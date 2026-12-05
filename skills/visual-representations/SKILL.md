---
name: visual-representations
description: 'Choose, justify and build the visual representation that fits what someone wants to understand, explain or study: charts, diagrams, maps, notations, drawings, instruments and historical forms. Finds the finding in the data first, picks the form from 77 data forms, 31 domain specialists and 262 catalogued types, then builds one interactive view that leads with the answer, keeps every field one interaction away, reads well on a phone and in dark mode, and is checked in a real browser before anyone sees it. Use whenever someone, especially a student or researcher, wants to visualize, chart, plot, map, diagram, organize, explain or study something, hands over a CSV, JSON, table or dataframe, asks which chart to use or how to show something, wants an interactive tool to learn, plan or compare, or says a chart or dashboard is cluttered, wrong or broken, even if they never name a chart.'
argument-hint: "[goal, and a data file if you have one]"
---

# Visual representations

Make the one visual that lets this person see the answer to their question, and make it hold up: every number on it right, every control working, readable on a phone and in dark mode. Paths below are relative to this skill's directory. You don't need to read any script's source; this page says how to use each one.

**The bar.** Within ten seconds of opening it, the person can say what it shows and what the answer is. Nothing on it is decoration. Everything else in their data is one tap away. It looks like something a good newsroom or lab would publish.

## Pick the job

| They asked | Do | Deliver |
| --- | --- | --- |
| Which chart, how to show it, advice only | Steps 1 to 3 | The advice format in step 7 |
| Make something from their data | Steps 1 to 7 | One page, `assets/starter.html` as the base |
| Make a study, planning or thinking tool (often no data) | Steps 1 to 7, plus "Tools people work in" | One page; editors start from `assets/editor-starter.html` |
| Fix or improve a chart or dashboard they have | "Fixing someone's page", then steps 5 to 7 | Their page, repaired and calmer |

## 1. Find the finding before drawing anything

The form follows from what the data says, so compute that first, with code, not by eye.

1. Load the data and profile it: `python scripts/pathfind.py data.csv` prints each column's role (measure, category, time, ID, place), the dimensions and a first pick. Check the roles it assigned before trusting the pick.
2. Answer the person's question directly: the comparison, trend, difference or relationship they asked about, with the number. Check any premise in their request against the data too (a pricing plan, a cause, a date they mention); if the data contradicts it or can't show it, that belongs on the page.
3. Account for every column they collected. They gathered each for a reason, so say what each one adds, or that it adds nothing once the main one is known (a partial correlation, a comparison holding the main variable fixed).
4. Look for what changes the story. Check whether the effect differs across groups (the split is often the real answer to "for whom" and "why"), whether one item or one period drives a total, whether there is a break in a time series, and whether outliers or small groups distort the picture. Before you headline a subgroup or an extreme, rerun it without its one or two most extreme rows; if the finding goes away, it isn't the headline.
5. Run the sanity checks an expert would look for first, and show the result on the page: the effect that must appear does (positive controls move, known benchmarks match), what must not change doesn't (reference items stay flat), parts add up to the total.
6. Note the traps the data sets: missing or untested values (`NA`), measurements too sparse to trust, tiny groups, self-report, correlation without cause, mixed units, a price, rate or definition that changed partway through.
7. Write down, before designing:
   - **Headline:** one sentence stating the finding with its number ("Delivery times rose only on weekends: +18 minutes since March").
   - **Two to four supporting facts**, each with its number.
   - **Caveats** the reader must see.

Word every claim, on the page and in titles, only as strongly as the evidence allows. With small groups or intervals that cross zero, say "in most groups", "suggestive" or give the interval; never "every", "all" or "proves". If one person or one row drives a group's result, say so where that result appears.

These go on the page, not only in your reply: the headline as the title, supporting facts as annotations on the marks they are about, sanity checks and caveats in a short note the reader can't miss. Every number you put on the page must come from code you ran, and you will check three of them again in step 6.

