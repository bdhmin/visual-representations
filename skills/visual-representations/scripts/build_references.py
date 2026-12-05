#!/usr/bin/env python3
"""Regenerate the data-form and interaction markdown from data/forms.json and data/interactions.json.

    python scripts/build_references.py          # rebuild the files listed below
    python scripts/build_references.py --check  # exit 1 if any of them is out of date with the data

data/forms.json is the single source of truth for
    references/choosing/decision-path.md, dimensionality.md, composition.md, specialists.md
    references/forms/<family>.md (one per family)
and data/interactions.json for
    references/interaction/vocabulary.md, methods.md, patterns.md, clutter.md

The few sentences on those pages that are not about any one entry (a page's opening line, the
notes under a table, short lists of advice) live in each file's top-level "prose" object, keyed
by page. references/choosing/corpus-evidence.md and references/interaction/ui-contract.md are
written by hand; references/catalogue/ has its own builder (scripts/build_catalogue.py).
Edit the data, then run this script.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORMS = ROOT / "data" / "forms.json"
INTERACTIONS = ROOT / "data" / "interactions.json"
CHOOSING = ROOT / "references" / "choosing"
FORMS_REF = ROOT / "references" / "forms"
INTERACTION = ROOT / "references" / "interaction"

TIERS = ["core", "specialist"]


def page(title, *blocks, gap=3):
    """A page: the title, `gap` blank lines, then blocks separated by one blank line."""
    return "\n".join([f"# {title}"] + [""] * gap + ["\n\n".join(blocks)]) + "\n"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def bullets(items):
    return "\n".join(f"- {x}" for x in items)


def numbered(items):
    return "\n".join(f"{i}. {x}" for i, x in enumerate(items, 1))


# ---------------------------------------------------------------- data forms

def by_tier_then_name(leaves):
    return sorted(leaves, key=lambda l: (TIERS.index(l["tier"]), l["name"]))


def starred(leaf):
    """A form's name, with an asterisk when it is a specialist form."""
    return leaf["name"] + ("" if leaf["tier"] == "core" else "*")


def render_leaf(lid, l, f):
    lv = f["leaves"]
    out = [f"### {l['name']}", "",
           " · ".join([f"**Id:** `{lid}`", f"**Tier:** {l['tier']}", f"**Data:** {', '.join(l['data_dim'])}",
                       f"**Display:** {l['display_dim']}", f"**Composition:** {l['composition']}"]),
           " · ".join([f"**Structure:** {', '.join(l['structure'])}", f"**Task:** {', '.join(l['task'])}",
                       f"**Channels:** {', '.join(l['channels'])}"]),
           ""]
    for key, label in [("why", "Encodes"), ("use_when", "Use when"), ("encode", "Visual grammar"),
                       ("interactions", "Interactions"), ("build_notes", "Build notes")]:
        out += [f"**{label}.** {l[key]}", ""]
    out += [f"**Avoid.** {'; '.join(l['avoid'])}.", ""]
    nb = []
    for n in l["neighbors"]:
        other = lv[n["id"]]
        where = "" if other["family"] == l["family"] else f" [{other['family']}]"
        nb.append(f"{other['name']}{where}: {n['difference']}")
    out += ["**Neighbors.** " + " · ".join(nb), ""]
    if l.get("mermaid"):
        out += ["**Starter.**", "", "```mermaid", l["mermaid"], "```", ""]
    out += ["**Corpus precedents.** " + ", ".join(f"{name} ({n:,})" for name, n in l["corpus"]), ""]
    return out


def render_family(fam, f):
    leaves = by_tier_then_name([dict(l, id=lid) for lid, l in f["leaves"].items() if l["family"] == fam["key"]])
    lines = [f"# {fam['name']}", "",
             f"{fam['covers']}. Corpus genre: {fam['corpus_genre']} ({fam['corpus_count']:,} exemplars).", "",
             f"{len(leaves)} forms.", "",
             "## Contents", ""]
    for tier in TIERS:
        names = [l["name"] for l in leaves if l["tier"] == tier]
        if names:
            lines.append(f"- **{tier.capitalize()}:** " + ", ".join(names))
    lines += ["", table(["Form", "Data", "Display", "Composition", "Channels"],
                        [[l["name"], ", ".join(l["data_dim"]), l["display_dim"], l["composition"], ", ".join(l["channels"])]
                         for l in leaves]),
              "", "---", ""]
    for l in leaves:
        lines += render_leaf(l["id"], l, f) + ["---", ""]
    return "\n".join(lines).rstrip("\n") + "\n"


