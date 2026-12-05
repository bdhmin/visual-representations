# Time and sequence

Lays events, steps or durations along a time axis or ordered track.

10 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** calendar, gantt chart, storyboard, timeline, timetable
- **Specialist:** departure board, line of balance, planting calendar, timing chart
- **Precedent:** canon table

---

### calendar

**Tier:** core · **Data shape:** events in time, cycles & periodicity · **Task:** plan / schedule, locate / navigate
**Also called:** calendars

**Encodes.** Days arranged in a grid of weeks and months, so position reveals weekday and week patterns; cells can hold events or be shaded by a value (a calendar heatmap).

**Use when.** A student is planning deadlines, tracking a habit (study streaks, sleep), seeing weekly rhythms in data such as gym attendance or bike rentals, or teaching cycles of the year.

**Avoid when.** Precise trends over long periods matter (use a line chart); events span many weeks and overlap (use a timeline or gantt chart).

**Visual grammar.** Weeks as rows and weekdays as columns (or the transposed GitHub-style layout); month boundaries marked; a colour legend for shaded values.

**Interactions.** Click a day to add or view entries; hover for values; switch between month and year views; filter by category.

**Build notes.** Data is {date, value or event}. FullCalendar for events; cal-heatmap or d3 for heatmap calendars.

**Neighbors.** timetable: fixed repeating schedule · gantt chart: planned tasks · heatmap [grids-tables]: general two-dimensional shading · planting calendar: activities by season

**Data forms.** Calendar heatmap in `references/forms/time.md`

