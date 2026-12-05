# Interface patterns

Interaction techniques, not representation types — referenced from type entries.

13 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Interface patterns:** animated data visualization, calendar & scheduling UI, data table / grid, diagram editor workspace, geospatial monitoring, guided data exploration, interactive map, linked map and list, numbered procedural sequence, temporal map filtering, timeline UI, tree / outline UI, wayfinding system

---

### animated data visualization

**Kind:** interface pattern
**Also called:** animations of data visualization

**What it is.** Animated transitions between states of a chart (over time or between encodings), so changes can be followed by the eye.

**Use when.** Change itself is the message (Gapminder-style bubbles over years, sorting algorithms, a distribution forming), or transitions help a student keep track of items between views. Good for engagement in presentations and for showing processes such as sorting algorithms.

**Avoid when.** Precise comparison across time is needed (use small multiples or a line chart); motion would distract or harm accessibility.

**Behavior.** Play, pause and scrub controls; consistent object identity across frames; a reduced-motion option.

**Build notes.** d3 transitions, Plotly animation frames, or Vega-Lite with parameters; respect prefers-reduced-motion.

**Pairs with.** bubble chart (axis-plots), bar chart (axis-plots), population pyramid (axis-plots), data structure diagram (node-link), orrery (instruments)

**Neighbors.** timeline UI: manual time navigation · temporal map filtering: maps over time

