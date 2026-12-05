#!/usr/bin/env python3
"""Plan the interactions for a visualization from a list of functions.

Usage:
  python plan_ui.py spec.json            # markdown interaction plan
  python plan_ui.py spec.json --json     # machine-readable plan

spec.json:
  {"form": "<chosen form>", "devices": ["mouse", "touch", "keyboard"],
   "frame": [1200, 800],
   "functions": [{"name": "Add an element", "intent": "create", "target": "mark", "value": "position",
                  "frequency": "high", "risk": "safe", "choices": "few", "shown_as_marks": false}, ...],
   "texts": [{"name": "Stop name", "importance": "identity", "count": 6}, ...]}

Fields: intent, target, value, frequency and risk take the values listed in data/interactions.json.
`choices` (few|many) says how many valid places or options a create or pick has.
`shown_as_marks` marks a count the graphic already draws as repeated marks.
`actions_on_target` (optional) is how many functions share the same target; computed if absent.
Standard library only.
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "interactions.json")
IMPORTANCE = {"identity": "P0", "answer": "P1", "detail": "P2", "exact": "P3"}


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def choose(fn, n_on_target, devices):
    """Return (direct, fast, fallback, rules) method keys for one function."""
    it, tg, val = fn["intent"], fn["target"], fn.get("value", "none")
    freq, risk = fn.get("frequency", "medium"), fn.get("risk", "safe")
    many = fn.get("choices") == "many"
    rules = ["R1"]
    direct = fast = fallback = None

    if it == "inspect":
        direct, fast, fallback = "hover", "roving-focus", "popover"
    elif it == "select":
        direct, fast, fallback = "click-select", "command-bar" if many else "roving-focus", "list-mirror"
    elif it == "connect":
        direct, fast, fallback = "hover", "click-select", "roving-focus"
    elif it == "navigate":
        direct, fast, fallback = "zoom-pan", "shortcut", "control-zone"
    elif it == "learn":
        direct, fast, fallback = "control-zone", "shortcut", "command-bar"
    elif it == "history":
        direct, fast, fallback = "control-zone", "shortcut", "command-bar"
        rules.append("R16")
    elif it == "create":
        rules.append("R4")
        direct = "command-bar" if many else "ghost-target"
        fast = "command-bar" if not many else "shortcut"
        fallback = "list-mirror"
        if val == "position":
            rules.append("R12")
    elif tg in ("view", "parameter"):
        rules.append("R3")
        direct = "scrub" if val == "continuous" and tg == "parameter" else "control-zone"
        fast = "shortcut"
        fallback = "control-zone" if direct != "control-zone" else "command-bar"
    elif it == "filter" and tg == "scale":
        direct, fast, fallback = "brush", "drag-handle", "control-zone"
    elif it == "filter":
        direct, fast, fallback = "on-mark-control", "shortcut", "list-mirror"
    else:
        rules.append("R2")
        if val == "toggle":
            rules.append("R6"); direct = "on-mark-control"
        elif val == "count":
            rules.append("R9"); direct = "on-mark-control" if fn.get("shown_as_marks") else "popover"
        elif val == "text":
            rules.append("R11"); direct = "inline-edit"
        elif val == "position":
            rules.append("R12"); direct = "drag-mark"
        elif val == "continuous":
            rules.append("R10"); direct = "drag-handle"
        elif val == "many":
            rules.append("R8"); direct = "popover"
        elif val == "few":
            rules.append("R7"); direct = "popover"
        else:
            direct = "popover" if n_on_target > 1 else "on-mark-control"
        fast = {"many": "command-bar", "text": "shortcut", "continuous": "scrub"}.get(val, "shortcut")
        fallback = "popover" if direct != "popover" else "roving-focus"
        if it in ("delete", "reorder") and fallback == "roving-focus":
            fallback = "list-mirror"

    if risk in ("destructive", "reversible") and it != "history":
        rules.append("R5")
    if freq == "high":
        rules.append("R13")
        if direct in ("context-menu", "command-bar") and it != "create":
            direct = "on-mark-control" if tg in ("mark", "relation") else "control-zone"
    elif freq == "low":
        rules.append("R14")
        if direct == "on-mark-control" and n_on_target > 1:
            direct = "popover"
    if "touch" in devices:
        rules.append("R15")
        if direct == "hover":
            direct = "click-select"
    return direct, fast, fallback, rules


SHORTCUTS = {
    ("delete", None): "Delete",
    ("history", None): "Ctrl+Z / Ctrl+Shift+Z",
    ("create", None): "/",
    ("reorder", None): "[ and ]",
    ("annotate", None): "N",
    ("learn", None): "?",
    ("navigate", None): "0 (fit)",
    ("select", None): "Tab, arrows, Enter",
    ("inspect", None): "Focus shows it",
    ("elaborate", None): "1 / 2 / 3",
    ("modify", "count"): "+ and -",
    ("modify", "position"): "Arrow keys",
    ("modify", "few"): "1 to 5",
    ("modify", "text"): "Enter to edit",
    ("modify", "continuous"): "Arrow keys",
}


def shortcut_for(fn, used):
    it, val = fn["intent"], fn.get("value", "none")
    key = SHORTCUTS.get((it, val)) or SHORTCUTS.get((it, None))
    if it == "select" and fn.get("choices") == "many":
        key = "/"
    if not key and fn.get("frequency") == "low":
        return None
    if not key:
        for ch in fn["name"].upper():
            if ch.isalpha() and ch not in used and ch not in "NZ":
                key = ch
                break
    if key in used:
        key = None
    if key:
        used.add(key)
    return key


def patterns_for(fn, methods, data):
    scored = []
    for p in data["patterns"]:
        if fn["intent"] not in p["intents"] or fn["target"] not in p["targets"]:
            continue
        if p["key"] == "count-beads" and fn.get("value") != "count":
            continue
        if p["key"] in ("inline-label-edit",) and fn.get("value") != "text":
            continue
        if p["key"] in ("scrub-value",) and fn.get("value") not in ("continuous", "count", "date"):
            continue
        if p["key"] in ("toggle-on-connection",) and fn.get("value") != "toggle":
            continue
        if p["key"] in ("drag-reorder", "insert-after") and fn["intent"] not in ("reorder", "create"):
            continue
        s = 2 + (fn["target"] in p["targets"]) + len(set(p["methods"]) & set(methods))
        if fn.get("value") == "count" and p["key"] == "count-beads" and fn.get("shown_as_marks"):
            s += 3
        if fn.get("value") == "position" and p["key"] in ("drag-reorder", "insert-after"):
            s += 2
        if fn.get("risk") in ("destructive", "reversible") and p["key"] == "undo-toast":
            s += 3
        if fn.get("choices") == "many" and p["key"] == "type-to-add":
            s += 3
        if fn.get("choices") != "many" and p["key"] == "ghost-insert":
            s += 2
        scored.append((s, p["key"]))
    return [k for _, k in sorted(scored, reverse=True)[:2]]


def plan(spec, data):
    devices = spec.get("devices", ["mouse", "keyboard"])
    fns = spec["functions"]
    by_target = {}
    for f in fns:
        by_target[f["target"]] = by_target.get(f["target"], 0) + 1
    used = set()
    out = []
    for f in fns:
        n = f.get("actions_on_target", by_target[f["target"]])
        d, fa, fb, rules = choose(f, n, devices)
        key = shortcut_for(f, used)
        if not key and fa == "shortcut":
            fa = "command-bar"
            if fb == "command-bar":
                fb = "control-zone" if f["target"] in ("view", "parameter") else "popover"
        if fb == d:
            fb = "roving-focus"
        out.append({"function": f["name"], "intent": f["intent"], "target": f["target"],
                    "direct": d, "fast": fa, "fallback": fb, "shortcut": key,
                    "patterns": patterns_for(f, [d, fa, fb], data), "rules": rules})

    # clutter: tiers and budget
    w, h = spec.get("frame", [1200, 800])
    budget = int(w * h / (80 * 40))
    texts = []
    persistent = 0
    for t in spec.get("texts", []):
        tier = IMPORTANCE.get(t.get("importance", "detail"), "P2")
        texts.append({"text": t["name"], "tier": tier, "count": t.get("count", 1)})
        if tier in ("P0", "P1"):
            persistent += t.get("count", 1)
    zone = sorted({o["function"] for o in out if "control-zone" in (o["direct"], o["fallback"]) and
                   next(f for f in fns if f["name"] == o["function"])["target"] in ("view", "parameter")})
    needs = []
    intents = {f["intent"] for f in fns}
    edits = intents & {"create", "delete", "modify", "reorder", "annotate"}
    if edits and "history" not in intents:
        needs.append("Add an Undo/Redo function (R16): edits are possible but no history function is listed.")
    if edits and "learn" not in intents:
        needs.append("Add a ? shortcut sheet and an empty state (R16).")
    if "create" in intents:
        needs.append("Design the empty state: ghosts plus one sentence on how to add the first element.")
    if any(o["direct"] == "brush" for o in out) and any(o["direct"] == "zoom-pan" for o in out):
        needs.append("Brush and pan both want drag on empty space: give pan a modifier (Space+drag) or brush a mode.")
    if any(o["direct"] == "hover" for o in out) and "touch" in devices:
        needs.append("Hover-only detail found on a touch target: show it on tap.")
    return {"form": spec.get("form", ""), "devices": devices, "functions": out, "control_zone": zone,
            "texts": texts, "persistent_labels": persistent, "label_budget": budget,
            "over_budget": persistent > budget, "add": needs}


def to_markdown(p, data):
    M = {m["key"]: m["name"] for m in data["methods"]}
    PT = {x["key"]: x["name"] for x in data["patterns"]}
    L = [f"# Interaction plan{': ' + p['form'] if p['form'] else ''}", "",
         f"Devices: {', '.join(p['devices'])}", "",
         "| Function | Direct (on the graphic) | Fast | Fallback | Key | Patterns |", "| --- | --- | --- | --- | --- | --- |"]
    for o in p["functions"]:
        L.append(f"| {o['function']} | {M[o['direct']]} | {M[o['fast']]} | {M[o['fallback']]} | "
                 f"{o['shortcut'] or '—'} | {', '.join(PT[k] for k in o['patterns'])} |")
    L += ["", f"**Control zone** (one place, view-wide only): {', '.join(p['control_zone']) or 'none needed'}", ""]
    if p["texts"]:
        L += ["| Text | Tier | Count | Shown |", "| --- | --- | --- | --- |"]
        T = {t["key"]: t for t in data["clutter"]["tiers"]}
        L += [f"| {t['text']} | {t['tier']} {T[t['tier']]['name']} | {t['count']} | {T[t['tier']]['shown']} |" for t in p["texts"]]
        L += ["", f"Persistent labels at default detail: {p['persistent_labels']} (budget about {p['label_budget']})"
              + (" — over budget: move some P1 text to P2 or aggregate." if p["over_budget"] else "."), ""]
    if p["add"]:
        L += ["**Also add**", ""] + [f"- {x}" for x in p["add"]] + [""]
    rules = {r["id"]: r for r in data["rules"]}
    used = sorted({r for o in p["functions"] for r in o["rules"]}, key=lambda r: int(r[1:]))
    L += ["**Rules applied:** " + "; ".join(f"{r} {rules[r]['if']}" for r in used)]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    data = load()
    with open(a.spec, encoding="utf-8") as f:
        spec = json.load(f)
    p = plan(spec, data)
    print(json.dumps(p, indent=2, ensure_ascii=False) if a.json else to_markdown(p, data))


if __name__ == "__main__":
    main()
