# Quantities

Values measured across categories or items. Corpus genre: data-graphic (3,515 exemplars).

24 forms.

## Contents

- **Core:** 100% stacked bars, Bar chart of shares, Box plot with points, Bubble chart, Bullet chart, Contour plot, Diverging bar chart, Diverging stacked bar, Dumbbell chart, Faceted scatterplot, Grouped bar chart, Heatmap, Hexbin density plot, Histogram, Parallel coordinates, Ridgeline plot, Scatterplot, Scatterplot matrix, Single stacked bar, Small multiples, Sorted bar chart, Strip (dot) plot, Top-N bar + Other
- **Specialist:** Surface plot

| Form | Data | Display | Composition | Channels |
| --- | --- | --- | --- | --- |
| 100% stacked bars | 3D | 2D | single | position, length, color hue |
| Bar chart of shares | 2D | 2D | single | position, length |
| Box plot with points | 2D | 2D | layered | position |
| Bubble chart | 3D | 2D | fused | position, area |
| Bullet chart | 0D, 2D | 1D | layered | length, position |
| Contour plot | 3D | 2D | layered | position, color value, connection |
| Diverging bar chart | 2D | 2D | single | position, length, color hue |
| Diverging stacked bar | 3D | 2D | fused | position, length, color value |
| Dumbbell chart | 3D | 2D | fused | position, connection |
| Faceted scatterplot | 3D | 2D | faceted | position, facet |
| Grouped bar chart | 3D | 2D | single | position, length, color hue |
| Heatmap | 3D | 2D | single | position, color value |
| Hexbin density plot | 2D | 2D | single | position, color value |
| Histogram | 1D | 2D | single | position, length |
| Parallel coordinates | nD | 2D | single | position, connection |
| Ridgeline plot | 2D | 2D | faceted | position, area |
| Scatterplot | 2D, 3D | 2D | layered | position, color hue |
| Scatterplot matrix | nD | 2D | faceted | position, facet |
| Single stacked bar | 2D | 1D | single | length, color hue |
| Small multiples | nD | 2D | faceted | position, length, facet |
| Sorted bar chart | 2D | 2D | single | position, length |
| Strip (dot) plot | 1D | 1D | single | position |
| Top-N bar + Other | 2D | 2D | single | position, length |
| Surface plot | 3D | 3D | single | position, depth, color value |

---

### 100% stacked bars

**Id:** `stacked-100` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** part-to-whole, compare · **Channels:** position, length, color hue

**Encodes.** Compares the mix across several wholes on a common 0–100% scale.

**Use when.** The mix of parts compared across several wholes on a common 0 to 100% scale.

**Visual grammar.** One bar per whole, parts in fixed categorical order (max 5, rest to Other), the most important part on the baseline.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Several pies side by side.

**Neighbors.** Grouped bar chart: when totals differ and matter · Diverging stacked bar: for ordered scales

**Corpus precedents.** stacked bar chart (2), chart (230)

---

### Bar chart of shares

**Id:** `share-bar` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** part-to-whole, rank · **Channels:** position, length

**Encodes.** With many parts, segments become slivers; sorted bars of percent stay legible.

**Use when.** A single total split into many parts that would become slivers in one bar.

**Visual grammar.** Sorted horizontal bars labeled with percent; fold parts under 2% into Other.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Pie with many slices.

**Neighbors.** Single stacked bar: for 5 or fewer parts · Treemap [relations]: when parts nest

**Corpus precedents.** bar chart (71)

---

### Box plot with points

**Id:** `box` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** layered
**Structure:** numbers by category or item · **Task:** distribution, compare · **Channels:** position

**Encodes.** Compares median, spread and outliers across a handful of groups; jittered points keep the sample size honest.

**Use when.** The spread of a measure compared across up to 8 groups, with enough values per group to estimate quartiles.

**Visual grammar.** Group on the band axis, box = quartiles, whiskers = 1.5 IQR, raw points jittered at low opacity.

**Interactions.** Hover a bin or box for counts and quartiles; toggle raw points; adjust bin width.

**Build notes.** Data: a list of values (plus group). Vega-Lite bin transform, boxplot mark, or d3.bin; kernel density for ridgelines.

**Avoid.** Bar of means with error bars hiding the distribution.

