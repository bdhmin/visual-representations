#!/usr/bin/env python3
"""Run the rule cases: python tests/run_tests.py"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import plan_ui

data = plan_ui.load()
fails = 0
for c in json.loads((ROOT / "tests" / "rule_cases.json").read_text(encoding="utf-8")):
    spec = {"devices": c.get("devices", ["mouse", "keyboard"]), "functions": [c["fn"]]}
    got = plan_ui.plan(spec, data)["functions"][0]
    bad = [f"{k}={got[k]!r} (want {v!r})" for k, v in c["expect"].items() if got[k] != v]
    bad += [f"rule {r} not applied" for r in c["rules"] if r not in got["rules"]]
    fails += bool(bad)
    print(("FAIL " if bad else "ok   ") + c["id"] + " " + c["fn"]["name"] + ("  " + "; ".join(bad) if bad else ""))
print(f"\n{fails} failures")
sys.exit(1 if fails else 0)
