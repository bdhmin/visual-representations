# Relations

Links, nesting and membership between things. Corpus genre: knowledge-representation, network diagram (796 exemplars).

11 forms.

## Contents

- **Core:** Adjacency matrix, Alluvial (parallel sets), Chord diagram, Family tree / cladogram, Node-link diagram, Org chart, Sankey diagram, Tree diagram, Treemap, UpSet plot, Venn diagram

| Form | Data | Display | Composition | Channels |
| --- | --- | --- | --- | --- |
| Adjacency matrix | relational, 3D | 2D | single | position, color value |
| Alluvial (parallel sets) | nD | 2D | fused | position, length, connection |
| Chord diagram | 3D | 2D | fused | angle, connection, color hue |
| Family tree / cladogram | relational | 2D | single | position, connection |
| Node-link diagram | relational | 2D | single | position, connection |
| Org chart | relational | 2D | single | position, connection, text |
| Sankey diagram | 3D | 2D | fused | position, length, connection |
| Tree diagram | relational | 2D | single | position, connection |
| Treemap | relational | 2D | fused | area, enclosure, color hue |
| UpSet plot | relational | 2D | fused | position, length, connection |
| Venn diagram | relational | 2D | single | enclosure |

---

### Adjacency matrix

**Id:** `adjacency-matrix` · **Tier:** core · **Data:** relational, 3D · **Display:** 2D · **Composition:** single
**Structure:** links · **Task:** connection, structure · **Channels:** position, color value

**Encodes.** Large or dense networks stay readable as a sorted grid.

**Use when.** Large or dense networks, or weighted links where every pair must be readable.

**Visual grammar.** Nodes on both axes, ordered by cluster; cell fill = edge weight.

**Interactions.** Hover a cell for row, column and value; sort rows and columns by total or cluster.

**Build notes.** Data: {row, column, value}. Vega-Lite rect mark with a sequential scheme, or d3 rects on two band scales.

**Avoid.** Force layout hairball.

**Neighbors.** Node-link diagram: for small sparse networks · Heatmap [quantities]: for non-network grids

**Corpus precedents.** network diagram (24), input-output table (1)

---

### Alluvial (parallel sets)

**Id:** `alluvial` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** fused
**Structure:** categories only · **Task:** flow, composition · **Channels:** position, length, connection

**Encodes.** Three or more categorical columns: ribbons show how records split and regroup.

**Use when.** Three or more categorical columns per record, where the reader follows how records split and regroup.

**Visual grammar.** One axis per column, ribbon width = count, color by the first column (max 5).

**Interactions.** Hover a link or node to highlight its paths and show its value; click a node to isolate its flows.

**Build notes.** Data: {source, target, value}. d3-sankey or d3-chord; Plotly sankey for quick builds.

**Avoid.** Mosaic plot with more than 2 variables.

**Neighbors.** Sankey diagram: for quantities between stages · Heatmap [quantities]: for two columns at a time

**Corpus precedents.** sankey diagram (41)

---

### Chord diagram

**Id:** `chord` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** links · **Task:** flow, connection · **Channels:** angle, connection, color hue

**Encodes.** Two-way exchanges inside one group of entities.

**Use when.** Two-way exchanges among up to about 10 entities in one group.

**Visual grammar.** Entities around a circle, ribbons sized by flow, colored by source; max about 10 entities.

**Interactions.** Hover a link or node to highlight its paths and show its value; click a node to isolate its flows.

**Build notes.** Data: {source, target, value}. d3-sankey or d3-chord; Plotly sankey for quick builds.

**Avoid.** Over 12 entities.

**Neighbors.** Adjacency matrix: for more than 12 entities · Sankey diagram: for one-way stages

**Corpus precedents.** circos plot (1), wagon wheel chart (17)

---

### Family tree / cladogram

**Id:** `lineage` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** hierarchy · **Task:** structure, sequence · **Channels:** position, connection

**Encodes.** Descent is a tree with time or generations as depth.

**Use when.** Descent across generations or evolution.

**Visual grammar.** Generations as rows (pedigree) or branch length as divergence (cladogram).

**Interactions.** Hover to highlight connections; collapse and expand branches; search to locate a node.

**Build notes.** Data: nodes plus links or parent ids. d3-hierarchy (tree, treemap), d3-force, Cytoscape.js or ELK for layered layouts.

**Avoid.** Unordered network.

**Neighbors.** Tree diagram: for non-descent hierarchies

**Corpus precedents.** genealogy (48), family tree (24), cladogram (15), pedigree chart (8), language family tree (3)

---

### Node-link diagram

**Id:** `node-link` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** links · **Task:** connection, structure · **Channels:** position, connection

**Encodes.** Shows who connects to whom and the clusters that form.

**Use when.** Connections among up to about 100 entities where clusters, hubs and paths matter.

**Visual grammar.** Force or layered layout; node size by degree; color only for a few communities; labels on hubs.

**Interactions.** Hover to highlight connections; collapse and expand branches; search to locate a node.

**Build notes.** Data: nodes plus links or parent ids. d3-hierarchy (tree, treemap), d3-force, Cytoscape.js or ELK for layered layouts.

