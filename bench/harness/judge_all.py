#!/usr/bin/env python3
"""Judge every task where both runs exist and no verdict yet.

    python3 judge_all.py <cond1> <cond2> [--both] [--jobs 3]
"""
import os, pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
a = sys.argv[1:]
c1, c2 = a[0], a[1]
both = "--both" in a
jobs = int(a[a.index("--jobs") + 1]) if "--jobs" in a else 3
env = dict(os.environ)
todo = []
for t in sorted(p.name for p in (HERE.parent / "tasks").iterdir()):
    r1, r2 = HERE.parent / "runs-local" / f"{t}-{c1}", HERE.parent / "runs-local" / f"{t}-{c2}"
    if not ((r1 / "result.json").is_file() and (r2 / "result.json").is_file()):
        continue
    for r in (r1, r2):
        if not (r / "measure.json").is_file():
            subprocess.run([sys.executable, str(HERE / "measure.py"), str(r)], env=env, capture_output=True)
    if not (HERE.parent / "judge-local" / f"{t}-{c1}-{c2}" / "verdict.json").is_file():
        todo.append([t])
    if both and not (HERE.parent / "judge-local" / f"{t}-{c1}-{c2}-swap" / "verdict.json").is_file():
        todo.append([t, "--swap"])


def run(job):
    p = subprocess.run([sys.executable, str(HERE / "judge.py"), "pair", job[0], c1, c2, *job[1:]], capture_output=True, text=True)
    line = (p.stdout.strip().splitlines() or [p.stderr.strip()[-200:]])[-1]
    print(line, flush=True)


print(f"{len(todo)} judgments", flush=True)
with ThreadPoolExecutor(jobs) as ex:
    list(ex.map(run, todo))