With no data (a historical sequence, a mechanism, a process), the same step means listing the facts the visual must carry and getting them right: names, dates, order, cause and effect. Mark what is uncertain or disputed instead of smoothing it over.

## 2. Choose the form

Start with the common answer. It is right most of the time:

| They have, and want | Default form | Switch when |
| --- | --- | --- |
| Values for categories, compare or rank | Sorted horizontal bars, labelled directly | Dot plot when zero isn't meaningful; table for exact lookup |
| Each item at two times or two conditions | Dumbbell or slope chart, sorted by change | Bars of the change itself when only the change matters |
| A trend over time, up to 4 series | Line chart, series labelled at their ends | 5 or more series: one highlighted in color, the rest gray; many: heatmap of series × time |
| How a total's mix changes over time | Stacked area or stacked columns (5 parts or fewer, the main driver on the baseline) | Lines of each part's share when the total doesn't matter |
| What drives a change in a total | Waterfall, or stacked columns of the parts that changed | |
| Two measures, relationship | Scatterplot with a fitted line and r | The relationship differs by group: color or facet by that group, with a line per group |
| One measure's spread | Histogram (30+ values) or strip plot; box plots with points for groups | |
| Parts of one whole | One stacked bar (5 parts or fewer) or sorted bars of shares | Pie only for 2 or 3 parts |
| Places: states, countries, regions | Tile grid map (every place the same size), or a choropleth of rates | Sorted bars or a dumbbell list when exact comparison matters more than location; never color area by raw counts |
| A hierarchy with sizes | Treemap or icicle, drillable | Sorted bars per level when change or exact comparison matters |
| Survey responses on an agree–disagree scale | Diverging stacked bars centred on neutral, sorted by net agreement | Heatmap of % favorable for many groups × items |
| Tasks with durations and dependencies | Gantt chart with dependency links and the critical path highlighted | |
| Steps, decisions, causes | Flowchart, or a cause-and-effect chain on a timeline | |
| Links between things | Node-link diagram (100 nodes or fewer) | Adjacency matrix for more |
| A domain with its own convention | That convention: differential expression → volcano plot (MA plot as a second mode); meta-analysis → forest plot; survival → Kaplan–Meier; see `references/choosing/specialists.md` | |

For anything the table doesn't cover, or to check a choice, use the two deeper routes:

- **From data:** `python scripts/pathfind.py data.csv` walks Structure → Dimensions → Spine → Task → Characteristics → Form; override a step with `--answer quant=part` (or walk with no file: `--start process --answer process=states`). Read the form's entry in `references/forms/<family>.md` (search `### <form name>`).
- **From content and task:** the routing table in `references/catalogue/routing.md` lists candidates by data shape and task across 262 types, including diagrams, maps, notations, technical drawings, instruments and historical forms. Read two to four entries (search `### <type name>`) and compare their **Use when** and **Avoid when**. Core types are the default; specialist types when the field matches; precedents (a volvelle, a canon table) only when the person wants something novel or the mechanism fits unusually well. The table at the end of `routing.md` links data forms and catalogue types that are the same thing.

When advising, also say what would make you choose differently.

## 3. Design one view around the finding

**One view per question.** One graphic in one frame answers the main question, with the controls that expand it. Don't put a grid of charts, a row of number tiles, or a chart, map and table side by side for one question: the reader then has to connect them. Fold a second variable into the one graphic (color, a second mark on the same row, lanes, a line per group, an annotation), or make it a mode that replaces the view. Small multiples of one form with shared scales count as one graphic (wrap them in `data-facets`), and so do a docked detail panel, the control bar and a table mirror.