**Neighbors.** Ridgeline plot: for many groups · Strip (dot) plot: for small samples · Histogram: for one group's shape

**Corpus precedents.** box plot (3), q-q plot (27)

---

### Bubble chart

**Id:** `bubble` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** numbers by category or item · **Task:** relationship · **Channels:** position, area

**Encodes.** A third measure as area adds magnitude without another axis.

**Use when.** Three measures per item where the third is a magnitude.

**Visual grammar.** Area (not radius) scales with the value; largest drawn first; 2px surface ring on overlaps.

**Interactions.** Hover for the item; brush to select and highlight in linked views; toggle a trend line.

**Build notes.** Data: {x, y, group?, size?}. Vega-Lite point or circle mark; d3.scaleLinear on both axes; d3-hexbin for density.

**Avoid.** Radius-scaled bubbles.

**Neighbors.** Scatterplot: without the third measure · 3D scatterplot [space]: when all three are spatial · Contour plot: when the third is a surface over a grid

**Corpus precedents.** bubble chart (1), hertzsprung-russell diagram (56)

---

### Bullet chart

**Id:** `bullet` · **Tier:** core · **Data:** 0D, 2D · **Display:** 1D · **Composition:** layered
**Structure:** single values, numbers by category or item · **Task:** deviation, monitor · **Channels:** length, position

**Encodes.** Shows actual against target with qualitative bands in a line of space.

**Use when.** A value must be read against a target and qualitative bands, especially many such values in a compact list.

**Visual grammar.** Bar = actual, tick = target, gray bands = poor/ok/good ranges. Sort by gap to target.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Speedometer gauge.

**Neighbors.** Diverging bar chart: shows only the gap to target · KPI row [records]: when targets are not needed

**Corpus precedents.** growth percentile chart (6), audiogram (20)

---

### Contour plot

**Id:** `contour` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** layered
**Structure:** 3D coordinates, numbers by category or item · **Task:** shape of a surface · **Channels:** position, color value, connection

**Encodes.** A measure over a 2D grid shown as lines or bands of equal value, so 3D data reads on a flat page.

**Use when.** A measure defined over a regular x,y grid.

**Visual grammar.** x and y on position, z as filled bands on a one-hue sequential ramp with 6 to 10 levels; label a few isolines.

**Interactions.** Hover for the z value; toggle filled bands and lines; adjust the number of levels.

**Build notes.** Data: a regular grid of z values (or scattered points to interpolate). d3-contour or Plotly contour; Vega has no native contour, so precompute.

**Avoid.** Rainbow ramp; Too many levels to read.

**Neighbors.** Surface plot: when the viewer can rotate · Heatmap: for coarse or categorical grids · Shaded relief map [space]: for geographic elevation

**Corpus precedents.** contour map (18), topographic map (52), isochrone map (14)

---

### Diverging bar chart

**Id:** `diverging-bar` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** deviation, rank · **Channels:** position, length, color hue

**Encodes.** Values above and below a baseline read as direction as well as size.

**Use when.** Values with meaningful signs.

**Visual grammar.** Bars from the baseline, sorted; two hues for the two signs; baseline drawn darker than the grid.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Single color for positive and negative.

**Neighbors.** Sorted bar chart: for values without a meaningful sign · Bullet chart: when each item has its own target

**Corpus precedents.** chart (230), funnel plot (14)

---

### Diverging stacked bar

**Id:** `diverging-stacked` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** numbers by category or item · **Task:** part-to-whole, deviation · **Channels:** position, length, color value

**Encodes.** Ordered scales (Likert) split around the neutral answer so agreement and disagreement read as direction.

**Use when.** Responses on an ordered scale (agree to disagree) compared across questions or groups.

**Visual grammar.** Centered on neutral; negative answers left in one hue arm, positive right in the other, neutral gray.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Categorical colors on ordered answers.

**Neighbors.** 100% stacked bars: for unordered parts

**Corpus precedents.** chart (230)

---

### Dumbbell chart

**Id:** `dumbbell` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** numbers by category or item · **Task:** change, compare · **Channels:** position, connection

**Encodes.** Two values per item read as a gap; the line between them makes change visible.

**Use when.** Two values per item where the gap is the story.

