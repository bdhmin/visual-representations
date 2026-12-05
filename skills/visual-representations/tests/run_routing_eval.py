#!/usr/bin/env python3
"""Routing benchmark: does the skill help an agent pick a fitting representation?

Each prompt in routing_prompts.json is a realistic student request with a list of
acceptable representation types. The script asks a Claude model to recommend one
type (plus up to two alternatives) under two conditions:

  with_skill     the model gets SKILL.md and references/catalogue/routing.md as its system
                 prompt and two tools to look up entries in references/catalogue/ (the way an
                 agent would use the skill's catalogue route)
  without_skill  the same request and answer format, no skill

and scores:
  top1   the recommendation is an acceptable type
  top3   the recommendation or an alternative is acceptable
  named  the recommendation matches some catalogue type (vocabulary coverage)

Usage
  pip install anthropic
  export ANTHROPIC_API_KEY=...
  python tests/run_routing_eval.py                       # all prompts, both conditions
  python tests/run_routing_eval.py --limit 5 --runs 3    # quick check, 3 repeats each
  python tests/run_routing_eval.py --judge               # let the model judge unmatched names
  python tests/run_routing_eval.py --mock                # no API: checks the pipeline only

Results go to tests/results/<timestamp>/ (results.jsonl and summary.md).
"""
import argparse, json, os, re, sys, time, random, difflib, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "types.json").read_text())
TYPES = {t["name"]: t for t in DATA["types"] if t["tier"] != "interface pattern"}
CATALOGUE = ROOT / "references" / "catalogue"
SKILL_BODY = ((ROOT / "SKILL.md").read_text().split("---", 2)[2].strip()
              + "\n\n" + (CATALOGUE / "routing.md").read_text().strip())

# Common names people use that are not already listed as aliases in the data.
EXTRA_ALIASES = {
    "fishbone diagram": "ishikawa diagram", "cause and effect diagram": "ishikawa diagram",
    "subway map": "transit map", "metro map": "transit map", "tube map": "transit map",
    "er diagram": "entity relationship diagram", "erd": "entity relationship diagram",
    "state machine": "state diagram", "finite state machine": "state diagram", "fsm diagram": "state diagram",
    "state transition diagram": "state diagram", "uml sequence diagram": "sequence diagram",
    "node link diagram": "network diagram", "graph diagram": "network diagram", "social network graph": "network diagram",
    "force directed graph": "network diagram", "calendar heatmap": "calendar", "time series plot": "line chart",
    "time series": "line chart", "line plot": "line chart", "dichotomous key": "decision tree",
    "flow chart": "flowchart", "process flow diagram": "process diagram", "phylogenetic tree": "phylogenetic tree (cladogram)",
    "cladogram": "phylogenetic tree (cladogram)", "evolutionary tree": "phylogenetic tree (cladogram)",
    "survival curve": "kaplan-meier survival curve", "kaplan meier curve": "kaplan-meier survival curve",
    "correlation matrix": "heatmap", "adjacency matrix": "heatmap", "confusion matrix": "table",
    "comparison table": "table", "matrix": "table", "concept-map": "concept map", "mindmap": "mind map",
    "waffle chart": "isotype pictogram chart", "pictograph": "isotype pictogram chart", "donut chart": "pie chart",
    "grouped bar chart": "bar chart", "column chart": "bar chart", "dot plot": "scatterplot", "strip plot": "scatterplot",
    "ternary plot": "soil texture triangle", "ternary diagram": "soil texture triangle",
    "rotating wheel": "volvelle", "interactive wheel": "volvelle", "circle of fifths wheel": "volvelle",
    "rotating disc": "volvelle", "electroencephalogram": "signal trace", "eeg trace": "signal trace", "time-frequency plot": "spectrogram",
    "parallel text table": "canon table", "synopsis table": "canon table", "frequency response plot": "bode plot",
    "box and whisker plot": "box plot", "box-and-whisker plot": "box plot", "violin plot": "box plot",
    "pitch contour": "tone contour diagram", "pitch contour diagram": "tone contour diagram",
}


