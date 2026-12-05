#!/usr/bin/env python3
"""Check the catalogue data for completeness and consistency.

    python scripts/validate.py

Checks: every entry in data/types.json has every field filled; facet values come from
the allowed lists; neighbor and pairs_with names point at real entries; names are
unique; entries are not suspiciously short; every name in data/crosswalk.json is a real
data form or catalogue type; the generated markdown in references/ is up to date (both builders).
"""
import json, sys, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
d = json.loads((ROOT / "data" / "types.json").read_text())
names = [t["name"] for t in d["types"]]
by = {t["name"]: t for t in d["types"]}
fams = {f["key"] for f in d["families"]}
errors, warnings = [], []

TYPE_FIELDS = ["encodes", "use_when", "avoid_when", "visual_grammar", "interactions", "build_notes"]
PATTERN_FIELDS = ["what_it_is", "use_when", "avoid_when", "behavior", "build_notes"]

for n in set(names):
    if names.count(n) > 1:
        errors.append(f"duplicate name: {n}")

for t in d["types"]:
    n = t["name"]
    if t["family"] not in fams:
        errors.append(f"{n}: unknown family {t['family']}")
    if t["tier"] not in ("core", "specialist", "precedent", "interface pattern"):
        errors.append(f"{n}: unknown tier {t['tier']}")
    pattern = t["tier"] == "interface pattern"
    for f in (PATTERN_FIELDS if pattern else TYPE_FIELDS):
        if not str(t.get(f, "")).strip():
            errors.append(f"{n}: missing {f}")
    if not pattern:
        for s in t["data_shape"]:
            if s not in d["data_shapes"]:
                errors.append(f"{n}: unknown data shape '{s}'")
        for s in t["task"]:
            if s not in d["tasks"]:
                errors.append(f"{n}: unknown task '{s}'")
        if not t["data_shape"] or not t["task"]:
            errors.append(f"{n}: needs at least one data shape and one task")
        if len(t.get("neighbors", [])) < 2:
            warnings.append(f"{n}: fewer than 2 neighbors")
    else:
        for p in t.get("pairs_with", []):
            if p not in by:
                errors.append(f"{n}: pairs_with unknown type '{p}'")
        if not t.get("pairs_with"):
            errors.append(f"{n}: pairs_with is empty")
    for nb in t.get("neighbors", []):
        if nb["name"] not in by:
            errors.append(f"{n}: neighbor '{nb['name']}' is not an entry")
        elif nb["name"] == n:
            errors.append(f"{n}: lists itself as a neighbor")
        if not nb.get("difference", "").strip():
            errors.append(f"{n}: neighbor '{nb['name']}' has no difference")
    words = sum(len(str(t.get(f, "")).split()) for f in (PATTERN_FIELDS if pattern else TYPE_FIELDS))
    if words < 90:
        warnings.append(f"{n}: only {words} words")

forms = json.loads((ROOT / "data" / "forms.json").read_text(encoding="utf-8"))
form_names = {x["name"] for x in forms["leaves"].values()} | {x["form"] for x in forms["specialists"]}
cw = json.loads((ROOT / "data" / "crosswalk.json").read_text(encoding="utf-8"))
for c in cw["close"]:
    if c["form"] not in form_names:
        errors.append(f"crosswalk: '{c['form']}' is not a data form in data/forms.json")
    for t in c["types"]:
        if t not in by:
            errors.append(f"crosswalk: '{c['form']}' points at '{t}', which is not a catalogue type")
for e in cw["exclude"]:
    if e["form"] not in form_names:
        errors.append(f"crosswalk exclude: '{e['form']}' is not a data form")
    if e["type"] not in by:
        errors.append(f"crosswalk exclude: '{e['type']}' is not a catalogue type")

for builder in ("build_catalogue.py", "build_references.py"):
    check = subprocess.run([sys.executable, str(ROOT / "scripts" / builder), "--check"], capture_output=True, text=True)
    if check.returncode:
        errors.append(f"markdown out of date — run scripts/{builder} (" + (check.stdout + check.stderr).strip() + ")")

total_words = sum(sum(len(str(t.get(f, "")).split()) for f in TYPE_FIELDS + PATTERN_FIELDS) for t in d["types"])
print(f"{len(d['types'])} entries, {total_words:,} words, {len(errors)} errors, {len(warnings)} warnings")
for e in errors:
    print("ERROR  ", e)
for w in warnings[:40]:
    print("warning", w)
sys.exit(1 if errors else 0)
