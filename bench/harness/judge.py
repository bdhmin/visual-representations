#!/usr/bin/env python3
"""Blind pairwise judge for the visual-representations bench.

    python3 judge.py pair <task> <cond1> <cond2> [--swap] [--effort high]
    python3 judge.py report [cond1 cond2]

pair: copies both runs' out/ and replies into bench/judge-local/<task>-<c1>-<c2>[-swap]/ as
A/ and B/ (which is which is decided by a hash of the task, flipped by --swap), with the
request, the data, both runs' screenshots and neutral metrics, and runs Claude Code
headless in that folder (Opus 5.5, JUDGE_EFFORT or high) on judge-brief.md. The verdict
JSON is saved with the mapping back to conditions in verdict.json. Run measure.py on both
runs first. The published verdicts were judged inside a network-isolated sandbox that
saw only the judging folder; this portable version has none.
"""
import hashlib, json, os, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
BENCH = HERE.parent
RUNS, TASKS, JUDGE = BENCH / "runs-local", BENCH / "tasks", BENCH / "judge-local"


def reply_text(run):
    r = json.loads((run / "result.json").read_text())
    return (r.get("result") or "").strip()


def pair(task, c1, c2, swap=False, effort="high"):
    r1, r2 = RUNS / f"{task}-{c1}", RUNS / f"{task}-{c2}"
    for r in (r1, r2):
        if not (r / "result.json").is_file():
            sys.exit(f"missing run {r.name}")
    first_is_c1 = int(hashlib.sha1(task.encode()).hexdigest(), 16) % 2 == 0
    if swap:
        first_is_c1 = not first_is_c1
    mapping = {"A": c1, "B": c2} if first_is_c1 else {"A": c2, "B": c1}
    name = f"{task}-{c1}-{c2}" + ("-swap" if swap else "")
    jd = JUDGE / name
    if jd.exists():
        shutil.rmtree(jd)
    jd.mkdir(parents=True)
    (jd / "shots").mkdir()
    shutil.copy(TASKS / task / "request.md", jd / "request.md")
    if (TASKS / task / "files").is_dir():
        shutil.copytree(TASKS / task / "files", jd / "data")
    metrics = {}
    for label, cond in mapping.items():
        run = RUNS / f"{task}-{cond}"
        (jd / label).mkdir()
        if (run / "out").is_dir():
            shutil.copytree(run / "out", jd / label / "out")
        reply = reply_text(run)
        reply = re.sub(r"\S*skills/visual-representations\S*", "(a reference file)", reply)
        (jd / label / "reply.md").write_text(reply + "\n")
        for s in (run / "shots").glob("*.png") if (run / "shots").is_dir() else []:
            shutil.copy(s, jd / "shots" / f"{label}-{s.name}")
        m = json.loads((run / "measure.json").read_text()) if (run / "measure.json").is_file() else {}
        metrics[label] = {k: m.get(k) for k in ("page", "files", "page_kb", "desk", "desk_dark", "phone", "controls")}
    (jd / "metrics.json").write_text(json.dumps(metrics, indent=1))
    brief = (HERE / "judge-brief.md").read_text()
    prompt = brief + "\n\nThe folder is your working directory."
    cmd = ["claude", "-p", prompt,
           "--model", os.environ.get("JUDGE_MODEL", "claude-opus-5-5"), "--effort", effort,
           "--safe-mode", "--strict-mcp-config", "--disable-slash-commands",
           "--tools", "Bash", "Read", "Glob", "Grep", "--allowedTools", "Bash", "Read", "Glob", "Grep",
           "--permission-mode", "dontAsk", "--max-budget-usd", "6", "--no-session-persistence",
           "--output-format", "json"]
    p = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, cwd=jd)
    (jd / "judge-raw.json").write_text(p.stdout)
    try:
        res = json.loads(p.stdout)
        text = res.get("result") or ""
        cost = res.get("total_cost_usd")
    except Exception:
        text, cost = p.stdout, None
    verdict = None
    for m in re.finditer(r"\{", text):
        try:
            cand = json.loads(text[m.start():])
            verdict = cand
            break
        except Exception:
            try:
                dec = json.JSONDecoder().raw_decode(text[m.start():])[0]
                if isinstance(dec, dict) and "winner" in dec:
                    verdict = dec
            except Exception:
                pass
    out = {"task": task, "mapping": mapping, "swap": swap, "effort": effort, "cost_usd": cost, "verdict": verdict}
    if verdict and verdict.get("winner") in ("A", "B"):
        out["winner_condition"] = mapping[verdict["winner"]]
    elif verdict:
        out["winner_condition"] = "tie"
    (jd / "verdict.json").write_text(json.dumps(out, indent=1))
    (jd / "reply.txt").write_text(text)
    print(name, "->", out.get("winner_condition"), verdict and verdict.get("strength"), cost)
    return out


def report(c1=None, c2=None):
    rows = []
    for v in sorted(JUDGE.glob("*/verdict.json")):
        d = json.loads(v.read_text())
        conds = set(d["mapping"].values())
        if c1 and conds != {c1, c2}:
            continue
        rows.append(d)
    dims = ["fit", "answer", "truth", "interaction", "craft", "phone", "overall"]
    by = {}
    for d in rows:
        vd = d.get("verdict") or {}
        for label, cond in d["mapping"].items():
            s = vd.get(label) or {}
            for k in dims:
                if isinstance(s.get(k), (int, float)):
                    by.setdefault(cond, {}).setdefault(k, []).append(s[k])
        print(f"{d['task']:12} {'swap' if d['swap'] else '    '} winner={d.get('winner_condition'):6} strength={vd.get('strength')} "
              f"A={d['mapping']['A']} | {vd.get('reason','')[:150]}")
    for cond, ks in by.items():
        print(cond, " ".join(f"{k}={sum(v)/len(v):.2f}" for k, v in ks.items()))
    wins = {}
    for d in rows:
        wins[d.get("winner_condition")] = wins.get(d.get("winner_condition"), 0) + 1
    print("wins", wins)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "pair":
        pair(a[1], a[2], a[3], swap="--swap" in a, effort=(a[a.index("--effort") + 1] if "--effort" in a else os.environ.get("JUDGE_EFFORT", "high")))
    elif a and a[0] == "report":
        report(*(a[1:3] if len(a) >= 3 else []))
    else:
        print(__doc__)