When the person will present, teach or explain, or asked several questions, a **sequence** is right: sections or slides in reading order, each with one view and a title that states its own finding, starting with the answer. A sequence is not a dashboard, because the reader meets one view at a time. Give each section the form that suits its own point (a dot-and-whisker chart for several effects side by side, a small table for a two-by-two, intervals for a robustness check), not the same chart again with a different highlight. When they will present or defend it to people who know the subject (a class, a lab meeting, a board), include what an expert in the room would ask for: the controls, the robustness check, the alternative explanation, a short note on method. Slides must fit a 1280 × 720 screen and a phone with nothing cut off; screenshot both. A dashboard (several charts on screen at once) is right only when the person asks for one or monitors several unrelated things; then declare the reason in `window.__viz.linked`.

**Lead with the answer at rest.** The resting view shows the finding: the title states it, the marks it is about are highlighted, and an annotation sits on them. Quizzes, guided steps and "predict before you see" belong in a mode the person turns on, never in the opening state, unless they asked for something to study with.

**Every field gets a home.** List every column and decide where it lives:

| Where | For | Opens by |
| --- | --- | --- |
| In the stem | What answers the question at a glance | Always visible |
| Detail level | Useful on every mark, too much at rest | A "values" or "detail" toggle |
| Selection | One item's full record, long text, related items | Click or tap a mark: a docked panel beside the chart (below it on a phone) |
| Expand in place | Members of a group, parts of a total, history of a point | The mark opens into its parts in the same frame, and closes again |
| Find and filter | One item among many ("find my state") | A search box that selects the match; filters that narrow the stem |

When the answer to their question is itself a list (which genes, which stores, which tasks), show that list in view next to or under the chart, ranked, with its top items visible at rest. Don't fold it into a collapsed table.

Any field is at most one interaction away (two for nested breakdowns), every expansion reverses with Escape or a second click, and something that can expand shows it quietly (a count, a chevron, "+3").

**Craft.** These are the rules people notice when they're broken:

- The title is the finding, in words a reader would use. A short line under it says what is shown, in what units, for when, and for how many.
- Label lines and points directly at their ends instead of using a legend. Use gray for context and one accent color for what the title is about. Color is never the only cue.
- Put the key numbers on the marks they describe. In a heatmap or table of a few dozen cells, print the value in each cell; color alone makes people guess. Keep number formats consistent (`12.4%`, `$1.2M`, `+0.34`), use tabular figures, and give every axis its unit.
- Bars start at zero. Don't use dual value axes. Time runs left to right and is never sorted by value. Sort categories by value unless they have a natural order.
- Use 4 or fewer series colors for lines and bars, 3 for scatter and maps, in colorblind-safe hues that keep their meaning everywhere they appear.
- Notes under the chart: the source, what was computed and how, caveats, and "Example data" in plain words if you made any up.
- **Phone:** re-lay it out instead of shrinking it. Draw the SVG at the container's real pixel width and redraw on resize; never scale a wide `viewBox` down, which turns 13 px labels into 5 px ones. Use one column, chart text of 12 px or more, tap targets of 44 px, and put the detail panel below the chart. Long category lists become horizontal bars, not columns.
- **Dark mode:** color tokens for light and `prefers-color-scheme: dark`. In SVG, fill text with tokens (`fill: var(--ink)`), never hard-coded hex. Text on a colored mark needs its own token.
- **Self-contained:** inline all CSS, JS and data. Use no CDN or web font, so the page works offline and in sandboxes.

## 4. Plan the interactions

Give each interaction a job the person has: find their item, compare two, see an item's detail, narrow to a subset, change the level of detail, try a what-if, or, in a tool, edit. Drop any control that has no such job.

- Each function gets a **direct** way on the graphic (click a mark, drag a bar), a **fast** way (a key or a typed search) and an accessible **fallback** (a button, the table mirror).
- Nothing editable at rest: actions on an item appear when it's selected. View-wide controls share one compact bar above the chart.
- Removal happens at once, with Undo. Keep confirmation for actions that leave the page.
- Hover is a bonus. Everything hover shows must also open by tap and by keyboard (focus the mark, then press Enter).
- `references/catalogue/interface-patterns.md` has whole-interface patterns (linked map and list, timeline scrubber, diagram editor workspace, guided exploration), and `references/interaction/patterns.md` has 26 smaller ones. For a tool with many functions, `python scripts/plan_ui.py spec.json` turns a function list into a plan (spec format in `references/interaction/vocabulary.md`).

