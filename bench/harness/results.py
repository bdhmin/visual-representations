#!/usr/bin/env python3
"""Summarise the bench verdicts as markdown: python3 results.py > results.md

Each round is one frozen version of the skill run on its tasks; v2e is the version that ships.
Every pair was judged twice, once in each A/B order; both verdicts count.
"""
import json, pathlib, statistics as st

HERE = pathlib.Path(__file__).resolve().parent
NAMES = {"t1-sleep": "Sleep and GPA survey (explore and present)", "t2-energy": "Household electricity: what drives the bill",
         "t3-deseq": "RNA-seq results for a lab meeting", "t4-ww1": "Study tool: causes of World War I",
         "t5-survey": "Advice only: engagement survey chart", "t6-fix": "Fix a broken, cluttered sales dashboard",
         "t7-states": "News graphic: unemployment by state, phone-first", "t8-budget": "University budget for a board packet",
         "t9-thesis": "Planner: can I defend by August?"}
DIMS = ["fit", "answer", "truth", "interaction", "craft", "phone", "overall"]


def verdicts(task, c1, c2):
    out = []
    for suffix in ("", "-swap"):
        p = HERE.parent / "judge-local" / f"{task}-{c1}-{c2}{suffix}" / "verdict.json"
        if p.is_file():
            out.append(json.loads(p.read_text()))
    return out


def cost(task, cond):
    p = HERE.parent / "runs-local" / f"{task}-{cond}" / "result.json"
    if not p.is_file():
        return None
    r = json.loads(p.read_text())
    return r.get("total_cost_usd"), (r.get("duration_ms") or 0) / 60000


def table(final_for, label):
    rows, wins, scores = [], {"skill": 0, "base": 0, "tie": 0}, {"skill": {}, "base": {}}
    for task in NAMES:
        cond = final_for(task)
        if not cond:
            continue
        vs = verdicts(task, "base", cond)
        if not vs:
            continue
        marks = []
        for v in vs:
            w = v.get("winner_condition")
            who = "skill" if w == cond else ("base" if w == "base" else "tie")
            wins[who] += 1
            s = (v.get("verdict") or {}).get("strength")
            marks.append({"skill": "skill", "base": "bare", "tie": "tie"}[who] + (f" ({s})" if who != "tie" else ""))
            for lab, c in v["mapping"].items():
                side = "skill" if c == cond else "base"
                for k in DIMS:
                    x = ((v.get("verdict") or {}).get(lab) or {}).get(k)
                    if isinstance(x, (int, float)):
                        scores[side].setdefault(k, []).append(x)
        cb, cs = cost(task, "base"), cost(task, cond)
        rows.append(f"| {NAMES[task]} | {cond} | {' · '.join(marks)} | ${cb[0]:.2f} / ${cs[0]:.2f} |")
    lines = [f"### {label}", "", "| Task | Skill version | Winner, each A/B order (strength 1 slight, 2 clear, 3 decisive) | Cost: bare / skill |",
             "| --- | --- | --- | --- |", *rows, "",
             f"**Judgments won:** skill {wins['skill']}, bare model {wins['base']}" + (f", ties {wins['tie']}" if wins['tie'] else "") + ".", "",
             "| Mean score (1–10) | " + " | ".join(DIMS) + " |", "| --- |" + " --- |" * len(DIMS)]
    for side, name in (("skill", "With the skill"), ("base", "Bare Opus 5.5, extra-high")):
        lines.append(f"| {name} | " + " | ".join(f"{st.mean(scores[side][k]):.2f}" if scores[side].get(k) else "–" for k in DIMS) + " |")
    return "\n".join(lines)


def fixed(cond):
    return lambda t: cond if verdicts(t, "base", cond) else None


print(table(fixed("v2e"), "Final skill (v2e) against bare Opus 5.5 at extra-high effort, all nine tasks"))
print()
print(table(fixed("v2b"), "Earlier revision (v2b), all nine tasks"))
print()
print(table(fixed("v1"), "The merged skill before the revamp (v1), one A/B order"))
for c, what in (("v2a", "first revision, three tasks"), ("v2c", "study and advice lessons"), ("v2d", "calibrated claims")):
    if any(verdicts(t, "base", c) for t in NAMES):
        print()
        print(table(fixed(c), f"Intermediate revision {c} ({what})"))
