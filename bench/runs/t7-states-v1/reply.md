I've built the graphic: a single page at `out/index.html` that works on phones and on desktop. The browser checker found no failures. Before you publish, please check the figures in the file against official data. Several of them don't match the Bureau of Labor Statistics numbers as I remember them, and I couldn't look them up because there's no internet here.

**The graphic: a dumbbell chart, one row per state**
- **What readers see first:** all 50 states plus D.C., each with its name, a line running from the 2019 rate (hollow dot) to the 2024 rate (filled dot), and the change in points. Rows are sorted by change and split under three headers: "Rose · 31", "No change · 2" and "Fell · 18". The headline is worked out from the data: "Unemployment rose in 30 states and D.C. from 2019 to 2024."
- **Finding your state:** a search box takes a name or postal code ("ohio", "OH", "d.c."). It highlights the matching rows, opens the state's details and scrolls to it. Typing "virginia" picks Virginia, not West Virginia. If nothing matches, it says so and suggests what to type.
- **The details:** tapping a row opens them directly beneath it. They give the exact 2019 and 2024 rates, the census region, the state's rank (for example "tied for the 4th-largest rise", "the smallest of the 18 drops"), where its 2024 rate sits against the median of 3.8%, and roughly how many people were unemployed. That last figure is the 2024 rate times the labor force.
- **Other options:** menus to sort by 2024 rate or A–Z and to show one region, a button that puts both rates on every row, and a collapsed table of all the figures for screen readers. On desktop, hovering a row shows its two rates and arrow keys step between states.
- **On phones:** the axis labels stay at the top while you scroll, and the text, tap targets and inputs are sized so phones don't zoom in. It fits screens 360 px wide, and dark mode works.

**Why this form:** with 51 rows it scrolls naturally on a phone, and it shows both years and the change at once. A map would only show one number per state and would put small states like Delaware and Rhode Island out of easy reach. A slope chart with 51 lines would be a tangle.

**Testing:** at 1280, 390 and 360 px wide I clicked every control (23 to 25 per width), pressed all 11 keyboard shortcuts, tried the hover, checked 5 views for overlapping labels, and confirmed that all 7 kinds of information in the file can be reached. There were no failures. I also confirmed that the right thing changes, not just that something changes: search results, arrow keys, closing details, region filtering, and the rank wording for several states, which I checked by hand against the data. I looked at screenshots of every view in light mode and the phone view in dark mode. What I couldn't test is a real phone with an on-screen keyboard and touch scrolling, so please try it on your own phone.

**Check before publishing**
- **The numbers may be wrong.** Several values in `states.csv` differ from the BLS annual averages as I remember them. Utah's 2019 rate is listed as 4.1% (I recall about 2.6%), Mississippi's as 3.1% (about 5.4%) and Vermont's as 4.3% (about 2.4%). Please check the file against the BLS state figures (its Local Area Unemployment Statistics); the page will update itself if you correct the data.
- **Small changes may not mean much.** Changes of 0.1 to 0.2 points may not be statistically meaningful, so you may not want the copy to lean on "rose in 31".
- **The source line is a placeholder.** The footer currently says "states.csv (newsroom data file)"; replace it with your real citation.

**Assumptions I made**
- D.C. is included as a row but kept separate from the states in the headline count.
- Change is shown in percentage points.
- The regions follow the file, which uses the Census Bureau's groupings (Delaware, Maryland and D.C. are in the South).
- The file has no national rate, so the details compare each state with the median of the 51 instead.

Files are in `./out`:
- index.html
