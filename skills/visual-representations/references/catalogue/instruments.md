# Dials, scales and instrument readouts

Readings off a scale, dial or trace, often computed by turning or aligning parts.

25 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** assessment scale, dashboard, signal trace, spectrogram
- **Specialist:** audiogram, instrument panel, medication chart, munsell chart, odontogram, particle track record, radiation pattern diagram, radiograph, snellen chart, spray chart, stereonet, visual field chart
- **Precedent:** astrolabe, cipher wheel, equatorium, luopan diagram, nocturnal instrument, orrery, slide rule scale, sundial face, volvelle

---

### assessment scale

**Tier:** core · **Data shape:** classification · **Task:** read off a value
**Also called:** beaufort scale chart, faces pain scale, avalanche rose

**Encodes.** An ordered scale linking levels to descriptions or images, for rating or classifying: the Beaufort wind scale, the Wong-Baker faces pain scale, avalanche danger roses, Likert scales.

**Use when.** A student is rating something consistently, designing a survey instrument, or explaining a standard scale. Good for research methods students designing questionnaires.

**Avoid when.** A continuous measurement is available (use it). Ordinal scales are not interval; avoid averaging without justification.

**Visual grammar.** Ordered levels; a description or image per level; colour from low to high; anchors at the ends. Label all points or at least the anchors clearly.

**Interactions.** Tap to rate; show the description for the selected level.

**Build notes.** HTML radio groups styled as a scale; SVG faces.

**Neighbors.** classification chart [grids-tables]: unordered categories · munsell chart: colour reference · snellen chart: clinical test chart · bar chart [axis-plots]: distribution of ratings

