# Proportion and flow

Encodes amounts as area, angle or band width; shows how a whole splits or moves.

8 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** chord diagram, isotype pictogram chart, pie chart, sankey diagram, treemap
- **Specialist:** cartogram, flame graph, input-output table

---

### chord diagram

**Tier:** core · **Data shape:** flow / transfer, network / relations · **Task:** find relationships, trace a path or flow

**Encodes.** Flows or relationships between every pair of a set of groups arranged around a circle; ribbons connect groups with width proportional to the flow in each direction.

**Use when.** A student is showing exchange among peers rather than a pipeline: migration between regions, trade between countries, co-authorship between departments, which brain regions connect.

**Avoid when.** Flows move through ordered stages (use a sankey diagram); there are more than about 15 groups; exact values matter (use a heatmap of the matrix).

**Visual grammar.** Groups as arcs on the circle sized by total flow; ribbons between arcs; colour by source group; labels around the outside.

**Interactions.** Hover a group to fade all ribbons except its own; hover a ribbon for both directional values; reorder groups.

**Build notes.** Data is a square matrix. d3.chord with d3.ribbon, or Plotly via Circos-style libraries.

**Neighbors.** sankey diagram: staged flows · heatmap [grids-tables]: the same matrix as cells · network diagram [node-link]: relationships without quantities · input-output table: the matrix itself

**Data forms.** Chord diagram in `references/forms/relations.md`