## 5. Build it

Copy `assets/starter.html` for a view people read and explore, or `assets/editor-starter.html` for a tool they edit. Keep the frame (title, the line under it, control bar, chart, docked panel, notes, table mirror), the tokens, the helpers and the wiring. Replace the data, the words and `draw()`. Both starters pass every check in step 6 at desktop and phone widths, in light and dark.

The wiring is a contract the checker uses (full version in `references/interaction/ui-contract.md`):

- One `ACTIONS` table. Each entry has a `label`, optional `keys`, an optional `when()` guard, and `run(arg)`. `act(name, arg)` is the only way anything happens.
- Controls only name actions: `data-action="select" data-arg="hp"` on buttons and marks, `data-change="find"` on fields. One `click`, one `change`/`input` and one `keydown` listener dispatch to `act`. No `onclick`, no per-element listeners.
- Pressed or selected things carry `aria-pressed="true"`. Disabled controls are `disabled`, and become enabled when they can run.
- All state lives in one `state` object; `render()` draws everything from it.
- `window.__viz = {actions, act, state: () => state, reveal: [...], stress: [...], gestures: [...]}`:
  - `reveal` is the field map: `{field, at: "rest" | "select" | "detail" | "expand", setup: [["select", "id"]], expect: "text that then appears"}`.
  - `stress` lists the fullest states: `{name, setup: [[action, arg], ...]}`, such as everything shown, the most connected item selected, or every task added.
  - `gestures` lists drags and double-clicks: `{name, steps: [{type: "drag", from: "css", to: "css"}]}`.

## 6. Verify, then look

```bash
python scripts/verify_ui.py out/index.html --shots shots/
```

It opens the page in Chromium at 1280 and 390 px wide and clicks, fills, presses and drags everything. It fails dead controls, JavaScript errors, a page wider than the phone, more than one chart on screen, text under 10.5 px on a phone, text under 3:1 contrast against what is behind it (in light and dark), label collisions, lines through marks, and fields in the map that never appear. If Playwright is missing: `pip install playwright` and `playwright install chromium`. Fix every FAIL at its cause and rerun until there are none. Don't delete a control to silence it, and don't mark something `effect: "external"` to get a pass.

Then look, because passing is not the same as good:

1. Open the screenshots in `shots/` (desktop, phone, dark, and each stress state) and read them as the person would. Can you tell the answer in ten seconds? Is anything cramped, clipped, overlapping, faint or noisy? Fix it and rerun.
2. Check three numbers or claims on the page (the headline figure and two annotations) against the data with code.
3. Read the page's words once more: title, labels, buttons, notes, empty states. Each should tell the person something they need, in plain words.
4. Score it as a demanding reviewer who has the person's goal in mind would, 1 to 10: **fit** (form suits their data, question and audience), **answer** (the finding is obvious on opening), **truth** (every number and encoding right, caveats shown), **interaction** (everything they need works and is easy to find; nothing pointless), **craft** (legible, labelled, calm, well written) and **phone**. Fix whatever scores under 8, then verify again.

If no browser can run, say plainly that the controls are untested. Never claim they work because the code looks right.

## 7. Deliver

After a build, the reply leads with what the person will see, not with process:

```markdown
**<The finding, one sentence>** — `out/index.html`
<What the page shows and how to use it, 2–4 short lines: the main view, what clicking or searching does, any mode.>
**Also in the data:** <1–3 supporting facts or caveats worth saying aloud.>
**Assumptions:** <any, briefly.>
**Checked:** <N> controls at desktop and phone, light and dark, 0 failures; the headline and <N> figures recomputed from the data. Not tested: <what, or nothing>.
```

For advice only, make it specific enough to build from without asking again. One chart per question they need answered, in the order they'll show them:

