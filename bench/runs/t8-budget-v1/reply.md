I've built the board graphic at `out/index.html`. It's a ranked bar chart of the seven divisions, with the FY2025 total drawn in two parts: the FY2024 amount in grey and the added money in blue. Cuts show as a dashed orange segment. Each division opens into its departments, and each department into its line items. Every control was clicked and every shortcut key pressed in Chromium at desktop (1280 px) and phone (390 px) widths, with no failures.

**One stem visualization: expandable ranked bar outline with the change built into each bar** (fused)

- **Stem:** the 7 divisions ranked by FY2025 size, an "All divisions" total row, and a change column ($ and %). A short summary above the chart is written from the data, so it can't drift from the numbers:
  - The budget is $1.81B, up $100.2M (+5.8%) from FY2024.
  - Health Sciences accounts for 41% of the increase, mostly the School of Medicine (+$36.5M).
  - Counseling & Wellness grew fastest (+20.7%).
  - Libraries (−7.0%) and the School of Education (−4.3%) are the only departments that shrank.
- **Expands to:**
  - department and line item: click or tap a row, which opens in place.
  - FY2024 amounts on every row: the "FY2024 amounts" button.
  - exact dollars, share of the total and of the parent, and the biggest contributor to the change: select a row and a detail strip opens under it.
  - expense type (salaries, benefits, travel and so on) as the top level: the "Group by" switch.
  - any unit or line item: the search box.
- **Structure:** a three-level hierarchy (division → department → line item) with two amounts per item.
- **Dimensions:** the data has 5 variables. The display is 2D, with the units on rows and dollars on one shared axis; the change is drawn as the blue or orange end of each bar.
- **Task:** where the money goes (size) and what grew (change).
- **Data:** 7 divisions, 28 departments, 196 line items, all positive values. No missing values or duplicates.
- **Instead:** a treemap colored by growth, if the board wants a one-glance picture of proportions more than exact comparisons. Treemaps are weaker at comparing sizes accurately and get hard to read on a phone, which is why I chose bars.

| Function | On the graphic | Fast | Fallback |
| --- | --- | --- | --- |
| Open or close a unit | Click or tap its row | Enter, → / ← | Table of all line items (collapsed under the chart) |
| Exact figures, shares, biggest contributor | Select a row; × closes the strip | ↑ ↓ move between rows, Esc closes | Table |
| Sort by size, $ growth or % growth | Sort buttons | s | — |
| Group by units or expense type | Group-by buttons | g | — |
| Show FY2024 amounts | FY2024 amounts button | y | Table |
| Find a unit or line item | Search box | / | — |
| Open or close everything | Open all / Close all button | e | — |
| Controls sheet | ? button | ? | — |

**Verified:** 17 controls (four rows of each kind were sampled) and 12 keys, at 1280 px and 390 px wide. There are no drag or hover gestures. Clutter was measured in 6 states, including every line item open and a search across all levels. All 10 data fields are reachable. **0 failures.**

- There are 5 warnings, all on purpose: the arrow keys and "/" have no button of their own, because clicking a row does the same thing.
- All 231 rows with every line item open match totals computed separately in Python from `budget.csv`. The one difference is a rounding tie: Advancement's student support grew exactly 6.25%, and the page shows it as +6.3%.
- I looked at the screenshots of every state at both widths and fixed the phone layout. The change and % columns were running together, line-item names sat too close to their bars, and the detail text ran under its × button.

**Not tested:** real phones and touch input (only the phone screen width was simulated), browsers other than Chromium, screen readers (the page announces changes, but I didn't try them with real software), and printing (the page isn't designed for print).

**Assumptions:**
- The amounts are budgeted operating expenses in nominal dollars, with no inflation adjustment.
- "What grew" means FY2025 minus FY2024, shown both in dollars and as a percentage.
- Bars at every level share one dollar scale, so a department's bar compares directly with its division's.
- The heading label "Board of Trustees · Operating budget review" is invented. No university name or personal details are used.