**Corpus examples.** [Bordesley chords diagram](https://api.openverse.org/v1/images/190326bc-e871-434a-ac09-032d650be290/thumb/); [Chord-diagram-C](https://api.openverse.org/v1/images/a7881502-a924-4735-a367-a5720e8a153f/thumb/); [Chord diagrams K6 matchings](https://api.openverse.org/v1/images/5df303d1-18a1-47c7-821e-82edfe3692ed/thumb/) (9 corpus records)

---

### isotype pictogram chart

**Tier:** core · **Data shape:** quantities by category · **Task:** compare
**Also called:** isotype pictogram

**Encodes.** Quantities as rows of repeated identical icons, each icon standing for a fixed amount (for example one figure = 1 million people). Developed by Otto Neurath and Gerd Arntz to make statistics readable for the public.

**Use when.** A student is communicating counts to a general or young audience, making an infographic or poster, or explaining a ratio such as '1 in 4 people' where whole units feel concrete.

**Avoid when.** Values need precision beyond the icon unit; there are many categories; the audience is technical (use a bar chart).

**Visual grammar.** Identical icons of the same size; quantity shown by count, never by enlarging the icon; a key stating what one icon equals; aligned rows for comparison.

**Interactions.** Hover an icon row for the exact value; animate icons filling in; a waffle-grid variant where the student clicks to colour '1 in N'.

**Build notes.** SVG icons repeated with a loop or Vega-Lite's image or text marks; keep icons simple and consistent.

**Neighbors.** bar chart [axis-plots]: the precise version · pictogram [notation]: single icons as signs · infographic [pictorial]: a full explanatory layout · pie chart: shares of a whole

**Corpus examples.** none with a public image (2 corpus records)

---

### pie chart

**Tier:** core · **Data shape:** part-to-whole · **Task:** see part-whole

**Encodes.** Parts of one whole as slices of a circle, with angle and area proportional to each part's share. Readers judge large differences and 'about half' or 'about a quarter' well, small differences poorly.

**Use when.** A student wants to show the composition of a single whole with few parts where one or two dominate: how a budget is split, what share of a class chose each option, the composition of air.

**Avoid when.** There are more than about 5 slices; parts must be compared precisely or across several wholes (use a bar chart or stacked bar chart); values do not sum to a meaningful 100%.

**Visual grammar.** Slices ordered largest first starting at 12 o'clock; direct labels with percentages; an 'other' slice for small parts; a donut hole optional for a total in the centre.

**Interactions.** Hover to show value and percent; click a slice to explode it or filter a linked view; a toggle to a bar chart for comparison.

**Build notes.** Data is {part, value}. Chart.js, Plotly pie, Vega-Lite arc mark, or d3.pie with d3.arc.

**Neighbors.** stacked bar chart [axis-plots]: several wholes compared · treemap: many or nested parts · isotype pictogram chart: counts as icons · bar chart [axis-plots]: precise comparison of parts

**Corpus examples.** [San Francisco-shaped pie chart (San Francisco Greenhouse Gas Emissions in 2008)](https://api.openverse.org/v1/images/fa30751e-4e8a-4eb1-bbc2-9299dd414ab3/thumb/); [Mixed Nut pie chart!](https://api.openverse.org/v1/images/bcf9b242-28dd-485e-a6d7-77db869c2107/thumb/); [Venn Pie Chart describing Bayes' law](https://api.openverse.org/v1/images/2c30ae66-b23d-432e-98c9-900b9f319acb/thumb/) (18 corpus records)

---

### sankey diagram

**Tier:** core · **Data shape:** flow / transfer, part-to-whole · **Task:** trace a path or flow, see part-whole

**Encodes.** Quantities moving between stages or categories. Nodes are stages; band width is proportional to the amount flowing; totals are conserved, so splits, merges and losses are visible at a glance.

**Use when.** A student is tracing where something goes and how much is lost or split at each step: energy through a power plant, carbon through an ecosystem, students through course pathways, a budget through departments, water use from source to consumer.

**Avoid when.** There is no conserved quantity (use a flowchart); flows loop back heavily (use a chord diagram); there are more than about 30 nodes or many tiny flows (aggregate first or use a table).

**Visual grammar.** Stages arranged left to right; bands with width to scale; node labels with values; colour by source or by destination, not both.

**Interactions.** Hover a band for its value and share of the source; click a node to highlight only its inflows and outflows; toggle between absolute amounts and percentages.

**Build notes.** Data is a list of nodes plus links {source, target, value}. d3-sankey, Plotly sankey, ECharts, or Mermaid sankey-beta. Check inflow equals outflow at each node before drawing.

**Neighbors.** chord diagram: flows with no stage order · flowchart [node-link]: logic with no quantities · stacked bar chart [axis-plots]: parts at fixed stages · input-output table: the same flows as a matrix

**Data forms.** Alluvial (parallel sets), Sankey diagram in `references/forms/relations.md`

**Corpus examples.** [Sankey diagram gas turbine energy flows](https://api.openverse.org/v1/images/3dc40b93-40ea-407e-a306-8e2966479545/thumb/); [AnyMOD sankey diagram](https://api.openverse.org/v1/images/0fa801ca-9761-41b9-b10f-4d10c59a0bdb/thumb/); [Sankey diagram showing the magnitude and routing of the energetic flows through the solar hydrogen production ](https://api.openverse.org/v1/images/add1308d-cd0b-49fa-ae36-dfeae976d1b3/thumb/) (111 corpus records)

---

### treemap

**Tier:** core · **Data shape:** part-to-whole, hierarchy · **Task:** see part-whole, compare

**Encodes.** A hierarchy as nested rectangles whose areas are proportional to a quantity, so the whole canvas is the total and every level of the tree subdivides its parent.

**Use when.** A student wants to see what a large, nested whole is made of: a national budget by department and programme, disk usage by folder, a course's grade weight by unit and assignment, biodiversity by taxon.

**Avoid when.** The hierarchy is the point rather than the sizes (use a tree diagram); there are only a few parts (use a pie or bar chart); precise comparison is needed (areas are hard to compare).

**Visual grammar.** Rectangles tile the space with no gaps; colour by top-level group or by a second measure; labels inside rectangles large enough to hold them; padding to show parent boundaries.

**Interactions.** Click to zoom into a branch and back out with breadcrumbs; hover for value and share of parent; switch the size measure.

**Build notes.** Data is nested JSON {name, children} or a table with a parent column. d3.treemap with d3.hierarchy, Plotly treemap, or ECharts.

**Neighbors.** tree diagram [node-link]: shows hierarchy without sizes · pie chart: one level only · flame graph: hierarchy sized along one axis · mind map [node-link]: hierarchy of ideas

**Data forms.** Treemap in `references/forms/relations.md`

**Corpus examples.** none with a public image (2 corpus records)

---

### cartogram

**Tier:** specialist · **Data shape:** quantities by category, geographic or celestial space · **Task:** compare

**Encodes.** A map whose regions are resized (and sometimes reshaped) in proportion to a variable such as population or votes, so area represents the data instead of land.

**Use when.** A geography, politics or public health student needs to correct the visual bias of large, sparsely populated areas: election results, GDP by country, disease burden. Effective in election units to counter the visual dominance of large rural areas, and in global health to show where people actually are.

**Avoid when.** Readers need to recognise locations precisely (distortion confuses); the variable is a rate rather than a total (use a choropleth map). Do not use for small multiples comparisons of many variables; each distortion takes time to learn.

**Visual grammar.** Regions sized by value while keeping adjacency where possible; colour for a second variable; a small conventional map inset for orientation. Keep region shapes recognisable and label large regions directly.

**Interactions.** Animate between the geographic map and the cartogram; switch the sizing variable; hover for values.

**Build notes.** Contiguous cartograms via the cartogram-chart or go-cart libraries; a simpler Dorling version uses circles with d3-force. Precomputed cartograms (worldmapper.org) save heavy computation.

**Neighbors.** choropleth map [maps]: colour on true geography · bubble chart [axis-plots]: sized circles without map positions · reference map [maps]: undistorted geography

**Data forms.** Tile grid map in `references/forms/space.md`

**Corpus examples.** [San Francisco Muni travel time cartogram](https://api.openverse.org/v1/images/749d16e7-4be5-4b6f-b3b2-84afe1f8e62a/thumb/); [San Francisco taxi travel time cartogram](https://api.openverse.org/v1/images/dc7c3641-d2c3-4d8b-80e6-73d4c6e37ce9/thumb/); [San Francisco travel time cartogram for whole taxi trips](https://api.openverse.org/v1/images/87342d44-04ae-4488-9efc-91d1417c5f21/thumb/) (21 corpus records)

---

### flame graph

**Tier:** specialist · **Data shape:** hierarchy, part-to-whole · **Task:** identify / classify, see part-whole

**Encodes.** A hierarchical profile, usually of a program's call stack, where each bar's width is proportional to time (or memory) spent and bars stack upward from callers to callees.

**Use when.** A computer science student is finding where a program spends its time or explaining recursion and call stacks; also any hierarchy where widths sum along one axis.

**Avoid when.** Order in time matters (flame graphs merge identical stacks; use a timeline or flame chart); the audience is not technical.

**Visual grammar.** Root at the bottom spanning full width; child bars above parents, never wider; alphabetical or by-width ordering, not time; warm colours by convention.

**Interactions.** Click a bar to zoom so it fills the width; search to highlight a function; hover for percent of total.

**Build notes.** Generate from profiler output with Brendan Gregg's FlameGraph, speedscope, or d3-flame-graph.

**Neighbors.** treemap: the same hierarchy in two dimensions · tree diagram [node-link]: structure without sizes · timeline [time-sequence]: events in order

**Data forms.** Flame graph, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Visualizing the Guardian: Beckham and Rooney](https://api.openverse.org/v1/images/815549df-5b95-4e52-9463-154b7cfc81d0/thumb/); [Facebook's Graph Search will make SEO Outsourcing Better](https://api.openverse.org/v1/images/9ea8310c-f3d2-4183-8e0e-fd3ab9db7610/thumb/); [Sine-O-Graph One](https://api.openverse.org/v1/images/e3286227-756f-4594-bf98-7083d99a4246/thumb/) (9 corpus records)

---

### input-output table

**Tier:** specialist · **Data shape:** flow / transfer, quantities by category · **Task:** read off a value, trace a path or flow

**Encodes.** A matrix of flows between sectors of an economy (or any system): each row is what a sector supplies, each column what a sector uses, with totals at the margins.

**Use when.** An economics or systems student is studying how sectors depend on one another, multiplier effects, or supply chains. Useful for introducing linear algebra in an applied setting (Leontief inverse) or showing supply-chain shocks.

**Avoid when.** The audience needs the overall pattern quickly (draw a sankey or chord diagram from the same matrix). Raw tables overwhelm; collapse to a handful of sectors for teaching.

**Visual grammar.** Sectors in the same order on rows and columns; row and column totals; cells optionally shaded by size. Shade the diagonal (within-sector flows) differently and include totals.

**Interactions.** Shade cells as a heatmap; click a sector to highlight its row and column; compute multipliers live.

**Build notes.** An HTML table or a heatmap; national statistics agencies publish IO tables. OECD and national accounts provide tables; math.js handles matrix inversion in the browser.

**Neighbors.** chord diagram: the matrix as ribbons · sankey diagram: flows across stages · heatmap [grids-tables]: shaded matrix · table [grids-tables]: general rows and columns

**Corpus examples.** [Phylogenetic reconciliation summary](https://api.openverse.org/v1/images/240ff3ee-438c-451b-8ed8-5fc40ce27c78/thumb/) (1 corpus records)

---