```markdown
**Make <form> (then <form>, if they have a second question)**: <one sentence on why it fits their data, question and audience>.
- **How:** <encodings, order, colors, labels, what to annotate; how to handle their specifics (many groups, neutral answers, small n, noise)>.
- **Sketch:** <a small text mock-up of the chart or table, using their own items, with an example title that states a finding>.
- **In the deliverable:** <where each chart goes, the one-line finding that goes with it, a summary slide or paragraph, and what belongs in an appendix or method note>.
- **Avoid:** <the tempting wrong choice, and why>.
- **Instead:** <alternative> if <condition>.
```

## Tools people work in

Some requests are for something to study with, plan with or edit, not just to read.

- **Study tools.** Judge it as study material, not as a chart: a student should be able to prepare for the test with it alone. Make a small kit. Its home view is the whole structure in one visual (the timeline, the chain of causes, the cycle). Around it, as tabs or sections with one job each: every term, event and person likely to be asked, each with a line on what it was and why it mattered; the usual mix-ups side by side; practice in the test's own formats (identify, put in order, cause to effect, short answers with model answers, an outline for an essay question), scored, with the right answer explained; and a one-minute summary to read aloud. Content must be accurate: names, dates and the "why", with disputed points marked as disputed.
- **Planning tools** (schedules, budgets, plans). Compute the consequence live: when an estimate changes, the end date, the critical path, the total and the slack update at once, with a clear verdict against the person's goal ("Launch lands May 9, three weeks after your deadline"). Model the constraints that make real plans slip, not just the dependencies: one person's limited capacity (tasks with no dependency between them still compete for the same weeks), fixed commitments, and estimates that run long (give a likely range as well as the best case). Show what to worry about: the tasks on the critical path, the ones with no slack, and the changes that would close the gap. Let them drag, type new numbers, undo, and reset to their original data. Keep their edits only if asked, and say where they're kept.
- **Editors.** Use direct manipulation on the graphic, Undo and Redo, keyboard shortcuts, and a `?` sheet generated from `ACTIONS`.

## Fixing someone's page

1. Read the page and run `verify_ui.py` on the original first, so you know what's broken: list each dead control, error and unreadable element.
2. Find what they use it for (in their words, such as "spot which stores missed quota") and make that the main view, leading with the answer: its title states the current finding, not the page's name. If they rely on it as a dashboard, it can stay one, with that view first and largest.
3. Keep their data exactly. Keep every figure and control their page offered, working, unless it was wrong (then say why it's gone); a fix that drops features people used reads as a step back. Numbers the old page showed at rest stay visible at rest, not behind a toggle. Remove decoration and anything that doesn't serve the use: 3D, rainbow palettes, pies with many slices, dual axes, KPI tiles that repeat the chart.
4. Deliver the repaired page in place of theirs (or beside it if they might want the original), and say what was broken, what you changed and why, in a short list.

## Files

| Path | Use |
| --- | --- |
| `assets/starter.html` | Base for a view people read and explore: responsive SVG drawn at real size, tokens for light and dark, docked panel, search, keyboard, table mirror, contract |
| `assets/editor-starter.html` | Base for a tool people edit: undo and redo, add, remove, reorder by drag, a `?` sheet, contract |
| `scripts/pathfind.py` | Profile a data file and walk the decision path to a form |
| `scripts/verify_ui.py` | Click everything in Chromium at desktop and phone widths, check text size, contrast and clutter, take screenshots |
| `scripts/plan_ui.py` | Turn a list of functions into an interaction plan |
| `references/forms/` | Full entry for each of the 77 data forms, in six families |
| `references/choosing/` | Decision path, dimensionality, composition, specialist forms, corpus evidence |
| `references/catalogue/` | `routing.md` and one file per family of the 262 representation types, plus interface patterns |
| `references/interaction/` | Vocabulary, methods, patterns, clutter, UI contract |
| `data/`, `scripts/build_*.py`, `scripts/validate.py`, `tests/` | Sources and maintenance; see `README.md` |
