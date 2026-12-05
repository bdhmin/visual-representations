**Unemployment rose in 30 states and D.C. from 2019 to 2024, and the increases were bigger than the declines.** The graphic is in `out/index.html`.

There's one row per state, with a gray ring for the 2019 rate and a dot for 2024. The dot is orange where the rate rose and blue where it fell, and each row ends with the change in percentage points. The rows are grouped into "Rose 1 point or more (7)", "Rose less than 1 point (24)", "No change (2)" and "Fell (18)". An "All states" row pinned at the top gives readers a benchmark (3.6% → 4.0%, +0.4).

- **Finding a state:** readers type a name or abbreviation ("ohio", "OH", "dc") into the search box. Their state is highlighted and a details panel opens right under its row. The panel shows both rates, the change, its rank, roughly how many people were unemployed, and how its region did. Tapping any row does the same.
- **On phones:** the search box and the percent scale stay pinned at the top while readers scroll the 51 rows.
- **Other options:** readers can re-sort by 2024 rate or A–Z, filter to one region, or turn on "Show rates" to print the exact numbers by every dot. A full table sits under the chart.

**Also in the data:**
- The rises outweigh the declines. Seven places rose by a point or more, led by Nevada (+1.7) and D.C. (+1.6), while no state fell by more than 0.8 points (Arkansas).
- About three in four people in the labor force live in a place where the rate went up.
- Twenty of the 51 changes are 0.2 points or less. That's close to the error in state estimates, so the note under the chart tells readers to treat those as roughly no change.

**Before you publish:**
- **Check the source data.** Some figures look off compared with the official Bureau of Labor Statistics state averages as I remember them, and I couldn't check them here. Oregon at 2.1% in 2019 looks low (I recall about 3.7%), as do New Jersey at 2.3% and California's 2024 rate of 4.8% (I recall about 5.3%). Please compare the file with the official figures.
- **Fill in the source line.** It currently reads "newsroom analysis… (states.csv)" because the file doesn't say where the data came from.
- **Rebuilding after a data fix:** run `python3 /home/scientist/work/build.py states.csv /home/scientist/work/template.html out/index.html`. The page has no fixed numbers in it, so the headline and dek are the only text you'd need to update by hand.

**Assumptions:**
- The rates are annual averages.
- D.C. is counted with the states, in the South, as the file has it.
- The "All states" figure is a labor-force-weighted average of the state rates. The file only has 2024 labor force, so that's used for both years, which makes it an estimate of the national rate. The note under the chart says so.

**Checked:**
- An automated test clicked, typed in or pressed every control and keyboard shortcut at desktop (1280 px) and phone (390 px) widths, in light and dark mode: 0 failures. It also found no text too small or too faint and no overlapping labels.
- I looked at the screenshots and walked through searching and tapping on a phone-sized screen.
- An independent script recomputed every row's change label and dot position, the headline, the dek figures and one state's details from the CSV: 0 mismatches.
- **Not tested:** real iPhone or Android browsers, or how it behaves inside your site's page.
- **Known limit:** keyboard users can step between states with the arrow keys, but there's no on-screen previous/next button.
