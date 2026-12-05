# visual-representations

A skill for Claude that turns a question, with or without data, into the visual that answers it: a chart, diagram, map, timeline, planner or study tool. Claude builds it as one interactive page that leads with the answer and works on a phone and in dark mode. Before you see it, Claude clicks every control in a real browser and recomputes the numbers on the page from your data.

<table>
<tr>
<td><img src="docs/examples/rna-seq-volcano.png" alt="Volcano plot of 2,003 genes with the top hits labelled and a ranked gene list beside it"></td>
<td><img src="docs/examples/sales-dashboard-fixed.png" alt="Grid of sales against target by region and product line, sorted worst first"></td>
</tr>
<tr>
<td><img src="docs/examples/thesis-planner.png" alt="Gantt chart of a thesis plan with critical tasks in orange and a projected defense date"></td>
<td><img src="docs/examples/ww1-study-kit.png" alt="Timeline of the causes of World War I with a column per country"></td>
</tr>
</table>

## What it makes

Each example below is what Claude Opus 5.5 made with this skill from one request, unedited. The requests are the ones from the benchmark in [`bench/`](bench/), and the data was invented for it.

### Explore a dataset, then present it

> I surveyed 80 classmates for my psych stats project: how much they sleep, when they go to bed, caffeine, hours of paid work, and GPA (sleep.csv). I want to show whether sleep actually matters for grades, and for whom. Make me something I can explore and also put up during my class presentation.

![Scatterplot of sleep against GPA with separate fitted lines for students who work 15+ hours and everyone else](docs/examples/sleep-survey.png)

Claude analysed the data before drawing anything and found the answer to "for whom": sleep goes with GPA mainly for the 23 students who work 15 or more paid hours a week. The page opens on that finding. It shows a scatterplot with one fitted line per group, and the slopes and intervals sit in a side panel. Buttons swap the horizontal axis to bedtime, caffeine or work, regroup the lines by year or major, or find a student by ID. Present turns the five steps, including a robustness check, into slides.

### Find what's driving a number

> Here are two years of our household electricity use by appliance, plus the bill and outdoor temperature (home-energy.csv). We got an EV in March 2024 and our bills jumped. Our plan is time-of-use, and off-peak power costs about half the peak price. Help me see what's actually driving the bills and where we could cut.

![Waterfall from the 2023 bill total to the 2024 total, with the EV, higher prices and lower other use as steps](docs/examples/electricity-bill.png)

The title answers the question: the EV is three-quarters of the jump, and 70% of its charging happens at the peak price. A waterfall walks from the 2023 total to the 2024 total, one step per cause, and each step opens into its parts. The page goes on to month-by-month columns, then sliders that price the savings from charging off-peak. It also checked the premise: the bills in the file show no off-peak discount, so it says to check a real statement.

### Read a specialist result the way the field does

> These are my DESeq2 results comparing TGF-β-treated vs control human dermal fibroblasts, 3 replicates each (deseq_results.csv). My PI wants to see which genes matter. Make something we can look through together in lab meeting on Thursday.

![Volcano plot with up- and down-regulated genes in orange and blue and a ranked list of the top genes](docs/examples/rna-seq-volcano.png)

Claude used the field's own form: a volcano plot, with an MA plot one click away. It labelled the top genes and drew the untested ones as hollow circles. The ranked list of genes that answers "which genes matter" sits beside the plot, and the FDR and fold-change thresholds are live controls.

### Study a topic

> I'm studying for my AP European History exam and I can never keep the causes of World War I straight: the alliances, the crises before 1914, and how one thing led to another in July 1914. Make me something to study with.

![Timeline with one column per great power; lines turn blue or orange as countries join a camp](docs/examples/ww1-study-kit.png)

The home view is the whole story in one picture. Each country has a column, its line takes its camp's colour when it joins an alliance, and arrows show who acted on whom. Tapping a row explains what happened, why it mattered and what it led to. Tabs hold the terms to know, the usual mix-ups side by side, scored practice questions and a one-minute summary.

### Fix a broken, cluttered dashboard

> My team's sales dashboard (dashboard.html) is unreadable and half the filter buttons don't do anything. Can you fix it? We use it every month to see which regions and product lines are falling behind target.

