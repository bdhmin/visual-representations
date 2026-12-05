**Budget up $100M (+5.8%) to $1.81B, and the School of Medicine took $36.5M of the increase, 36% of it.** The page is `out/index.html`.

The page is one ranked chart. Each of the 7 divisions is listed with its departments under it. Every row has an FY2025 budget bar and a bar for the change from FY2024, with the dollar and percent figures printed on each. The School of Medicine is highlighted, and short notes in the chart call out the other findings.
- **Click or tap a department** to open its 7 line items in place. A side panel (below the chart on a phone) shows FY2024, FY2025, its share of the budget and of the increase, its rank, and a full line-item table.
- **Toggles** switch the rows between Departments, Divisions and Line items, the change between $ and %, and the order between budget size and size of increase. In % mode, a dashed line marks the university-wide +5.8%.
- **Find** jumps to any department, division or line item. Escape closes the open row, and the arrow keys move between rows.
- All 196 budget lines are in a collapsible table at the bottom.

**Also in the data:**
- **Where the money goes:** salaries and benefits are 70% of the budget and 67% of the increase.
- **Fastest growth:** Counseling & Wellness rose 21%, with all 7 line items up 19–23%. Intercollegiate Athletics rose 15%. IT Services rose 14%, including a 45% jump in contracted services.
- **Cuts:** only Libraries (−7.0%) and the School of Education (−4.3%) shrank, with every line item down in both. Academic Affairs, 27% of the budget, grew 2.3%, less than half the university-wide rate.
- **Without the School of Medicine,** the budget grew 4.8% instead of 5.8%.

**Assumptions:**
- The figures are budgets, not actual spending, in nominal dollars with no inflation adjustment.
- Two years show one year's change, not a trend.
- Two claims rest mostly on one row, and the page says so where they appear. Contracted services is the fastest-growing line item only because of IT Services; without it, its growth is 6.3%. Athletics' growth is 93% Intercollegiate Athletics.

**Checked:**
- An automated browser check clicked, typed and pressed every control at desktop and phone widths, in light and dark mode, with 0 failures. Its only warnings are that next/previous row are keyboard-only, which is intended because clicking a row does the same thing.
- I compared about a dozen on-page figures with an independent Python calculation, including the headline, the 36% and 41% shares, and the 52%/70% salary figures. All match.
- Division, department and line-item totals all add up to the same totals.
- I looked at screenshots of every state.
- Not tested: a real phone or browsers other than Chromium.

My working scripts and screenshots are in `work/`. Nothing else in the project was changed.