**Corpus examples.** [My Planning Calendar](https://archive.org/download/20240209-204253/__ia_thumb.jpg); [Missale: Fol. 3r: January Calendar Page](https://archive.org/download/clevelandart-2006.154.3.a-missale-fol-3r-janua/__ia_thumb.jpg); [2006 Lunar Wheel Calendar (cst jpg version)](https://archive.org/download/RevDanCatt2006LunarWheelCalendarcstjpgversion/__ia_thumb.jpg) (87 corpus records)

---

### gantt chart

**Tier:** core · **Data shape:** events in time · **Task:** plan / schedule

**Encodes.** Tasks as horizontal bars on a time axis, each from start to finish, stacked in rows, often with dependency arrows and milestones. Shows what happens when, what overlaps, and what blocks what.

**Use when.** A student is planning a project: a thesis, a lab experiment schedule, a group assignment, revision for several exams, or an event. Also for teaching project management.

**Avoid when.** Tasks have no dates; the student needs a record of past events (use a timeline); the work is a simple list (use a checklist).

**Visual grammar.** Time across the top with today marked; one row per task with a name at the left; bars for duration; diamonds for milestones; arrows for dependencies; grouping by phase.

**Interactions.** Drag bars to reschedule and shift dependent tasks; mark progress as a fill; collapse phases; highlight the critical path.

**Build notes.** Data is {task, start, end, depends_on, progress}. Mermaid gantt for quick versions, frappe-gantt or dhtmlx-gantt for interactive ones.

**Neighbors.** timeline: events rather than planned tasks · burndown chart [axis-plots]: remaining work against a deadline · line of balance: repetitive work across units · calendar: dates in a month grid

**Data forms.** Gantt chart in `references/forms/time.md`

**Corpus examples.** [Gantt Chart Template for Film Production](https://api.openverse.org/v1/images/5cb32aa8-7ece-4d6e-adaa-b238734c933b/thumb/); [Project manager](https://api.openverse.org/v1/images/0f398c29-0a5c-4252-90f8-ae89586b082e/thumb/) (42 corpus records)

---

### storyboard

**Tier:** core · **Data shape:** process / procedure, events in time · **Task:** plan / schedule, explain a mechanism

**Encodes.** A sequence of panels, each a sketch of a moment with a caption, telling how a scene, user experience or process unfolds.

**Use when.** A student is planning a video or animation, designing a user experience, explaining a procedure through scenes, or retelling a story or historical episode visually. Good for reflective learning: students storyboard how they solved a problem, step by step, which reveals their process.

**Avoid when.** The sequence is abstract with no visual scenes (use a flowchart); timing must be precise (use a timeline). Overly detailed drawings slow the process; quick sketches are enough at planning stage.

**Visual grammar.** Panels in reading order; a sketch or image per panel; captions for action, dialogue or notes; numbering; arrows for camera or motion. Keep panels the same size and include a one-line caption under each.

**Interactions.** Reorder panels by dragging; step through as a slideshow; add notes per panel.

**Build notes.** A CSS grid of cards with images; let students upload sketches. Support drag-and-drop images and export to PDF or slides.

**Neighbors.** timeline: events by date · flowchart [node-link]: logic and branching · process diagram [node-link]: stages of a process

**Corpus examples.** [Scoreboard Storyboard](https://api.openverse.org/v1/images/6afe4865-5397-4d5d-9adf-9fa68cb90ace/thumb/); [P2PU Animation Storyboard](https://api.openverse.org/v1/images/8e767ee3-10ab-4d93-b844-f133e10383b0/thumb/); [CCF storyboard (visitor registration)](https://api.openverse.org/v1/images/0167609e-ac06-4e5d-be9a-522fb077a95a/thumb/) (20 corpus records)

---

### timeline

**Tier:** core · **Data shape:** events in time · **Task:** see trend, organize ideas, explain a mechanism

**Encodes.** Events placed along a time axis, as points for moments and bars for periods, often in lanes for parallel threads. Position shows when, spacing shows how long between.

**Use when.** A student is ordering events or seeing them in context: a history unit, a scientist's career, the stages of a novel's plot, the development of a theory, a personal study log, or reflecting on how their own understanding changed over a term.

**Avoid when.** Values are measured quantities over time (use a line chart); tasks have dependencies and deadlines to plan (use a gantt chart); time is cyclical (use a calendar or cycle diagram).

**Visual grammar.** A time axis to scale (or explicitly not to scale, with a break); events labelled with date and short title; lanes or colour for themes; periods as spans.

**Interactions.** Zoom from centuries to years; filter by theme lane; click an event for a detail card; let the student add their own events, which makes it a reflection tool.

**Build notes.** Data is {title, start, end?, lane?}. vis-timeline, TimelineJS, Mermaid timeline for simple lists, or d3.scaleTime with SVG.

**Neighbors.** gantt chart: planning tasks with dependencies · line chart [axis-plots]: measured values over time · storyboard: a sequence of scenes with pictures · calendar: dates in a repeating grid

**Data forms.** Timeline in `references/forms/time.md`

**Corpus examples.** [Timeline on Archaeopteryx. Mainly according to the informations described in en:w:Archaeopteryx . (This timeli](https://upload.wikimedia.org/wikipedia/commons/thumb/8/85/Archaeopteryx_timeline.svg/1280px-Archaeopteryx_timeline.svg.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail); [2003 Timeline test for Timeline of the 2003 Atlantic hurricane season on en.wikipedia.](https://upload.wikimedia.org/wikipedia/commons/5/53/2003_Timeline_test.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Timeline of the 1982 Atlantic hurricane season](https://upload.wikimedia.org/wikipedia/commons/7/77/1982_ATL_Timeline.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled) (370 corpus records)

---

### timetable

**Tier:** core · **Data shape:** events in time · **Task:** plan / schedule, read off a value

**Encodes.** A repeating schedule as a grid: times on one axis, days, routes or stops on the other, and activities or departures in the cells.

**Use when.** A student is laying out a weekly class schedule, a lab rota, a bus or train schedule, or a study plan with fixed slots. Also helpful for students planning a semester: seeing classes, work and study blocks together reveals realistic free time.

**Avoid when.** Events are one-off rather than repeating (use a calendar); dependencies matter (use a gantt chart). Overlapping events in a single cell become unreadable; split columns or use a calendar view.

**Visual grammar.** Times down one side; days or stops across; blocks sized by duration; colour by subject or route; clear current-time marker. Keep time increments consistent and show durations to scale.

**Interactions.** Drag blocks to rearrange; filter by subject; highlight clashes; export to calendar formats.

**Build notes.** A CSS grid with absolutely positioned blocks, or FullCalendar's timeGrid view. Export to iCal (ics) so the plan can move into the student's calendar.

**Neighbors.** calendar: dates rather than a repeating week · departure board: live next departures · gantt chart: project tasks

**Corpus examples.** [North Pacific Coast Railroad timetable](https://archive.org/download/cmlpl_000878/__ia_thumb.jpg); [Northeast Airlines Timetable Cover 1967](https://archive.org/download/northeast-airlines-timetable-cover-1967/__ia_thumb.jpg); [1982 Pacific Express System Timetable Cover Boise](https://archive.org/download/1982-pacific-express-system-timetable-cover-boise/__ia_thumb.jpg) (29 corpus records)

---

### departure board

**Tier:** specialist · **Data shape:** events in time · **Task:** read off a value

**Encodes.** A live, ordered list of upcoming departures or events with time, destination, platform and status, updating as time passes.

**Use when.** A student is building a live status display (a lab queue, upcoming deadlines sorted by urgency, transit times) or studying wayfinding design. A fun model for class or lab dashboards that show what is due next, with urgency emphasised by position.

**Avoid when.** A full schedule must be scanned (use a timetable). Too many rows defeat the at-a-glance purpose; cap the list and link to the full schedule.

**Visual grammar.** Rows sorted by time; fixed columns; high contrast; status coloured (on time, delayed); a clock. Use fixed-width digits and avoid scrolling text for accessibility.

**Interactions.** Auto-refresh; filter by destination; highlight the next item; countdown timers. Flip-board animation on update for engagement, with reduced-motion respected.

**Build notes.** An HTML table refreshed from an API or local data; transit agencies publish GTFS-realtime feeds.

**Neighbors.** timetable: the full repeating schedule · dashboard [instruments]: several live measures · scoreboard [grids-tables]: live state of a game

**Corpus examples.** [Acela board](https://api.openverse.org/v1/images/98e54fe3-767c-4f4c-9bd2-6022fb261793/thumb/); [Departure board in Shinjuku Station](https://api.openverse.org/v1/images/b8d17e4e-027e-40e9-9d86-97376830bcd7/thumb/); [039 Bahnhof Winterthur - railway station departure board in Winterthur, Switzerland](https://api.openverse.org/v1/images/2c7025e6-6cae-4acc-9377-ebe363340228/thumb/) (19 corpus records)

---

### line of balance

**Tier:** specialist · **Data shape:** events in time · **Task:** plan / schedule

**Encodes.** Progress of repetitive work across many identical units (floors of a building, kilometres of road) as sloped lines of units completed against time, one line per activity; parallel lines mean balanced crews.

**Use when.** A construction management or operations student is scheduling repetitive work where a gantt chart would have hundreds of rows. Also a way to show any production line or repeated lab protocol across many samples.

**Avoid when.** Tasks are unique rather than repeated (use a gantt chart). Readers unfamiliar with it misread slope; explain that steeper means faster.

**Visual grammar.** Time on x; unit number on y; one sloped band per activity; buffers between activities; conflicts where lines would cross. Label rates on each line and mark buffers as shaded gaps.

**Interactions.** Change crew rates and watch slopes change; highlight clashes. Drag the start of an activity and see the knock-on effect on others.

**Build notes.** Lines computed from start date and rate per activity; any line chart library.

**Neighbors.** gantt chart: unique tasks · burndown chart [axis-plots]: remaining work · line chart [axis-plots]: general form · timeline: general events

**Corpus examples.** [in the waiting line](https://api.openverse.org/v1/images/1a0cdcb6-504e-4467-8aee-3c2c34b339ca/thumb/); [Credit Card Debt Examples](https://api.openverse.org/v1/images/7b07146b-2aac-48c1-af3f-7d67c1b42ce9/thumb/) (1 corpus records)

---

### planting calendar

**Tier:** specialist · **Data shape:** events in time, cycles & periodicity · **Task:** plan / schedule

**Encodes.** When to do seasonal activities, such as sowing, transplanting and harvesting each crop, as bars across the months of the year.

**Use when.** A student is planning a garden, studying agriculture or phenology, or showing any annual cycle of activities (migration seasons, festival calendars). Useful for school garden projects or for linking botany lessons to local climate and seasons.

**Avoid when.** Activities are not seasonal. Calendars from another climate zone mislead; always state the region and frost dates.

**Visual grammar.** Twelve months across; one row per crop or activity; coloured bars by activity type; the current month highlighted; regional climate zone stated. Use distinct colours for sowing indoors, sowing outdoors, transplanting and harvesting.

**Interactions.** Choose a climate zone and shift the bars; filter crops; click a crop for details. Enter a postcode to look up frost dates and shift bars.

**Build notes.** A gantt-like grid of month cells; easy in CSS grid or Vega-Lite bar with month bins.

**Neighbors.** calendar: specific dates · gantt chart: one-time project tasks · companion planting chart [cosmological]: which plants go together · timeline: events in sequence

**Corpus examples.** [White House Vegetable Garden](https://api.openverse.org/v1/images/04ecfb1a-3558-4a47-a594-380842c47a1c/thumb/); [n32_w1150](https://api.openverse.org/v1/images/f5d3cf58-1b16-4baf-b3d0-f98768a69825/thumb/); [Date Due](https://api.openverse.org/v1/images/e875cb82-d09d-4d1e-805f-04d898676550/thumb/) (10 corpus records)

---

### timing chart

**Tier:** specialist · **Data shape:** events in time, measured signal · **Task:** read off a value, explain a mechanism

**Encodes.** How signals or actors change state over a shared time axis: digital timing diagrams show high and low levels of clock and data lines; UML timing diagrams show object states.

**Use when.** A digital electronics, computer architecture or embedded systems student is reasoning about clocks, setup and hold times, or communication protocols; also any explanation of parallel state changes. Helps students debugging microcontroller projects (I2C, SPI) compare expected and captured signals.

**Avoid when.** Values are continuous measurements (use a line chart or signal trace); messages between actors matter more than states (use a sequence diagram). Including too many signals obscures the key relationship; show only the lines involved.

**Visual grammar.** One horizontal lane per signal; time left to right; square-wave transitions; buses drawn as hexagons with values; arrows for causal edges. Draw clock edges with arrows where causality matters and mark setup and hold windows.

**Interactions.** Step a clock and watch signals change; hover a transition for timing values. Overlay a logic analyser capture to compare with the ideal diagram.

**Build notes.** WaveDrom renders timing diagrams from JSON; it is the standard tool.

**Neighbors.** sequence diagram [node-link]: messages between actors · state diagram [node-link]: states without a time axis · signal trace [instruments]: analogue signals

**Corpus examples.** [File:All Digital PLL (TDC timing-chart).PNG](https://api.openverse.org/v1/images/41e79af7-cb62-4f06-8197-49f7a9e0f16b/thumb/); [Fees and Timings Chart - Bardhaman Science Centre - Bardhaman 2015-07-24 1357](https://api.openverse.org/v1/images/edfd8710-7ba6-4d69-8f29-5de762fb6364/thumb/); [Illuminated Manuscript, Compendium of computistical texts, TOP: Diagram of the planetary orbits and zodiac BOT](https://api.openverse.org/v1/images/cc209259-33a3-41ab-8ead-baa18483b4ca/thumb/) (18 corpus records)

---

### canon table

**Tier:** precedent · **Data shape:** events in time, classification · **Task:** read off a value

**Encodes.** Eusebian canon tables: a medieval concordance arranged in decorated columns, listing which passages appear in which Gospels, so a reader can find parallel accounts.

**Use when.** As inspiration when a student needs to align parallel versions of the same content: comparing translations, different textbook explanations of one concept, or parallel accounts of a historical event. A useful historical precedent when students compare multiple accounts of the same events in history or religious studies.

**Avoid when.** Plain modern alignment is enough (use a table). Modern readers may not know the source texts; supply brief context for each column.

**Visual grammar.** Columns per source; rows of matching section numbers; ornamental arches framing the columns in manuscripts. Keep rows aligned strictly so missing parallels are visible as blanks.

**Interactions.** A modern version: click a passage to highlight its parallels in other columns; filter to sections unique to one source.

**Build notes.** An HTML table with linked highlighting.

**Neighbors.** table [grids-tables]: modern rows and columns · interlinear gloss [notation]: alignment line by line · timetable: grid alignment of entries · venn diagram [sets]: shared and unique content

**Corpus examples.** [Illuminated Manuscript, Reichenau Gospels, Canon table, Walters Art Museum Ms. W.7, fol. 2r](https://api.openverse.org/v1/images/7636e49a-0f0b-433b-b378-49a7408ed5bd/thumb/); [Illuminated Manuscript, Reichenau Gospels, Canon table, Walters Art Museum Ms. W.7, fol. 1v](https://api.openverse.org/v1/images/6f23780f-44e1-4d37-ab2b-21ead1e1b95e/thumb/); [Illuminated Manuscript, Reichenau Gospels, Canon table, Walters Art Museum Ms. W.7, fol. 8v](https://api.openverse.org/v1/images/a73ee287-8811-4eb3-9477-e3e1c08118f9/thumb/) (6 corpus records)

---
