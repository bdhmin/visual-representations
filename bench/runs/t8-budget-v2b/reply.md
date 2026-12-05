**Spending grew $100.2M (+5.8%) to $1.81B, and the School of Medicine alone took $36.5M of that, 36% of the increase.** The page is `out/index.html`.

The page is a single bar table, grouped by division. For each department it shows two bars: its FY2025 budget, and its change from FY2024 in dollars and percent. The School of Medicine is highlighted, and short notes sit on the rows that matter.
- **Open a department:** tap it to see its seven line items, its FY2024 figure, its share of the budget and its share of the growth. Tap it again or press Escape to close it.
- **Other views:** you can switch to one ranked list of all 28 departments, or to a view by line item. Rows sort by budget, dollar change or percent change. You can also fold the divisions down to seven summary rows, or search for any department.
- **Full table:** under the notes there's a table with every row in the file.

**Also in the data:**
- Salaries and benefits are 70% of spending and 67% of the growth. Without Medicine, the rest of the university grew 4.8%.
- Counseling & Wellness grew fastest (+20.7%, though only +$2.7M). Intercollegiate Athletics was next (+15.0%), then IT Services (+14.1%), where contracted services rose 45%.
- Only 2 of 28 departments shrank: Libraries (−$2.9M, −7.0%) and the School of Education (−$1.7M, −4.3%).

**Assumptions:**
- The figures are budgeted amounts, not actual spending, in nominal dollars with no inflation adjustment.
- The file has no official totals, so the page adds up its 196 rows. Someone should tie the $1.81B to the adopted budget before the packet goes out.
- The data can't tell a real cut from a transfer between units, so the Libraries and Education declines may partly reflect a reorganization. The page's notes say so.

**Checked:**
- An automated browser test clicked every control at desktop and phone widths, and checked text size, contrast and overlapping labels in light and dark mode: 0 failures.
- Three keyboard shortcuts have no on-screen button: up and down arrows step through rows, and Escape closes one. Tapping an open row also closes it.
- I recomputed the headline figures and seven others on the page from the CSV separately, and all of them match.
- Not tested: real phones and browsers other than headless Chromium.
