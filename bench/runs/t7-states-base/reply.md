I've built the graphic at `out/index.html`. It's one self-contained file with no outside libraries, so it will open offline and can be dropped into an embed.

**What it is:** one row per state (plus D.C.), each with a dot for 2019 and a dot for 2024. The 2024 dot is orange if unemployment rose and blue if it fell. The default sort runs from the biggest increase to the biggest drop, split into "Rate rose · 31", "No change · 2" and "Rate fell · 18". The title follows from the data: "Unemployment rose in 30 states and D.C. between 2019 and 2024."

**Finding your state:**
- **"Find your state" menu:** on a phone this opens the native picker. Choosing a state scrolls to it, highlights it and opens a plain-English summary, for example: *"In Ohio, the unemployment rate fell from 2.8% in 2019 to 2.2% in 2024, down 0.6 percentage point. That was tied for the third-largest decline among the 50 states and D.C. Its 2024 rate was the third-lowest in the country."*
- **Tapping any row** opens the same summary.
- **Sort buttons:** by change, by 2024 rate, or A–Z. Re-sorting keeps the chosen state on screen.
- **Shareable links:** `index.html#OH` opens with Ohio already selected.

**Phones:** I tested it in headless Chromium at 320px wide (the smallest common phone), at 390px and on desktop. Nothing scrolls sideways, buttons are big enough to tap, and the axis labels stay pinned at the top while you scroll the list. Phones show just the change; wider screens also get 2019 and 2024 number columns. I checked all 51 summaries for correct rankings and ties. I haven't tried it on a real phone.

**Please check before publishing:**
1. **The data may not be official figures.** Several values don't match the Bureau of Labor Statistics annual averages as I remember them. For example, the file has Alaska at 3.0% in 2019, but I recall about 6%; it has Vermont at 4.1% in 2024, but I recall about 2%. I couldn't check this without internet access, so please compare the file with the official state figures. If the numbers change, the title and summary text will need rewriting.
2. **The source line reads "Source: TK".** Fill it in, and say whether these are annual averages.

**Assumptions I made:**
- D.C. is shown and ranked as a state, labelled "D.C." in the chart.
- Change means the 2024 rate minus the 2019 rate, in percentage points, using the rounded rates in the file.
- I left out the region and labor force columns, and there's no national-average line, because the file has no 2019 labor force figures to build a fair 2019 average.
- The graphic is 700px wide at most, to fit a typical article column.

**To update:** paste a new CSV into the marked data block near the bottom of the file. The rows, rankings and summaries rebuild themselves. The title and summary text under it are typed in by hand, so edit those yourself.
