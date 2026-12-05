# Benchmark: the skill against Claude Opus 5.5 with no skill

The skill was revised against this benchmark, and every run and verdict is here. `results.md` has the tables.

## What was compared

Nine requests (`tasks/`, each a `request.md` and invented data, each hiding a story a good answer should surface) went to Claude Opus 5.5 at extra-high effort, once with no skill (`base`) and once with each version of the skill: `v1`, the two original skills merged; `v2a` to `v2e`, the revisions. `v2e` is the version in `skills/`. Every run had the same request, data, tools and note (`harness/bench-note.md`). The runs were done in a network-isolated sandbox: only the Claude API was reachable, and the agent saw only its own workspace and, in skill runs, the skill.

A blind judge (Opus 5.5 at high effort, in the same kind of sandbox) compared each skill run with the bare run as both the person who asked and an expert reviewer, following `harness/judge-brief.md`. It used both pages in a browser at desktop and phone width, checked figures against the data, and scored fit, answer, truth, interaction, craft and phone from 1 to 10. Final versions were judged twice, with A and B swapped.

| Version | Judgments won (skill – no skill) |
| --- | --- |
| v1, the merged skill before revision | 1 – 8 (one order) |
| v2b, the first full revision | 9 – 9 |
| v2e, the published version | 13 – 5 |

## What's here

| Path | What it is |
| --- | --- |
| `results.md` | Winners per task, mean scores and costs, for each version |
| `tasks/` | The nine requests and their data |
| `runs/<task>-<condition>/` | `page.html` (what the agent made), `reply.md` (its final message), `run.json` (cost, turns, time), `measure.json` (neutral checks: errors, tiny or overlapping text, overflow, dead controls) |
| `verdicts/<task>-base-<condition>[-swap].json` | Each judgment: which run was A and which B, scores, the judge's checks against the data, winner, strength and reason |
| `harness/` | Portable versions of the scripts: `run.sh`, `queue.sh`, `measure.py`, `judge.py`, `judge_all.py`, `results.py`, the bench note and the judge brief |

## Running it yourself

```bash
bench/harness/run.sh t2-energy base
bench/harness/run.sh t2-energy v2e skills/visual-representations
python3 bench/harness/measure.py bench/runs-local/t2-energy-base bench/runs-local/t2-energy-v2e
python3 bench/harness/judge.py pair t2-energy base v2e            # and again with --swap
python3 bench/harness/judge.py report base v2e
```

You need Claude Code (`claude`), Python 3, and Python Playwright with Chromium (`pip install playwright` and `playwright install chromium`). Unlike the published runs, these scripts don't sandbox the agent, so it can see the rest of the machine and the network. Use a container or VM for a clean comparison. A bare run cost $1–6 and took 15–30 minutes; a judgment about $0.40.

## Limits

- **One run per condition per task, and runs vary.** The RNA-seq and dashboard tasks flipped between revisions.
- **Small set.** Nine tasks, all with invented data.
- **One judge.** A single judge model, from the same family as the builder.
- **An artefact in the RNA-seq data.** Low-count genes come out significant too often, an unrealistic pattern caused by how the data was generated.
