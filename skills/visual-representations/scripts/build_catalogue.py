#!/usr/bin/env python3
"""Regenerate the catalogue's markdown from data/types.json.

    python scripts/build_catalogue.py          # rebuild references/catalogue/*.md
    python scripts/build_catalogue.py --check  # exit 1 if the markdown is out of date with the data

data/types.json is the single source of truth for the catalogue. data/forms.json and
data/crosswalk.json supply the links from catalogue types to data forms (the "Data forms"
line in each entry and the table at the end of routing.md). Edit the data, then run this
script and scripts/validate.py.
"""
import json, sys, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "types.json"
FORMS = ROOT / "data" / "forms.json"
CROSSWALK = ROOT / "data" / "crosswalk.json"
REF = ROOT / "references" / "catalogue"
ROUTING = REF / "routing.md"

TYPE_FIELDS = [("encodes", "Encodes"), ("use_when", "Use when"), ("avoid_when", "Avoid when"),
               ("visual_grammar", "Visual grammar"), ("interactions", "Interactions"),
               ("build_notes", "Build notes")]
PATTERN_FIELDS = [("what_it_is", "What it is"), ("use_when", "Use when"), ("avoid_when", "Avoid when"),
                  ("behavior", "Behavior"), ("build_notes", "Build notes")]
TIER_ORDER = {"core": 0, "specialist": 1, "precedent": 2, "interface pattern": 3}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.replace("\u2013", "-").lower())


def name_variants(name):
    """'Family tree / cladogram' -> the whole name, each side of the slash, and with or without the parenthetical."""
    parts = re.split(r"\s*/\s*", name)
    out = {name, re.sub(r"\s*\(.*?\)", "", name)}
    for p in parts:
        out |= {p, re.sub(r"\s*\(.*?\)", "", p)}
    out |= set(re.findall(r"\((.*?)\)", name))
    return out


def load_forms():
    """Every data form: the decision-path leaves, then the specialists that have no leaf of their own."""
    f = json.loads(FORMS.read_text(encoding="utf-8"))
    forms = [{"name": x["name"], "where": f"references/forms/{x['family']}.md"} for x in f["leaves"].values()]
    leaf_names = {x["name"] for x in f["leaves"].values()}
    for sp in f["specialists"]:
        if sp["form"] not in leaf_names:
            forms.append({"name": sp["form"], "where": "references/choosing/specialists.md", "specialist": sp["domain"]})
    return forms


def crosswalk(d):
    """[(form, where, type name, 'same' | 'close')], matched by name and alias, plus data/crosswalk.json."""
    alias = {}
    for t in d["types"]:
        if t["tier"] == "interface pattern":
            continue
        for n in [t["name"]] + t.get("also_called", []):
            alias.setdefault(norm(n), t["name"])
    cw = json.loads(CROSSWALK.read_text(encoding="utf-8"))
    close = {c["form"]: c["types"] for c in cw["close"]}
    exclude = {(e["form"], e["type"]) for e in cw["exclude"]}
    rows, seen = [], set()
    for fm in d["forms"]:
        same = sorted({alias[norm(v)] for v in name_variants(fm["name"]) if norm(v) in alias})
        pairs = [(t, "same") for t in same] + [(t, "close") for t in close.get(fm["name"], []) if t not in same]
        for t, rel in pairs:
            key = (fm["name"], t)
            if key in exclude or key in seen:
                continue
            seen.add(key)
            rows.append({"form": fm["name"], "where": fm["where"], "type": t, "relation": rel,
                         "specialist": fm.get("specialist")})
    return rows


def load():
    d = json.loads(DATA.read_text())
    d["by_name"] = {t["name"]: t for t in d["types"]}
    d["forms"] = load_forms()
    d["crosswalk"] = crosswalk(d)
    return d


def render_forms_line(t, d):
    rows = [r for r in d["crosswalk"] if r["type"] == t["name"]]
    if not rows:
        return None
    groups = {}
    for r in rows:
        groups.setdefault(r["where"], []).append(r["form"])
    parts = []
    for where, names in groups.items():
        if where.endswith("specialists.md"):
            parts.append(f"{', '.join(names)}, a specialist form `scripts/pathfind.py` picks by column names (`{where}`)")
        else:
            parts.append(f"{', '.join(names)} in `{where}`")
    return "**Data forms.** " + " · ".join(parts)


def render_entry(t, d):
    fam = t["family"]
    out = [f"### {t['name']}", ""]
    if t["tier"] == "interface pattern":
        out.append("**Kind:** interface pattern")
    else:
        meta = [f"**Tier:** {t['tier']}", f"**Data shape:** {', '.join(t['data_shape'])}",
                f"**Task:** {', '.join(t['task'])}"]
        out.append(" · ".join(meta))
    if t.get("also_called"):
        out.append(f"**Also called:** {', '.join(t['also_called'])}")
    out.append("")
    fields = PATTERN_FIELDS if t["tier"] == "interface pattern" else TYPE_FIELDS
    for key, label in fields:
        out.append(f"**{label}.** {t[key]}")
        out.append("")
    if t["tier"] == "interface pattern":
        pw = ", ".join(f"{n} ({d['by_name'][n]['family']})" for n in t.get("pairs_with", []))
        out.append(f"**Pairs with.** {pw}")
        out.append("")
    nb = t.get("neighbors", [])
    if nb:
        parts = []
        for n in nb:
            other = d["by_name"][n["name"]]
            where = "" if other["family"] == fam else f" [{other['family']}]"
            parts.append(f"{n['name']}{where}: {n['difference']}")
        out.append("**Neighbors.** " + " · ".join(parts))
        out.append("")
    forms_line = render_forms_line(t, d)
    if forms_line:
        out.append(forms_line)
        out.append("")
    ex = t.get("examples", [])
    if ex or t.get("corpus_records"):
        links = "; ".join(f"[{e['title']}]({e['image']})" for e in ex)
        n = t.get("corpus_records", 0)
        tail = f" ({n:,} corpus records)" if n else ""
        out.append(f"**Corpus examples.** {links or 'none with a public image'}{tail}")
        out.append("")
    return "\n".join(out)