**Visual grammar.** Item on the band axis, two dots joined by a line, sorted by the change. Two shades of one hue.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Grouped bars that hide the gap.

**Neighbors.** Slope chart [time]: when the two values are two dates · Diverging bar chart: to show only the difference

**Corpus precedents.** chart (230)

---

### Faceted scatterplot

**Id:** `scatter-facet` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** faceted
**Structure:** numbers by category or item · **Task:** relationship, compare · **Channels:** position, facet

**Encodes.** More than 3 color groups collide; one panel per group keeps each readable.

**Use when.** Two measures per item with more than 3 groups, where groups should be compared side by side.

**Visual grammar.** Small multiples with shared axes; all points in gray behind each highlighted group.

**Interactions.** Hover for the item; brush to select and highlight in linked views; toggle a trend line.

**Build notes.** Data: {x, y, group?, size?}. Vega-Lite point or circle mark; d3.scaleLinear on both axes; d3-hexbin for density.

**Avoid.** 8-color scatter.

**Neighbors.** Scatterplot: for 3 groups or fewer

**Corpus precedents.** scatterplot (24)

---

### Grouped bar chart

**Id:** `grouped-bar` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** compare · **Channels:** position, length, color hue

**Encodes.** Compares a measure across two categorical dimensions when the second has few levels.

**Use when.** One measure across two categorical keys where the second key has at most 4 levels.

**Visual grammar.** Primary category on the axis, up to 4 groups as adjacent bars in fixed categorical order, 2px gap, legend plus direct labels.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** More than 4 colors; 3D bars.

**Neighbors.** Heatmap: when the second key has more than 4 levels · Small multiples: for one panel per group · 100% stacked bars: when the groups are parts of a whole

**Corpus precedents.** bar chart (71), chart (230)

---

### Heatmap

**Id:** `heatmap` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item, categories only · **Task:** compare, relationship · **Channels:** position, color value

**Encodes.** Two categorical dimensions with many levels fit a grid; sequential color shows magnitude.

**Use when.** One measure across two keys with many levels each, or a contingency table of counts.

**Visual grammar.** Rows and columns sorted by total or natural order; one-hue sequential ramp; 2px gaps; label cells only if sparse.

**Interactions.** Hover a cell for row, column and value; sort rows and columns by total or cluster.

**Build notes.** Data: {row, column, value}. Vega-Lite rect mark with a sequential scheme, or d3 rects on two band scales.

**Avoid.** Rainbow ramp; Diverging ramp on non-polar data.

**Neighbors.** Grouped bar chart: for few groups and precise comparison · Series × time heatmap [time]: when one key is time · Contour plot: when both keys are continuous

**Corpus precedents.** heatmap (2), karnaugh map (10), punnett square (6)

---

### Hexbin density plot

**Id:** `hexbin` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** relationship, distribution · **Channels:** position, color value

**Encodes.** Thousands of points overplot; binning shows where they concentrate.

**Use when.** Two measures with thousands of points, where density matters more than individual points.

**Visual grammar.** Hexagonal bins colored by count on a sequential ramp; overlay outliers as dots.

**Interactions.** Hover for the item; brush to select and highlight in linked views; toggle a trend line.

**Build notes.** Data: {x, y, group?, size?}. Vega-Lite point or circle mark; d3.scaleLinear on both axes; d3-hexbin for density.

**Avoid.** Opaque overplotted scatter.

**Neighbors.** Scatterplot: for fewer points · Contour plot: as a smoothed density

**Corpus precedents.** scatterplot (24)

---

### Histogram

**Id:** `histogram` · **Tier:** core · **Data:** 1D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** distribution · **Channels:** position, length

**Encodes.** Shows the shape of one variable: center, spread, skew, gaps.

**Use when.** The shape of one measure with 30 or more values.

**Visual grammar.** Contiguous bins (Freedman–Diaconis or about √n), zero-based count axis, one hue.

**Interactions.** Hover a bin or box for counts and quartiles; toggle raw points; adjust bin width.

**Build notes.** Data: a list of values (plus group). Vega-Lite bin transform, boxplot mark, or d3.bin; kernel density for ridgelines.

**Avoid.** Gaps between bins; Unequal bin widths without density.

**Neighbors.** Strip (dot) plot: for fewer than 30 values · Box plot with points: to compare groups