**Avoid.** Hairball of 1,000 nodes.

**Neighbors.** Adjacency matrix: for large or dense networks · Tree diagram: when the network is a hierarchy

**Corpus precedents.** node-link graph (40), network graph (40), dependency graph (20), citation network (1)

---

### Org chart

**Id:** `org-chart` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** hierarchy · **Task:** structure · **Channels:** position, connection, text

**Encodes.** Reporting lines read top-down.

**Use when.** Reporting lines in an organization.

**Visual grammar.** Top-down tree, cards with name and role, group by department.

**Interactions.** Hover to highlight connections; collapse and expand branches; search to locate a node.

**Build notes.** Data: nodes plus links or parent ids. d3-hierarchy (tree, treemap), d3-force, Cytoscape.js or ELK for layered layouts.

**Avoid.** Free-form network.

**Neighbors.** Tree diagram: for non-organizational hierarchies

**Corpus precedents.** organizational chart (42)

---

### Sankey diagram

**Id:** `sankey` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** links · **Task:** flow, part-to-whole · **Channels:** position, length, connection

**Encodes.** Quantities flowing between stages: link width conserves the amount.

**Use when.** A quantity that flows through stages and splits or merges.

**Visual grammar.** Stages left to right, node height = total, links colored by source (max 5 hues) or gray with one highlighted.

**Interactions.** Hover a link or node to highlight its paths and show its value; click a node to isolate its flows.

**Build notes.** Data: {source, target, value}. d3-sankey or d3-chord; Plotly sankey for quick builds.

**Avoid.** Cycles (use chord).

**Neighbors.** Alluvial (parallel sets): for categorical records · Chord diagram: for cyclic exchanges · Flow map [space]: for movement between places

**Corpus precedents.** sankey diagram (41), flow diagram (24)

---

### Tree diagram

**Id:** `tree` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** hierarchy · **Task:** structure · **Channels:** position, connection

**Encodes.** Parent-child structure as branching links.

**Use when.** A hierarchy whose shape, depth and paths matter.

**Visual grammar.** Tidy tree left to right; collapsible for depth; indented list for very large trees.

**Interactions.** Hover to highlight connections; collapse and expand branches; search to locate a node.

**Build notes.** Data: nodes plus links or parent ids. d3-hierarchy (tree, treemap), d3-force, Cytoscape.js or ELK for layered layouts.

**Avoid.** Radial tree for reading labels.

**Neighbors.** Treemap: when branch sizes matter · Org chart: for reporting lines · Mind map [process]: for loose ideas

**Corpus precedents.** tree diagram (24), syntax tree (24), decision tree (5), b-tree diagram (7)

---

### Treemap

**Id:** `treemap` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** fused
**Structure:** hierarchy · **Task:** part-to-whole, structure · **Channels:** area, enclosure, color hue

**Encodes.** Nested sizes fit in a rectangle; area shows each branch's share.

**Use when.** A hierarchy with sizes, where the reader compares branches by share.

**Visual grammar.** Squarified layout, color by top-level branch (max 5) or by a sequential measure, labels where they fit.

**Interactions.** Hover to highlight connections; collapse and expand branches; search to locate a node.

**Build notes.** Data: nodes plus links or parent ids. d3-hierarchy (tree, treemap), d3-force, Cytoscape.js or ELK for layered layouts.

**Avoid.** Treemap for precise comparison.

**Neighbors.** Tree diagram: when shape matters more than size · Bar chart of shares [quantities]: for one level only

**Corpus precedents.** treemap (2), hierarchy diagram (17)

---

### UpSet plot

**Id:** `upset` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** fused
**Structure:** sets · **Task:** membership, compare · **Channels:** position, length, connection

**Encodes.** Four or more sets: a matrix of combinations with bar sizes scales where Venn cannot.

**Use when.** Overlap among 4 or more sets, or when intersection sizes must be compared.

**Visual grammar.** Dot matrix of set combinations, bars of intersection size sorted, set sizes on the side.

**Interactions.** Hover to highlight connections; collapse and expand branches; search to locate a node.

**Build notes.** Data: nodes plus links or parent ids. d3-hierarchy (tree, treemap), d3-force, Cytoscape.js or ELK for layered layouts.

**Avoid.** Venn with 5 ellipses.

**Neighbors.** Venn diagram: for 2 or 3 sets · Heatmap [quantities]: for pairwise overlaps only

**Corpus precedents.** venn diagram (37)

---

### Venn diagram

**Id:** `venn` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** sets · **Task:** membership · **Channels:** enclosure

**Encodes.** Two or three sets: overlaps are visible as shared regions.

**Use when.** Membership and overlap among 2 or 3 sets.

**Visual grammar.** Circles (area-proportional if counts matter), counts in each region.

**Interactions.** Hover to highlight connections; collapse and expand branches; search to locate a node.

**Build notes.** Data: nodes plus links or parent ids. d3-hierarchy (tree, treemap), d3-force, Cytoscape.js or ELK for layered layouts.

**Avoid.** 4+ set Venn.

**Neighbors.** UpSet plot: for 4 or more sets

**Corpus precedents.** venn diagram (37), euler diagram (10)

---