def norm(s):
    s = s.lower().replace("&", "and")
    s = re.sub(r"\((.*?)\)", r" \1 ", s)
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    s = re.sub(r"\b(interactive|animated|simple|annotated|labeled|labelled|an|a|the)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"s$", "", s)


ALIASES = {}
for name, t in TYPES.items():
    for a in [name] + t.get("also_called", []):
        ALIASES[norm(a)] = name
for a, name in EXTRA_ALIASES.items():
    ALIASES[norm(a)] = name


def resolve(answer):
    """Map a free-text type name to a catalogue type, or None."""
    if not answer:
        return None
    n = norm(answer)
    if n in ALIASES:
        return ALIASES[n]
    for suffix in (" diagram", " chart", " plot", " graph", " map"):
        if n.endswith(suffix) and n[: -len(suffix)] in ALIASES:
            return ALIASES[n[: -len(suffix)]]
        if n + suffix in ALIASES:
            return ALIASES[n + suffix]
    close = difflib.get_close_matches(n, ALIASES.keys(), n=1, cutoff=0.88)
    return ALIASES[close[0]] if close else None


# ---- the skill's lookup tools ------------------------------------------------------

def entry_text(name):
    t = TYPES.get(name) or TYPES.get(resolve(name) or "")
    if not t:
        return f"No entry named '{name}'. Use list_family to see names."
    md = (CATALOGUE / f"{t['family']}.md").read_text()
    m = re.search(r"^### " + re.escape(t["name"]) + r"\n(.*?)(?=^---$)", md, re.S | re.M)
    return "### " + t["name"] + "\n" + (m.group(1) if m else "")


def family_contents(family):
    p = CATALOGUE / f"{family}.md"
    if not p.exists():
        return "Unknown family. Families: " + ", ".join(f["key"] for f in DATA["families"])
    return p.read_text().split("\n---\n", 1)[0]


TOOLS_WITH_SKILL = [
    {"name": "read_entry", "description": "Read the full entry for one representation type from references/catalogue/ (the text under its '### name' heading).",
     "input_schema": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}},
    {"name": "list_family", "description": "Read the header and contents list of a family file in references/catalogue/, e.g. 'node-link'.",
     "input_schema": {"type": "object", "properties": {"family": {"type": "string"}}, "required": ["family"]}},
]
SUBMIT = {"name": "submit_answer", "description": "Submit your final choice of representation type for the request.",
          "input_schema": {"type": "object", "properties": {
              "recommendation": {"type": "string", "description": "The single representation type you recommend, by its common name."},
              "alternatives": {"type": "array", "items": {"type": "string"}, "maxItems": 2},
              "reason": {"type": "string"}}, "required": ["recommendation", "alternatives", "reason"]}}

TASK = ("A student sent the request below. Decide which visual representation type would serve them best. "
        "Do not build it. Call submit_answer with one recommendation, up to two alternatives, and a one-sentence reason.\n\n"
        "Request: {prompt}")
BASELINE_SYSTEM = "You are a helpful assistant who helps students choose visual representations for what they want to understand or communicate."


def run_model(client, model, prompt, with_skill, max_turns=8):
    system = (BASELINE_SYSTEM + "\n\nThe following skill is available to you.\n\n" + SKILL_BODY) if with_skill else BASELINE_SYSTEM
    tools = (TOOLS_WITH_SKILL if with_skill else []) + [SUBMIT]
    messages = [{"role": "user", "content": TASK.format(prompt=prompt)}]
    usage = {"input_tokens": 0, "output_tokens": 0}
    lookups = []
    for _ in range(max_turns):
        resp = client.messages.create(model=model, max_tokens=1500, system=system, tools=tools, messages=messages)
        usage["input_tokens"] += resp.usage.input_tokens
        usage["output_tokens"] += resp.usage.output_tokens
        messages.append({"role": "assistant", "content": resp.content})
        results = []
        for block in resp.content:
            if block.type != "tool_use":
                continue
            if block.name == "submit_answer":
                return block.input, usage, lookups
            out = entry_text(block.input.get("name", "")) if block.name == "read_entry" else family_contents(block.input.get("family", ""))
            lookups.append(f"{block.name}:{block.input}")
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": out})
        if not results:
            messages.append({"role": "user", "content": "Please call submit_answer now."})
        else:
            messages.append({"role": "user", "content": results})
    return {"recommendation": "", "alternatives": [], "reason": "no answer within turn limit"}, usage, lookups


def judge(client, model, answer, acceptable):
    q = (f"Is the visual representation '{answer}' essentially the same type as any of these: {', '.join(acceptable)}? "
         "Answer with only yes or no.")
    r = client.messages.create(model=model, max_tokens=5, messages=[{"role": "user", "content": q}])
    return r.content[0].text.strip().lower().startswith("y")


