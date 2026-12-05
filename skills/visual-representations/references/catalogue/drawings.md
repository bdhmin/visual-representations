# Spatial plans and technical drawings

Scaled drawings of a physical object, building or site.

16 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** cross-section, evacuation plan, exploded view, floor plan, plan drawing
- **Specialist:** crime scene sketch, framing plan, geological section, orthographic projection, patent drawing, range card, reflected ceiling plan, shadow study, stage plot
- **Precedent:** lines plan, muqarnas plan

---

### cross-section

**Tier:** core · **Data shape:** physical structure / layout · **Task:** explain a mechanism
**Also called:** cross section, cross-section drawing, sectional diagram

**Encodes.** An object, building, organism or landscape as if sliced, revealing internal layers and parts and their thicknesses.

**Use when.** A student needs to show what is inside: layers of the Earth, a volcano, a leaf, skin, a building's floors, a battery, a heart. Effective for science lessons where internal layers explain function (skin, leaves, Earth's interior).

**Avoid when.** How parts fit together in assembly matters (use an exploded view); the overall exterior form matters (use an illustration).

**Visual grammar.** A cut plane shown on a key view; hatching or colour for cut materials; labels with leader lines; scale or 'not to scale' note.

**Interactions.** Drag the cut plane through the object; toggle labels; quiz labels.

**Build notes.** SVG layers; Three.js clipping planes for 3D models.

**Neighbors.** exploded view: parts separated · anatomical illustration [pictorial]: body structures · geological section: layers of rock · floor plan: horizontal cut

**Data forms.** Slice viewer in `references/forms/space.md`