**Corpus examples.** [Warming stripes data visualization graphic portraying history of annual global surface temperature as an order](https://upload.wikimedia.org/wikipedia/commons/7/79/20210604_Warming_stripes_-_XLSX_to_SVG_-_various_Diamond_etc_configurations_-_GIF.gif?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled) (1 corpus records)

---

### calendar & scheduling UI

**Kind:** interface pattern
**Also called:** Calendar interface pattern, Calendar-assisted date input, Calendar and scheduling

**What it is.** Month, week and day views for placing and moving events, plus date pickers for entering dates.

**Use when.** The student is planning or logging events (study sessions, deadlines, experiments) and needs to edit them directly. Good for study planners that help students spread work and avoid cramming.

**Avoid when.** The dates are fixed data for analysis (use a calendar heatmap or timeline). Complex recurrence rules confuse; keep defaults simple.

**Behavior.** Drag to create and move events; switch views; recurring events; date-range pickers for filtering other views. Show today clearly; colour by course; conflict warnings.

**Build notes.** FullCalendar; native input type=date for simple entry. Persist events in local storage or a backend; export to ics.

**Pairs with.** calendar (time-sequence), timetable (time-sequence), gantt chart (time-sequence)

**Neighbors.** timeline UI: linear time navigation · temporal map filtering: time as a filter

**Corpus examples.** none with a public image (3 corpus records)

---

### data table / grid

**Kind:** interface pattern
**Also called:** Table interface pattern, Data Table interface pattern, Dense data tables, Accessible data grids

**What it is.** An interactive table for many rows: sortable and resizable columns, filtering, search, pagination or virtual scrolling, row selection and keyboard navigation.

**Use when.** The representation includes records the student will look up, sort, or filter, or a table must stay usable with hundreds of rows; also as the linked detail view beside a chart. Also suits reflection logs where students sort entries by date, topic or confidence.

**Avoid when.** There are only a few rows (a plain table is clearer); the pattern matters more than exact values (use a chart). Avoid horizontal scrolling on mobile; prioritise columns.

**Behavior.** Click a header to sort; type to filter; select rows to highlight them in linked views; sticky header; accessible with screen readers via proper table semantics and ARIA grid roles. Freeze the first column and header; show sort direction icons.

**Build notes.** TanStack Table, Tabulator or AG Grid; use semantic table markup and test keyboard access.

**Pairs with.** table (grids-tables), heatmap (grids-tables), scatterplot (axis-plots), choropleth map (maps)

**Neighbors.** linked map and list: map plus list · guided data exploration: structured analysis

**Corpus examples.** none with a public image (4 corpus records)

---

### diagram editor workspace

**Kind:** interface pattern
**Also called:** Diagram editor workspace

**What it is.** A canvas where the student creates nodes, connects them, moves them and labels links, with a palette, undo and auto-layout.

**Use when.** The learning value comes from the student constructing the representation themselves: concept maps, flowcharts, state machines, causal diagrams, argument maps. Core to the representation project: students build their own representations, which supports active learning and reflection.

**Avoid when.** The student only needs to read a finished diagram. Too many tools overwhelm beginners; start with a minimal palette.

**Behavior.** Drag from a palette; connect by dragging between handles; double-click to edit labels; auto-layout button; export as image or JSON. Snap to grid; autosave; clear selection state.

**Build notes.** React Flow, JointJS, tldraw, or Excalidraw; ELK for auto-layout. Store diagrams as JSON so they can be reloaded and analysed.

**Pairs with.** concept map (node-link), flowchart (node-link), state diagram (node-link), mind map (node-link), network diagram (node-link)

**Neighbors.** tree / outline UI: text-first editing · guided data exploration: structured steps

**Corpus examples.** none with a public image (1 corpus records)

---

### geospatial monitoring

**Kind:** interface pattern
**Also called:** Geospatial monitoring

**What it is.** A live map with status markers that update in real time, alerts and a side panel of current states.

**Use when.** The student is tracking moving or changing things: buses, sensors, weather stations, a field team. Good for campus projects tracking shuttles or environmental sensors.

**Avoid when.** Data are historical (use temporal map filtering). Live data can fail; show last-updated times.

**Behavior.** Markers update on an interval; colour by status; click for detail; alert list sorted by severity. Use status colours sparingly with a legend.

**Build notes.** MapLibre with GeoJSON sources updated from an API or WebSocket. Use WebSockets or polling with backoff.

**Pairs with.** reference map (maps), dashboard (instruments), transit map (maps)

**Neighbors.** linked map and list: static places · dashboard [instruments]: non-spatial monitoring

**Corpus examples.** none with a public image (1 corpus records)

---

### guided data exploration

**Kind:** interface pattern
**Also called:** Guided data exploration

**What it is.** A sequence of prompts or steps that leads the student through a dataset, each step revealing or configuring a view and asking a question.

**Use when.** A student is new to a dataset or analysis method and needs scaffolding, or the goal is inquiry-based learning rather than a finished chart. Good for introducing statistical concepts with real data in a structured way.

**Avoid when.** Experienced users want free exploration. Too much guidance stifles curiosity; allow free exploration at the end.

**Behavior.** Step-by-step panels; each step sets filters or encodings; predict-then-reveal questions; a summary of findings at the end. Show progress and allow going back.

**Build notes.** Scrollama or a stepper component driving Vega-Lite specs; Observable notebooks. Store each step as a chart specification so steps are easy to edit.

**Pairs with.** scatterplot (axis-plots), histogram (axis-plots), bar chart (axis-plots), dashboard (instruments)

**Neighbors.** animated data visualization: narrative motion · data table / grid: detail records

**Corpus examples.** none with a public image (1 corpus records)

---

### interactive map

**Kind:** interface pattern

**What it is.** A pannable, zoomable web map (slippy map) with clickable features and toggleable layers.

**Use when.** Any map representation where the student needs to explore at more than one scale or inspect individual features. Good default for any map in a learning tool, since students explore at their own pace.

**Avoid when.** A single static overview suffices, such as in print. Avoid scroll-wheel capture that traps page scrolling; require a click to activate.

**Behavior.** Drag to pan; wheel or pinch to zoom; click for popups; layer switcher; geolocation. Show zoom controls and attribution.

**Build notes.** Leaflet for simplicity, MapLibre GL for vector tiles and 3D terrain. Respect tile usage policies of OpenStreetMap.

**Pairs with.** reference map (maps), topographic map (maps), choropleth map (maps), layered geospatial map (maps), star chart (maps)

**Neighbors.** linked map and list: synced details · temporal map filtering: time control

**Corpus examples.** none with a public image (43 corpus records)

---

### linked map and list

**Kind:** interface pattern
**Also called:** Linked map and list

**What it is.** A map beside a list of the same places, where selecting or hovering in one highlights the other and panning the map filters the list.

**Use when.** A student is exploring places with attributes (field sites, colleges, historical events) and needs both location and readable details. Good for comparing options such as universities, internships or field sites by location and attributes.

**Avoid when.** Location does not matter. Too many markers clutter; cluster at low zoom.

**Behavior.** Hover a list item to highlight its marker; click a marker to scroll the list; the visible map area filters the list; filters apply to both. Highlight colour consistent between map and list.

**Build notes.** Leaflet or MapLibre plus a list component sharing state. Shared state via a small store; debounce map move events.

**Pairs with.** reference map (maps), choropleth map (maps), layered geospatial map (maps)

**Neighbors.** geospatial monitoring: live map status · data table / grid: the list as a table

**Corpus examples.** none with a public image (1 corpus records)

---

### numbered procedural sequence

**Kind:** interface pattern
**Also called:** Numbered procedural sequence

**What it is.** Ordered, numbered steps shown one at a time or as a list with progress, each step with text and an optional image or diagram.

**Use when.** The student follows or authors a procedure: a lab protocol, a craft technique, an assembly, a derivation. Good for lab protocols and coding tutorials students follow independently.

**Avoid when.** The procedure branches (use a flowchart with step-through). Long sequences need sections and a progress overview.

**Behavior.** Next and back controls; progress indicator; tick off completed steps; expand details. Number steps clearly and show completed state.

**Build notes.** An ordered list with stepper state; accessible with headings per step. Accessible: use ordered lists and headings.

**Pairs with.** process diagram (node-link), exploded view (drawings), bookbinding diagram (craft), knot board (craft)

**Neighbors.** guided data exploration: steps through data · animated data visualization: motion between steps

**Corpus examples.** none with a public image (1 corpus records)

---

### temporal map filtering

**Kind:** interface pattern
**Also called:** Temporal map filtering

**What it is.** A time slider or brush that filters which features appear on a map, often with play to animate change.

**Use when.** Spatial data change over time: spread of a disease, historical borders, migration, land use change. Good for history projects showing change over centuries.

**Avoid when.** Only one time point exists. Fast animation hides detail; offer step controls.

**Behavior.** Drag the slider or brush a range; play and pause; a histogram of events under the slider shows activity. Show the current time prominently.

**Build notes.** Leaflet or MapLibre filters bound to a d3 brush or range input. Pre-index features by time for performance.

**Pairs with.** choropleth map (maps), layered geospatial map (maps), weather map (maps), battle plan map (maps)

**Neighbors.** timeline UI: time navigation · animated data visualization: time as motion

**Corpus examples.** none with a public image (1 corpus records)

---

### timeline UI

**Kind:** interface pattern
**Also called:** Timeline interface pattern

**What it is.** A horizontal or vertical time axis that the user zooms, pans and scrubs, often driving other views.

**Use when.** A representation spans a long period and the student needs to move between overview and detail, or time should filter linked charts and maps. Good for exploring long histories or long recordings such as EEG sessions.

**Avoid when.** Only a few events exist (a static timeline is enough). Very dense events need clustering when zoomed out.

**Behavior.** Wheel to zoom; drag to pan; brush a range to filter; click an event for details; keyboard steps. Show the current range in an overview strip (focus plus context).

**Build notes.** vis-timeline; d3.zoom with d3.brushX. Keep rendering fast with canvas for many events.

**Pairs with.** timeline (time-sequence), line chart (axis-plots), gantt chart (time-sequence), revision graph (node-link)

**Neighbors.** temporal map filtering: time slider for maps · animated data visualization: time as animation

**Corpus examples.** none with a public image (1 corpus records)

---

### tree / outline UI

**Kind:** interface pattern
**Also called:** Tree interface pattern

**What it is.** A collapsible, indented list of nested items with expand and collapse controls, like a file explorer or outliner.

**Use when.** A hierarchy is large and the student needs to navigate, edit or reorder it; also a text-friendly companion to a tree diagram or mind map. Good for note-taking and organising course content hierarchically.

**Avoid when.** Sizes or cross-links matter (use a treemap or concept map). Deep nesting becomes hard to navigate; limit depth or show breadcrumbs.

**Behavior.** Arrow keys to move and expand; drag to reorder; search reveals matching branches; selection syncs with a diagram. Indent consistently and show child counts.

**Build notes.** ARIA tree pattern; react-arborist or a native details/summary structure. Follow the WAI-ARIA tree view pattern for accessibility.

**Pairs with.** tree diagram (node-link), mind map (node-link), treemap (proportion-flow), organizational chart (node-link)

**Neighbors.** diagram editor workspace: visual editing · data table / grid: flat records

**Corpus examples.** none with a public image (1 corpus records)

---

### wayfinding system

**Kind:** interface pattern
**Also called:** wayfinding

**What it is.** Coordinated signs, maps and cues that help people orient themselves and find their way through a building, campus or website.

**Use when.** The student is designing navigation for a physical or digital space, or studying spatial cognition. Good for HCI projects on navigation in apps or campuses.

**Avoid when.** A single map answers the question. Inconsistent naming breaks wayfinding; audit terminology.

**Behavior.** You-are-here orientation; consistent naming and colour coding by zone; directional signs at decision points; progressive disclosure from overview to local detail.

**Build notes.** In a web interface: breadcrumbs, a mini-map, and consistent landmarks; physical systems use maps plus signage plans. Test with users unfamiliar with the space.

**Pairs with.** evacuation plan (drawings), floor plan (drawings), transit map (maps), traffic sign (notation), pictogram (notation)

**Neighbors.** interactive map: explorable map · numbered procedural sequence: stepwise guidance

**Corpus examples.** none with a public image (15 corpus records)

---
