# Records

Exact values to read, look up or act on. Corpus genre: notation, instrument-readout, tables (2,164 exemplars).

3 forms.

## Contents

- **Core:** KPI row, Stat tile, Table

| Form | Data | Display | Composition | Channels |
| --- | --- | --- | --- | --- |
| KPI row | 0D | 1D | single | text |
| Stat tile | 0D | 1D | single | text |
| Table | nD | 2D | single | text, position |

---

### KPI row

**Id:** `kpi` · **Tier:** core · **Data:** 0D · **Display:** 1D · **Composition:** single
**Structure:** single values · **Task:** headline, monitor · **Channels:** text

**Encodes.** A few headline numbers read fastest as a row of equal tiles.

**Use when.** A page leads with three to six headline numbers in different units that readers scan before the detail.

**Visual grammar.** One tile per measure, same edges and baselines; deltas in success/critical ink with an arrow.

**Interactions.** Sort, filter and search; highlight rows that cross a threshold.

**Build notes.** Render as semantic HTML with right-aligned tabular figures; add in-cell bars with CSS widths.

**Avoid.** Grouped bar of unrelated units.

**Neighbors.** Stat tile: for a single value · Table: past about 6 values

**Corpus precedents.** scoreboard (38)

---

### Stat tile

**Id:** `stat` · **Tier:** core · **Data:** 0D · **Display:** 1D · **Composition:** single
**Structure:** single values · **Task:** headline · **Channels:** text

**Encodes.** One value is the message; a chart would add nothing but chrome.

**Use when.** The message is one current value, perhaps with its change.

**Visual grammar.** Value large in the system sans, label above, delta and a sparkline below if history exists.

**Interactions.** Sort, filter and search; highlight rows that cross a threshold.

**Build notes.** Render as semantic HTML with right-aligned tabular figures; add in-cell bars with CSS widths.

**Avoid.** A one-bar bar chart; A gauge with no target.

**Neighbors.** KPI row: for several headline values · Line chart [time]: when the history matters more than the current value

**Corpus precedents.** scoreboard (38), departure board (19)

---

### Table

**Id:** `table` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** single
**Structure:** numbers by category or item · **Task:** lookup · **Channels:** text, position

**Encodes.** When readers need exact values, a table beats any chart.

**Use when.** Readers need exact values, look up specific rows, or compare many attributes per item that no single chart can carry.

**Visual grammar.** Right-align numbers in tabular figures; add in-cell bars or sparklines for one column worth scanning.

**Interactions.** Sort, filter and search; highlight rows that cross a threshold.

**Build notes.** Render as semantic HTML with right-aligned tabular figures; add in-cell bars with CSS widths.

**Avoid.** A chart where every point is labeled.

**Neighbors.** Sorted bar chart [quantities]: when comparison matters more than exact values · Heatmap [quantities]: when patterns across a grid matter

**Corpus precedents.** timetable (29), life table (11), fmea table (20), canon table (6)

---
