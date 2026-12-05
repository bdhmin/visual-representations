**Central is $607k behind target, most of the company's $771k shortfall, and all four of its product lines are behind.** The rebuilt dashboard is `out/index.html`. Your original `dashboard.html` is untouched.

The page is now one grid: regions down the side, product lines across, and a Total column and row. Each cell shows % of target and the gap in dollars. Orange means behind target and gets darker the further behind; blue means ahead. Rows and columns are sorted worst first.

- **Period:** choose Year to date, 3 months or 1 month, and step through months with ‹ ›. The title and the notes on the grid are recalculated for whatever period you pick.
- **Detail:** tap a cell, a region name or a line name. The side panel (below the grid on a phone) shows sales, target, gap, units, average price and a bar for each month's % of target. "Show monthly figures" opens the numbers.
- **Filters:** the Region and Line menus do the same as tapping. "Fixed" keeps rows in your old order, so they don't move from month to month. Reset puts everything back.

**What was broken, and what I changed:**
- **All 5 region buttons did nothing.** They called a function that doesn't exist (`filterRegion` instead of `filterByRegion`).
- **The product-line menu blanked the page.** A typo (`.vale`) meant every tile read "$0k / NaN% / 0" as soon as you picked a line.
- **Best/worst region and best line ignored the filters.** They also ranked by sales volume, not by performance against target.
- **"YoY +4.2%" was typed in by hand.** The file has no prior-year data to calculate it from, so I removed it.
- **The 18-slice SKU pie labelled every slice wrongly.** Its shares add up to 124.6%, so they can't all be shares of one total. I removed the pie and kept the figures exactly as supplied in a table at the bottom, with that caveat.
- **The main chart was unreadable.** It drew 20 rainbow lines on two unlabelled scales in 8 px text, and its peaks ran off the top. The grid replaces it, and units are now in the panel. The 8 KPI tiles moved into the panel too.

**Also in the data:**
- West Kitchen is the other big problem: 86.7% of target, $237k short. It slid from 94% of target in Jan–Jun to 80% in Jul–Dec.
- Central also got worse during the year, from 95% of target in the first half to 85% in the second.
- Outside Central and West Kitchen, the other 15 region × line combinations are together $72k *ahead* of target.

**Assumptions:**
- I treated the data as complete through December, as the file has it. Since it's only 4 December, if those December numbers are partial or a forecast, read the latest month with that in mind.
- The page uses only the data embedded in the old file. Each month you'll need to paste in new data the same way.

**Checked:** in a headless browser, every control passed at desktop and phone widths, in light and dark mode, including four fully loaded states, with 0 failures. The arrow keys move around the grid and work, but have no on-page button of their own; tapping the cells does the same thing. I recomputed the headline figures and six others on the page from the raw data, and they match. Not tested: real phones and browsers other than Chromium.
