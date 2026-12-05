I've built the plan as one interactive page, `out/index.html`. The short answer is that **mid-August 2027 isn't realistic as the tasks stand.**

- **With dependencies only:** even if you could work on everything at once, the Study 3 chain puts the defense in the week of **Sep 27, 2027**, 7 weeks late. That chain is IRB → pilot → data collection → analysis → Ch.5 → Ch.6 → assemble → advisor read → committee → defense.
- **Fitted to one person's time:** the defense moves to the week of **Dec 27, 2027**, 20 weeks late. Before the defense there are about 44 weeks of hands-on work, and only 34 working weeks until Aug 13. Reordering tasks can't fix that.

## What to worry about
1. **The amount of work.** This matters more than the order. When your weeks are full, almost any task that takes a week longer pushes the defense back a week.
2. **The IRB amendment.** It's the first link in the chain, and the review runs over the winter break. Submit it in the first week and ask whether it qualifies for expedited review.
3. **Recruiting 60 people in 10 weeks.** That's 6 a week, and it's the least predictable part of the plan.
4. **CogSci.** Its paper deadline is usually around early February (please check this year's), but Study 3 won't have results until May. If the talk is really about Study 2, remove its link to the Study 3 analysis. The talk prep also lands on Ch.5 writing in July.
5. **Job applications from September.** If the defense slips, they take half your time while you're finishing the thesis.

## What would move the date
I tested these changes in the page, one after another:

| Change | Dependencies only | Fitted to your time |
|---|---|---|
| As given | Sep 27 | Dec 27 |
| IRB takes 4 weeks instead of 6 | Sep 13 | Dec 27 |
| + data collection 7 weeks instead of 10 | Aug 23 | Nov 29 |
| + analysis 2 weeks instead of 4 | Aug 9 | Nov 1 |
| + Ch.5 methods written during data collection, advisor read 2 weeks instead of 4, assembly 1 week instead of 2 | Jul 5 | Oct 18 |

So the dependency chain can be brought in under August, but the workload can't. Unless your estimates already assume part-time effort, you'd need to drop or shrink some work, or move the target to roughly October.

---

**One stem visualization: Gantt chart** (everything in one frame)
- **Resting view:** one row per task, with bar thickness showing how much of your time a task takes each week. The longest dependency chain is red-orange. There's a load strip along the top, a target line, the projected defense, and a faint marker for the dependencies-only date.
- **On selection:** clicking a task opens a panel with its dates, why it starts when it does, how much it can slip, what it waits for and what needs it, editable fields, and notes. Clicking a week in the load strip shows what's booked that week and lets you mark it as time off. "Slack & dates" adds end dates and how far each task can slip.
- **Why this form:** these are tasks with durations and dependencies, and the questions are when you can finish and what drives the date. A dependency diagram would show the links but not the calendar or your load.

| Function | On the graphic | Keyboard | Elsewhere |
|---|---|---|---|
| Select a task | Click its bar or name | ↑ ↓ | Links in the "What to watch" panel |
| Move a task | Drag its bar | ← → | Earlier/later buttons, or a "start no earlier than" date |
| Change an estimate | Drag the handle at the end of the selected bar | + / − | Number field in the panel |
| Share of time, waiting task, status, dependencies, notes | – | x marks done | Fields in the panel |
| Add or delete a task (with Undo) | "+ Add a task" row | n / Delete | – |
| Mark a week as time off | Click the week in the load strip | o | – |
| Switch between fitted and dependencies-only | – | m | Toolbar |
| Show slack and end dates | – | d | Toolbar |
| Target date, your capacity, plan start | – | – | Toolbar, or the More menu |
| Undo / redo | – | Ctrl+Z / Ctrl+Shift+Z | Toolbar |
| Download or load CSV, back to original file | – | – | More menu |

Edits are saved in your browser automatically. To keep a copy or move between devices, use "Download plan as CSV" and load the file on the other device. A collapsed table version sits below the chart.

**Verified:** 85 controls, 22 keys and 2 drag gestures work at 1280, 390 and 360 px wide. Clutter was measured in 7 states, and all 10 data fields can be reached. There are no failures and two harmless warnings. I also checked that the actions do the right thing: estimate edits and undo, dragging a bar, time off, CSV export and re-import, and saving across reloads.

**Not tested:** dragging with a finger on a real phone (tapping was tested with touch emulation, dragging with a mouse), the native file picker (import was tested by giving the page the file directly), and dark mode, which I didn't look at.

**Assumptions to check (all editable in the page):**
- **Estimates are weeks of work at a share of your time I guessed.** Writing and analysis are 100%. IRB is 15%, data collection 40%, advisor read 50%, committee 25%, job market 50% and CogSci 75%. The two in-progress tasks are 50% each, and their estimates are read as weeks left.
- **Some tasks run on the calendar however busy you are:** IRB, data collection, the advisor and committee reads, the job market, CogSci and the defense.
- **Dates:**
  - Time off is Dec 21 – Jan 1.
  - The target is Fri Aug 13, 2027.
  - CogSci is Jul 19–30.
  - Job applications start Sep 6, at half your time for 8 weeks.

If you set lower shares of time on the writing tasks, the fitted date moves earlier.