def render_node(nid, f, depth, out):
    node, ind = f["nodes"][nid], "  " * depth
    out.append(f"{ind}- **`{nid}`** [{node['axis']} · {node['kind']}] {node['q']}")
    for opt in node["options"]:
        head = f"{ind}  - `{opt['id']}` {opt['label']}" + (f" — when `{opt['when']}`" if "when" in opt else "") + " →"
        if opt["to"].startswith("leaf:"):
            leaf = f["leaves"][opt["to"][len("leaf:"):]]
            out.append(f"{head} **{leaf['name']}** (data {'/'.join(leaf['data_dim'])} → display {leaf['display_dim']})")
        else:
            out.append(head)
            render_node(opt["to"], f, depth + 2, out)
    if node.get("default"):
        out.append(f"{ind}  - default: " + "; ".join(f"`{cond}` ⇒ {to}" for cond, to in node["default"]))
    return out


def render_decision_path(f):
    p = f["prose"]["decision-path"]
    return page("Decision path", p["intro"], "\n".join(render_node("root", f, 0, [])))


def render_dimensionality(f):
    dims, p = f["dimensions"], f["prose"]["dimensionality"]
    displays = [d["key"] for d in dims["display"]]
    rows = []
    for d in dims["data"]:
        row = [f"**{d['key']}**"]
        for disp in displays:
            hits = by_tier_then_name([l for l in f["leaves"].values()
                                      if d["key"] in l["data_dim"] and l["display_dim"] == disp])
            row.append(", ".join(starred(l) for l in hits) or "·")
        rows.append(row)
    return page(
        "Dimensionality",
        p["intro"],
        f"**The rule.** {dims['rule']}",
        "## Data dimensionality",
        table(["Class", "Meaning", "Example", "Default display"],
              [[f"**{d['key']}** {d['name']}", d["definition"], d["example"], d["default_display"]] for d in dims["data"]]),
        "## Display dimensionality",
        table(["Display", "What it is", "When"],
              [[f"**{d['key']}**", d["definition"], d["when"]] for d in dims["display"]]),
        "## Forms by data and display dimensionality",
        p["forms_table"],
        table(["Data ↓ / Display →"] + displays, rows),
        "## How the extra dimensions are carried",
        p["channels_intro"],
        numbered(p["channels"]),
        "## Common mistakes",
        bullets(p["mistakes"]),
    )


def render_composition(f):
    comp, p = f["composition"], f["prose"]["composition"]
    rungs = []
    for r in comp["ladder"]:
        hits = sorted((l for l in f["leaves"].values() if l["composition"] == r["key"]), key=lambda l: l["name"])
        rungs.append([f"**{r['rank']}. {r['name']}**", r["definition"], ", ".join(starred(l) for l in hits) or p["empty_rung"]])
    return page(
        "Composition",
        f"**The rule.** {comp['rule']}",
        "## The ladder",
        p["ladder_intro"],
        table(["Rung", "Holds the variables by", "Forms"], rungs),
        "## Finding the spine",
        p["spine_intro"],
        table(["Spine", "When", "Fold the rest as"], [[f"**{s['name']}**", s["when"], s["fold"]] for s in comp["spines"]]),
        "## Tests before splitting into panels",
        bullets(comp["tests"]),
        "## Folding moves",
        bullets(p["folding_moves"]),
        "## When linked views are right",
        p["linked_views"],
    )


def render_specialists(f):
    rows = [[s["form"], s["domain"], s["data_dim"], f"{', '.join(s['when'])} ({s['need']})", f"{s['count']:,}",
             f["leaves"][s["leaf"]]["name"] if s.get("leaf") else ""] for s in f["specialists"]]
    return page("Specialist forms", f["prose"]["specialists"]["intro"],
                table(["Form", "Domain", "Data", "Triggers (need)", "Corpus", "Path leaf"], rows))


# ---------------------------------------------------------------- interaction

def rating(n, top=3):
    return "●" * n + "○" * (top - n)


