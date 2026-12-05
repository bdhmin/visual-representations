**Make a diverging stacked bar chart of the 8 statements, then a department × statement heatmap of % favorable, then one drill-down on your weakest statement.** Leadership will ask three things in order: where do we stand, where does it differ, and how bad is the worst spot. Each chart answers one of them and shows that one finding.

I had no data file, so the statements, departments and numbers in the sketches below are made up. Swap in your own, and make each title state your real finding.

---

**Chart 1: Diverging stacked bars, one row per statement, sorted by % favorable.** This is the standard way to show agree–disagree answers. Agreement and disagreement read as direction from a center line, and the reader sees the full 5-point split, not just an average.

- **How:**
  - Agree runs right from the center line and disagree runs left. Use blue for agree and orange for disagree, dark for "strongly" and light for the milder answer. Both are colorblind-safe.
  - Put **neutral in a separate gray bar off to the right**, not split across the center. That way both arms start from the same baseline, and you can compare the favorable share across rows by eye.
  - Print % favorable (agree + strongly agree) at the right end of each bar, % unfavorable at the left end, and % neutral on its own bar.
  - Sort with the highest favorable at the top, so the weak statements end up together at the bottom. Add a short note on the bottom one or two.
  - Under the title: "% of 1,200 respondents, [month year]; favorable = agree + strongly agree."
- **Sketch:**
  ```
  People know their job and trust their manager; fewer than half see a future here
  % of 1,200 respondents · favorable = agree + strongly agree
                                  ◄ disagree │ agree ►                   neutral
  I know what's expected of me     6% ▒│░░░▓▓▓▓▓▓▓▓▓▓▓▓ 84%               ▒ 10%
  My manager cares about me        9% ▒▒│░░░▓▓▓▓▓▓▓▓▓▓▓ 79%               ▒ 12%
  I have the tools I need         14% ▓▒▒│░░░░▓▓▓▓▓▓▓▓ 70%                ▒ 16%
  I'd recommend working here      15% ▓▒▒│░░░░▓▓▓▓▓▓▓ 66%                 ▒ 19%
  Leadership communicates openly  24% ▓▓▒▒▒│░░░░▓▓▓▓ 55%                  ▒ 21%
  My workload is manageable       29% ▓▓▓▒▒▒│░░░░▓▓▓ 52%                  ▒ 19%
  I'm paid fairly                 33% ▓▓▓▒▒▒▒│░░░▓▓▓ 47%                  ▒ 20%
  I see a path to grow here       38% ▓▓▓▓▒▒▒▒│░░░▓▓ 41%  ← 1 in 3 disagree ▒ 21%
  ```
- **In the deliverable:** Use it as the first chart, right after a summary slide. The finding goes in the title.
- **Avoid:**
  - **Average scores (3.4 out of 5) as the main number.** Averages hide splits: a 3.0 can mean everyone is neutral or half love it and half hate it. Leaders also find "52% favorable" easier to act on than "3.4".
  - **Ordinary 100% stacked bars that start at the left edge.** The agree segments then float at different starting points and can't be compared.
  - **Five unrelated colors for the five answers.** The answers are ordered, so the colors should be too.
- **Instead:** If you have last year's results, make a **dumbbell chart** (last year → this year, % favorable for each statement, sorted by change), because the change will be leadership's first question.

---

**Chart 2: Heatmap, 8 statements × 6 departments, with % favorable printed in every cell.** 48 numbers is too many for one bar chart. A heatmap shows patterns at a glance ("Support is low on almost everything", "workload is low everywhere except Sales"), and the printed numbers mean no one has to guess from the color.

- **How:**
  - Rows are the statements, in the same order as Chart 1. The first column is **Company** as a reference, then the departments ordered from highest to lowest average favorable. Put each department's n under its name.
  - **Color each cell by its gap from the company figure, not by raw %.** Use blue where a department is above the company and orange where it is below (the same color meanings as Chart 1). Leave a cell white if the gap is within the margin of error.
  - The margin of error depends on department size. A department of about 200 people needs a gap of about **8 points** before it means anything; one of about 100 needs about **10 points**. Company-wide figures are good to ±3 points.
  - 48 comparisons will produce about two false flags by chance. Build the story on patterns, such as a department shaded on several statements or a statement shaded in several departments, not on one cell.
- **Sketch:**
  ```
  Customer Support trails the company on 6 of 8 statements, most on workload (31% vs 52%)
  % favorable · shaded only where a department differs from the company by more than its margin of error
                          Company  Fin/HR   Eng  Mktg  Sales   Ops  Support
                          n=1,200    130    260   150    240   220     200
  Know what's expected        84      88     86    85     83    82      80
  Manager cares               79      82     81    78     80    77     [72]
  Have the tools              70      74     77    69     68    66     [58]
  Would recommend             66      71     70    67     65    63     [54]
  Leadership communicates     55      60     57    56     54    52      48
  Workload manageable         52      60     55    58    [63]   49     [31]
  Paid fairly                 47      51     49    45    [37]   48     [39]
  Path to grow                41      44     47    42     40    38     [30]
  ```
  ([ ] = shaded cell)
- **In the deliverable:** Use it as the second chart, with the title naming the department or statement that stands out. Next to it, add one line on what you're **not** claiming, for example "differences under 8 points are within noise".
- **Avoid:**
  - **Grouped bars with 6 department colors × 8 statements.** That's 48 bars and a legend, and no one can find the pattern.
  - **Radar charts per department.**
  - **Six small diverging charts on the main slide.** They're accurate but too dense for leaders. Put them in the appendix.
- **Instead:** If the story is about one department (say, a reorg), make a **dot plot**: one row per statement, gray dots for the other departments, a highlighted dot for the focus department, and a tick for the company figure.

---

**Chart 3: Diverging stacked bars for your weakest statement, one row per department.** Once Chart 2 shows *where* the problem is, this chart shows *how deep* it goes. 41% favorable with lots of neutrals is a different problem from 41% with 25% *strongly* disagreeing.

- **How:** Use the same colors and neutral bar as Chart 1, with departments sorted by % favorable. Add a note on the department with the largest strongly-disagree share.
- **Sketch title:** "In Support, 1 in 4 strongly disagree that they have a path to grow, twice the company rate."
- **In the deliverable:** Use it as the third chart, followed by the recommended actions.

---

**Around the charts**

- **Summary slide first:** the headline plus 3 bullets (strongest statement, weakest statement, the department pattern), each with its number.
- **What an expert in the room will ask, so have it ready in a method note or appendix:**
  - Response rate overall and **by department**. A department where 40% responded may not represent the rest.
  - The exact wording of each statement.
  - How "favorable" is defined.
  - How skipped questions were handled: percentages should be of the people who answered that statement, with its n.
  - The margin-of-error rule you used.
  - Your minimum group size for reporting. Departments are fine, but don't cut down to teams of fewer than about 10 people, for anonymity.
- **Appendix:** full 5-point breakdowns for each department (six small diverging charts on the same scale) and the verbatim statements.

**Assumptions:**
- Departments have roughly 100–260 people each.
- Favorable means the top two answers.
- No prior-year data exists. If it does, the dumbbell chart moves up to second place.
- The report is static slides or a PDF, so every key number is printed on the chart rather than shown on hover.
