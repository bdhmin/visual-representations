# Time

Values or events indexed by time. Corpus genre: data-graphic (timeline, calendar, timekeeping) (1,393 exemplars).

16 forms.

## Contents

- **Core:** Annotated trend, Bump chart, Calendar heatmap, Column chart over time, Emphasis line chart, Gantt chart, Line chart, Multi-line chart, Series × time heatmap, Slope chart, Space-time path, Stacked area chart, Timeline
- **Specialist:** Burndown chart, Control chart, Kaplan–Meier curve

| Form | Data | Display | Composition | Channels |
| --- | --- | --- | --- | --- |
| Annotated trend | 3D, nD | 2D | layered | position, connection, text |
| Bump chart | 3D | 2D | fused | position, connection, order |
| Calendar heatmap | 2D | 2D | fused | position, color value |
| Column chart over time | 2D | 2D | single | position, length |
| Emphasis line chart | 3D | 2D | layered | position, connection, color hue |
| Gantt chart | 3D | 2D | fused | position, length |
| Line chart | 2D | 2D | single | position, connection |
| Multi-line chart | 3D | 2D | layered | position, connection, color hue |
| Series × time heatmap | 3D | 2D | single | position, color value |
| Slope chart | 3D | 2D | fused | position, connection |
| Space-time path | nD | 2D | fused | position, connection, color hue |
| Stacked area chart | 3D | 2D | fused | position, area, color hue |
| Timeline | 1D | 1D | layered | position, text |
| Burndown chart | 2D | 2D | layered | position, connection |
| Control chart | 2D | 2D | layered | position, connection |
| Kaplan–Meier curve | 3D | 2D | layered | position, connection, color hue |

---

### Annotated trend

**Id:** `annotated-trend` · **Tier:** core · **Data:** 3D, nD · **Display:** 2D · **Composition:** layered
**Structure:** numbers over time, dated events · **Task:** trend, explain · **Channels:** position, connection, text

**Encodes.** A measure over time with the events that explain it written onto the line, so cause and effect sit in one frame.

**Use when.** A trend has known turning points that the reader should connect to it.

**Visual grammar.** Line as the spine; events as short leaders to the line with a one-line label; shade intervals (campaigns, recessions) behind the line.

**Interactions.** Hover an event to highlight its effect window; toggle annotation layers.

**Build notes.** Data: series [{time, value}] plus events [{time, label}]. Vega-Lite layer of line + rule + text, or d3 with d3-annotation.

**Avoid.** More than about 8 annotations; Annotations that restate the value instead of the cause.

**Neighbors.** Line chart: without events · Timeline: events without a measure

**Corpus precedents.** line chart (24), timeline (159), keeling curve (4)

---

### Bump chart

**Id:** `bump` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** numbers over time · **Task:** rank, change · **Channels:** position, connection, order

**Encodes.** Rank changes are clearer than value changes when position matters.

**Use when.** Ranks of items over several periods, where position matters more than value.

**Visual grammar.** Rank on y (1 at top), one line per item, highlight a few.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Raw-value lines when only rank matters.

**Neighbors.** Slope chart: for two periods · Multi-line chart: when values matter more than ranks

**Corpus precedents.** chart (230)

---

### Calendar heatmap

**Id:** `calendar-heatmap` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** fused
**Structure:** numbers over time · **Task:** cycle · **Channels:** position, color value

**Encodes.** Daily or hourly values laid out by week and weekday reveal cycles.

**Use when.** Daily or hourly values where weekly or seasonal cycles are the question.

**Visual grammar.** Week columns × weekday rows (or hour × weekday), sequential ramp.

**Interactions.** Hover a cell for row, column and value; sort rows and columns by total or cluster.

**Build notes.** Data: {row, column, value}. Vega-Lite rect mark with a sequential scheme, or d3 rects on two band scales.

**Avoid.** Line chart of 365 noisy points.

**Neighbors.** Line chart: when the overall trend matters · Series × time heatmap: for several series

**Corpus precedents.** calendar (64), calendars (21), planting calendar (10), analemma (32)

---

### Column chart over time

**Id:** `column-time` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** single
**Structure:** numbers over time · **Task:** trend, compare · **Channels:** position, length

**Encodes.** With 12 or fewer discrete periods, columns compare each period's total.

**Use when.** One measure over 12 or fewer discrete periods.

**Visual grammar.** Periods in order on x (never sorted by value), zero-based y, one hue.

**Interactions.** Hover for exact values; sort by value or name; click a bar to filter linked views.