def render_family(f, d):
    ts = sorted([t for t in d["types"] if t["family"] == f["key"]],
                key=lambda t: (TIER_ORDER[t["tier"]], t["name"]))
    lines = [f"# {f['name']}", "", f"{f['mechanism']}", "",
             f"{len(ts)} entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.", "",
             "## Contents", ""]
    for tier in ["core", "specialist", "precedent", "interface pattern"]:
        names = [t["name"] for t in ts if t["tier"] == tier]
        if names:
            label = "Interface patterns" if tier == "interface pattern" else tier.capitalize()
            lines.append(f"- **{label}:** " + ", ".join(names))
    lines += ["", "---", ""]
    for t in ts:
        lines.append(render_entry(t, d))
        lines.append("---")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_routing(d):
    """Data shape -> task -> candidate types (core first, then specialist; precedents listed per family)."""
    out = []
    for shape in d["data_shapes"]:
        rows = []
        for task in d["tasks"]:
            hits = [t for t in d["types"] if t["tier"] in ("core", "specialist")
                    and shape in t["data_shape"] and task in t["task"]]
            if not hits:
                continue
            hits.sort(key=lambda t: (TIER_ORDER[t["tier"]], t["name"]))
            cells = [f"{t['name']}{'' if t['tier'] == 'core' else '*'} [{t['family']}]" for t in hits[:8]]
            more = f" (+{len(hits) - 8} more)" if len(hits) > 8 else ""
            rows.append(f"  - {task} → " + " · ".join(cells) + more)
        if rows:
            out.append(f"- **{shape}**")
            out += rows
    return "\n".join(out)


def render_families_table(d):
    lines = ["| File | Family | How it encodes | Core types | Precedents |", "| --- | --- | --- | --- | --- |"]
    for f in d["families"]:
        ts = [t for t in d["types"] if t["family"] == f["key"]]
        core = ", ".join(t["name"] for t in ts if t["tier"] == "core") or "—"
        prec = ", ".join(t["name"] for t in ts if t["tier"] == "precedent") or "—"
        if f["key"] == "interface-patterns":
            core = ", ".join(t["name"] for t in ts)
        lines.append(f"| {f['key']}.md | {f['name']} | {f['mechanism']} | {core} | {prec} |")
    return "\n".join(lines)


def render_crosswalk(d):
    lines = ["| Data form | Its entry | Catalogue type | Match |", "| --- | --- | --- | --- |"]
    for r in sorted(d["crosswalk"], key=lambda r: (r["where"], r["form"].lower(), r["type"])):
        fam = d["by_name"][r["type"]]["family"]
        lines.append(f"| {r['form']} | {r['where'].replace('references/', '')} | {r['type']} [{fam}] | {r['relation']} |")
    return "\n".join(lines)


def render_routing_file(d):
    n_types = sum(1 for t in d["types"] if t["tier"] != "interface pattern")
    n_patterns = len(d["types"]) - n_types
    n_forms = len({r["form"] for r in d["crosswalk"]})
    return "\n".join([
        "# Catalogue routing",
        "",
        f"How to find a representation type in the catalogue: {n_types} types in {len(d['families']) - 1} families, plus {n_patterns} interface patterns. "
        "Generated from data/types.json, data/forms.json and data/crosswalk.json by scripts/build_catalogue.py; edit the data, not this file.",
        "",
        "Every family file is in this folder (`references/catalogue/`). Each entry is a level-three heading, so search a file for `### <type name>` instead of reading all of it.",
        "",
        "## Families",
        "",
        render_families_table(d),
        "",
        "## Routing table",
        "",
        "Data shape, then task, then candidates. Core types are listed first; an asterisk marks a specialist type. "
        "The bracket names the family file. Precedent types are not routed here; find them in the families table above or in each family file's contents list.",
        "",
        render_routing(d),
        "",
        "## Data forms and catalogue types",
        "",
        f"{n_forms} of the {len(d['forms'])} data forms that `scripts/pathfind.py` and the decision path pick have a catalogue type to match. "
        "When a choice lands on one of these, read both entries: the data form for dimensions, channels, encoding and composition, "
        "the catalogue type for tier, neighbors, interactions and corpus examples. "
        "*same* means the two name the same form; *close* means the data form is a variant of the type or its nearest relative.",
        "",
        render_crosswalk(d),
        "",
    ])



def build():
    d = load()
    files = {REF / f"{f['key']}.md": render_family(f, d) for f in d["families"]}
    files[ROUTING] = render_routing_file(d)
    return files


if __name__ == "__main__":
    files = build()
    if "--check" in sys.argv:
        stale = [str(p.relative_to(ROOT)) for p, s in files.items() if not p.exists() or p.read_text() != s]
        if stale:
            print("Out of date:", ", ".join(stale)); sys.exit(1)
        print("Catalogue markdown is up to date with the data"); sys.exit(0)
    REF.mkdir(exist_ok=True)
    for p, s in files.items():
        p.write_text(s)
    print(f"Wrote {len(files)} files")
