# Visual representations: a skill for agents

This agent skill helps an AI agent choose, justify and build the visual representation that fits what someone wants to understand, explain or study, and then prove it holds up: every number right, every control working, readable on a phone and in dark mode.

It combines two earlier skills, *visual-representation-design-space* (a catalogue of 262 representation types in 14 families plus 13 interface patterns, routed by data shape and task) and *visualize-data* (a decision path from a dataset to one of 77 data forms or 31 domain specialists, an interaction planner, and a browser checker). Both catalogues come from the same corpus of 14,115 visual representation exemplars, and a generated table links the 87 data forms that have a catalogue type to match.

Version 2 was revised against a benchmark of nine requests, judged blind against Claude Opus 5.5 at extra-high effort with no skill, and won 13 of 18 judgments. See "Benchmark" below.

## How it works

`SKILL.md` gives the agent seven steps:

1. **Find the finding** in the data with code before drawing anything: the answer with its number, what changes the story (a split by group, one item driving a total, a break), a robustness check before headlining a subgroup, and the traps in the data.
2. **Choose the form** from a table of common defaults, then, for anything else, the decision path (`scripts/pathfind.py`) or the catalogue's routing table.
3. **Design one view per question** that leads with the answer at rest (the title states the finding, the marks it is about are highlighted and annotated), with every other field one interaction away. A sequence of sections is fine for presenting; side-by-side dashboards only when asked.
4. **Plan the interactions** around jobs the person has.
5. **Build** from a starter that already handles responsive drawing, dark mode, keyboard, a docked detail panel and the checker's contract.
6. **Verify, then look**: the checker clicks everything at desktop and phone widths and fails dead controls, errors, overflow, side-by-side charts, tiny or faint text in light or dark, clutter and unreachable fields. Then the agent reads its own screenshots, rechecks three numbers against the data, and scores the page as a reviewer would.
7. **Deliver** a reply that leads with the finding.

There are also notes for study tools, planning tools, editors, fixing someone's page, and advice-only answers.

## What's in the folder

| Path | What it is |
| --- | --- |
| `SKILL.md` | What the agent reads |
| `assets/starter.html` | Base for a view people read and explore: SVG drawn at the container's real width (text keeps its size on phones), light and dark tokens, finding-first header, control bar, docked panel, search, keyboard, table mirror, contract |
| `assets/editor-starter.html` | Base for a tool people edit: undo and redo, add, remove, reorder by drag, `?` sheet, contract |
| `scripts/pathfind.py` | Profiles a data file (detects measures, categories, times, IDs, clock times, missing values, nested categories, task dependencies) and walks the decision path to a form |
| `scripts/verify_ui.py` | Opens a page in Chromium at 1280 and 390 px, clicks, fills, presses and drags everything, checks text size and contrast in light and dark, measures clutter, takes screenshots |
| `scripts/plan_ui.py` | Turns a list of functions into an interaction plan |
| `references/forms/` | Full entry for each data form, in six families |
| `references/choosing/` | Decision path, dimensionality, composition ladder, specialist forms, corpus evidence |
| `references/catalogue/` | `routing.md` (families, routing table, data form ↔ type table) and one file per catalogue family, plus `interface-patterns.md` |
| `references/interaction/` | Interaction vocabulary, methods, patterns, clutter rules, UI contract |
| `data/forms.json` | Decision path, forms, specialists, and the prose of the pages generated from them |
| `data/interactions.json` | Interaction facets, methods, patterns, rules, and the prose of their pages |
| `data/types.json` | Every catalogue entry, its facets and corpus examples |
| `data/crosswalk.json` | Links between forms and types that the builder can't find by name, and name matches to drop |
| `scripts/build_references.py` | Regenerates `references/forms/`, `references/choosing/` (except `corpus-evidence.md`) and `references/interaction/` (except `ui-contract.md`) from `forms.json` and `interactions.json` |
| `scripts/build_catalogue.py` | Regenerates `references/catalogue/` from `types.json`, `forms.json` and `crosswalk.json` |
| `scripts/validate.py` | Checks every catalogue entry and cross-reference, and that all generated markdown is up to date |
| `tests/` | Rule, path and checker tests, and the routing benchmark with its 40 prompts |

## Install

**Claude Code, as a plugin.** In Claude Code, run `/plugin marketplace add bdhmin/visual-representations`, then `/plugin install visual-representations@visual-representations`. Start a new session.

**Claude Code, by hand.** Copy this `visual-representations` folder into `~/.claude/skills/` to use it in every project, or into `.claude/skills/` inside one project. Start a new session; the skill loads when a request matches its description. Remove either of the two earlier skills (*visual-representation-design-space*, *visualize-data*) if they're installed, or they will compete for the same requests.

**Claude apps.** Download `visual-representations.skill` from the repository's releases (or zip this folder) and upload it as a custom skill.

