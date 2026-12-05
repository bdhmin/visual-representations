I built it: **`out/index.html`**, one interactive scatterplot of sleep against GPA that works for both exploring and presenting. The verifier found 0 failures at desktop and phone widths, and I checked the page's numbers against an independent calculation in Python.

**What your data says** (the page works these out from your CSV):
- **Overall:** more sleep goes with a higher GPA. That's about +0.12 GPA per extra hour, with r = .49 across all 80 students.
- **For whom:** students who work 15+ hours a week. For them it's +0.34 GPA per hour (r = .87, n = 23). For students with no job or under 15 hours a week, the line is nearly flat (+0.05 and +0.01). I also tested this as a regression with a sleep × work interaction, and the difference is very unlikely to be chance (t = 6.1, p < .001). That number isn't on the page; it's worth putting on a slide or in your write-up.
- **Caffeine doesn't change the picture:** all three caffeine groups show about +0.13 per hour.
- **Holding work hours constant**, sleep still goes with +0.10 GPA per hour.
- **Caveats:** this is self-reported and correlational, from one class. Long work hours may cut into both sleep and study time.

**One stem visualization: Scatterplot** (layered, one frame)
Stem: the 80 classmates as dots, sleep across and GPA up, with a one-line headline · Expands to: work, caffeine, bedtime → "Split by" colours the dots into 3 groups, each with its own trend line and slope label · year and major → one panel per group on the same axes (4 groups are too many to tell apart by colour) · r, n and 95% confidence bands → Detail "Full" · one classmate's full answers, and how far they sit from their group's line → hover or tap a dot · all rows → the collapsed table under the chart
Structure: numbers per student · Dimensions: data 7 variables → display 2D (position, plus colour or panels) · Spine: sleep → GPA · Task: relationship, then "for whom" · Characteristics: 80 rows, 4 measures, 3 categories
Instead: a scatterplot matrix if you want to show every pair of variables at once. It answers less directly whether sleep matters.

**For your talk:** press **Present** or **P** to get big type and hide the explore controls. Then step through 5 slides with **→ / ←**; most clicker remotes send Page Down / Page Up, which also work.
1. Your classmates guess which way the cloud of dots tilts, then the line is revealed.
2. The overall link.
3. The work-hours split.
4. Caffeine makes no difference.
5. What the survey can't tell us.

Pressing F11 makes the browser full-screen.

| Function | On the graphic | Fast | Fallback |
| --- | --- | --- | --- |
| See one classmate | hover or tap a dot | `[` `]` steps through them | table row button |
| Split by work, caffeine, bedtime, year or major | Split by buttons | `s` | the story steps |
| Highlight one group | click its line label | `f` | Escape clears it |
| Trend lines / detail level | toggle buttons | `t` / `d` | — |
| Story steps / predict the tilt | step dots, ‹ ›, guess buttons | → ← PgDn PgUp | — |
| Present / close / help | buttons | `p` / Esc / `?` | — |

Verified: 46 controls, 13 keys and 2 gestures at 1280×800 and 390×844, clutter measured in 7 states, 11 of 11 fields reachable: 0 failures. I also checked dark mode, an 820 px tablet width and phone presentation mode by eye. Not tested: a real phone with touch input or a real projector (only the screen sizes were simulated), and every one of the 80 dots (the checker clicks a sample).

**Assumptions:** I grouped work hours as 0 / 1–14 / 15+ per week, caffeine as under 100 / 100–249 / 250+ mg a day, and bedtime as before 11 pm / 11 pm–midnight / after. Results for small groups, such as Arts majors (n = 17), are flagged on the page as hints rather than findings. Bedtime comes with a note that it's tightly linked to sleep length (r = −.81), so each bedtime group covers only a narrow range of sleep.

My working files are in `tmp/work/`; you only need `out/index.html`.
