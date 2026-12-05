# Text and clutter



**The rule.** Every word and control must earn its place in the frame. Give each text and control a priority, show only what the current detail level and selection need, and reveal the rest on demand inside the same frame.

## Priority tiers

| Tier | Name | What | Shown |
| --- | --- | --- | --- |
| P0 | Always | Identity of spine elements: names of the elements the reader follows. | Every detail level. |
| P1 | Standard | The values that answer the main question: dates, totals, key numbers. | Standard and Full. |
| P2 | Full | Secondary detail: notes, secondary values, descriptions. | Full, or when zoomed in. |
| P3 | On demand | Exact values, long text, metadata. | Hover, focus or selection only. |
| C0 | Selection controls | Actions for one element. | Only while it is selected. |
| C1 | View controls | Detail level, range, view-wide toggles. | One fixed control zone, compact. |

**Budget.** At default detail, aim for no more than one persistent label per 80 x 40 px of frame, no more lines than marks, no line through a mark, and no more than one persistent control zone. Hints count as text.

## Tactics

- **Label the marks, drop the legend.** Put names next to their marks; keep a legend only as a compact key for encodings that cannot be labeled.
- **Progressive disclosure.** Show P0 and P1 by default; P2 at higher detail; P3 on hover or select.
- **Resolve collisions in order.** Try another position, then a shorter form (abbreviation, first line), then a leader line, then hide the lower priority label.
- **Truncate with recovery.** Cut long text at a word boundary with an ellipsis; the full text is one hover or tap away.
- **Aggregate labels.** Replace many small labels with one group label (a cluster name, a range) at overview levels.
- **Controls follow selection.** No per-element buttons in the resting view; actions appear when an element is selected.
- **One control zone.** View-wide controls live together in one compact place, usually a corner of the frame.
- **Hints leave.** Show one hint at a time and remove it after the action is used once.
- **Quiet affordances.** Ghost targets are faint until hovered or focused; they never compete with data.
- **Short numbers.** Round to what matters (~5h, 2.4k); exact values go to hover.
- **Say it once.** Do not repeat a value in a label, a tooltip and a panel; pick the one place it lives at each level.
- **Same thing, same place.** Each kind of label sits in the same position relative to its mark everywhere.
- **Connections on demand.** When marks are already ordered by what links them, the position says enough. Draw no links at rest, or only a few that matter now, and reveal one element's links when it is selected.
- **Reduce before drawing.** Remove links implied by others, merge parallel links into one bundle, and show a count instead of many lines. If about 1.5 links per mark would remain, use a matrix, an indented outline or a table.
- **Route around marks.** A line never passes through or behind a mark it does not connect. Run lines in the gaps between rows and columns, turn with rounded corners, and order rows so linked marks sit close together.
- **Line budget.** Never show more lines than marks. Keep crossings under one for every two lines. If a state goes over, change what that state shows; do not make the lines thinner and hope.
- **Design the fullest state.** Clutter appears as content accumulates. Design and check the state with everything completed, selected, expanded or added, not only the opening view.
- **Progress gets quieter.** Finished work should recede, because the reader's attention belongs on what remains. Completed items lighten; they do not gain ink, color or lines.
- **Visual calm.** Use one strong accent, generous even spacing, one alignment grid and a small type scale. Whitespace separates better than boxes and lines, and every element that repeats must earn its ink.

## Resolving a crowded label, in order

1. Move it to another free position around its mark.
2. Use its short form (abbreviation, first line, rounded number).
3. Pull it out with a leader line.
4. Hide it if its tier is lower than the label it collides with; it stays available on hover and selection.
5. If many labels still collide, aggregate them into one group label at this detail level.
