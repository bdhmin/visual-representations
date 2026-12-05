**Sleep tracks GPA strongly for classmates who work 15+ hours a week (+0.34 GPA per extra hour of sleep, r = 0.87, n = 23), and barely for everyone else (+0.04).** — `out/index.html`

The page has two modes, switched at the top:
- **Present** is a six-slide deck. Use the arrow keys or a clicker's Page Up/Down. "Full screen" hides the page header. Every slide fits a 1280×720 projector and also works on a phone. The slides go in this order:
  1. The answer: a scatterplot of sleep vs. GPA with a fitted line for each work group.
  2. In plain numbers: among heavy workers, those who sleep 7+ hours average 3.23 vs. 2.81 for those who sleep less.
  3. The same direction shows up in each class year and major.
  4. What your other columns add.
  5. Robustness checks.
  6. Limits and method.
- **Explore** is a scatter you can change:
  - Put sleep, bedtime, caffeine or work hours on the horizontal axis.
  - Split it into panels by work group, year or major.
  - Hide or show work groups.
  - Tap a dot, or type an ID like S038, to see that student's full answers. There's also a table of all 80 students.

**Also in the data:**
- **Bedtime** adds nothing once you know sleep hours (partial r = −0.02). It's largely the same information: later bedtimes go with less sleep, r = −0.81.
- **Caffeine** doesn't track GPA (r = −0.05), even though heavy caffeine users sleep less.
- **Paid work** lowers GPA on its own, even holding sleep fixed (partial r = −0.29).
- **The finding isn't just two students.** Without the two lowest GPAs, the slope for heavy workers is still +0.29. A model with work hours as a plain number instead of a 15-hour cutoff gives the same answer (interaction p < 0.001; p = 0.009 without those two).
- **Arts majors** look steepest, but that rests on two students, so I put it in a caveat rather than calling it a finding.
- **Expect the "does sleep cause better grades?" question.** This is correlational, self-reported data from one class. Slide 6 covers that and the other limits.

**Assumptions:**
- I put bedtimes after midnight down as late, not early.
- "Heavy work" means 15+ hours a week, and "enough sleep" means 7+ hours, the usual adult recommendation. I chose both cutoffs, which is why slide 5 includes the no-cutoff model.
- With only 4–9 heavy workers per year or major, the groups are small, and the slides say so where it matters.

**Checked:** I tested every control in a real browser, on desktop and phone screens, in light and dark mode: 0 failures. Every figure on the page is computed from `sleep.csv` by `analysis/build.py`, and you can re-run it if your data changes. The headline and five other numbers match a second, independent calculation. Screenshots of each slide are in `out/screenshots/`, in case the classroom computer can only show images. Not tested: a real projector, and whether a given browser grants true full screen.
