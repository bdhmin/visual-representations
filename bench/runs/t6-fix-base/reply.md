I've rebuilt the dashboard as `out/index.html`. Every filter now works, and it's readable on a desktop and on a phone (I checked down to 360px wide). Your original `dashboard.html` is unchanged.

**Why half the filters did nothing**
- **Region buttons:** they called a function by the wrong name (`filterRegion` instead of `filterByRegion`), so every click failed silently.
- **Product-line dropdown:** a typo (`.vale` instead of `.value`) filtered out every row, so the numbers dropped to `$0k` / `NaN%`.
- **Best/Worst region and Best line:** these ignored the filters. "Worst" also meant lowest total sales, not furthest behind target.
- **YoY +4.2%:** this was hard-coded text. The file has no prior-year data, so nothing produced that number.

**What the new page shows**
- **Filters:** buttons for region and product line that show which one is selected. A period control lets you pick year to date or a single month, and choose the month.
- **Headline figures:** % of target, dollar gap, sales, target, units and average price per unit for the current selection.
- **"Where are we behind target?" grid:** every region × product line, colour-coded by how far above or below target it is, with % of target and the dollar gap in each cell. Tap a cell to focus the rest of the page on it.
- **Shortfall list:** everything under target, biggest dollar gap first.
- **Month by month chart:** sales against target for each month, plus the monthly gap. Hover or tap a month for its figures; a table version is underneath.
- **Shareable links:** the page address saves your filters, so you can bookmark or share a specific view.

**What this year's data shows:** overall sales are at 97.9% of target, $771k short. Central is behind on all four lines (89.7% overall, $607k short). West Kitchen is the weakest single combination (86.7%): its sales fell through the year while its target kept rising.

**Things I removed or flagged**
- **YoY:** removed, because there's no prior-year data to calculate it from.
- **Units on the chart:** they were plotted on a second scale with no axis labels. Units are now a headline figure instead.
- **SKU pie chart:** I replaced the 18-slice pie with a sorted bar list and added a visible warning. The shares add up to **124.6%**, which suggests a problem in the SKU export, and they aren't split by region, line or month, so the filters can't affect them. Someone should check that export.

**Assumptions**
- Anything under 100.0% counts as behind target. The colour bands are at 90%, 95%, 100% and 105%.
- The page opens on year to date through the latest month in the data.
- I switched to a light colour scheme for readability and used a red/blue scale that still works for most colour-blind readers.

**Monthly updates:** the data block is copied over exactly as it was (`const DATA = …` and `const SKUS = …, SHARE = …`), so you can paste in new data the same way. Regions, lines and months are read from the data itself, so new entries appear automatically.

**Testing:** I clicked through every region, line and period option, the grid cells, Reset, saved links and the chart tooltips (mouse and touch) in headless Chrome. The numbers matched a separate calculation I ran in Python, with no browser errors.
