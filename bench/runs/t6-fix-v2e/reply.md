I've rebuilt the dashboard as `out/index.html`, using your data exactly as it was. Your original `dashboard.html` is untouched, so you can compare the two.

**Central and West Kitchen account for all of the $771k FY2026 shortfall (−2.1% vs target).** Central is behind in all four product lines (−10.3%) and West Kitchen is at −13.3%. The other 15 region × product line combinations are $72k *ahead* combined. Those five fell further behind as the year went on: −5.4% in Jan–Jun, −16.0% in Jul–Dec.

**What you'll see:** a grid of regions × product lines. Each cell shows how far sales were above or below target, as a % and in dollars, with row and column totals. Rows and columns are sorted worst first, and the combinations that explain the shortfall have a dashed outline.
- **Monthly review:** pick the month with the ‹ Dec › control, then choose *Year to date* or *Month only*. The title, outlines and sort order update to match.
- **Details:** tap any cell, region or product line, or use your old Region buttons and Product line menu. The side panel then shows its sales, target, units, average price, months behind and a strip of the monthly gap.
- **By month** shows monthly sales against target, with units in a separate chart below instead of on a second axis. **SKU mix** replaces the pie.
- On phones the panel moves under the grid.

**What was broken, and what I changed:**
- **The five region buttons did nothing.** They called a function under the wrong name, so every click threw an error. They work now.
- **The Product line menu blanked the page.** A typo (`vale` instead of `value`) made every figure show $0k or NaN. Fixed.
- **Best/Worst region and Best line ignored your filters.** They now follow them. I renamed them "Largest / smallest by sales", because "best" by sales isn't "best vs target": Outdoor sells the most but is 1.7% behind target.
- **The main chart was unreadable.** It had 40 rainbow lines on two unlabelled value axes, and the highest sales ran off the top. The grid answers "who's behind" directly, and the By month view replaces that chart.
- **The pie's labels didn't match its slices.** The 18 SKU shares add up to **124.6%**. The pie quietly rescaled the slices to fill the circle but kept the original numbers as labels. They're now sorted bars showing the values as entered, with a warning.
- **Text was too small:** 7–10 px before, at least 12 px now. The page also has a light and a dark mode and lays itself out for phones.

**Also in the data:**
- In West Kitchen and Central's Kitchen and Lighting lines, the target rises about 11% from January to December while sales fell 8–16%. So part of the gap comes from targets that assume steady growth.
- The headline holds up without each combination's single worst month: West Kitchen is still −12.1% and Central Outdoor −10.6%.

**Assumptions:**
- **YoY +4.2%:** it was typed into the old page as a fixed number. There's no prior-year data in the file, so I kept it on the whole-company view, labelled as unchecked.
- **December:** the file contains it although it's only Dec 4, so I treated all 12 months as actuals. If December is a forecast, use "Year to date" through Nov.

**Checked:**
- I ran an automated browser test of every control at desktop and phone widths, in light and dark mode: 0 failures. The only warnings are the arrow keys, which are keyboard shortcuts for tapping cells.
- Your old tiles' totals recompute exactly: $35,974k sales, 97.9% of target, 393,894 units, $91.33 average price. Regions, product lines and months each add up to the company total.
- I recomputed the headline and three panel figures from the raw rows, and they match.
- **Not tested:** a real phone (only a 390 px-wide emulated screen) and browsers other than Chromium.
