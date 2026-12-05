#!/usr/bin/env python3
"""The checker must pass the starter and catch every planted bug: python tests/run_verify_tests.py"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
run = lambda page: subprocess.run([sys.executable, "scripts/verify_ui.py", page, "--json", "--viewports", "1280x800"],
                                  cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
fails = 0
for starter in ("assets/starter.html", "assets/editor-starter.html"):
    good = subprocess.run([sys.executable, "scripts/verify_ui.py", starter, "--json"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    print(f"ok   {starter} passes at desktop and phone" if good.returncode == 0 else f"FAIL {starter}:\n" + good.stdout[-800:])
    fails += good.returncode != 0
bad = run("tests/fixtures/broken.html")
found = {r["label"]: r["kind"] for r in json.loads(bad.stdout)["viewports"]["1280x800"] if r["status"] == "FAIL"}
want = {"Dead button": "DEAD", "Throws": "ERROR", "Covered": "BLOCKED", "#deadmark": "DEAD", "Never enabled": "NEVER ENABLED"}
for label, kind in want.items():
    ok = found.get(label) == kind
    fails += not ok
    print(("ok   " if ok else "FAIL ") + f"catches {kind}: {label}" + ("" if ok else f" (got {found.get(label)})"))
if "Works" in found:
    fails += 1
    print("FAIL flagged the working button")
tangle = run("tests/fixtures/tangled.html")
kinds = [r["kind"] for r in json.loads(tangle.stdout)["viewports"]["1280x800"] if r["status"] == "FAIL"]
ok = "CLUTTER" in kinds
fails += not ok
print(("ok   " if ok else "FAIL ") + "catches CLUTTER: tangled lines")
dash = run("tests/fixtures/dashboard.html")
kinds = [r["kind"] for r in json.loads(dash.stdout)["viewports"]["1280x800"] if r["status"] == "FAIL"]
ok = "DASHBOARD" in kinds
fails += not ok
print(("ok   " if ok else "FAIL ") + "catches DASHBOARD: three charts side by side")
hid = json.loads(run("tests/fixtures/hidden.html").stdout)["viewports"]["1280x800"]
ok = any(r["kind"] == "HIDDEN DATA" and "breakdown" in r["label"] for r in hid) and any(r["kind"] == "REACHABLE" and "total" in r["label"] for r in hid)
fails += not ok
print(("ok   " if ok else "FAIL ") + "catches HIDDEN DATA: a field with no way to open it")
look = subprocess.run([sys.executable, "scripts/verify_ui.py", "tests/fixtures/look.html", "--json", "--viewports", "390x844"],
                      cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
lk = json.loads(look.stdout)["viewports"]["390x844"]
fl = lambda kind, scheme, text: any(r["kind"] == kind and scheme in r["label"] and text in r["detail"] for r in lk if r["status"] == "FAIL")
for kind, scheme, text, what in [("TINY TEXT", "light", "Scaled label", "a label in a viewBox scaled down on a phone"),
                                 ("LOW CONTRAST", "light", "Faint grey note", "light grey text on white"),
                                 ("LOW CONTRAST", "dark", "Scaled label", "hard-coded dark text on a dark background")]:
    ok = fl(kind, scheme, text)
    fails += not ok
    print(("ok   " if ok else "FAIL ") + f"catches {kind} ({scheme}): {what}")
ok = not any(r["status"] == "FAIL" and "Readable title" in r.get("detail", "") for r in lk)
fails += not ok
print(("ok   " if ok else "FAIL ") + "leaves readable text alone")
sys.exit(1 if fails else 0)
