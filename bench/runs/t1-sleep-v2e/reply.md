**Sleep goes with better grades mainly for students who work 15+ paid hours a week. For those 23 students, each extra hour of sleep goes with +0.34 GPA (r = 0.87); for the other 57 the line is almost flat (+0.04).** — `out/index.html`

The page is a five-step deck. Each step is one chart whose title states its finding:

1. **The answer:** a scatterplot of sleep against GPA, with a separate fitted line for heavy workers and everyone else. You can plot GPA against bedtime, caffeine or work hours instead, and split the lines by year or major. "Reset view" takes you back.
2. **In GPA points:** heavy workers who sleep 7+ hours average **3.23**, level with classmates who work less (3.24). Heavy workers sleeping under 7 hours average **2.81**.
3. **Year and major:** the sleep–GPA slope for every subgroup, with confidence intervals. Only the work-hours split holds up.
4. **Bedtime and caffeine:** each survey question's link to GPA on its own, and with the other three held fixed.
5. **Checks:** the result doesn't depend on where the work cutoff is drawn, plus the method and limits.

To explore, tap any dot or row for details, or search a student ID. Each step has a table of its numbers underneath.

To present, press **P** or "Present". The page goes full screen and each step fits a 1280×720 screen. Use ←/→ or a clicker to move between steps, and Esc to leave.

**Also in the data:**
- **Bedtime adds nothing once you know sleep hours** (correlation with GPA drops from −0.40 to −0.02). Bedtime and sleep hours are close to the same measure (r = −0.81).
- **Caffeine shows no clear link to GPA** (r = −0.05), though it goes with less sleep (r = −0.41).
- **Arts majors look like an exception, but it's one student.** Their slope (+0.30) mostly comes from S038, who works 23 hours a week and has a 1.91 GPA. Without S038, the difference between majors is not significant (p = 0.27). The work-hours result survives dropping S037 and S038, the two lowest GPAs (+0.29), and adding year and major to the model.
- **This shows a link, not a cause.** It's a single self-reported survey of one class, and step 1 says so on screen. Expect someone in class to raise money stress or course load as possible third factors.

**Assumptions:**
- **15 hours as the cutoff for "heavy work":** nobody reported 13 or 14 hours, so the data has a natural break there. Step 5 shows the result holds at any cutoff.
- **7 hours as the sleep line:** the usual adult recommendation.
- **Bedtimes after midnight** count as later the same night.

**Checked:**
- All controls work at desktop and phone widths, in light and dark mode, with 0 failures. The checker's only warnings are that ↑/↓ (step through dots) have no button; tapping a dot does the same thing.
- All five steps fit at 1280×720 in presenting mode.
- The headline slopes, the 2×2 averages, the Arts slope with and without S038, and the caffeine correlations were recomputed from `sleep.csv` with separate code and match the page.
- Not tested: full-screen on a real projector, since the browser here was headless.

The analysis scripts are in `analysis/`. Running `build_data.py` then `build_page.py` rebuilds the page if your data changes.