**Build notes.** Data: {category, value}. Vega-Lite bar mark, or d3.scaleBand + d3.scaleLinear with a zero baseline.

**Avoid.** Sorting periods by value.

**Neighbors.** Line chart: for many time points

**Corpus precedents.** bar chart (71)

---

### Emphasis line chart

**Id:** `emphasis-line` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** layered
**Structure:** numbers over time · **Task:** trend · **Channels:** position, connection, color hue

**Encodes.** With 5–8 series, highlight the one that matters and gray the rest.

**Use when.** Five to eight series where one is the subject and the rest are context.

**Visual grammar.** One series in the accent hue, others in de-emphasis gray; let the reader switch the highlight.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** 8 colored lines.

**Neighbors.** Multi-line chart: for 4 series or fewer · Series × time heatmap: for more than 8 series

**Corpus precedents.** line chart (24)

---

### Gantt chart

**Id:** `gantt` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** intervals · **Task:** sequence, compare · **Channels:** position, length

**Encodes.** Items with start and end dates read as bars along a time axis.

**Use when.** Tasks or periods with start and end dates, especially with owners or dependencies.

**Visual grammar.** One row per task, bar from start to end, group by phase or owner, today line, dependency arrows if any.

**Interactions.** Hover a bar for dates; drag to reschedule in planning tools; show the today line and highlight the critical path.

**Build notes.** Data: {task, start, end, owner?, depends_on?}. Vega-Lite bar with x and x2 temporal, or Mermaid gantt for quick plans.

**Avoid.** Table of dates alone for planning.

**Neighbors.** Timeline: for events without duration · Calendar heatmap: for daily load

**Corpus precedents.** gantt chart (44), timetable (29), line of balance (2)

---

### Line chart

**Id:** `line` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** single
**Structure:** numbers over time · **Task:** trend · **Channels:** position, connection

**Encodes.** Continuous change over time reads as slope.

**Use when.** One measure over continuous time with more than about 12 points.

**Visual grammar.** Time on x at even spacing, 2px line, area fill only for a single volume series, endpoint labeled.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Smoothing that invents values; Markers on every point.

**Neighbors.** Column chart over time: for 12 or fewer periods · Multi-line chart: for 2 to 4 series · Control chart: when stability is the question

**Corpus precedents.** line chart (24), line graph (25), light curve (24), time series chart (3), keeling curve (4)

---

### Multi-line chart

**Id:** `multi-line` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** layered
**Structure:** numbers over time · **Task:** trend, compare · **Channels:** position, connection, color hue

**Encodes.** Up to 4 series share one axis comfortably when each is direct-labeled.

**Use when.** Two to four series over the same time axis.

**Visual grammar.** Fixed categorical order, labels at line ends plus a legend, crosshair tooltip.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Dual y-axes.

**Neighbors.** Emphasis line chart: for 5 to 8 series · Stacked area chart: when series add up to a total · Small multiples [quantities]: when series overlap badly

**Corpus precedents.** line chart (24), light curve (24)

---

### Series × time heatmap

**Id:** `time-heatmap` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** single
**Structure:** numbers over time · **Task:** trend, cycle · **Channels:** position, color value

**Encodes.** Past 8 series, lines become spaghetti; a grid of series by period keeps every series visible.

**Use when.** More than eight series over time, where every series must stay visible.

**Visual grammar.** Rows = series sorted by total or peak time, columns = periods, sequential color.

**Interactions.** Hover a cell for row, column and value; sort rows and columns by total or cluster.

**Build notes.** Data: {row, column, value}. Vega-Lite rect mark with a sequential scheme, or d3 rects on two band scales.

**Avoid.** Spaghetti chart.

**Neighbors.** Emphasis line chart: for 8 series or fewer · Calendar heatmap: for one daily series

**Corpus precedents.** calendar (64)

---

### Slope chart

**Id:** `slope` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** numbers over time, numbers by category or item · **Task:** change, rank · **Channels:** position, connection

**Encodes.** Two dates per item: line direction shows who rose and fell.

**Use when.** Each item's value at two dates, where direction and crossings matter.

**Visual grammar.** Two vertical axes (same scale), one line per item, labels at both ends, emphasize the movers.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Grouped bars.

**Neighbors.** Dumbbell chart [quantities]: when the two values are not times · Bump chart: for more than two periods

**Corpus precedents.** chart (230)

---

### Space-time path

**Id:** `space-time-path` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** fused
**Structure:** places, intervals, numbers over time · **Task:** sequence, compare, flow · **Channels:** position, connection, color hue

