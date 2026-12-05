#!/usr/bin/env python3
"""Run the deterministic path cases.

    python tests/run_path_tests.py

Path cases (tests/path_cases.json) run scripts/pathfind.py on an example dataset with optional
--answer overrides and check the form, the data dimensionality, the display dimensionality and
any expected specialist match.
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
forms = json.loads((ROOT / "data" / "forms.json").read_text(encoding="utf-8"))["leaves"]
fails = 0
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

for case in json.loads((ROOT / "tests" / "path_cases.json").read_text(encoding="utf-8")):
    cmd = [sys.executable, "scripts/pathfind.py", "--json"]
    if case.get("data"):
        cmd.insert(2, "tests/fixtures/" + case["data"])
    for node, opt in case.get("answers", {}).items():
        cmd += ["--answer", f"{node}={opt}"]
    run = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if run.returncode:
        print(f"FAIL {case['id']}: pathfind exited {run.returncode}: {run.stderr.strip()[-200:]}")
        fails += 1
        continue
    res = json.loads(run.stdout)
    got = res["recommendation"]["id"]
    problems = []
    if got != case["expect"]:
        problems.append(f"form {got} != {case['expect']}")
    if "data_dim" in case and res["dimensions"]["data"] != case["data_dim"]:
        problems.append(f"data {res['dimensions']['data']} != {case['data_dim']}")
    if "display_dim" in case and res["dimensions"]["display"] != case["display_dim"]:
        problems.append(f"display {res['dimensions']['display']} != {case['display_dim']}")
    if "specialist" in case and case["specialist"] not in [s.get("leaf") for s in res["specialists"]]:
        problems.append(f"specialist {case['specialist']} not matched")
    status = "FAIL" if problems else "ok  "
    fails += bool(problems)
    print(f"{status} {case['id']} {case.get('data') or '(no data)':<16} -> {got:<18} "
          f"{res['dimensions']['data']}→{res['dimensions']['display']}  {'; '.join(problems)}")

print(f"\n{fails} path failures")
sys.exit(1 if fails else 0)
