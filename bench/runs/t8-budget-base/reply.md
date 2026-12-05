The graphic is ready at `out/index.html`. It's one self-contained page that works without internet, and I checked it in a desktop and a phone viewport.

**Headline:** The budget grew $100 million, and the School of Medicine accounted for more than a third of the increase.

**What it shows:**
- **Three key numbers:** FY2025 budget of $1.81B; up $100.2M (+5.8%) from $1.71B; 70% of spending goes to salaries and benefits.
- **Main chart:** each of the 7 divisions, with its departments underneath, sorted by size. Every row has two bars:
  - **FY2025 budget** (where the money goes).
  - **Dollar change from FY2024** (what grew), with the percent change next to it. Blue means an increase, orange a decrease.
- **Four short notes** on the main findings:
  - Medicine added $36.5M, or 36% of all growth. $23.6M of that is salaries and benefits.
  - Libraries (−7.0%) and Education (−4.3%) are the only departments that shrank.
  - Athletics is the fastest-growing division (+12.5%).
  - Counseling & Wellness is the fastest-growing department (+20.7%).
- **By type of spending:** the same total split by line item. Salaries and benefits are 70% of the budget and 67% of the increase.
- **Line items:** click or tap any department to see its 7 line items, or use "Show all line items". This puts all 196 rows of the CSV in the page. For example, opening IT Services shows contracted services up 45%.
- **On a phone,** each name sits above its two bars, and the column headers stay at the top as you scroll.

**Checks:** The data is clean (no gaps, duplicates or negative values). All 42 division, department and spending-type rows on the page match totals I computed directly from the CSV. No labels overflow at either screen width.

**Assumptions:**
- The figures are budgeted amounts in nominal dollars, not actual spending and not adjusted for inflation. The footer says so.
- Bars are sized by dollar change, not percent, because the board's question is where the $100M went. Percent is shown as text on every row.
- Every bar in a column uses the same scale, including the spending-type section, so small departments get very short bars. The labels give the exact numbers.
- The top label ("Board packet · Operating budget…") is placeholder wording; I didn't name the university.

**Updating it:** `out/build_chart.py` rebuilds the page from `out/template.html`. Run `python3 out/build_chart.py budget.csv out/index.html` from the project folder. The headline and notes are written text, so the script checks each number they quote against the data. If new data no longer supports a claim, the build stops instead of publishing an out-of-date headline.
