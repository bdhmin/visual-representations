**Make a diverging stacked bar chart of the 8 statements, then a department × statement heatmap of gaps.** Leaders have two questions: where are we strong or weak as a company, and is it everywhere or only in some departments? Each chart answers one of them.

I had no data file, so the numbers and wording in the sketches below are made-up examples. Your own results set the titles.

---

**1. Diverging stacked bars, one per statement, company-wide.** This is the standard way to show agree–disagree answers. Agreement grows to the right of a centre line and disagreement to the left, so strengths and problems are visible at a glance.

- **How:**
  - Sort the statements by % favourable (agree + strongly agree), highest first.
  - Use one colour family for agree (blue) and another for disagree (orange). Use the darker shade for "strongly" at the outer ends. Avoid red/green, because colour-blind readers can't tell them apart.
  - Show **neutral as its own grey column at the right**, not split across the centre. Then every agree bar starts at the same line, so the % favourable figures can be compared directly.
  - Label each row with % favourable at the right end and % unfavourable at the left. Don't label every segment.
  - Add a note to the lowest one or two statements.
  - Give the base under the title: "% of 1,200 respondents (X% response rate)".
- **Sketch:**
  ```
  Most people believe in the work; few see a way to grow here
  % of 1,200 employees · sorted by % agree · ░ disagree ▒ strongly  ▓ agree █ strongly
                                    Disagree│Agree                 Neutral
  I know how my work fits in      6%        ░│▓▓▓▓▓▓▓▓▓▓▓█████ 81%    13%
  My manager treats me fairly     9%       ░░│▓▓▓▓▓▓▓▓▓▓█████ 76%     15%
  I have the tools I need        14%      ▒░░│▓▓▓▓▓▓▓▓▓█████ 68%      18%
  I'd recommend working here     15%      ▒░░│▓▓▓▓▓▓▓▓████ 62%        23%
  Leaders communicate openly     22%     ▒░░░│▓▓▓▓▓▓▓████ 54%         24%
  I feel recognized for my work  25%    ▒░░░░│▓▓▓▓▓▓▓███ 51%          24%
  My workload is manageable      33%  ▒▒░░░░░│▓▓▓▓▓▓███ 44%           23%
  I see a path to grow here      38% ▒▒░░░░░░│▓▓▓▓▓███ 38%            24%
  ```
- **Avoid:** average scores ("3.4 out of 5") as the main number. The scale is ordered categories, not measurements, and an average hides a split where some people love something and others hate it. Leaders also find "62% agree" easier to read. Put averages in the appendix if anyone asks for them.

**2. Heatmap: 6 departments × 8 statements, each cell showing the gap from the company figure.** Six small charts of 8 stacked bars each would be 48 bars for leaders to compare. A grid shows the pattern ("one department, two topics") in a few seconds.

- **How:**
  - Put statements in columns, in the same order as chart 1. Put departments in rows, sorted by their overall favourable score.
  - The top row shows the company's actual % favourable. Every other cell shows **points above or below the company**, with the number printed in the cell.
  - Use the same blue/orange scheme. Leave cells within ±5 points unshaded, and shade strongly only gaps of 10 points or more. With about 100–300 people per department, smaller gaps are within the margin of error (roughly ±10 points for 100 people, ±6 for 300).
  - Put each department's n in a right-hand column.
- **Sketch:** (`[ ]` = shaded dark orange)
  ```
  Customer Support's gap is workload and growth: 14–17 points below the company
  Top row: % agree. Other rows: points above (+) or below (−) the company
                      Work    Mgr  Tools  Recom  Comms  Recog   Load   Grow       n
  Company              81%    76%    68%    62%    54%    51%    44%    38%   1,200
  Engineering           +4     +6     +7     +6     +5     +4     +8     +9     310
  Marketing             +1     −1     +2      0     +3     +2     +6     +2     130
  Operations             0     +3     +2     −2     +4     −1     +5     −3     180
  Sales                 +2     −3     +1     +3     −4     +6     −2     +4     220
  Finance               −5     −6     +1     +2     −2     +2     +7     +3     100
  Customer Support      −5     −4  [−12]     −9     −6  [−11]  [−17]  [−14]     260
  ```
- **Avoid:** grouped bars (6 departments × 8 statements × 5 answers), a pie per statement, and radar charts. All of them make leaders do the comparing themselves.

**Optional 3. A "what to fix first" chart,** if one statement is an outcome measure (like "I'd recommend working here"). It's a scatter plot: each statement's correlation with that outcome on the x-axis, its % favourable on the y-axis. The bottom-right corner holds items that matter a lot but score low. Leaders often find this the most useful slide, but the correlations show association, not cause.

---

**Calculate these before writing titles:**
- **Does one department cause a low company score?** Recompute each statement without the lowest department. In the example, growth only rises from 38% to 42% without Support, so it's a company-wide problem. Workload rises from 44% to 49%, so it's partly a Support problem. That difference changes what leaders should do.
- **Are department gaps real?** Test them, or apply the 10-point rule above.
- **Response rate by department:** low response in one department can skew its scores.
- **Small groups:** don't report any group under about 10 people, to protect anonymity.

**In the deliverable:**
1. A summary slide with three sentences: the top strength, the weakest area with its figure, and where it's concentrated.
2. Chart 1.
3. Chart 2.
4. Optionally, one slide on the biggest gap: that statement's diverging bars split by department, so leaders can see the strongly-disagree share.

Put these in the appendix: the full table of answers (8 statements × 5 answers, % and n, overall and by department), averages if requested, and a short method note covering the response rate, how % favourable is defined, the minimum group size, and the margin of error. Leaders familiar with surveys will ask about each of these.

**Instead:**
- If you have last year's results or an outside benchmark, add it as a tick mark on each chart 1 bar and title the slide with the change.
- If leaders mainly care about one department at a time, use a dot plot per statement instead of the heatmap: six department dots on a 0–100% line, with the company figure marked.

**Assumptions:** all 8 statements are worded so that agreeing is good (flip any that aren't before counting favourable answers); there's no comparison year; and departments are roughly 100–300 people each.