<table>
<tr><th>Before</th><th>After</th></tr>
<tr>
<td><img src="docs/examples/sales-dashboard-before.png" alt="The original dashboard: 20 tangled lines on two axes, an 18-slice pie and gradient number tiles"></td>
<td><img src="docs/examples/sales-dashboard-fixed.png" alt="The rebuilt page: a grid of percent of target by region and product line, worst first"></td>
</tr>
</table>

Claude ran the browser checker on the original first. The region buttons called a function that didn't exist, and a typo (`.vale`) emptied the product-line filter. It then rebuilt the page around the team's own question. The new page is a grid of sales against target by region and product line, sorted worst first, with the number printed in every cell. Its title states the current finding: Central and West Kitchen account for all of the $771k shortfall. Every figure and filter the old page had still works. It also caught that the old pie's 18 slices added up to 124.6%, and replaced it with bars that show the values as entered, with a warning.

### Make a graphic for readers on phones

> I'm writing a piece for our local news site on how unemployment changed in each state between 2019 and 2024 (states.csv). Make the main graphic for the story. Readers should be able to find their own state, and it has to work on phones, since most of our readers are on one.

<img src="docs/examples/unemployment-phone.png" width="320" alt="Phone view: a find-your-state box and a ranked dumbbell list of each state's 2019 and 2024 rates">

On a phone the graphic is a dumbbell list ranked by change, with the national line on top and a "Find your state" box. A map is one tap away. Claude also warned the reporter that several values in the file didn't match the official figures it remembered, which was true, because the data was invented.

### Show where the money goes

> Here's our university's operating budget by division, department and line item for the last two fiscal years (budget.csv). The board wants to see where the money goes and what grew. Make the graphic for the online version of the board packet.

![Ranked table of divisions and departments with a budget bar and a change bar on each row; School of Medicine highlighted](docs/examples/university-budget.png)

Each division is listed with its departments under it. Every row has a bar for its budget and a bar for its change from last year, with the figures printed. The School of Medicine is highlighted because it took 36% of the increase, and short notes flag the two departments that were cut. Rows open into their line items.

### Plan something and see if it fits

> I'm planning the last year of my PhD, starting Monday December 7, 2026. These are my remaining tasks with rough estimates in weeks and what depends on what (thesis-tasks.csv). Help me plan it: I need to see whether I can realistically defend by mid-August 2027 and what I should be worried about. I'll want to move things around and change estimates as I go.

![Gantt chart scheduled for one person, critical tasks in orange, the target date marked, and a panel explaining why the defense lands in February](docs/examples/thesis-planner.png)

The answer is in the title: not as planned. The defense lands around February 1, 2028. Tasks are scheduled for one person, so independent tasks still compete for the same weeks. Critical tasks are orange, and a panel explains the slip in three steps: dependencies alone, then time off, then one person's capacity. A simulation of 300 versions of the year gives the likely range. Estimates can be edited, bars dragged, and changes undone.

### Just ask which chart to use

> I ran an employee engagement survey: 1,200 people rated 8 statements on a 5-point scale from strongly disagree to strongly agree, and I know each person's department (6 departments). For the report to our leadership team, what's the best way to show the results? Don't build anything; just tell me what to make and why.

Asked for advice only, Claude answers in chat. It names the charts in the order leadership will need them: diverging stacked bars, then a department heatmap of percent favourable, then one drill-down. For each it says how to build it, what to avoid and what to use instead, and it sketches the first chart with example labels:

```
People know their job and trust their manager; fewer than half see a future here
% of 1,200 respondents · favorable = agree + strongly agree
                                ◄ disagree │ agree ►                   neutral
I know what's expected of me     6% ▒│░░░▓▓▓▓▓▓▓▓▓▓▓▓ 84%               ▒ 10%
My manager cares about me        9% ▒▒│░░░▓▓▓▓▓▓▓▓▓▓▓ 79%               ▒ 12%
I have the tools I need         14% ▓▒▒│░░░░▓▓▓▓▓▓▓▓ 70%                ▒ 16%
...
I see a path to grow here       38% ▓▓▓▓▒▒▒▒│░░░▓▓ 41%  ← 1 in 3 disagree ▒ 21%
```

