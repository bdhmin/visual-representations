# Composition



**The rule.** Answer with one cohesive visualization. Find the spine (the one variable or structure the reader moves along), give it the frame, and fold every other variable onto that frame as a channel, a layer or an annotation. Prefer the highest rung that carries all the variables; split into panels only when the questions are genuinely independent.

## The ladder

Prefer the highest rung that carries every variable the reader needs.

| Rung | Holds the variables by | Forms |
| --- | --- | --- |
| **1. Fused** | One mark system carries several variables and structures at once: position, width, color and labels on the same marks. | Alluvial (parallel sets), Bubble chart, Bump chart, Calendar heatmap, Chord diagram, Diverging stacked bar, Dumbbell chart, Flow map, Gantt chart, Itinerary route map, Minard-style flow map*, Sankey diagram, Slope chart, Space-time path, Stacked area chart, Strip map, Swimlane / activity diagram, Treemap, UpSet plot |
| **2. Layered** | One frame and one coordinate system, with several mark layers that share it (a line plus its limits, a map plus symbols, a chart plus annotations). | Annotated trend, Box plot with points, Bullet chart, Burndown chart*, Contour plot, Control chart*, Dot map, Emphasis line chart, Exploded view, Globe (orthographic projection)*, Hexbin density map, Isometric drawing, Kaplan–Meier curve*, Multi-line chart, Proportional symbol map, Scatterplot, Shaded relief map, Slice viewer*, Timeline |
| **3. Single** | One frame, one mark type, the variables the form needs. | 100% stacked bars, 3D scatterplot*, Adjacency matrix, Bar chart of shares, Block / architecture diagram, Choropleth map, Column chart over time, Diverging bar chart, Entity-relationship diagram, Family tree / cladogram, Flowchart, Grouped bar chart, Heatmap, Hexbin density plot, Histogram, Ishikawa (fishbone) diagram, KPI row, Line chart, Mind map, Node-link diagram, Org chart, Parallel coordinates, Sequence diagram, Series × time heatmap, Single stacked bar, Sorted bar chart, Stat tile, State diagram, Strip (dot) plot, Surface plot*, Table, Tile grid map, Top-N bar + Other, Tree diagram, Venn diagram |
| **4. Faceted** | The same form repeated per group with shared scales; still one design, read as a set. | Faceted scatterplot, Ridgeline plot, Scatterplot matrix, Small multiples |
| **5. Linked views (dashboard)** | Different forms in separate panels connected by selection. Each panel answers its own question; the reader assembles the story. | none in this catalog: use only when the questions are independent |

## Finding the spine

The spine is the variable or structure the reader moves along. It gets the frame; everything else is folded onto it.

| Spine | When | Fold the rest as |
| --- | --- | --- |
| **Route or place** | The story moves through space. | Time as labels or beads along the route; quantity as line width; category as line style. |
| **Time** | The story unfolds over time. | Events as annotations on the line; categories as lanes or color; places as labels. |
| **Sequence of steps** | Order matters more than clock time. | Durations as segment length; volumes as width; owners as color. |
| **Hierarchy** | Everything belongs somewhere in a tree. | Size as area; change as color; detail on demand. |
| **Items to compare** | The reader ranks or compares a set of things. | Extra measures as dots, ticks or bands on the same row; groups as sections. |

## Tests before splitting into panels

- Can the reader answer the main question without moving their eyes between panels?
- Does every variable have a home in the one frame (a channel, a layer, or an annotation)?
- Is there one reading order, starting from the spine?
- If you split it into panels, would any panel answer a question the others cannot? If not, keep it whole.

## Folding moves

- **Label instead of legend.** Put the value, date or name on the mark; a legend is a second place to look.
- **Annotate instead of adding a chart.** An event, a target or a threshold is a rule or a callout on the spine, not its own panel.
- **Beads, ticks and stubs.** Count-like variables become repeated small marks on the spine.
- **Width and style on the connection.** Volume becomes line width; mode or status becomes dash pattern or hue.
- **Lanes.** A category becomes a lane on the same time axis, not a separate chart.
- **Detail on demand.** What the reader needs only sometimes goes into hover or click, inside the same frame.

## When linked views are right

Use separate panels only when the reader has several independent questions that share no spine (an operations dashboard watching unrelated systems), or is exploring with no story yet. Even then, lead with one integrated view and add panels for the questions it cannot hold.