**Corpus examples.** [Cross-section drawing by Thomas U. Walter for the dome of the United States Capitol building, circa, 1859](https://api.openverse.org/v1/images/8923f63e-af22-4908-8342-eb90d2a07f6e/thumb/); [Cross Section of a Face](https://api.openverse.org/v1/images/bd765360-2d7a-4a69-88f3-74ed0e16bcbf/thumb/); [Cross section of maize, a C4 plant.](https://api.openverse.org/v1/images/f9e84650-01ef-4ea2-9f3b-a8770b5ad019/thumb/) (61 corpus records)

---

### evacuation plan

**Tier:** core · **Data shape:** physical structure / layout · **Task:** locate / navigate, trace a path or flow
**Also called:** escape plan, egress plan

**Encodes.** A simplified floor plan with a 'you are here' marker, escape routes, exits, extinguishers and assembly points.

**Use when.** A student is designing safety signage or studying wayfinding and emergency design. Useful in design or psychology courses on emergency behaviour and signage comprehension.

**Avoid when.** Full architectural detail is needed. North-up orientation can confuse; orient the plan to the viewer's facing direction.

**Visual grammar.** Simplified walls; green route arrows; standard safety symbols; a you-are-here marker; oriented to the viewer's position. Use high-contrast green routes and standard ISO 7010 symbols.

**Interactions.** Choose a starting room and show the nearest exit route. Simulate blocked exits and recompute routes.

**Build notes.** SVG floor plan with a shortest-path overlay. Compute shortest paths with a simple grid or graph algorithm.

**Neighbors.** floor plan: full layout · wayfinding system [interface-patterns]: signage systems · transit map [maps]: route clarity

**Corpus examples.** [KSC-2010-4662](https://images-assets.nasa.gov/image/KSC-2010-4662/KSC-2010-4662~thumb.jpg); [KSC-2010-4661](https://images-assets.nasa.gov/image/KSC-2010-4661/KSC-2010-4661~orig.jpg); [Do You Know Where Your Valves Are?](https://api.openverse.org/v1/images/4bfb1544-39ea-4755-9fcc-46feaaaf2958/thumb/) (3 corpus records)

---

### exploded view

**Tier:** core · **Data shape:** physical structure / layout · **Task:** make or assemble, explain a mechanism

**Encodes.** An assembly with its parts pulled apart along their assembly axes, so every part and its position and order of assembly are visible.

**Use when.** A student is explaining how a device is made or assembled (a pen, an engine, a phone, a microscope), writing assembly instructions, or reverse-engineering an object. Effective for reverse-engineering projects where students disassemble a device and document it.

**Avoid when.** Internal layers of one solid object are the point (use a cross-section).

**Visual grammar.** Parts aligned on axes; dashed lines showing where they join; numbered callouts keyed to a parts list; consistent projection (often isometric).

**Interactions.** A slider that explodes and reassembles the object; click a part to name it; step-by-step assembly.

**Build notes.** SVG with transforms for 2D; Three.js with animated offsets for 3D models.

**Neighbors.** cross-section: internal layers · orthographic projection: precise views for manufacturing · patent drawing: illustrating an invention · wiring diagram [schematics]: electrical assembly

**Data forms.** Exploded view, Isometric drawing in `references/forms/process.md`

**Corpus examples.** none with a public image (10 corpus records)

---

### floor plan

**Tier:** core · **Data shape:** physical structure / layout · **Task:** locate / navigate, plan / schedule

**Encodes.** A building level seen from above as if cut horizontally at about 1.2 m: walls, doors, windows, rooms and fixtures to scale.

**Use when.** A student is designing or describing a space (a classroom layout, a lab, a museum exhibit, a home), studying architecture, or mapping where activities happen in a building. Students analysing how classroom layout affects interaction, or designing exhibit flow, benefit from editable plans.

**Avoid when.** Heights and vertical relations matter (use a cross-section); the space is outdoors at landscape scale (use a plan drawing or map). Non-specialists struggle with architectural symbols; label clearly.

**Visual grammar.** Thick cut walls; door swings; window symbols; room names and areas; dimensions; scale bar and north arrow.

**Interactions.** Click rooms for details; drag furniture; toggle layers; route between rooms.

**Build notes.** SVG with rooms as named polygons; floor-plan editors such as react-planner.

**Neighbors.** plan drawing: site or landscape plan · cross-section: vertical cut · evacuation plan: escape routes · reflected ceiling plan: the ceiling

**Corpus examples.** [homeplace first floor plan](https://api.openverse.org/v1/images/bf88e394-7d59-4dfd-9738-4491ab085cb7/thumb/); [Urbane Apts / One Bedroom Floor Plan / Adams](https://api.openverse.org/v1/images/a39c82b1-0eea-4995-906e-3d78c4d68992/thumb/); [Hand Drawn Floor Plan of a Bedroom](https://upload.wikimedia.org/wikipedia/commons/thumb/8/86/BedroomHandDrawnPlan.jpg/1280px-BedroomHandDrawnPlan.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail) (317 corpus records)

---

### plan drawing

**Tier:** core · **Data shape:** physical structure / layout · **Task:** locate / navigate
**Also called:** plan

**Encodes.** A scaled top-down view of a site, garden, landscape or object, showing layout and dimensions; floor plans are one kind.

**Use when.** A student is laying out a site, a garden, a stage, an experiment setup, or a historical site plan. Useful for lab setup plans, field-site layouts, and garden designs in environmental projects.

**Avoid when.** Interiors of buildings are the focus (use a floor plan); heights matter (use a cross-section). Missing scale makes plans misleading; always include a scale bar.

**Visual grammar.** Scale and north arrow; outlines of features; labels and dimensions; hatching for materials. Use line weight to show hierarchy: heavy for main features, light for details.

**Interactions.** Measure distances; toggle features; overlay on an aerial photo. Click features for notes and photos from the site.

**Build notes.** SVG; Leaflet with an image overlay for site plans.

**Neighbors.** floor plan: building interiors · permaculture zone map [maps]: site zoning · orthographic projection: multiple views of an object · reference map [maps]: geographic base

**Corpus examples.** [Plan of Chicago, Plate 63, Plan of a Proposed Park](https://www.artic.edu/iiif/2/d06f6bb3-018a-b1de-7e9e-b5ff2986e974/full/600,/0/default.jpg); [Plan of Chicago, Plate 62, Plan of a Proposed Park](https://www.artic.edu/iiif/2/d1deec73-ddb8-5a01-2992-af2ceb20c60b/full/600,/0/default.jpg); [Phryne before Her Judges](https://openaccess-cdn.clevelandart.org/2013.249/2013.249_web.jpg) (160 corpus records)

---

### crime scene sketch

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** record / transcribe
**Also called:** collision diagram

**Encodes.** A measured plan of a scene recording positions of evidence and objects, with measurements from fixed reference points; collision diagrams show vehicle paths and impact points.

**Use when.** A forensic science or criminal justice student is learning scene documentation, or reconstructing an event spatially. Useful for forensic science or law courses analysing how documentation affects interpretation.

**Avoid when.** A narrative of events matters more than positions (use a timeline). Sketches are selective; note what was not recorded.

**Visual grammar.** Plan view; numbered evidence markers; measurements; legend; north arrow; 'not to scale' if rough. Include measurement baselines and a legend.

**Interactions.** Click markers for evidence details; toggle measurements. Toggle between sketch and photographs.

**Build notes.** SVG with numbered markers.

**Neighbors.** floor plan: architectural layout · excavation plan [maps]: recording a site · timeline [time-sequence]: sequence of events · evacuation plan: annotated floor plans

**Corpus examples.** [The Process Of Creating a Crime Scene Sketch](https://api.openverse.org/v1/images/cff1d125-5200-4b78-a825-188ed92ecd0d/thumb/); [Crime Scene drawing](https://api.openverse.org/v1/images/927d3b3a-b2e7-4aa3-baeb-b0643a775889/thumb/); [1890 Bathurst Collision Diagram made on Paint](https://api.openverse.org/v1/images/a69ce15a-3010-42af-ab07-1e96a68fec1b/thumb/) (14 corpus records)

---

### framing plan

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** The structural members (joists, beams, studs, rafters) of a floor, wall or roof, with sizes and spacing, as a plan.

**Use when.** A construction or architecture student is designing or building a timber structure. Useful in design-build projects (tiny houses, sheds) to plan cutting lists and costs.

**Avoid when.** Finished room layout matters (use a floor plan). Structural sizing requires engineering checks; diagrams alone are not enough.

**Visual grammar.** Members as lines or rectangles; spacing dimensions; member sizes; openings and headers. Show member spacing consistently and label sizes.

**Interactions.** Change spacing and recompute members; hover for loads. Generate a cutting list from the plan.

**Build notes.** SVG generated from member lists.

**Neighbors.** floor plan: rooms · brick bond diagram [craft]: masonry patterns · cross-section: wall section · exploded view: assembly

**Corpus examples.** [Saint Joseph Church (Port Huron, Michigan) - Donaldson and Meier roof and roof framing plan](https://api.openverse.org/v1/images/41ad0e7b-9935-4338-a9df-ec43dfac213a/thumb/); [Google's Master Plan](https://api.openverse.org/v1/images/f31e2baa-fb8c-42bd-b7e3-1e749c272baa/thumb/); [Google Master Plan (frame 2)](https://api.openverse.org/v1/images/64d576cf-6f50-47d2-88b6-1287ca3dbe96/thumb/) (4 corpus records)

---

### geological section

**Tier:** specialist · **Data shape:** physical structure / layout, events in time · **Task:** read off a value
**Also called:** stratigraphic column

**Encodes.** A vertical slice through the ground showing rock layers, faults and folds; a stratigraphic column shows the sequence of layers at one location with thickness and lithology.

**Use when.** A geology or earth science student is interpreting the history of rock layers, the principle of superposition, or subsurface structure; archaeology uses the same idea for trench sections. Field course students can construct sections from maps, a classic exercise in spatial reasoning.

**Avoid when.** The surface pattern is the question (use a geological map).

**Visual grammar.** Horizontal distance and depth with vertical exaggeration stated; standard lithology patterns; layer ages; faults as lines.

**Interactions.** Click layers for age and rock type; animate deposition and faulting through time.

**Build notes.** SVG polygons with pattern fills.

**Neighbors.** geological map [maps]: the surface view · cross-section: general cutaway · pollen diagram [axis-plots]: proxies down a core

**Corpus examples.** [Stratigraphy of Ashfall Fossil Beds (Nebraska, USA)](https://api.openverse.org/v1/images/725e1b80-c891-4b56-9249-ab9adb203c22/thumb/); [Stratigraphic Section Column of Mesozoic Rocks in the Western Siberian Basin.](https://api.openverse.org/v1/images/b03887a6-16c2-47da-9a02-5c385a52dfd4/thumb/); [Wealden Supergroup spinosaurids map](https://api.openverse.org/v1/images/92d28205-a62d-4e11-a7ad-20c903b3242f/thumb/) (4 corpus records)

---

### orthographic projection

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** An object drawn in several aligned 2D views (front, top, side) with no perspective, so exact dimensions can be measured; isometric views often accompany them.

**Use when.** An engineering, design or architecture student is specifying a part for manufacture or learning technical drawing. Useful for 3D printing or maker projects where students must specify dimensions precisely.

**Avoid when.** A general audience needs to understand form quickly (use an isometric or perspective illustration). First-angle and third-angle conventions differ by region; state which is used.

**Visual grammar.** Views aligned in first- or third-angle arrangement; hidden lines dashed; centre lines; dimensions and tolerances; title block. Keep views aligned so features project across.

**Interactions.** Rotate a 3D model and see which view corresponds; highlight a feature across views.

**Build notes.** CAD exports to SVG; Three.js orthographic cameras. OpenSCAD and FreeCAD export orthographic views.

**Neighbors.** exploded view: assembly · cross-section: internal cut · patent drawing: formal illustration

**Data forms.** Isometric drawing in `references/forms/process.md`

**Corpus examples.** [Gloster Gladiator 3-view line drawing](https://api.openverse.org/v1/images/f17991d7-ad8a-4bc6-bdea-e912ddf9f3bc/thumb/); [Hawker Hotspur 3-view line drawing](https://api.openverse.org/v1/images/ab771610-1ecd-4904-b12d-7806fc75b300/thumb/); [Academ RegularOctahedron UnchangedCrossSectionsByOneThirdOrQuarterTurn](https://api.openverse.org/v1/images/0b7bf899-33b8-438b-a8cd-75dfc1510595/thumb/) (5 corpus records)

---

### patent drawing

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** explain a mechanism

**Encodes.** Formal black-and-white line drawings of an invention with numbered parts referenced in the text, following patent office rules.

**Use when.** A student is documenting an invention, studying historical inventions, or wants a clean numbered-part style. Students in entrepreneurship or engineering design courses can document inventions clearly.

**Avoid when.** Colour or shading conveys meaning. Overly artistic drawings break patent rules; keep it simple and clean.

**Visual grammar.** Black line art; reference numerals with lead lines; figure numbers; multiple views. Use consistent line weight and place numerals outside the object where possible.

**Interactions.** Hover numerals to show part names from the text. Link each numeral to a short description panel.

**Build notes.** SVG; Google Patents has historical examples. SVG with numbered callouts generated from a parts list.

**Neighbors.** exploded view: assembly order · orthographic projection: measured views · cross-section: internal view

**Corpus examples.** [Gretsch guitar patent Drawing from 1941](https://api.openverse.org/v1/images/dd54dc32-f95f-4217-896d-ca4af7613b3f/thumb/); [Banjo patent Drawing from 1883](https://api.openverse.org/v1/images/d4062230-0de9-4677-89fb-5d5e1f6aa5a0/thumb/); [Ukulele Patent Drawing from 1928](https://api.openverse.org/v1/images/0fd58d86-c3d0-4575-8582-78650b7cc6eb/thumb/) (19 corpus records)

---

### range card

**Tier:** specialist · **Data shape:** geographic or celestial space, physical structure / layout · **Task:** record / transcribe

**Encodes.** A sketch from one position showing sectors, distances and reference points in the surrounding area, used in military fieldcraft; a precedent for viewer-centred maps.

**Use when.** A student is learning field observation or wants a viewer-centred spatial record (an ecology observation point). Also applicable to wildlife observation or birdwatching, recording sightings from a fixed point.

**Avoid when.** A map independent of viewpoint is needed (use a reference or topographic map). Viewer-centred maps are hard to merge with other maps; record bearings.

**Visual grammar.** Position at the centre or bottom; sector lines; range arcs; labelled reference points. Use consistent sector angles and distance rings.

**Interactions.** Hover reference points for distance and bearing. Click a sector to log observations.

**Build notes.** SVG polar layout.

**Neighbors.** topographic map [maps]: terrain · radiation pattern diagram [instruments]: polar spatial plots · plan drawing: site layout · spray chart [instruments]: events located on a field

**Corpus examples.** [Long Range Card Reader PERCo SAAT-I801M](https://api.openverse.org/v1/images/081fa7d5-3603-43f1-8e32-b283a70c0aa7/thumb/); [Moocopoly](https://api.openverse.org/v1/images/a3592b68-9bb1-425c-b1b3-40f1eed05d6c/thumb/) (1 corpus records)

---

### reflected ceiling plan

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** The ceiling of a room drawn as if reflected in a mirror on the floor: lights, vents, sprinklers, ceiling heights and grids aligned with the floor plan.

**Use when.** An architecture or interior design student is coordinating lighting and services. Students in lighting design or interior architecture use it to plan light levels and fixture placement.

**Avoid when.** Floor-level layout is the question (use a floor plan). Beginners find the mirror convention confusing; explain it explicitly.

**Visual grammar.** Ceiling grid; fixture symbols; heights noted; a legend. Use consistent symbols with a legend and show ceiling heights.

**Interactions.** Toggle between floor and ceiling plans; hover fixtures. Simulate light levels from fixtures on a linked floor plan.

**Build notes.** SVG layers aligned with the floor plan.

**Neighbors.** floor plan: floor level · door schedule [grids-tables]: itemised fixtures · riser diagram [schematics]: services · heatmap [grids-tables]: light level distribution

**Corpus examples.** [Kindergarten Addition Reflected Ceiling Plan](https://api.openverse.org/v1/images/925806e5-5e77-400f-a31a-808db9707566/thumb/); [San Lorenzo, Library, plan; reflected ceiling plan; stair, detail (recto) San Lorenzo, Ricetto, plan (verso)](https://api.openverse.org/v1/images/fef60408-67f1-489e-b4ad-3f41e0fd59b8/thumb/); [Palazzo Pontifici, Sala Regia, coffer panels, reflected ceiling plan (recto) blank (verso)](https://api.openverse.org/v1/images/b17d040e-fbd4-44a1-989a-489535f4755f/thumb/) (19 corpus records)

---

### shadow study

**Tier:** specialist · **Data shape:** physical structure / layout, cycles & periodicity · **Task:** read off a value
**Also called:** sun path diagram

**Encodes.** Shadows cast by buildings at chosen times and dates, often as a series of plans; sun path diagrams show the Sun's position across the sky through the day and year.

**Use when.** An architecture or urban planning student is checking how a building affects sunlight, siting solar panels, or explaining seasons. Good for physics and geography projects measuring shadows to estimate latitude or time.

**Avoid when.** Only the building layout matters (use a plan drawing). Shadow studies assume clear skies; note limitations for energy estimates.

**Visual grammar.** Plan with shadow polygons per time; sun path arcs per season; azimuth and altitude scales. Use consistent shading for shadows at each time and label times.

**Interactions.** Date and time sliders that move the sun and shadows.

**Build notes.** SunCalc for sun positions; Three.js shadows on a 3D model.

**Neighbors.** eclipse diagram [pictorial]: astronomical geometry · plan drawing: site layout · sundial face [instruments]: reading time from shadow · orrery [instruments]: solar system geometry

**Corpus examples.** [Shadow study of palm tree shadow, The Block at Orange, Orange CA](https://api.openverse.org/v1/images/23d33b7b-e526-4acd-a9b1-43bff6505b59/thumb/); [Shadow Study](https://api.openverse.org/v1/images/16ccdd9b-293b-4b19-bcb7-33c80d40432d/thumb/); [Tree shadow study](https://api.openverse.org/v1/images/b5493fbf-9760-4a8c-8c1e-ab7dea1a62ae/thumb/) (15 corpus records)

---

### stage plot

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** plan / schedule
**Also called:** stage ground plan, lighting plot

**Encodes.** A top view of a stage showing where performers, instruments, microphones, monitors and lights go; lighting plots show fixtures, positions and focus.

**Use when.** A theatre, music or event student is planning a performance setup. Also helps students organising events, conferences or performances communicate with technicians.

**Avoid when.** The audience seating is the topic (use a floor plan). Too much detail obscures critical items such as power and inputs.

**Visual grammar.** Stage outline with downstage at the bottom; symbols for equipment; input lists; channel numbers. Use standard symbols for monitors and microphones with a legend.

**Interactions.** Drag equipment; export an input list. Generate an input list table from placed equipment.

**Build notes.** SVG with draggable icons.

**Neighbors.** floor plan: building layout · playbook diagram [node-link]: movement on a field · table [grids-tables]: input lists · plan drawing: site plans

**Corpus examples.** [File:The W.A.B. Planta de escenario (Stage Plot).png](https://api.openverse.org/v1/images/7a034cab-e1c0-44c0-9063-c8546604faf8/thumb/); [Stage Plot OLV](https://api.openverse.org/v1/images/a60b6106-5dac-46df-9e8b-f1d798808a58/thumb/); [Stage Plot EODP](https://api.openverse.org/v1/images/5349919b-7277-41b3-a440-cae29c7583af/thumb/) (26 corpus records)

---

### lines plan

**Tier:** precedent · **Data shape:** physical structure / layout · **Task:** make or assemble
**Also called:** half-hull model

**Encodes.** A ship's hull shape as three coordinated views of sections, waterlines and buttock lines; half-hull models are the physical version.

**Use when.** A naval architecture student is designing hulls, or as precedent for describing a curved 3D surface with sets of slices. Useful precedent for any surface reconstruction problem, including medical imaging slices or terrain.

**Avoid when.** The interior arrangement matters (use a floor plan or cross-section). Three coordinated views can overwhelm; introduce one view at a time.

**Visual grammar.** Profile, half-breadth and body plan views; families of curves; station numbers. Use consistent station spacing and label views.

**Interactions.** Select a station to highlight its curve in all views; rotate a 3D hull.

**Build notes.** SVG curves; FreeCAD or Three.js for the surface.

**Neighbors.** orthographic projection: multiview drawing · topographic map [maps]: contours of a surface · cross-section: slices

**Corpus examples.** [Lines plan en](https://api.openverse.org/v1/images/759cd6f6-7c33-450b-86a6-11a453272f18/thumb/); [Capesize bulk carrier lines plan](https://api.openverse.org/v1/images/f411a814-3e72-49a5-8b1c-23a21a03c193/thumb/); [Lines plan fr](https://api.openverse.org/v1/images/38ab5816-23cb-4d0f-90ec-82cf819817ba/thumb/) (21 corpus records)

---

### muqarnas plan

**Tier:** precedent · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** A two-dimensional plan from which a three-dimensional muqarnas vault (honeycomb-like Islamic architectural ornament) is built, encoding tiers of cells as a geometric pattern.

**Use when.** As inspiration for showing how a flat pattern encodes a 3D form, in art history, architecture or geometry. Inspires interactive geometry tools where students build 3D forms from 2D patterns.

**Avoid when.** Everyday building layout is the topic. Requires cultural and historical context for respectful use.

**Visual grammar.** Geometric cells in concentric tiers; lines for edges at different heights. Use consistent line weights for tiers and a legend for cell types.

**Interactions.** Hover a tier to raise it into 3D.

**Build notes.** SVG to Three.js extrusion. Three.js extrusion from SVG paths.

**Neighbors.** girih pattern [cosmological]: Islamic geometric tiling · imposition scheme [craft]: flat layout for folding · plan drawing: plans

**Corpus examples.** none with a public image (8 corpus records)

---
