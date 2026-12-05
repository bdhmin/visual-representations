# Dimensionality



Every form is classified twice: by the **data dimensionality** it carries and by the **display dimensionality** it draws with. The gap between the two is filled by non-positional channels.

**The rule.** Count the variables the view must place (keys + measures; lat/lon or a region counts as 2). That is the data dimensionality. Put at most two of them on position in a plane; carry the rest with length, color, size, order, or small multiples. Use a third position axis (a 3D display) only when the data is physically three-dimensional and the viewer can rotate it.

## Data dimensionality

| Class | Meaning | Example | Default display |
| --- | --- | --- | --- |
| **0D** Zero-dimensional | A single value or a few unrelated headline values. Nothing varies along an axis. | A single value | none (a stat tile) |
| **1D** One-dimensional | One variable: a list of values, dates or labels. | A list of values, dates or labels | 1D strip or a 2D histogram of counts |
| **2D** Two-dimensional | Two variables: a measure across one key, or two measures together. | A measure across one key, or two measures | 2D plane: position + length or two positions |
| **3D** Three-dimensional | Three variables: a measure across two keys, three measures, or a measure at 2D places. | A measure across two keys, three measures, or a measure at places | 2D plane + color, size or series; 3D only for physical space |
| **nD** Multidimensional | Four or more variables in one view. | Several measures per item | Small multiples, scatterplot matrix, parallel coordinates or a table |
| **relational** Relational | Links, nesting or membership. The structure is topology, not metric axes; layout positions are chosen, not measured. | Items connected, nested or grouped | 2D layout of nodes, links or regions |

## Display dimensionality

| Display | What it is | When |
| --- | --- | --- |
| **1D** | Marks along a single axis or bar. | One variable, or a part-to-whole of one total, or events in sequence. Fits inline and in small space. |
| **2D** | Marks positioned on a plane: two positional axes, a grid, or a 2D layout. | The default for nearly everything. Position on a common scale is the most accurate channel. |
| **3D** | A third positional axis drawn in perspective or projection, usually rotatable. | Physical 3D data (terrain, molecules, anatomy, buildings, point clouds, volumes) or surfaces explored interactively. Never for 2D data dressed up as 3D. |

## Forms by data and display dimensionality

An asterisk marks a specialist form. Read across a row to see how the same data can be drawn with fewer or more spatial axes.

| Data ↓ / Display → | 1D | 2D | 3D |
| --- | --- | --- | --- |
| **0D** | Bullet chart, KPI row, Stat tile | · | · |
| **1D** | Strip (dot) plot, Timeline | Histogram | · |
| **2D** | Bullet chart, Single stacked bar | Bar chart of shares, Box plot with points, Calendar heatmap, Column chart over time, Diverging bar chart, Dot map, Hexbin density map, Hexbin density plot, Line chart, Ridgeline plot, Scatterplot, Sorted bar chart, Top-N bar + Other, Burndown chart*, Control chart* | · |
| **3D** | · | 100% stacked bars, Adjacency matrix, Annotated trend, Bubble chart, Bump chart, Chord diagram, Choropleth map, Contour plot, Diverging stacked bar, Dot map, Dumbbell chart, Emphasis line chart, Faceted scatterplot, Gantt chart, Grouped bar chart, Heatmap, Multi-line chart, Proportional symbol map, Sankey diagram, Scatterplot, Series × time heatmap, Shaded relief map, Slope chart, Stacked area chart, Tile grid map, Kaplan–Meier curve* | Isometric drawing, 3D scatterplot*, Globe (orthographic projection)*, Surface plot* |
| **nD** | Strip map | Alluvial (parallel sets), Annotated trend, Flow map, Itinerary route map, Parallel coordinates, Scatterplot matrix, Small multiples, Space-time path, Table, Minard-style flow map* | Slice viewer* |
| **relational** | · | Adjacency matrix, Block / architecture diagram, Entity-relationship diagram, Family tree / cladogram, Flowchart, Ishikawa (fishbone) diagram, Mind map, Node-link diagram, Org chart, Sequence diagram, State diagram, Swimlane / activity diagram, Tree diagram, Treemap, UpSet plot, Venn diagram | Exploded view |

## How the extra dimensions are carried

When data has more variables than the display has axes, the remainder goes to these channels, in roughly decreasing accuracy:

1. **Length** on a common baseline (bars, stacked segments)
2. **Order** (sorting, rank)
3. **Color value** on a one-hue sequential ramp (heatmaps, contours, choropleths)
4. **Area** (bubbles, treemaps, symbol maps): scale area, never radius
5. **Color hue** for identity, capped at 3 to 4 series
6. **Facet**: one panel per level of a key (small multiples), unlimited and exact
7. **Connection** and **enclosure** for relational data
8. **Depth** (a third position axis): only for physical 3D, always rotatable, always with a 2D fallback

## Common mistakes

- **2D data drawn in 3D.** 3D bars, 3D pies and extruded lines add depth that encodes nothing and hides values. Use the 2D form.
- **3D data forced into one 2D chart with too many colors.** Facet instead, or move the third variable to a heatmap's color.
- **A static 3D surface or scatter in print.** Occlusion and perspective make values unreadable. Use a contour plot or three 2D projections.
- **Counting lat/lon as one variable.** Places are two dimensions of position; a value on a map is already 3D data.
- **Relational data treated as metric.** Node positions in a network layout are chosen by the algorithm, not measured; do not read distance as meaning unless the layout encodes it.