**Other agents.** Put `SKILL.md` in the system prompt or tool context, and give the agent a way to read files under `references/` and run the scripts.

## Test it

```bash
python scripts/validate.py                # 0 errors expected
python tests/run_tests.py                 # interaction rule cases
python tests/run_path_tests.py            # decision path on 30 fixture datasets
python tests/run_verify_tests.py          # the checker passes both starters and catches every planted bug
python tests/run_routing_eval.py --mock   # the routing benchmark pipeline runs; its numbers mean nothing
```

`run_verify_tests.py` needs Playwright (`pip install playwright` and `playwright install chromium`); the Python package and the installed Chromium build must match.

The routing benchmark with a real model needs an Anthropic API key: `python tests/run_routing_eval.py --runs 3 --judge`. It scores only the choice of type for 40 student requests, with and without the skill.

## Edit or extend

- **Catalogue types:** edit `data/types.json` (facet values must come from the lists at the top of the file), then run `python scripts/build_catalogue.py` and `python scripts/validate.py`.
- **Links between forms and types:** the builder matches names and aliases on its own. Add a pair it misses under `close` in `data/crosswalk.json`, or drop a wrong one under `exclude`, then rebuild.
- **Data forms, the decision path, interaction rules:** edit `data/forms.json` or `data/interactions.json` (the pages' hand-written paragraphs are under `prose`), then run `python scripts/build_references.py`, `python scripts/validate.py` and the path and rule tests.
- **Starters:** after changing either one, run `python tests/run_verify_tests.py`. Both must pass at desktop and phone widths, in light and dark.

## Benchmark

Nine requests with invented data, each hiding a clear story a good answer should surface: a sleep-and-GPA survey to explore and present, a household electricity bill, RNA-seq results for a lab meeting, a study tool on the causes of World War I, advice on charting an engagement survey, a broken sales dashboard to fix, a phone-first news graphic of unemployment by state, a university budget for a board, and a thesis planner. Each request ran once in a sandbox (only the Claude API reachable, the same tools, data and instructions) with Claude Opus 5.5 at extra-high effort, with and without the skill. A blind judge (Opus 5.5, high effort, in the same sandbox) compared each pair as both the requester and an expert reviewer: it used both pages in a browser at desktop and phone width, checked figures against the data, and scored fit, answer, truth, interaction, craft and phone from 1 to 10. Every pair was judged twice, with A and B swapped.

| Version | Judgments won (skill – bare model) | Tasks won in both orders |
| --- | --- | --- |
| v1, the merged skill before the revamp | 1 – 8 (one order) | 1 of 9 |
| v2b, the first full revision | 9 – 9 | 4 of 9 |
| **v2e, this version** | **13 – 5** | **6 of 9** (1 split, 2 lost) |

Mean scores for v2e against the bare model: fit 8.78 vs 8.56, answer 9.00 vs 8.28, truth 8.39 vs 8.67, interaction 8.75 vs 7.94, craft 8.44 vs 7.78, phone 7.81 vs 7.25, overall 8.33 vs 7.89. A skill run cost $3.70 on average against $2.80 bare.

What changed from v1, in the order the judge's reasons taught it: lead with the answer at rest (v1 opened on a guessing step), put caveats and sanity checks on the page rather than only in the reply, write the reply in plain words, allow a sequence of views for presenting while still refusing side-by-side dashboards, account for every column the person collected, check their premise against the data, show the list when the answer is a list, word claims only as strongly as the evidence allows, make study tools a full kit, give advice a sketch and a place in the deliverable, and keep every figure a fixed page had.

Where it still loses: the study tool (the bare model's kit had more varied visuals and more drill), and the RNA-seq task in this round, where the bare model noticed that low-count genes came out significant far too often and kept them out of its headline list (the quirk came from how the test data was generated, but spotting it was right). Truth is the one score where the skill trails.

Limits: one run per condition per task, and runs vary (the RNA-seq and dashboard tasks flipped between revisions); nine tasks; one judge model, from the same family as the builder. The tasks, every run's page and reply, every verdict, and portable scripts to rerun it are in the `bench/` folder of the repository.

## Known limitations

- **First-pass catalogue tags.** Data shape, task and tier tags were assigned in one pass and have not been reviewed by a second person, so a few routing-table cells list odd candidates.
- **Two vocabularies.** The data forms and the catalogue name some of the same things differently, and each has forms the other lacks. The crosswalk links 87 of the 106 data forms; *close* links are judgment calls.
- **Uneven corpus examples.** 4,437 corpus records with genre-only labels are not attached to any type, and 25 types have no example with a public image.
- **Thin long tail.** The specialist and precedent entries were written from general knowledge. Domain experts should review the ones in their field before relying on them in teaching.
- **The checker shows response, not correctness.** `verify_ui.py` proves each control changes something, and measures text size, contrast and clutter; whether a control does the right thing still needs a spot check and a look at the screenshots. Text drawn on a canvas isn't measured.