**Corpus examples.** [O on the Beaufort Scale - geograph.org.uk - 1856544](https://api.openverse.org/v1/images/2403f2f9-ea39-4cfb-b3f2-d8ab45b66c68/thumb/); [Beaufort Scale 8, Parklands, Wakefield - geograph.org.uk - 7695156](https://api.openverse.org/v1/images/2e366ea7-5117-43ee-9450-83a3277970d1/thumb/); [Beaufort Harbor and coast line between Charleston S.C. and Savanna Ga. : with 5 mile distance lines in circles](https://api.openverse.org/v1/images/5d480c71-d87e-4d72-93ce-37532b0586e9/thumb/) (7 corpus records)

---

### dashboard

**Tier:** core · **Data shape:** quantities by category, change over time · **Task:** read off a value, see trend
**Also called:** monitoring dashboard, Operational monitoring dashboard

**Encodes.** Several key measures shown together on one screen (numbers, small charts, status indicators), arranged for monitoring at a glance and usually updated live.

**Use when.** A student is tracking several things at once: personal study habits (hours, streaks, grades), a lab experiment's sensors, a club's metrics, or a class project's progress; also for teaching what makes monitoring displays effective.

**Avoid when.** There is one message to communicate (use a single chart); the audience needs to explore relationships in depth (use linked exploratory views).

**Visual grammar.** The most important number top left; consistent small charts (sparklines, bars); status colours reserved for alerts; units and time ranges stated; a grid layout.

**Interactions.** A time-range selector; filters that apply to all panels; click a panel to drill down; live refresh.

**Build notes.** HTML and CSS grid with Vega-Lite, Chart.js or Plotly panels; Observable Framework, Streamlit or Dash for data apps.

**Neighbors.** instrument panel: physical gauges · infographic [pictorial]: a narrative explanation · scoreboard [grids-tables]: live game state · guided data exploration [interface-patterns]: structured exploration

**Corpus examples.** none with a public image (5 corpus records)

---

### signal trace

**Tier:** core · **Data shape:** measured signal, change over time · **Task:** read off a value, identify / classify
**Also called:** electrocardiogram, seismogram, oscilloscope trace, kymograph tracing

**Encodes.** A continuously measured signal over time from an instrument (an electrocardiogram, seismogram, oscilloscope trace, EEG or EMG channel, kymograph tracing), usually as a line against time with amplitude units.

**Use when.** A neuroscience, physiology, physics, engineering or earth science student is reading raw signals: heartbeats, brain waves, muscle activity, earthquakes, circuit outputs.

**Avoid when.** Frequency content is the question (use a spectrogram); only summary values matter (use a bar chart or table).

**Visual grammar.** Time on x with seconds or milliseconds; amplitude with units on y; multiple channels stacked with labels; a grid (ECG paper) when reading values; events marked.

**Interactions.** Scroll and zoom through long recordings; adjust gain per channel; mark events; filter (band-pass) and see the result.

**Build notes.** Canvas or WebGL for long signals (uPlot, Plotly scattergl); MNE-Python for EEG and EMG; ObsPy for seismograms.

**Neighbors.** spectrogram: frequency over time · line chart [axis-plots]: general series · timing chart [time-sequence]: digital states · audiogram: hearing thresholds

**Corpus examples.** [Electrocardiograph](https://api.openverse.org/v1/images/9d1bd36c-5727-47a8-b422-91718e4b825c/thumb/); [Normal electrocardiogram](https://api.openverse.org/v1/images/3db652bf-147b-4be0-9807-f8e180a53ea1/thumb/); [A seismogram of 2011 Tōhoku earthquake and tsunami](https://api.openverse.org/v1/images/c39a1ead-12ae-4429-bfc6-f91b84126dd9/thumb/) (38 corpus records)

---

### spectrogram

**Tier:** core · **Data shape:** measured signal, change over time · **Task:** read off a value, identify / classify
**Also called:** sonogram

**Encodes.** How the frequency content of a signal changes over time: time on x, frequency on y, and colour as power, computed from short-time Fourier transforms; a sonogram is the same for sound.

**Use when.** A student is analysing speech, birdsong, music, EEG rhythms, or any signal where frequency bands matter. Effective for speech science, birdsong analysis, and EEG frequency band analysis.

**Avoid when.** Exact amplitude over time is needed (use a signal trace). Window size trades time and frequency resolution; explain the choice.

**Visual grammar.** Time and frequency axes with units; a colour scale for power in dB; a perceptual palette such as viridis.

**Interactions.** Play audio with a moving cursor; hover for frequency and power; adjust window size to show the time-frequency trade-off.

**Build notes.** scipy.signal.spectrogram or librosa in Python; Web Audio AnalyserNode with canvas in the browser; wavesurfer.js spectrogram plugin.

**Neighbors.** signal trace: raw signal · heatmap [grids-tables]: general colour grid · piano roll [notation]: symbolic pitches over time

**Data forms.** Spectrogram, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Face of Jesus seen in baby scan](https://api.openverse.org/v1/images/f7e496ee-5ff6-472b-be5c-650cd55f5321/thumb/); [Sleeping Beauty](https://api.openverse.org/v1/images/d5a18202-8f57-4a76-8e6a-fe219f39bc75/thumb/); [Girls 4 Guys 1!](https://api.openverse.org/v1/images/d8a8310b-6111-4cea-98de-d2e90142c1ee/thumb/) (16 corpus records)

---

### audiogram

**Tier:** specialist · **Data shape:** measured signal · **Task:** read off a value

**Encodes.** Hearing thresholds by frequency for each ear, plotted with frequency across the top and hearing level in decibels increasing downward, using standard symbols (O right ear, X left ear).

**Use when.** An audiology, health or acoustics student is interpreting hearing tests or explaining types of hearing loss. Effective for teaching sound frequency and hearing health, including noise-induced hearing loss.

**Avoid when.** General audio analysis (use a spectrogram). Y-axis direction is counter-intuitive; explain that lower on the chart means worse hearing.

**Visual grammar.** Frequencies 250 to 8000 Hz on a log scale; dB HL increasing downward; normal range shaded; standard symbols. Use standard symbols with a legend.

**Interactions.** Simulate how speech sounds with a given hearing loss; overlay the speech banana. Play tones at frequencies to demonstrate.

**Build notes.** SVG or Plotly with reversed y axis.

**Neighbors.** spectrogram: frequency content · visual field chart: another clinical sensory map · line chart [axis-plots]: general plot

**Data forms.** Audiogram, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [LDL-Audiogram](https://api.openverse.org/v1/images/f624995e-937d-42f9-ba66-d1d3b6e3380b/thumb/); [Audiogram](https://api.openverse.org/v1/images/a92cc1dc-12c7-4819-9ca9-5b7ca24e2f5c/thumb/); [Audiogram Symbols](https://api.openverse.org/v1/images/5160deb3-7a61-4afe-a323-bbf395fd68b7/thumb/) (20 corpus records)

---

### instrument panel

**Tier:** specialist · **Data shape:** measured signal · **Task:** read off a value
**Also called:** instrument display panel

**Encodes.** Gauges, dials and indicators arranged for an operator (an aircraft cockpit, a car dashboard, a control room), each showing one live system variable.

**Use when.** A human factors, engineering or aviation student is studying display design or situational awareness, or building a simulator interface. Useful for human factors courses studying layout standards (the basic T in aircraft).

**Avoid when.** Data are historical rather than live (use charts). Overloaded panels cause errors; design for priority.

**Visual grammar.** Dials with normal ranges marked; consistent orientation of 'normal' needles; grouping by function; alert colours. Use consistent colour coding (green normal, amber caution, red warning).

**Interactions.** Simulated live values; alarms when out of range.

**Build notes.** SVG gauges (gauge.js, canvas-gauges).

**Neighbors.** dashboard: digital monitoring · signal trace: values over time · sundial face: dial-based reading

**Corpus examples.** [Swissair Coronado HB-ICC](https://api.openverse.org/v1/images/b262a0c3-07d0-4c3e-823d-0b2b7e4bb4cb/thumb/); [PB120005](https://api.openverse.org/v1/images/18265bd4-57ee-43d4-93de-e72675146f52/thumb/); [The flight deck of our Cessna 208B](https://api.openverse.org/v1/images/968c4823-caa0-486d-8cb9-6442ce6baca6/thumb/) (4 corpus records)

---

### medication chart

**Tier:** specialist · **Data shape:** events in time · **Task:** record / transcribe
**Also called:** triage tag

**Encodes.** Which medicines a patient takes, in what dose, at what times, with administration records; triage tags record patient priority and treatment in emergencies.

**Use when.** A nursing or health student is learning medication administration records, or designing a schedule for adherence. Good for designing adherence tools or studying medication errors in healthcare courses.

**Avoid when.** Long-term trends matter (use a line chart). Teaching versions must not be used clinically.

**Visual grammar.** Medicines as rows; times as columns; doses in cells; initials for administered doses; colour for routes. Use clear time columns and high contrast.

**Interactions.** Tick off doses; alerts for missed doses; filter by time. Show warnings for interactions.

**Build notes.** HTML table with state.

**Neighbors.** timetable [time-sequence]: schedule grid · calendar [time-sequence]: dates · table [grids-tables]: records · calendar & scheduling UI [interface-patterns]: schedule editing

**Corpus examples.** [Doctor finally arrives, 'Mr Skeleton, sorry to keep you waiting...', plastic articulated skeleton, internal or](https://api.openverse.org/v1/images/9539df59-e3da-4432-a24f-0039d421db75/thumb/); [medical chart doctor electronic](https://api.openverse.org/v1/images/0e4669c8-3392-41d5-a076-d70d69487b88/thumb/); [Medical chart](https://api.openverse.org/v1/images/b5808491-5a36-4b95-94a7-48a5f7ee27b3/thumb/) (22 corpus records)

---

### munsell chart

**Tier:** specialist · **Data shape:** classification · **Task:** identify / classify

**Encodes.** Colours organised by hue, value (lightness) and chroma (saturation) in a perceptually ordered system, used to describe soil, skin and paint colours by matching.

**Use when.** A geology, archaeology, art or colour science student is describing colours precisely or learning colour spaces. Useful in archaeology and soil science for consistent colour description in field notes.

**Avoid when.** Screen colour reproduction is approximate and exact matching is needed (use physical chips). Screens vary; calibrate or use physical charts.

**Visual grammar.** Pages by hue; value rows; chroma columns; notation such as 10YR 5/4. Show notation alongside swatches.

**Interactions.** Pick a colour and find its nearest Munsell notation; navigate the colour solid in 3D.

**Build notes.** Munsell renotation data converted to sRGB; color.js for conversions.

**Neighbors.** heatmap [grids-tables]: colour as value · periodic table [grids-tables]: ordered grid · assessment scale: ordered reference

**Corpus examples.** [Munsell color charts to determine the color of soil in the different soil horizons](https://api.openverse.org/v1/images/952d350e-b0cd-44f0-a14c-156201961b66/thumb/); [Munsell-soil1 hg](https://api.openverse.org/v1/images/47950d52-0ef5-4c92-b3b6-20e0fd7a6fd3/thumb/); [The Munsell color chart as used by the World Color Survey](https://api.openverse.org/v1/images/a9c54c12-5759-4e12-bd44-73807ac9a1e3/thumb/) (25 corpus records)

---

### odontogram

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** record / transcribe

**Encodes.** A standard diagram of all teeth used to chart conditions and treatments, with each tooth numbered by a notation system (FDI, Universal).

**Use when.** A dental or forensic student is charting oral health or identifying individuals. Useful in forensic anthropology for identification exercises.

**Avoid when.** General anatomy is the focus. Notation systems differ by country; state which.

**Visual grammar.** Upper and lower arches; tooth numbers; surfaces per tooth; condition symbols and colours. Use consistent colours for conditions.

**Interactions.** Click a tooth surface to mark a condition; switch notation systems. Toggle between child and adult dentition.

**Build notes.** SVG tooth shapes with clickable surfaces.

**Neighbors.** body diagram [pictorial]: body locations · radiograph: dental X-rays · anatomical illustration [pictorial]: structure · identification plate [pictorial]: comparing examples

**Corpus examples.** [Lidocaine prescriptions (DrugStats)](https://api.openverse.org/v1/images/759399f0-9c6d-4849-aedc-745c1aada1bc/thumb/); [Lidocaine costs (DrugStats)](https://api.openverse.org/v1/images/d207a14f-c9df-489f-ae90-2758aec3ddb5/thumb/) (2 corpus records)

---

### particle track record

**Tier:** specialist · **Data shape:** measured signal · **Task:** identify / classify

**Encodes.** Paths of charged particles in a detector (bubble or cloud chamber photographs, modern event displays), with curvature in a magnetic field revealing charge and momentum.

**Use when.** A physics student is identifying particles or decays from tracks. Good for physics outreach using real CERN data in classrooms.

**Avoid when.** Aggregate statistics matter (use histograms). Tracks are projections; 3D information is lost.

**Visual grammar.** Tracks as curves; magnetic field direction; vertices marked; scale. Use consistent colours for particle types.

**Interactions.** Measure curvature to compute momentum; label tracks; step through events. Measure curvature to estimate momentum.

**Build notes.** CERN open data event displays; SVG for simplified versions.

**Neighbors.** identification plate [pictorial]: identify by features · scatterplot [axis-plots]: measured properties · signal trace: detector signals

**Corpus examples.** [Lorentz force on charged particles in bubble chamber - HD.6D.635 (12000265314)](https://api.openverse.org/v1/images/1b62a0a8-be8c-40c7-942c-0ff6e0f081ed/thumb/); [File:Radon decay in a cloud chamber.jpg](https://api.openverse.org/v1/images/fba5af4a-e1bb-4dca-92ff-31ba1a8737f2/thumb/) (2 corpus records)

---

### radiation pattern diagram

**Tier:** specialist · **Data shape:** geographic or celestial space · **Task:** read off a value

**Encodes.** How strongly an antenna (or loudspeaker or microphone) radiates or receives in each direction, as a polar plot of gain against angle.

**Use when.** An electrical engineering, physics or audio student is comparing antennas or microphones (omnidirectional, cardioid). Good for physics students exploring wave interference and directional antennas.

**Avoid when.** Frequency response is the question (use a bode plot). Polar plots in dB can confuse; explain logarithmic scale.

**Visual grammar.** Polar axes in degrees; gain in dB rings; main lobe and side lobes; separate azimuth and elevation planes. Label main lobe and beamwidth.

**Interactions.** Change antenna parameters and see lobes change; rotate a 3D pattern.

**Build notes.** Plotly barpolar or scatterpolar; Three.js for 3D.

**Neighbors.** smith chart [axis-plots]: impedance matching · range card [drawings]: polar sectors · stereonet: directions on a sphere · line chart [axis-plots]: gain against angle in Cartesian form

**Corpus examples.** [Dipole T Antenna](https://api.openverse.org/v1/images/b67a9685-0e03-47df-9910-a2a9bffe7a50/thumb/); [Monopole and image antenna](https://api.openverse.org/v1/images/81c77aac-d9e9-4471-ba8a-6c3f3df76716/thumb/); [Ground dipole ELF antenna](https://api.openverse.org/v1/images/15039be9-c3dc-4fab-ac6f-a4be9a99627a/thumb/) (5 corpus records)

---

### radiograph

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** identify / classify

**Encodes.** An X-ray image in which denser tissues absorb more radiation and appear brighter, showing internal structure in projection.

**Use when.** A medical, dental or veterinary student is learning to read imaging; also as precedent for projection imaging. Good for anatomy courses linking images to structures.

**Avoid when.** Soft-tissue detail or slices are needed (CT or MRI). Projection overlaps structures; interpret carefully.

**Visual grammar.** Greyscale image; orientation markers (L, R); annotations with arrows. Use annotations sparingly.

**Interactions.** Window and level adjustment; annotation overlays; quiz on landmarks. Toggle labels on and off for self-testing.

**Build notes.** Cornerstone.js or OHIF for medical images; DICOM handling.

**Neighbors.** anatomical illustration [pictorial]: labelled structure · cross-section [drawings]: slice views · odontogram: dental charting · identification plate [pictorial]: comparing examples

**Corpus examples.** [A knee joint, viewed through x-ray. Photoprint from radiograph after Sir Arthur Schuster, 1896.](https://api.openverse.org/v1/images/b40e1840-4628-4fef-9871-6b2a8087e601/thumb/); [Light emitted by RÃ¶ntgen Ray Tubes: the letters 'X' and 'D'. Photoprint from radiograph, by James Wimshurst, ](https://api.openverse.org/v1/images/26f75c18-f08a-4203-9f70-5c5a5b8aa6ab/thumb/); [Light emitted by RÃ¶ntgen Ray Tubes: the letter 'X' and shapes. Photoprint from radiograph, by James Wimshurst](https://api.openverse.org/v1/images/572429dc-cab6-472e-821d-4e3b1d8def14/thumb/) (8 corpus records)

---

### snellen chart

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** read off a value
**Also called:** ishihara plate

**Encodes.** Rows of letters (optotypes) decreasing in size, read at a fixed distance to measure visual acuity; Ishihara plates test colour vision with coloured dot patterns.

**Use when.** A vision science or health student is learning acuity or colour-vision testing, or designing perception experiments. Good for perception experiments and accessibility awareness.

**Avoid when.** Field of vision is the question (use a visual field chart). Screen tests are approximate; calibrate distance and size.

**Visual grammar.** Rows of letters with acuity labels (20/20 or 6/6); calibrated sizes. Use high contrast black on white.

**Interactions.** On-screen calibration by screen size and distance; simulate low vision or colour blindness.

**Build notes.** Size letters by visual angle; colour-blindness simulation with matrix filters.

**Neighbors.** visual field chart: field defects · assessment scale: ordered levels · identification plate [pictorial]: visual tests

**Corpus examples.** [Snellen chart](https://api.openverse.org/v1/images/997b3563-bdca-4eda-b6c0-f9fd8acff9fe/thumb/); [File:1606 Snellen Chart-02.jpg](https://api.openverse.org/v1/images/a1a513ca-f3a5-4d81-a827-451a95fa7359/thumb/); [Snellen chart in North American standard](https://api.openverse.org/v1/images/31c30b0f-f996-4207-a311-c1303741d9e6/thumb/) (22 corpus records)

---

### spray chart

**Tier:** specialist · **Data shape:** physical structure / layout, quantities by category · **Task:** record / transcribe
**Also called:** wagon wheel chart

**Encodes.** Where events happened on a field or court, such as every batted ball in baseball or every shot in basketball, plotted as points on a diagram of the playing area; wagon wheel charts show cricket shots as lines from the batter.

**Use when.** A sports analytics or statistics student is studying spatial tendencies of players or teams. Good for statistics students analysing sports data with real public datasets.

**Avoid when.** Totals by zone are enough (use a bar chart or heatmap). Point overlap hides density; add transparency or binning.

**Visual grammar.** Field outline to scale; points coloured by outcome; zones optional. Use outcome colours with a legend.

**Interactions.** Filter by player, outcome or game; toggle a density heatmap.

**Build notes.** SVG field with points from data (Statcast, NBA shot data).

**Neighbors.** heatmap [grids-tables]: density by zone · playbook diagram [node-link]: planned movement · scatterplot [axis-plots]: points by two variables

**Corpus examples.** [Spray Chart](https://api.openverse.org/v1/images/85dfb4d7-1a9f-43b1-9b0a-52540991bd3f/thumb/); [1963. David Knowlton, project clerk, tallies up the acreage on a spray progress report. Western hemlock looper](https://api.openverse.org/v1/images/72dc38d7-a502-4ed4-9185-851c3afa5763/thumb/); [1974. Charts of Acreages and Ownerships sprayed in the 1974 Douglas-fir tussock moth OR/WA/ID control project.](https://api.openverse.org/v1/images/3df3fc85-156b-4a51-ab77-b12a87087a6a/thumb/) (22 corpus records)

---

### stereonet

**Tier:** specialist · **Data shape:** geographic or celestial space · **Task:** read off a value

**Encodes.** Orientations of planes and lines (geological bedding, faults, crystal faces) projected onto a circle, so they can be plotted, compared and rotated.

**Use when.** A structural geology or crystallography student is analysing orientation data. Good for geology field courses analysing fault and bedding orientations.

**Avoid when.** A map of locations is needed (use a geological map). Projection types differ; state equal-area or equal-angle.

**Visual grammar.** Equal-area or equal-angle net; great circles for planes; points for poles and lines; density contours. Use consistent symbols for poles and planes.

**Interactions.** Enter strike and dip to plot; rotate data; contour densities. Rotate data to restore tilted bedding.

**Build notes.** mplstereonet in Python; SVG for interactive versions.

**Neighbors.** mohr's circle [axis-plots]: stress geometry · hodograph [axis-plots]: vector directions · geological map [maps]: where measurements were taken · radiation pattern diagram: polar plots

**Data forms.** Stereonet, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Stereonet](https://api.openverse.org/v1/images/f2d3a00d-c08b-4e4f-bc4a-68c4238121c4/thumb/); [Stereonet rock plane](https://api.openverse.org/v1/images/219f5f98-53a7-4ce6-a495-a8235d2d9a6b/thumb/); [Quartz c-axis scatter plot](https://api.openverse.org/v1/images/0756ecc0-b180-4329-9e0e-99d3d47619d2/thumb/) (14 corpus records)

---

### visual field chart

**Tier:** specialist · **Data shape:** physical structure / layout, measured signal · **Task:** read off a value

**Encodes.** Sensitivity across the visual field from perimetry tests, as a polar map with grey levels or numbers, showing blind spots and field loss.

**Use when.** A vision science, optometry or neuroscience student is interpreting visual field defects and relating them to lesions in the visual pathway. Good for neuroscience courses linking anatomy to perception.

**Avoid when.** Visual acuity is the question (use a Snellen chart). Clinical interpretation requires training; teaching use only.

**Visual grammar.** Polar grid in degrees; left and right eyes separate; grey scale or decibel values; blind spot marked. Use consistent grey scales and label eyes.

**Interactions.** Link a lesion site on a brain diagram to the predicted field loss. Simulate field loss on a sample image.

**Build notes.** SVG polar plot.

**Neighbors.** audiogram: hearing equivalent · snellen chart: acuity · anatomical illustration [pictorial]: the visual pathway · body diagram [pictorial]: locations on the body

**Corpus examples.** [Papers by academic discipline by year (visualization of studies in OpenAlex)](https://api.openverse.org/v1/images/a85bdf93-28bc-4dc4-b6f7-df4a12767c0b/thumb/); [20120213-NodeXL-Twitter-#tableau-network graph](https://api.openverse.org/v1/images/9dab3d8f-b96e-4085-8e00-723bc5f8ffc0/thumb/); [Форма Обмундирования и Знаки Различия Германской Армии Uniforms and Insignia of the German Army F.P. Konov I.A](https://api.openverse.org/v1/images/43b818a9-8d82-4b56-a6fc-102059276582/thumb/) (6 corpus records)

---

### astrolabe

**Tier:** precedent · **Data shape:** cycles & periodicity, geographic or celestial space · **Task:** read off a value

**Encodes.** A hand-held model of the sky: a stereographic projection of the celestial sphere on brass plates, with a rotating star map (rete) over a latitude plate, used to tell time, find stars and solve astronomical problems.

**Use when.** As inspiration for interactive tools that compute by rotation and alignment, or in history of science and astronomy courses. Valuable for history of science and Islamic science courses showing scientific instruments as computers.

**Avoid when.** Modern sky positions are needed quickly (use a star chart).

**Visual grammar.** Mater with hour scale; latitude plate with altitude and azimuth lines; rotating rete with star pointers and ecliptic ring; alidade on the back.

**Interactions.** Rotate the rete to set the time and see stars rise and set; switch latitude plates.

**Build notes.** SVG layers with stereographic projection math; rotate groups with drag.

**Neighbors.** star chart [maps]: flat sky map · volvelle: paper rotating discs · equatorium: planet positions · nomogram [axis-plots]: computation by alignment

**Corpus examples.** [Astrolabe, 18th century](https://api.openverse.org/v1/images/5299fa47-2509-40f2-a6de-16aa627c0fee/thumb/); [How to use an astrolabe](https://api.openverse.org/v1/images/d4c9b38f-2b7f-4158-aacf-da1b50a84aed/thumb/); [Planispheric Astrolabe Similar in Style to Those of Egnazio Danti](https://api.openverse.org/v1/images/82a5a633-2a2b-4ca2-9c30-1fdb686b22c8/thumb/) (208 corpus records)

---

### cipher wheel

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** Two concentric alphabet rings that rotate relative to each other to encrypt and decrypt a shift (Caesar) cipher.

**Use when.** A student is learning basic cryptography or modular arithmetic. Good for introducing cryptography concepts to younger students or in outreach.

**Avoid when.** Modern encryption. Easily broken; useful for showing why stronger ciphers are needed.

**Visual grammar.** Outer plaintext ring; inner ciphertext ring; a key indicator. Use clear letters and a visible key indicator.

**Interactions.** Rotate to set the key; type a message and see it encrypted letter by letter. Brute-force all 25 shifts to show weakness.

**Build notes.** SVG rings; JS string mapping.

**Neighbors.** volvelle: general rotating discs · vigenere tableau [grids-tables]: polyalphabetic lookup grid · code reference chart [notation]: encodings · table [grids-tables]: letter frequency tables

**Corpus examples.** [Cipher wheel from Gabriel de Collange's translation of Polygraphiae Libri VI by Johannes Trithemius (1462-1516](https://api.openverse.org/v1/images/d3ab1022-c986-4fab-af9f-185167a79660/thumb/) (1 corpus records)

---

### equatorium

**Tier:** precedent · **Data shape:** cycles & periodicity · **Task:** read off a value

**Encodes.** A medieval instrument that models planetary positions with movable discs and threads based on Ptolemaic geometry, replacing tedious calculation.

**Use when.** As inspiration in history of science, or for physical-model style interactives of complex motion. Good for history of astronomy lessons on Ptolemaic models before Copernicus.

**Avoid when.** Accurate modern ephemerides are needed. Models are geocentric; clarify historical context.

**Visual grammar.** Deferent and epicycle discs; scales in degrees; a thread for the line of sight. Label deferent and epicycle clearly.

**Interactions.** Set a date and move the epicycle to find a planet's longitude. Compare predicted positions to modern data.

**Build notes.** SVG with rotating circles. SVG with rotation transforms.

**Neighbors.** orrery: mechanical solar system · astrolabe: sky instrument · volvelle: paper rotating discs

**Corpus examples.** [Equatorium](https://api.openverse.org/v1/images/c4ec80f5-ef54-4ebf-9cb3-c35a394234f4/thumb/); [MHS 49847 Astrolabe and Equatorium](https://api.openverse.org/v1/images/f3e70e8d-ac27-450e-b244-6a3f9b2a51ab/thumb/); [Albion, astrolabio equatorium, 1350-1450 ca. (roma, osservatorio astronomico copernicano)](https://api.openverse.org/v1/images/21cc6bda-abe5-4e4c-a1a4-57b453ca39ec/thumb/) (5 corpus records)

---

### luopan diagram

**Tier:** precedent · **Data shape:** correspondence system, geographic or celestial space · **Task:** read off a value

**Encodes.** The Chinese geomantic compass: concentric rings around a magnetic needle listing directions, trigrams, stems and branches, and stars used in feng shui.

**Use when.** As precedent in anthropology, history of science or design for dense concentric correspondence systems. Useful as precedent for dense, layered circular information displays.

**Avoid when.** Navigational accuracy is needed. Needs cultural context; avoid presenting as science.

**Visual grammar.** Many concentric rings of characters; a central needle; a square base plate with crosshairs. Keep ring labels readable with sufficient spacing.

**Interactions.** Rotate to a direction and highlight the corresponding entry in each ring. Highlight entries by direction.

**Build notes.** SVG concentric text rings.

**Neighbors.** volvelle: rotating correspondences · mandala diagram [cosmological]: concentric cosmology · geomantic figure chart [cosmological]: divinatory correspondences · stereonet: directions on a circle

**Corpus examples.** [Feng Shui master's Luopan](https://api.openverse.org/v1/images/215119bc-0747-4b1c-ad86-64971cbb3553/thumb/); [Luopan](https://api.openverse.org/v1/images/1d049926-a881-4f50-8a66-6f3b667fc3ff/thumb/); [Luopan-bagua1](https://api.openverse.org/v1/images/4897fb39-2ec8-45ec-b6e0-8acf06abb9e0/thumb/) (12 corpus records)

---

### nocturnal instrument

**Tier:** precedent · **Data shape:** cycles & periodicity · **Task:** read off a value

**Encodes.** A dial for telling time at night from the rotation of the Big Dipper's pointer stars around Polaris.

**Use when.** As inspiration for tools that read time or state from a rotating reference. Useful as inspiration for interactive tools based on rotation and alignment.

**Avoid when.** Practical timekeeping. Accuracy limited; it is a historical tool.

**Visual grammar.** Outer date ring; inner hour ring; a long arm aligned with the stars. Mark date and hour rings clearly.

**Interactions.** Rotate to the date, align the arm, read the hour. Show star positions changing over a night.

**Build notes.** SVG rings with drag rotation.

**Neighbors.** sundial face: daytime equivalent · volvelle: rotating discs · star chart [maps]: the sky · astrolabe: related sky instrument

**Corpus examples.** [Measuring Time By Night](https://api.openverse.org/v1/images/2d18ca52-02ac-4c1a-95ee-1f1e8cd0d35f/thumb/) (1 corpus records)

---

### orrery

**Tier:** precedent · **Data shape:** physical structure / layout, cycles & periodicity · **Task:** explain a mechanism
**Also called:** armillary sphere

**Encodes.** A mechanical model of the solar system in which planets orbit the Sun at relative speeds (not to scale); armillary spheres model the celestial sphere with rings.

**Use when.** An astronomy student is explaining orbits, retrograde motion, seasons or planetary alignment. Effective for explaining seasons, planetary periods and retrograde motion interactively.

**Avoid when.** Accurate distances matter (show scale explicitly or use a log scale). Not to scale; state this clearly to avoid misconceptions.

**Visual grammar.** Sun at centre; orbits as circles; planets with relative periods; a date readout. Use consistent orbital colours and label planets.

**Interactions.** Play and speed up time; follow a planet's view from Earth to show retrograde loops.

**Build notes.** SVG or Three.js with orbital periods; astronomy-engine for real positions.

**Neighbors.** eclipse diagram [pictorial]: sun-moon-earth geometry · equatorium: computed positions · star chart [maps]: the sky from Earth

**Corpus examples.** [Armillary sphere, 18th Century](https://api.openverse.org/v1/images/f8c67495-4830-4636-87ea-183747894ef6/thumb/); [Antonio Santucci's Armillary Sphere - detail](https://api.openverse.org/v1/images/363410b2-ccd2-43bf-82ad-8cff4b97100c/thumb/); [Armillary Sphere by Dorney Lake](https://api.openverse.org/v1/images/305bcbf7-b666-4da0-b0aa-1cb0eb37b587/thumb/) (6 corpus records)

---

### slide rule scale

**Tier:** precedent · **Data shape:** correlation / multivariate · **Task:** read off a value

**Encodes.** Logarithmic scales on sliding rulers, so adding lengths multiplies numbers; additional scales handle roots, trigonometry and logs.

**Use when.** As inspiration for teaching logarithms, or for interactive tools that compute by sliding alignment. Effective for teaching logarithms and significant figures, since precision is limited by reading the scale.

**Avoid when.** Precision is required. Requires understanding of logarithms; introduce gradually.

**Visual grammar.** Log-spaced ticks with labels; C and D scales; a cursor line. Use clear logarithmic tick spacing with labels.

**Interactions.** Drag the slide and cursor to multiply; show the log addition behind it. Show the addition of log lengths visually as the slide moves.

**Build notes.** SVG log scales with drag. Pure SVG; log10 for positions.

**Neighbors.** nomogram [axis-plots]: alignment calculator · volvelle: rotating scales · astrolabe: instrument calculation

**Corpus examples.** [Slide Rule](https://api.openverse.org/v1/images/47e8c0e9-a332-45aa-85c8-2b026009cfc0/thumb/); [Improvised circular slide rule](https://api.openverse.org/v1/images/de58e28b-76eb-47a8-bce2-10e0e38f382d/thumb/); [Carpenter's Slide Rule by S. A. Jones](https://api.openverse.org/v1/images/5a9cae88-7cad-4dbc-b408-3dcf2454355e/thumb/) (15 corpus records)

---

### sundial face

**Tier:** precedent · **Data shape:** cycles & periodicity · **Task:** read off a value
**Also called:** diptych dial

**Encodes.** Time of day from the shadow of a gnomon falling on hour lines laid out for a given latitude; portable diptych dials fold flat.

**Use when.** As inspiration or in a physics or astronomy lesson: explaining the Sun's apparent motion, latitude, or how geometry becomes a clock. Good for hands-on physics projects building a sundial for your latitude.

**Avoid when.** Accurate timekeeping is needed. Solar time differs from clock time; explain the equation of time and time zones.

**Visual grammar.** Hour lines radiating at computed angles; the gnomon at latitude angle; a date line or equation-of-time correction. Mark hour lines with labels and the noon line clearly.

**Interactions.** Set latitude and date and see the shadow move through the day.

**Build notes.** SunCalc for sun position; SVG geometry.

**Neighbors.** shadow study [drawings]: shadows on buildings · astrolabe: astronomical instrument · eclipse diagram [pictorial]: sun geometry · orrery: solar system motion

**Corpus examples.** [The Sundial of Mamaia (AP4P0903 1PS)](https://api.openverse.org/v1/images/e6a85777-4d58-45ad-a22d-600f0566f2d6/thumb/); [Sundial beside Rhu Parish Church](https://api.openverse.org/v1/images/29b72f49-465c-4819-b7b9-3afce18d21d7/thumb/); [Sundial on Johnstone Castle](https://api.openverse.org/v1/images/1209a121-b7e6-48f6-b201-05dec0caca7d/thumb/) (11 corpus records)

---

### volvelle

**Tier:** precedent · **Data shape:** cycles & periodicity, correspondence system · **Task:** read off a value

**Encodes.** A lookup between two or more circular scales: rotating paper discs, pinned at the centre, align values on one ring with values on another, computing moon phases, calendars, ciphers or correspondences.

**Use when.** As inspiration: a student needs to explore a cyclic correspondence by turning it rather than reading a table (the circle of fifths, a Caesar cipher, time zones, seasons against the Earth's orbit, phases of the cell cycle).

**Avoid when.** The relationship is not cyclic, or all pairings must be seen at once (use a table or matrix).

**Visual grammar.** Concentric rings, each a labelled scale; a pointer or window marking the current alignment; a fixed outer reference ring.

**Interactions.** This is the interactive form: drag to rotate a ring; snap to discrete positions; show the current reading in plain text beside the dial.

**Build notes.** SVG rings as groups rotated by a state angle; pointer events for dragging; degrees per step = 360 / n.

**Neighbors.** cipher wheel: a two-ring volvelle for one job · astrolabe: a volvelle with a sky projection · slide rule scale: the same alignment idea on a straight line · cycle diagram [node-link]: a static repeating process

**Corpus examples.** [MHS 45127 Astrolabe and Astrological Volvelle](https://api.openverse.org/v1/images/2d2303a9-7fae-42cb-a616-9c491d26f78f/thumb/); [MHS 47367 Astrolabe with Astronomical Volvelle](https://api.openverse.org/v1/images/0666abdf-58b8-423b-b7b7-d9d72f966a67/thumb/); [Cipher volvelle on toilet paper created by Charles J. Mendelsohn for his use while studying Aloys Meister's Di](https://api.openverse.org/v1/images/48ce547a-9bea-4e59-b41e-33bb02a82c4d/thumb/) (23 corpus records)

---
