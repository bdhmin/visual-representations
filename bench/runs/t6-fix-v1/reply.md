I've rebuilt the dashboard as a single page, `out/index.html`. It shows one heatmap of sales against target. Every control works at desktop and phone widths, and I checked the numbers against a separate calculation from the same data. Your original `dashboard.html` is unchanged.

**Why half the controls did nothing**
- **Region buttons:** they call `filterRegion()`, but the function is named `filterByRegion()`, so all five were dead.
- **Product-line dropdown:** it reads `e.target.vale` (a typo for `value`), so picking any line blanked the chart.
- **Best and worst region tiles:** they ignored the filters.
- **"YoY +4.2%":** typed into the page. The file has no prior-year sales.
- **The chart:** 20 colored sales lines and 20 dashed units lines on two unlabeled scales, with peaks drawn off the top of the canvas.
- **The SKU pie:** its 18 shares add up to 124.6%, and they aren't split by region or line.

**What the data shows:** across Jan–Dec, the company is 2.1% (−$771k) behind target. Central is behind in all four lines (−10.3% overall), and it gets worse from May onward. West·Kitchen is the worst single combination at −13.3%. Kitchen is the weakest line company-wide (−4.0%).

**The new page: a heatmap with one row per region × product line**
- **At a glance:** rows are the 20 region × line combinations, grouped under region totals, with a company total on top. Columns are Jan–Dec plus a year-to-date column. Color shows how far ahead of or behind target each cell is, with red for behind. A sentence above the grid names the regions, lines and rows furthest behind.
- **One step away:**
  - Actual, target, $ gap, units, average price and the 3-month trend: click a row or cell (on a phone, a panel slides up).
  - Exact monthly figures: hover a cell.
  - The percentage in every cell: the Values button.
  - Product-line totals: By line.
  - The four lines inside a region: open or close it with its arrow.
- **Why this form:** 20 rows over 12 months is too many for line charts, which is what made the old chart unreadable. A heatmap keeps every row visible and shows when each one went red.
- **Alternative:** a diverging bar chart of the 20 year-to-date figures, if the team only ever wants the year-to-date number.

| What you want to do | On the page | Shortcut |
| --- | --- | --- |
| Review a month (year-to-date runs Jan to that month) | Click a month heading, or ◀ ▶ | `[` `]` |
| See one row or cell in detail | Click it | Arrow keys, `Esc` to clear |
| Show only what's behind | Behind only | `b` |
| Worst at the top | Worst first | `s` |
| One region or one line | The two dropdowns | — |
| Rows by region or by line | By region / By line | `g` |
| Open or close groups | Arrow next to a group, or Collapse all | `Enter`, `e` |
| Numbers in every cell | Values | `v` |
| Start over | Reset | `r` |

The `?` button lists all the shortcuts. A collapsed table under the grid holds every number.

**Testing:** at 1280×800 and 390×844, the automated check passed every control (27 tested at each width), all 15 keyboard shortcuts and the hover tooltip, with 0 failures. It found no overlapping labels in the 5 page states measured. Every field in the data can be reached from the page.
- **Correctness:** I checked by hand that filtering, Behind only, sorting, the month controls and the West·Kitchen figures match the Python calculation.
- **Screenshots:** I looked through them, including dark mode. That review caught a cut-off label the automated check missed, which I fixed.
- **Not tested:** a real phone (I used a simulated phone screen). I also didn't click all 300 grid cells: the check samples a few of each kind.

**Assumptions to check**
- "Behind" means 2% or more under target; within ±2% counts as on target. This is one setting (`BEHIND`) if your team uses a different cutoff.
- The page opens on December, the latest month in the file.
- Region rows show the whole region's total even when the line dropdown is filtered.
- To update it each month, replace the `DATA` list in the page. It uses the same format as the old dashboard.
- I left out the SKU pie and the YoY figure; a note on the page says why. Both can come back once there's proper data for them.