def render_vocabulary(d):
    p = d["prose"]["vocabulary"]
    return page(
        "Vocabulary",
        p["intro"],
        "## Intents",
        table(["Intent", "The user is asking", "Examples"], [[f"`{x['key']}` {x['name']}", x["question"], x["examples"]] for x in d["intents"]]),
        "## Targets",
        table(["Target", "Examples"], [[f"`{x['key']}` {x['name']}", x["examples"]] for x in d["targets"]]),
        "## Values",
        table(["Value", "Examples"], [[f"`{x['key']}` {x['name']}", x["examples"]] for x in d["values"]]),
        "## Frequency",
        ", ".join(f"`{x}`" for x in d["frequency"]),
        "## Risk",
        ", ".join(f"`{x}`" for x in d["risk"]) + ". " + p["risk"],
    )


def render_methods(d):
    p = d["prose"]["methods"]
    rows = [[m["name"], m["role"], rating(m["discover"]), rating(m["speed"]), rating(m["a11y"]),
             ", ".join(m["devices"]), p["clutter_levels"][m["clutter"]]] for m in d["methods"]]
    entries = [f"### {m['name']}\n\n"
               f"**Key:** `{m['key']}` · **Role:** {m['role']} · **Devices:** {', '.join(m['devices'])}\n\n"
               f"**How.** {m['how']}\n\n"
               f"**Caveat.** {m['caveat']}" for m in d["methods"]]
    return page("Methods: ways to perform a function", p["intro"],
                table(["Method", "Role", "Discoverable", "Fast", "Accessible", "Devices", "Clutter"], rows), *entries)


def render_patterns(d):
    intent = {x["key"]: x["name"] for x in d["intents"]}
    method = {x["key"]: x["name"] for x in d["methods"]}

    def facets(x):
        return (", ".join(intent[k] for k in x["intents"]), ", ".join(x["targets"]),
                ", ".join(method[k] for k in x["methods"]) or "—")

    rows = [[x["name"], *facets(x)] for x in d["patterns"]]
    entries = []
    for x in d["patterns"]:
        i, t, m = facets(x)
        entries.append(f"### {x['name']}\n\n"
                       f"**Key:** `{x['key']}` · **Intents:** {i} · **Targets:** {t} · **Methods:** {m}\n\n"
                       f"**What.** {x['what']}\n\n**Use when.** {x['when']}\n\n**Avoid.** {x['avoid']}\n\n**Build.** {x['build']}")
    return page("Patterns", f"{len(d['patterns'])} reusable interaction designs. {d['prose']['patterns']['intro']}",
                table(["Pattern", "Intents", "Targets", "Methods"], rows), *entries)


def render_clutter(d):
    c = d["clutter"]
    return page(
        "Text and clutter",
        f"**The rule.** {c['rule']}",
        "## Priority tiers",
        table(["Tier", "Name", "What", "Shown"], [[t["key"], t["name"], t["what"], t["shown"]] for t in c["tiers"]]),
        f"**Budget.** {c['budget']}",
        "## Tactics",
        bullets(f"**{t['name']}.** {t['how']}" for t in c["tactics"]),
        "## Resolving a crowded label, in order",
        numbered(d["prose"]["clutter"]["crowded_label"]),
    )


# ---------------------------------------------------------------- build

def build():
    f = json.loads(FORMS.read_text(encoding="utf-8"))
    d = json.loads(INTERACTIONS.read_text(encoding="utf-8"))
    files = {
        CHOOSING / "decision-path.md": render_decision_path(f),
        CHOOSING / "dimensionality.md": render_dimensionality(f),
        CHOOSING / "composition.md": render_composition(f),
        CHOOSING / "specialists.md": render_specialists(f),
    }
    for fam in f["families"]:
        files[FORMS_REF / f"{fam['key']}.md"] = render_family(fam, f)
    files[INTERACTION / "vocabulary.md"] = render_vocabulary(d)
    files[INTERACTION / "methods.md"] = render_methods(d)
    files[INTERACTION / "patterns.md"] = render_patterns(d)
    files[INTERACTION / "clutter.md"] = render_clutter(d)
    return files


if __name__ == "__main__":
    files = build()
    if "--check" in sys.argv:
        stale = [str(p.relative_to(ROOT)) for p, s in files.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != s]
        if stale:
            print("Out of date:", ", ".join(stale)); sys.exit(1)
        print("Reference markdown is up to date with the data"); sys.exit(0)
    for p, s in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(s, encoding="utf-8")
    print(f"Wrote {len(files)} files")
