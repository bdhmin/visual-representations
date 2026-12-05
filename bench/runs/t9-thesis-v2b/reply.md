**Mid-August doesn't work as planned. Doing all the work yourself, you'd defend around Jan 13, 2028, about 22 weeks late.** The planner is in `out/index.html`.

Each bar on the Gantt chart is when a task runs, scheduled day by day with you as the only person doing the work. The dashed line is your Aug 13 target, and the title updates as you change things.

- **Editing:** click or tap a bar to open its editor. There you can change the estimate, how much of your week it takes, its risk level, what it needs first, its status, or pin it to a start date. You can also drag a bar sideways to pin it.
- **Unlimited hands:** this button shows the schedule if your time weren't the limit, so only the order of tasks constrains it.
- **What to worry about:** with nothing selected, the side panel lists the risks, plus changes that would close the gap. Each change shows the weeks it saves and has a **Try** button; Undo takes it back.

**Why it's late, and what to worry about:**
- **Your time is the bottleneck.** The work your defense depends on needs about 46 weeks of your time, and 37 of those are full-time tasks. There are 34 working weeks before Aug 13 once the winter break is out. That makes 13 of 16 tasks critical: a week's overrun on any of them moves the defense a week.
- **Even with unlimited hands, the Study 3 chain runs late.** IRB → pilot → data collection → analysis → Ch.5 → Ch.6 → full draft → advisor read → committee → defense is 41 weeks long. That alone ends Oct 1, 2027.
- **If estimates run long the way they usually do, it's more like April 2028.** The riskiest are data collection, the advisor read and the IRB amendment.
- **No single non-scope change closes the gap.** All seven together (an RA running sessions, applying for jobs after the defense, shorter Ch.1 and Ch.6, rolling advisor reads, and so on) get you to the week of Oct 11, 2027, still 9 weeks late. Closing the rest needs a scope decision about Study 3 with your committee: n=40 saves 5 weeks, and making it a proposal chapter saves 22.
- **Check the CogSci plan.** CogSci papers are usually due around Feb 1, and your Study 3 data collection doesn't start until Feb 15. A talk on Study 3 would need a late-breaking or abstract track, or the talk could cover Study 2.
- **Job applications only collide if you slip.** Sept–Dec falls after an August defense, but it lands right on your final months if the defense slips.

**Assumptions I made** (all listed on the page and editable per task):
- **Estimates are weeks of focused work.** If yours already allow for juggling several tasks, the real answer is between Oct 1 and Jan 13.
- **Share of your week for the part-time tasks:**
  - IRB amendment: 10%
  - Pilot: 50%
  - Data collection: 40%
  - Advisor read: 50%
  - Committee read: 25%
  - Everything else: full-time
- **Dates I filled in:**
  - Winter break Dec 21–Jan 1, with everything paused.
  - CogSci prep and talk Jul 19–30.
  - Job applications from Sep 6 at half time.
  - "Mid-August" means defending by Friday, Aug 13.
- **"If estimates run long"** adds 10%, 25% or 50% to each estimate, depending on its risk.
- **The planner's own ordering** doesn't touch your in-progress lit review (T01) until August, because only the full draft needs it. Pin it if you'd rather finish it now; the end date barely moves either way.

**Saving your edits:** edits save in that browser only. When you reopen the page, it offers to restore your saved version. Use **Export CSV** to keep a copy or move the plan to your phone.

**Checked:** all controls work at desktop and phone widths, in light and dark mode, with 0 failures. The only warning is that typing an unknown task ID into "Needs" is rejected, which is intended. I recomputed the headline date, the likely and chain-only dates, the critical count and the lever savings with separate code; all match the page. I tested drag-to-pin, reload-and-restore, and Try plus Undo in a headless browser. Not tested: a real phone's touch dragging, as opposed to a simulated mouse drag.
