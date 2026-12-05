**Sleep goes with better grades mainly for students who work 15+ paid hours a week.** For those 23 classmates, each extra hour of sleep goes with +0.34 GPA (r = 0.87). For the other 57 it's +0.04, which isn't distinguishable from zero. Across all 80 together it's +0.12 (r = 0.49). The page is `out/index.html`.

It's five slides, and each title states that slide's finding:
1. **Answer:** a scatterplot of GPA against sleep, with one fitted line for heavy workers and one for everyone else. You can drag the work-hours cutoff (5–25 h), show one major or class year, plot GPA against bedtime or caffeine instead, search for a student ID, or click a dot to see everything that student answered.
2. **For whom:** the sleep slope for heavy workers and for everyone else, within each major and class year.
3. **Factors:** each measure's correlation with GPA, on its own and with the other three held fixed.
4. **Checks:** the main result rerun four other ways.
5. **Limits:** what the survey can't show, plus the sanity checks and method, for the questions a stats audience will ask.

**For class:** press **Present** or **P**. Each slide then fills a 1280×720 screen. The arrow keys and PageUp/PageDown change slides, so a presentation clicker should work. Press F11 for full screen and Esc to leave.

**Also in the data:**
- **It holds in every subgroup:** in all 4 majors and all 4 class years, heavy workers have the steeper slope. But each group has only 4–9 heavy workers, so those intervals are wide.
- **It survives every check:** the heavy-worker slope stays between +0.21 and +0.42 when I drop the two lowest GPAs (1.91 and 2.29), use a 10 h or 20 h cutoff, or hold bedtime and caffeine fixed. A model that treats work hours as a continuous number instead of a cutoff agrees (p < 0.001).
- **Bedtime and caffeine add nothing once sleep is known.** Bedtime's link to GPA (r = −0.40) disappears because late sleepers simply sleep less. Caffeine was never linked to GPA (r = −0.05). Paid work still lowers GPA on its own (partial r = −0.29).
- **Caveats:**
  - This is a correlation, so it can't show that more sleep would raise anyone's GPA.
  - Every answer is self-reported.
  - Only 2 of the 23 heavy workers sleep 8 hours or more, so the top end of their line rests on very few people.

**Assumptions:**
- "Heavy work" means 15 or more paid hours a week. That's my choice; the slider lets you test others, and slide 4 shows 10 h and 20 h give the same picture.
- Bedtimes like 00:23 are counted as after midnight, not before 23:30.
- Slopes are least-squares fits with 95% confidence intervals. The "held fixed" correlations control for the other three measures.

**Checked:**
- An automated browser test operated every control (58 checks each at desktop and phone widths, in light and dark mode) with 0 failures.
- Every number in the slide tables (14 slope rows and 4 correlation rows) matches a separate analysis I ran in Python, and so do the headline figures and the 2.59 vs 3.17 annotation.
- Present mode fits 1280×720 and 1366×768 with nothing cut off.

**Not tested:** a real phone or touchscreen (only a phone-sized browser window) and clicker hardware. In present mode on a phone, the slides scroll instead of fitting on one screen.