**Encodes.** Distance along the route on one axis, time on the other: stays are vertical runs, travel is a slope whose steepness is speed.

**Use when.** When timing is the point: movements along a route over time, coordinating several travelers, or comparing schedules.

**Visual grammar.** x = place in route order (spaced by distance), y = time running down; one line per traveler or vehicle; stations as labeled vertical gridlines.

**Interactions.** Hover a segment for times and speed; drag a stay's end to change it; toggle travelers.

**Build notes.** Data: [{traveler, place, arrive, depart}]. Linear scale for cumulative distance, time scale for y; draw with d3.line.

**Avoid.** Places spaced evenly when distances differ a lot; More than about 6 travelers without highlighting.

**Neighbors.** Itinerary route map [space]: keeps true geography · Gantt chart: for tasks without movement

**Corpus precedents.** spacetime diagram (32), timetable (29), lexis diagram (1)

---

### Stacked area chart

**Id:** `stacked-area` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** fused
**Structure:** numbers over time · **Task:** composition, trend · **Channels:** position, area, color hue

**Encodes.** Shows how a total and its mix change over time.

**Use when.** A total over time and how its parts contribute, with at most 5 parts.

**Visual grammar.** Max 5 layers (rest to Other), most stable layer on the baseline, 100% variant when only mix matters.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Streamgraph for precise reading.

**Neighbors.** Multi-line chart: when each series' own trend matters · 100% stacked bars [quantities]: for a few periods

**Corpus precedents.** area chart (2), sankey diagram (41)

---

### Timeline

**Id:** `timeline` · **Tier:** core · **Data:** 1D · **Display:** 1D · **Composition:** layered
**Structure:** dated events · **Task:** sequence · **Channels:** position, text

**Encodes.** Events without measures are positioned in time and labeled.

**Use when.** Dated events without measures, where order and spacing in time are the story.

**Visual grammar.** Linear time axis; events as marks with labels staggered to avoid collisions; lanes for categories.

**Interactions.** Hover an event for details; zoom the time range; filter by lane.

**Build notes.** Data: {date, label, lane?}. Vega-Lite tick or point mark on a temporal axis; stagger labels to avoid collisions.

**Avoid.** Equal spacing for unequal intervals.

**Neighbors.** Gantt chart: for events with duration

**Corpus precedents.** timeline (159), spacetime diagram (32)

---

### Burndown chart

**Id:** `burndown` · **Tier:** specialist · **Data:** 2D · **Display:** 2D · **Composition:** layered
**Structure:** numbers over time · **Task:** trend, monitor · **Channels:** position, connection

**Encodes.** Work remaining against the ideal pace shows if a team will finish on time.

**Use when.** Work remaining in a sprint or project against an ideal pace.

**Visual grammar.** Remaining work on y, ideal straight line dashed, actual line solid.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Velocity bars alone.

**Neighbors.** Line chart: without the ideal pace · Gantt chart: for task-level planning

**Corpus precedents.** burndown chart (15), line of balance (2)

---

### Control chart

**Id:** `control-chart` · **Tier:** specialist · **Data:** 2D · **Display:** 2D · **Composition:** layered
**Structure:** numbers over time · **Task:** monitor, trend · **Channels:** position, connection

**Encodes.** Separates normal variation from special-cause signals.

**Use when.** A process measure over time where the question is whether variation is normal or special-cause.

**Visual grammar.** Measure over time with mean and ±3σ limits; flag points outside limits.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Plain line with no limits.

**Neighbors.** Line chart: without control limits

**Corpus precedents.** control chart (9)

---

### Kaplan–Meier curve

**Id:** `kaplan-meier` · **Tier:** specialist · **Data:** 3D · **Display:** 2D · **Composition:** layered
**Structure:** numbers over time · **Task:** trend, compare · **Channels:** position, connection, color hue

**Encodes.** Time-to-event with censoring needs a step survival curve, not a mean.

**Use when.** Time-to-event data with censoring.

**Visual grammar.** Step function of survival probability, censor ticks, confidence band, number-at-risk table below.

**Interactions.** Crosshair with a tooltip at the nearest point; click a legend item to isolate a series; brush to zoom the time range.

**Build notes.** Data: {time, series, value}. Vega-Lite line mark with temporal x, or d3.line over a d3.scaleTime.

**Avoid.** Bar chart of mean survival time.

**Neighbors.** Line chart: for data without censoring

**Corpus precedents.** kaplan-meier survival curve (9), life table (11)

---