**Corpus precedents.** histogram (4), q-q plot (27), population pyramid (5)

---

### Parallel coordinates

**Id:** `parallel-coords` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** relationship, compare · **Channels:** position, connection

**Encodes.** Many measures as parallel axes; each item is a line, so profiles and clusters show across all measures at once.

**Use when.** Many measures per item, with hundreds of items, where the reader wants profiles, trade-offs and clusters.

**Visual grammar.** One vertical axis per measure, normalized; lines in low-opacity gray with brushing to highlight; order axes so related ones sit together.

**Interactions.** Brush any axis to filter lines; drag to reorder axes; hover a line to highlight the item.

**Build notes.** Data: one row per item, one column per measure. d3 with one d3.scaleLinear per axis and brush per axis; Plotly parcoords.

**Avoid.** Unordered axes; Hundreds of opaque colored lines.

**Neighbors.** Scatterplot matrix: for pairwise relationships · Small multiples: for few items · Table [records]: for exact values

**Corpus precedents.** parallel coordinates plot (2)

---

### Ridgeline plot

**Id:** `ridgeline` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** faceted
**Structure:** numbers by category or item · **Task:** distribution, compare · **Channels:** position, area

**Encodes.** Many group distributions stacked as overlapping density curves stay comparable.

**Use when.** The distribution of a measure compared across many groups, or across ordered groups.

**Visual grammar.** One density row per group, sorted by median, shared x-axis, slight overlap.

**Interactions.** Hover a bin or box for counts and quartiles; toggle raw points; adjust bin width.

**Build notes.** Data: a list of values (plus group). Vega-Lite bin transform, boxplot mark, or d3.bin; kernel density for ridgelines.

**Avoid.** Overlaid histograms.

**Neighbors.** Box plot with points: for up to 8 groups · Histogram: for one group

**Corpus precedents.** pollen diagram (34)

---

### Scatterplot

**Id:** `scatter` · **Tier:** core · **Data:** 2D, 3D · **Display:** 2D · **Composition:** layered
**Structure:** numbers by category or item · **Task:** relationship · **Channels:** position, color hue

**Encodes.** Position on two axes is the clearest way to see correlation, clusters and outliers.

**Use when.** Two measures per item where correlation, clusters or outliers matter.

**Visual grammar.** Explanatory on x, response on y; up to 3 groups by color with a legend; add a trend line only if meaningful.

**Interactions.** Hover for the item; brush to select and highlight in linked views; toggle a trend line.

**Build notes.** Data: {x, y, group?, size?}. Vega-Lite point or circle mark; d3.scaleLinear on both axes; d3-hexbin for density.

**Avoid.** More than 3 colored groups; Dual-axis line chart.

**Neighbors.** Hexbin density plot: for thousands of points · Bubble chart: to add a third measure · Faceted scatterplot: for more than 3 groups

**Corpus precedents.** scatterplot (24), scatter plot (10), hertzsprung-russell diagram (56), pca biplot (20)

---

### Scatterplot matrix

**Id:** `splom` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** faceted
**Structure:** numbers by category or item · **Task:** relationship · **Channels:** position, facet

**Encodes.** Four or more measures: every pair at once reveals which relationships matter.

**Use when.** Four to about six measures where the reader needs to find which pairs relate.

**Visual grammar.** Grid of pairwise scatters; diagonal shows each histogram. Past 6 measures, use a correlation heatmap.

**Interactions.** Hover for the item; brush to select and highlight in linked views; toggle a trend line.

**Build notes.** Data: {x, y, group?, size?}. Vega-Lite point or circle mark; d3.scaleLinear on both axes; d3-hexbin for density.

**Avoid.** 3D scatter.

**Neighbors.** Parallel coordinates: for item profiles across many measures · Heatmap: as a correlation matrix past 6 measures

**Corpus precedents.** pca biplot (20), parallel coordinates plot (2)

---

### Single stacked bar

**Id:** `stacked-single` · **Tier:** core · **Data:** 2D · **Display:** 1D · **Composition:** single
**Structure:** numbers by category or item · **Task:** part-to-whole · **Channels:** length, color hue

**Encodes.** Parts of one whole read best as segments of one bar, with shares labeled.