### On a phone and in the dark

Every page re-lays itself out on a phone instead of shrinking, and follows the reader's light or dark setting. The checker fails text smaller than 10.5 px on a phone, and text that is too faint to read in either theme.

<img src="docs/examples/rna-seq-volcano-dark.png" alt="The volcano plot page in dark mode">

## How to use it

### Install

In Claude Code, as a plugin:

```
/plugin marketplace add bdhmin/visual-representations
/plugin install visual-representations@visual-representations
```

Or copy [`skills/visual-representations`](skills/visual-representations) into `~/.claude/skills/` (every project) or `.claude/skills/` (one project), and start a new session. In the Claude apps, download `visual-representations.skill` from the [releases](https://github.com/bdhmin/visual-representations/releases) and upload it as a custom skill.

The browser checker needs Python Playwright: `pip install playwright` and `playwright install chromium`. Without it, Claude still builds the page, but it says plainly that the controls are untested.

### Ask in plain words

You don't need to name a chart. Say what you have, what you want to know or do, and who it's for. The skill loads on requests like these:

- "Here's sales.csv. Which products are growing, and is it every region or just a few?"
- "This is a DESeq2 results file. Show me which genes matter."
- "Make me a study tool for the stages of mitosis."
- "My dashboard.html is cluttered and the filters don't work. Fix it."
- "Plan my move: here are the tasks and how long they take. Will I be out by June 30?"
- "I have survey results on a 1–5 agree scale by team. What chart should I use for the board deck? Don't build it."

Say where it will be seen, because that changes what you get. A talk gets a sequence of views and a Present mode. A news story gets a phone-first graphic and a way to find your own row. A planning tool gets editing and undo. Say "advice only" if you want an answer in chat instead of a page.

### What Claude does

Claude works in seven steps, all written in [`SKILL.md`](skills/visual-representations/SKILL.md):

1. Finds the finding with code. That means the answer with its number, what changes the story (often a split by group), the sanity checks an expert would ask for, and the traps in the data.
2. Chooses the form, starting from a table of common defaults and using the full catalogue when the content needs something else.
3. Designs one view around the finding, or a sequence of views for a talk.
4. Plans the interactions around jobs you have: find, compare, see detail, filter, try a what-if, edit.
5. Builds from a starter page that already handles phones, dark mode, keyboard use and the checker's wiring.
6. Runs `verify_ui.py` at desktop and phone widths in light and dark, fixes every failure, reads its own screenshots, and rechecks three numbers against the data.
7. Replies, leading with the finding.

### What you get back

You get one self-contained HTML file (`out/index.html` unless you say otherwise) that opens in any browser, offline, with no installs. Its title states the finding. The marks it is about are highlighted and annotated. Details open by clicking, tapping or searching, and notes underneath give the source, the method and the caveats.

In chat, Claude replies with the finding first, how to use the page, what else is in the data, its assumptions, and what it checked. For the electricity request it began:

> **The EV caused about three-quarters of your bill increase, and 70% of its charging happens at the peak price. Charging it off-peak would save about $440 a year.** — `out/index.html`
>
> Your bills totalled $3,293 in 2024, up $1,280 (64%) on 2023. The page has three sections, and each heading states its finding: …
>
> **Checked:** 46 controls, at desktop and phone widths, in light and dark mode, with no failures. I recomputed the headline and six other figures from the CSV, and they match the page.

## Representations it can choose from

Most questions are best served by a common chart, and the skill starts there. When the content isn't a table of numbers, or a field has its own convention, it draws on a catalogue of 262 representation types in 14 families. Each type has a tier. Core types are familiar and broadly useful. Specialist types are the right choice inside their field. Precedents are historical or craft forms, offered when someone wants something memorable or the mechanism fits unusually well.

| Family | Types | Examples |
| --- | --- | --- |
| Axis-based plots | 52 | bar, line, scatter, box plot, histogram; forest plot, volcano plot, Kaplan–Meier curve, Bode plot, phase portrait |
| Node-link diagrams | 39 | concept map, mind map, network, family tree, flowchart, state diagram, sequence diagram, decision tree; pedigree chart, UML class diagram |
| Notation systems | 26 | musical score, tablature, piano roll, phonetic chart; graphic score, dance notation; neume notation, knotted cord record |
| Maps | 25 | reference, transit, topographic, choropleth, weather map, star chart; isochrone map, nautical chart; Nolli map, stick chart |
| Dials, scales and instrument readouts | 25 | dashboard, signal trace, spectrogram; audiogram, Snellen chart; astrolabe, volvelle, slide rule |
| Spatial plans and technical drawings | 16 | floor plan, cross-section, exploded view, evacuation plan; patent drawing, shadow study; muqarnas plan |
| Grids, tables and matrices | 14 | table, heatmap, periodic table, Punnett square; Karnaugh map, FMEA table; Vigenère tableau |
| Symbolic, cosmological and pattern diagrams | 13 | girih pattern, maze diagram; mandala, horoscope, kolam grid |
| Craft and making charts | 12 | knitting chart, cross-stitch chart; quilt block draft, bookbinding diagram; ikat binding diagram |
| Schematics | 11 | circuit, block and architecture diagrams; wiring diagram, piping and instrumentation diagram |
| Time and sequence | 10 | timeline, Gantt chart, calendar, timetable, storyboard; line of balance; canon table |
| Proportion and flow | 8 | pie, treemap, Sankey, chord diagram, isotype chart; cartogram, flame graph |
| Pictorial and illustrative | 8 | infographic, anatomical illustration, botanical plate, cell diagram; body diagram |
| Sets and containment | 3 | Venn and Euler diagrams; Swiss cheese model |

In each row, the semicolons separate core, specialist and precedent examples, in that order.

When there is a data file, `scripts/pathfind.py` profiles it and walks a decision path to one of 77 data forms. They come in six families: quantities, time, space, relations, process and records. They range from sorted bars, dumbbells and slope charts to tile grid maps, alluvial diagrams and swimlanes. The profiler also matches 31 domain specialists from column names, such as a volcano plot for columns like `pvalue` and `padj`, or a forest plot for study estimates with intervals. Thirteen interface patterns, among them a linked map and list, a timeline and a diagram editor workspace, cover pages that need to be explored or edited. The catalogue and the data forms were derived from a corpus of 14,115 visual representation exemplars.

## Does it help?

Nine requests with invented data, the ones shown above, each went to Claude Opus 5.5 at extra-high effort, once with no skill and once with the skill. A blind judge compared each pair twice, with the order swapped. It used both pages in a browser, checked figures against the data, and scored them as the person who asked and as an expert reviewer.

| | Judgments won (skill – no skill) |
| --- | --- |
| The two original skills, merged (v1) | 1 – 8 |
| This version (v2e) | **13 – 5** |

The skill scored higher on average for fit (8.78 vs 8.56), getting the answer across (9.00 vs 8.28), interaction (8.75 vs 7.94), craft (8.44 vs 7.78), phone (7.81 vs 7.25) and overall (8.33 vs 7.89). It scored lower on truth (8.39 vs 8.67). It lost the study-tool task, and the RNA-seq task, where the bare model caught a suspicious pattern the skill missed. Each task ran once per condition, and runs vary. Everything is in [`bench/`](bench/): the tasks, every page and reply, every verdict, and scripts to run it yourself.

## What's inside

[`skills/visual-representations/README.md`](skills/visual-representations/README.md) describes the skill's files, its tests and how to extend the catalogues. In short:

- `SKILL.md`: what Claude reads.
- `assets/`: two starter pages, one for views people read and one for tools they edit.
- `scripts/`: `pathfind.py` (profile data, walk to a form), `verify_ui.py` (the browser checker), `plan_ui.py` (plan interactions), and builders that regenerate the reference pages from the data.
- `references/`: the full entry for every data form and catalogue type, the routing tables, and interaction design references.
- `data/`: the catalogues as JSON.

## Credits

Made by Bryan Min, Jordan Chen and Sanaa Taneja. It merges and extends two earlier skills from the same project. *visualize-data* walks a decision path from a dataset to a form, with an interaction planner and a browser checker. *visual-representation-design-space* is a catalogue of 262 representation types.

## License

MIT. See [LICENSE](LICENSE).