def mock_answer(prompt, with_skill):
    """Offline stand-in that exercises the pipeline. Not a measure of anything."""
    if with_skill:
        words = set(re.findall(r"[a-z]+", prompt.lower()))
        scored = sorted(TYPES.values(), key=lambda t: -len(words & set(re.findall(r"[a-z]+", (t["use_when"] + " " + t["name"]).lower()))))
        picks = [t["name"] for t in scored[:3]]
    else:
        picks = random.sample(["bar chart", "line chart", "pie chart", "flowchart", "mind map", "table"], 3)
    return {"recommendation": picks[0], "alternatives": picks[1:], "reason": "mock"}, {"input_tokens": 0, "output_tokens": 0}, []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default=os.environ.get("EVAL_MODEL", "claude-sonnet-5-5"))
    ap.add_argument("--prompts", default=str(ROOT / "tests" / "routing_prompts.json"))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--runs", type=int, default=1, help="repeats per prompt and condition")
    ap.add_argument("--conditions", default="with_skill,without_skill")
    ap.add_argument("--judge", action="store_true", help="ask the model whether unmatched names are equivalent to an acceptable type")
    ap.add_argument("--mock", action="store_true", help="no API calls; checks that the pipeline runs")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    prompts = json.loads(Path(args.prompts).read_text())
    for p in prompts:
        bad = [a for a in p["acceptable"] if a not in TYPES]
        if bad:
            sys.exit(f"{p['id']}: acceptable types not in catalogue: {bad}")
    if args.limit:
        prompts = prompts[: args.limit]

    client = None
    if not args.mock:
        try:
            import anthropic
        except ImportError:
            sys.exit("pip install anthropic (or run with --mock)")
        if not os.environ.get("ANTHROPIC_API_KEY"):
            sys.exit("Set ANTHROPIC_API_KEY (or run with --mock)")
        client = anthropic.Anthropic()

    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ("-mock" if args.mock else "")
    out = Path(args.out) if args.out else ROOT / "tests" / "results" / stamp
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    conds = [c.strip() for c in args.conditions.split(",") if c.strip()]
    for p in prompts:
        for cond in conds:
            for run in range(args.runs):
                t0 = time.time()
                if args.mock:
                    ans, usage, lookups = mock_answer(p["prompt"], cond == "with_skill")
                else:
                    ans, usage, lookups = run_model(client, args.model, p["prompt"], cond == "with_skill")
                rec = resolve(ans.get("recommendation", ""))
                alts = [resolve(a) for a in ans.get("alternatives", [])]
                top1 = rec in p["acceptable"]
                judged = False
                if not top1 and rec is None and args.judge and client and ans.get("recommendation"):
                    top1 = judged = judge(client, args.model, ans["recommendation"], p["acceptable"])
                top3 = top1 or any(a in p["acceptable"] for a in alts)
                row = {"id": p["id"], "condition": cond, "run": run, "tags": p.get("tags", []),
                       "answer": ans, "resolved": rec, "resolved_alternatives": alts,
                       "top1": top1, "top3": top3, "named": rec is not None, "judged": judged,
                       "lookups": lookups, "seconds": round(time.time() - t0, 2), **usage}
                rows.append(row)
                print(f"{p['id']} {cond:13} {'OK ' if top1 else ('~  ' if top3 else 'MISS')} {ans.get('recommendation','')!r}")
    with open(out / "results.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")

    def rate(cond, key, filt=lambda r: True):
        rs = [r for r in rows if r["condition"] == cond and filt(r)]
        return (sum(r[key] for r in rs) / len(rs)) if rs else float("nan"), len(rs)

    lines = [f"# Routing eval {stamp}", "", f"Model: {'mock' if args.mock else args.model} · prompts: {len(prompts)} · runs: {args.runs}", "",
             "| Condition | Top-1 | Top-3 | Named a catalogue type | Mean input tokens | Mean lookups |", "| --- | --- | --- | --- | --- | --- |"]
    for c in conds:
        rs = [r for r in rows if r["condition"] == c]
        mi = sum(r["input_tokens"] for r in rs) / max(len(rs), 1)
        ml = sum(len(r["lookups"]) for r in rs) / max(len(rs), 1)
        lines.append(f"| {c} | {rate(c,'top1')[0]:.0%} | {rate(c,'top3')[0]:.0%} | {rate(c,'named')[0]:.0%} | {mi:,.0f} | {ml:.1f} |")
    tiers = ["core", "specialist", "precedent"]
    lines += ["", "Top-1 by prompt tier:", "", "| Condition | " + " | ".join(tiers) + " |", "| --- |" + " --- |" * len(tiers)]
    for c in conds:
        cells = [f"{rate(c,'top1',lambda r,t=t: t in r['tags'])[0]:.0%}" for t in tiers]
        lines.append(f"| {c} | " + " | ".join(cells) + " |")
    misses = [r for r in rows if not r["top1"]]
    if misses:
        lines += ["", "Misses (recommendation not acceptable):", ""]
        for r in misses:
            lines.append(f"- {r['id']} {r['condition']}: {r['answer'].get('recommendation','')!r} → {r['resolved']}")
    if args.mock:
        lines += ["", "Mock run: answers come from a keyword stand-in, so these numbers only show that the pipeline works."]
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
