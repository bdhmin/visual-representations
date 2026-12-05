I built the page. Sleep matters for grades mainly for classmates who work 15+ hours a week: for them, each extra hour of sleep goes with **+0.34 GPA** (r = 0.87, n = 23). For classmates with no job it's +0.05, and for those working 1–14 hours it's +0.01; neither is clearly different from zero. The difference between the groups is very unlikely to be chance (p < 0.001). The page is `out/index.html`.

**Exploring:** the main view is a scatterplot of sleep against GPA, one dot per classmate, with a fitted line for each work-hours group.
- **Group by** splits the lines by work hours, major, year or caffeine.
- **Across** swaps sleep on the horizontal axis for bedtime, caffeine or work hours.
- **Without 2 lowest GPAs** refits every line without the two most extreme students.
- In every view the title rewrites itself to state the current finding with its numbers. The side panel shows each group's slope, 95% CI and r, plus the test of whether the slopes differ.
- Click a dot, or type an ID like `S037`, to see that classmate's full answers.

**Presenting:** press **Present** (or `P`) for a 6-slide walkthrough. Arrow keys and PageUp/PageDown work, so a presentation clicker should too, and Esc exits. The slides go: the overall link, the work-hours split, the short-sleep/long-hours group, the outlier check, caffeine, and caveats.

**Also in the data:**
- **The 7 classmates who sleep under 6.5 hours and work 15+ hours** average a 2.59 GPA; everyone else averages 3.20.
- **It isn't driven by outliers.** Without the two lowest GPAs, the 15+ hours slope is still +0.29. Without that group's 2 shortest and 2 longest sleepers, it's +0.28.
- **Major looks like a story but mostly isn't.** Arts majors have the steepest slope, but 6 of the 17 work 15+ hours. Once work hours are accounted for, the major effect gets weaker (p = 0.012, and p = 0.08 without the two lowest GPAs).
- **Caffeine has no link to GPA** (r = −0.05), though heavy caffeine users sleep less.
- **Bedtime adds nothing once you know hours of sleep** (p = 0.94).
- **Two caveats belong on your slides.** This is a correlation from self-reports, so long work hours could be cutting both sleep and study time. And only 2 of the 23 heavy workers sleep 8+ hours, so the top of that line rests on few people.

**Assumptions:**
- Work groups are none, 1–14 and 15+ hours a week.
- The caffeine split is at 200 mg a day, about two cups of coffee.
- Bedtimes after midnight count as the same night.
- The "Without 2 lowest GPAs" toggle drops S038 and S037.

**Checked:**
- The automated browser check (56 tests) clicked every button, key and search at desktop and phone widths, in light and dark mode, with 0 failures.
- The statistics the page computes match my separate Python analysis in all 38 combinations of grouping, x-axis and exclusion.
- I recomputed every slide's numbers and the side notes' figures from `sleep.csv`; they match.
- **Not tested:** a real phone (the phone checks used a browser at phone width) or an actual clicker.

My analysis scripts are in `analysis/` if you want to show your work.
