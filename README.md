# visual-representations

An agent skill for Claude that chooses, justifies and builds the visual representation that fits what someone wants to understand, explain or study. It covers charts, diagrams, maps, notations, technical drawings, instruments and historical forms. Then it checks the result in a real browser before anyone sees it.

Given a CSV, it finds the finding in the data first: the answer to the question with its number, the split that changes the story, the sanity checks and the traps. Then it picks a form from 77 data forms, 31 domain specialists and 262 catalogued representation types, and builds one interactive page that leads with the answer. Every field stays one interaction away, and the page reads well on a phone and in dark mode. A browser checker clicks every control at desktop and phone widths, and fails dead controls, errors, overflow, tiny or faint text in light or dark mode, clutter and unreachable fields. The agent then reads its own screenshots and rechecks its numbers against the data.

It also handles advice-only questions ("which chart should I use?"), study tools, planning tools, and fixing someone's broken or cluttered dashboard.

## Does it help?

Nine requests with invented data each went to Claude Opus 5.5 at extra-high effort, once with no skill and once with the skill. A blind judge compared each pair twice, with the order swapped. It used both pages in a browser, checked figures against the data, and scored them as the person who asked and as an expert reviewer.

| | Judgments won (skill – no skill) |
| --- | --- |
| The two original skills, merged (v1) | 1 – 8 |
| This version (v2e) | **13 – 5** |

The skill scored higher on average for fit (8.78 vs 8.56), getting the answer across (9.00 vs 8.28), interaction (8.75 vs 7.94), craft (8.44 vs 7.78), phone (7.81 vs 7.25) and overall (8.33 vs 7.89). It scored lower on truth (8.39 vs 8.67). It lost the study-tool task and one data task where the bare model caught a suspicious pattern the skill missed. Each task ran once per condition, and runs vary. Everything is in [`bench/`](bench/): tasks, every page and reply, every verdict, and scripts to run it yourself.

## Install

**Claude Code, as a plugin:**

```
/plugin marketplace add bdhmin/visual-representations
/plugin install visual-representations@visual-representations
```

**Claude Code, by hand:** copy [`skills/visual-representations`](skills/visual-representations) into `~/.claude/skills/` (every project) or `.claude/skills/` (one project), and start a new session.

**Claude apps:** download `visual-representations.skill` from the [releases](https://github.com/bdhmin/visual-representations/releases) and upload it as a custom skill.

The browser checker needs Python Playwright: `pip install playwright` and `playwright install chromium`.

## What's inside

[`skills/visual-representations/README.md`](skills/visual-representations/README.md) describes the skill's seven steps, its files, its tests and how to extend the catalogues. In short:

- `SKILL.md`: what the agent reads.
- `assets/`: two starter pages, one for views people read and one for tools they edit. They draw at real size on phones, have light and dark themes, and are wired so the checker can test every control.
- `scripts/`:
  - `pathfind.py` profiles a data file and walks a decision path to a form.
  - `verify_ui.py` is the browser checker.
  - `plan_ui.py` plans interactions.
  - Builders regenerate the reference pages from data.
- `references/`: full entries for every data form and catalogue type, the routing tables, and the interaction design references.
- `data/`: the catalogues as JSON.

The catalogue of representation types and the data forms were derived from a corpus of 14,115 visual representation exemplars.

## Credits

Made by Bryan Min, Jordan and Sanaa. It merges and extends two earlier skills from the same project: *visualize-data*, a decision path from a dataset to a form with an interaction planner and a browser checker, and *visual-representation-design-space*, a catalogue of 262 representation types.

## License

MIT. See [LICENSE](LICENSE).
