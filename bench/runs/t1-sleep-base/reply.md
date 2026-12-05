I built `out/index.html`, a single self-contained file that works offline. Scroll through it as a page on your phone, or press **P** (or the ▶ Present button) for full-screen slides. In Present mode, → / Space / PageDown go forward, ← / PageUp go back, F toggles full screen and Esc exits; presentation clickers work too.

## What the data says

1. **Overall, yes.** More sleep goes with a higher GPA: r = .49, 95% CI [.30, .64], about +0.12 GPA per extra hour of sleep.
2. **It's how long, not when.** Late bedtime looks bad on its own (r = −.40), but once you account for hours slept it drops to −.01. Caffeine isn't linked to GPA (r = −.05), but heavy caffeine users sleep less (r = −.41).
3. **For whom: students with heavy jobs.**
   - **15 hours of paid work a week or less:** +0.05 GPA per hour of sleep, a small link.
   - **16+ hours a week:** +0.37 GPA per hour of sleep (r = .86).
   - **The two slopes differ:** p < .001.
   - **Short sleep alone vs. with a heavy job:** short sleepers without heavy jobs average a 3.15 GPA; short sleepers with heavy jobs average 2.81 (n = 13).
   - **No cutoff needed:** treating job hours as a plain number gives the same pattern.
4. **Class year doesn't matter (p = .17).** Major looks like it does (p = .007), but that rests on one student, S038. Without them it's p = .27, and one slide has a button that shows this live.

## How much to trust it
I checked whether a few students drive the result. Without the two lowest GPAs (S037, S038), the heavy-worker slope is +0.31 and the slopes still differ (p = .001). The slides also cover the limits:
- It's correlational: a heavy job could cut both sleep and study time.
- The heavy-work group is small (22 students).
- I tested 4 possible moderators. Job hours passes a corrected significance bar with or without the extreme students; major passes only while S038 is included.

## The page
- **Seven slides**, each with a one-sentence headline as the talking point.
- **Explorer:** choose any two variables, color the dots by group, filter by year, major or job hours, and leave out the extreme students. The correlation, slope and a plain-English sentence recalculate as you go. Tap any dot to see that student's answers.
- **Methods:** regression tables and all 80 responses, with a CSV download.

## Checking
- **Numbers:** everything is computed in the browser from your CSV, and I checked every figure against a separate Python analysis.
- **Screens:** I tested in Chromium on a desktop browser, at projector sizes from 1280×720 to 1920×1080, and on a phone-sized screen with touch. This fixed a layout bug in Present mode and a phone bug where the page scrolled sideways.
- **Known gap:** the explorer slide needs a little scrolling on a 720p projector.
- **Not tested:** Safari or Firefox, or a real phone.

## Assumptions
- Bedtimes before noon count as after midnight, so 00:46 is a late bedtime, not a morning one.
- For the summary groups I used 15 h/week of work, a threshold often used in research on working students, and 7 h of sleep, the recommended adult minimum. In this data the slope also happens to jump between 15 and 16 hours; the Methods section says so.
- There's no presenter name on the title slide. Add yours on line 233 if you want it there.