**Use when.** A single total split into at most 5 parts, where shares are the message.

**Visual grammar.** One horizontal bar, segments ordered largest first, categorical order, 2px gaps, direct percent labels.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Pie with more than 3 slices; Exploded 3D pie.

**Neighbors.** Bar chart of shares: for more than 5 parts · 100% stacked bars: for several wholes

**Corpus precedents.** pie chart (18), stacked bar chart (2)

---

### Small multiples

**Id:** `small-multiples` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** faceted
**Structure:** numbers by category or item · **Task:** compare · **Channels:** position, length, facet

**Encodes.** Measures in different units cannot share an axis; give each its own panel.

**Use when.** Several measures in different units for the same items, or the same chart repeated per group.

**Visual grammar.** One panel per measure, same category order across panels, independent value axes, shared title row.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Dual-axis chart.

**Neighbors.** Parallel coordinates: for hundreds of items · Table [records]: for exact values

**Corpus precedents.** chart taxonomy (81)

---

### Sorted bar chart

**Id:** `bar` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item, categories only · **Task:** compare, rank · **Channels:** position, length

**Encodes.** Length on a shared baseline is the most accurate magnitude encoding for categories.

**Use when.** One measure across up to about 20 categories, where the reader compares or ranks them.

**Visual grammar.** Category on the band axis, value on a zero-based axis. Sort by value unless categories have a natural order. Horizontal when labels are long or there are more than 8 bars. One hue.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Pie for comparison; Truncated axis; Rainbow bar colors.

**Neighbors.** Top-N bar + Other: past about 20 categories · Bar chart of shares: when values are shares of a whole · Column chart over time [time]: when categories are time periods

**Corpus precedents.** bar chart (71), statistical chart (152), stacked bar chart (2)

---

### Strip (dot) plot

**Id:** `strip` · **Tier:** core · **Data:** 1D · **Display:** 1D · **Composition:** single
**Structure:** numbers by category or item · **Task:** distribution · **Channels:** position

**Encodes.** With fewer than 30 values, show every value rather than binning.

**Use when.** Fewer than about 30 values on one measure, where every value should be visible.

**Visual grammar.** One dot per value on a single axis, jittered, median marked.

**Interactions.** Hover a bin or box for counts and quartiles; toggle raw points; adjust bin width.

**Build notes.** Data: a list of values (plus group). Vega-Lite bin transform, boxplot mark, or d3.bin; kernel density for ridgelines.

**Avoid.** Histogram with 3 bins.

**Neighbors.** Histogram: for 30 or more values · Box plot with points: for groups

**Corpus precedents.** chart (230)

---

### Top-N bar + Other

**Id:** `bar-topn` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** compare, rank · **Channels:** position, length

**Encodes.** Past about 20 bars, labels become unreadable; keep the top 15 and fold the rest.

**Use when.** One measure across many categories (20 to thousands) where only the leaders matter at a glance.

**Visual grammar.** Horizontal bars, sorted, top 15 plus an Other bar in gray. Offer search or a table for the tail.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** 80 vertical bars with rotated labels.

**Neighbors.** Sorted bar chart: for 20 or fewer categories · Table [records]: when the tail must be searchable

**Corpus precedents.** bar chart (71)

---

### Surface plot

**Id:** `surface` · **Tier:** specialist · **Data:** 3D · **Display:** 3D · **Composition:** single
**Structure:** 3D coordinates · **Task:** shape of a surface · **Channels:** position, depth, color value

**Encodes.** A height field drawn in perspective; useful only when the viewer can rotate it to see hidden parts.

**Use when.** A height field the viewer will explore by rotating, for teaching or inspection rather than precise reading.

**Visual grammar.** x and y on the floor, z up; shade by z on a sequential ramp; draw a contour projection on the floor; let the viewer rotate.

**Interactions.** Drag to rotate, scroll to zoom, reset view; hover a point for coordinates; offer a 2D projection toggle.

**Build notes.** Plotly scatter3d/surface or three.js; for terrain, deck.gl or MapLibre terrain. Always ship a 2D fallback image.

**Avoid.** Static 3D surface in print; Perspective that hides peaks.

**Neighbors.** Contour plot: for print or precise reading

**Corpus precedents.** scientific visualization (7), topographic map (52)

---
