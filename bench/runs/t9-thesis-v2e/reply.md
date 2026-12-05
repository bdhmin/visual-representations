**Mid-August 2027 isn't realistic with this plan. If every estimate holds, you'd defend around Feb 1, 2028, 25 weeks late.** The page is `out/index.html`.

The main view is a timeline of all 18 tasks, scheduled so you never work more than a full week. Orange bars are tasks where a week's slip moves the defense. A strip along the bottom shows how much of each week is booked: it's full from Dec 7 to Nov 26.

- **Changing the plan:** tap a task to edit its estimate, its share of your week, what it waits for, its start date or its status. Once a task is selected you can also drag its bar to move it, or drag its right end to change the estimate. Undo works for everything.
- **"Dependencies only"** shows the schedule as if you could work on everything at once. Even that would need about four of you in December (410% of a week).
- **"What would close the gap"** lists changes, each with the defense date it would give. "Try it" applies one.
- Every date, the range and the warnings update as you edit.

**Why the date moves:**
- **Dependencies alone:** the Study 3 chain (IRB → pilot → 60 participants → analysis → Ch.5 → … → defense) takes 41 weeks. Even with unlimited time, the earliest defense is Sep 17, 2027.
- **Time off:** adding the winter break and a CogSci trip week moves it to Oct 8.
- **Being one person:** the tasks before the defense need about 46 weeks of your time, and there are about 33 working weeks before Aug 13. That's what pushes it to February.

**What to worry about:**
- **The range:** estimates usually run long. In 300 simulated versions of the year, the defense falls between Mar 28 and Jun 6, 2028 half the time, and never by Aug 13.
- **CogSci:** your talk prep needs the Study 3 analysis done by Jul 12. It's done May 21 on your estimates, but late in 37% of simulated years.
- **Job applications:** if the thesis runs into the fall, applications compete with writing and add 4 weeks.
- **Each change alone:** an advisor who reads chapters as you go, an RA running sessions, or a smaller Study 3 each saves about 3 weeks. All three together give Dec 2, 2027. Only leaving Study 3 out of the thesis gets to Aug 6, 2027, and that's only a 25% chance once estimates run long.
- **Start Study 3 now:** the IRB amendment and the experiment software are scheduled for Monday. Finishing your in-progress Ch.2 and Study 2 work first doesn't move the defense. But it pushes Study 3 analysis to Jul 9, three days before CogSci prep starts.

**Assumptions:** the biggest is that I read your writing, analysis and software estimates as weeks of full-time work. If you meant calendar weeks at about half your time, the defense moves to Oct 15, 2027. There's a one-click "check an assumption" option for this.
- **Share of your week:** IRB 10% (mostly waiting), pilot 75%, data collection 50%, advisor read 30%, committee read 15%.
- **Dates:**
  - Job applications: half-time for 8 weeks from Sep 6.
  - CogSci: talk prep Jul 12–23, conference Jul 26–30 (I don't know the real 2027 dates).
  - Winter break: Dec 21 – Jan 1.
  - Target: Fri Aug 13.
- **Saving:** edits stay on the page until you press "Save in this browser". That keeps them in that browser only, so your phone and laptop each have their own copy. Use Export/Import CSV to move the plan between them.

**Checked:**
- All 106 controls pass in an automated browser check at desktop and phone widths, light and dark, with 0 failures.
- I tested drag, resize, undo, export, import and save/reload by hand, and fixed the resize so a drag changes the estimate in weeks of work rather than calendar weeks.
- I recomputed the headline date, the three "why" dates, every what-if date, the simulated range and the 37% CogSci figure with a separate Python model. They all match.

**Not tested:** the file picker for Import on a real phone.
