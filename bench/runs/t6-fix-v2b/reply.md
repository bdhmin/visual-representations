I've rebuilt the dashboard as `out/index.html`, and every filter now works. The data is copied unchanged from the original, and `dashboard.html` itself is untouched.

**Central region and West Kitchen account for all of the $771k shortfall against target.** Together they are $843k behind. The other 15 region–line pairs are $72k ahead combined.

**What you'll see:** a grid with one row per region and product line, sorted by full-year gap. Each cell is one month's sales against target, coloured from orange (behind) to blue (ahead). A total for each row sits at the end, and a dashed line separates the rows that are more than 5% behind.
- The title rewrites itself for whatever you filter to, for example "West is $271k (3.4%) behind target; Kitchen alone is $237k behind."
- The region buttons and product-line dropdown work. You can also show rows by region or by line, or sort by the worst latest month for your monthly check.
- "% in cells" prints the monthly numbers in the cells.
- Click any row for a side panel with sales against target, units, average price and the month-by-month figures. With rows by region or line, clicking a row also opens its parts.

**What was broken in the old page:**
- **Region buttons:** five of the six called a function that doesn't exist, so clicking them did nothing.
- **Product-line dropdown:** a one-letter typo (`vale` for `value`) made every choice blank the dashboard.
- **Main chart:** it never drew the target at all. It had 40 rainbow lines with units on a second, unlabelled scale. South Outdoor's best months (May–Sep) ran off the top of the chart. Text was 7–10 px.
- **Best/Worst region and Best line tiles:** they ignored the filters.
- **"YoY +4.2%" tile:** the number was typed in by hand, and the file has no prior-year data to check it against. I removed the tile.
- **SKU pie:** its 18 shares add up to 124.6%, so the slices didn't match their labels, and it ignored the filters. I took it off the page, but the figures are in a table at the bottom.

**Also in the data:**
- **Central:** behind in all four lines, $607k behind in total (−10.3%). That's 79% of the shortfall.
- **West Kitchen:** sales fell from $136k in January to $119k in December while its target rose from $141k to $156k.
- **Kitchen** looks like the weakest line (−4.0%), but outside West and Central it's $27k ahead.
- **The gaps opened over the year:** the company went from −0.5% against target in Jan–Apr to −3.7% in Sep–Dec. Everyone else stayed at +0.2%.

**Assumptions:**
- December is treated as a closed month. If it's a forecast or month-to-date, the page notes that its column should be read with care.
- Units and average price swing a lot from month to month, so they appear in the detail panel only. They can't cleanly tell you whether a gap comes from volume or price.

**Checked:** an automated browser test clicked every control at desktop and phone widths, in light and dark mode, with 0 failures.
- **Recomputed in Python:** the headline and seven other figures on the page all match the original data.
- **Totals add up:** all 240 monthly rows are present, and the region, line and pair gaps each sum to −$771k.
- **Not covered:** I tested in headless Chromium only, not in Safari or on a real phone.
