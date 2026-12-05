# Symbolic, cosmological and pattern diagrams

Correspondence systems, sacred geometry and generative patterns.

13 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Specialist:** companion planting chart, girih pattern, maze diagram, space-filling curve
- **Precedent:** alchemical symbol chart, geomantic figure chart, horoscope, kolam grid, mandala diagram, sefirot diagram, tonalamatl, yantra, zodiac man

---

### companion planting chart

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** read off a value

**Encodes.** Which plants grow well together and which do not, as a matrix of good, bad and neutral pairings or a network of beneficial links.

**Use when.** A gardening, agriculture or ecology student is planning plantings or studying plant interactions. Good for school garden projects and ecology lessons on plant interactions.

**Avoid when.** Timing is the main question (use a planting calendar). Evidence for many pairings is anecdotal; mark evidence strength.

**Visual grammar.** A symmetric matrix with coloured symbols; plant names on both axes; a legend. Use consistent symbols for good, bad and neutral.

**Interactions.** Select a plant to highlight friends and foes; build a bed and get warnings.

**Build notes.** HTML grid or heatmap with categorical colours.

**Neighbors.** heatmap [grids-tables]: matrix of values · planting calendar [time-sequence]: when to plant · network diagram [node-link]: relationships as links

**Corpus examples.** [companion planting](https://api.openverse.org/v1/images/3e468aa2-dbe2-448d-a737-6681bca81bbd/thumb/); [Companion Planting Mechanisms](https://api.openverse.org/v1/images/852113c0-7fac-4af6-983f-85a87725aeb7/thumb/); [Companion Planting Interactions](https://api.openverse.org/v1/images/f98da35a-346a-4013-9163-67ab851df121/thumb/) (4 corpus records)

---

### girih pattern

**Tier:** specialist · **Data shape:** physical structure / layout, classification · **Task:** make or assemble, identify / classify
**Also called:** wallpaper group diagram, penrose tiling

**Encodes.** Islamic geometric tilings built from a small set of tile shapes (girih tiles) whose decorative lines form continuous star-and-polygon patterns; wallpaper group diagrams classify all 17 planar symmetries; Penrose tilings never repeat.

**Use when.** A math, art or architecture student is studying symmetry, tiling, or quasicrystals, or designing pattern-based visuals. Good for math lessons on symmetry and for art projects creating patterns.

**Avoid when.** Data display is needed. Constructions require precision; use computed geometry.

**Visual grammar.** Tiles with edges matched; strapwork lines; symmetry axes and centres marked in wallpaper diagrams. Show tile outlines lightly beneath the strapwork.

**Interactions.** Place tiles with snapping; toggle symmetry operations; recolour.

**Build notes.** SVG with transforms; d3 or Paper.js for tiling.

**Neighbors.** kolam grid: dot-grid patterns · muqarnas plan [drawings]: 3D Islamic geometry · quilt block draft [craft]: pieced tiling · space-filling curve: rule-based geometric constructions

**Corpus examples.** [Girih compass straightedge example](https://api.openverse.org/v1/images/e8507158-17fa-4e63-a0c4-b534b14cc231/thumb/); [File:Green mosque girih.png](https://api.openverse.org/v1/images/dd6c8580-7153-4ded-ac8c-5722aff351d6/thumb/); [Lasercut Girih tiles](https://api.openverse.org/v1/images/f6ca495e-7e71-49d7-9a5a-f7e351265cf0/thumb/) (60 corpus records)

---

### maze diagram

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** trace a path or flow

**Encodes.** A network of passages with walls, dead ends and a solution path; labyrinths have a single path.

**Use when.** A student is teaching search algorithms (breadth-first, depth-first), graph traversal, or problem solving. Good for introducing algorithms to beginners through games.

**Avoid when.** The structure is better shown as an explicit graph (use a network diagram). Mazes are a simple model; real graphs are more complex.

**Visual grammar.** Grid of walls; start and goal marked; solution path in colour. Use clear walls and colour-coded search frontiers.

**Interactions.** Generate mazes; animate a search algorithm exploring; let the student solve by dragging.

**Build notes.** Canvas or SVG grid; maze generation by recursive backtracking.

**Neighbors.** dungeon map [maps]: game spaces · network diagram [node-link]: the maze as a graph · space-filling curve: paths through grids · dependency graph [node-link]: directed graphs

**Corpus examples.** [Maze game UML](https://api.openverse.org/v1/images/fd9bfdfd-f57f-4937-9e43-2f87fa0a721e/thumb/); [Maze-06 Barcelona Parc del Laberint (straight line diagram)](https://api.openverse.org/v1/images/1f06fe3c-1abf-4a27-9f6c-efd176911a3d/thumb/); [Hampton court maze](https://api.openverse.org/v1/images/e0bb87d2-3215-451e-b3ce-e18f6366f6f3/thumb/) (10 corpus records)

---

### space-filling curve

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** explain a mechanism
**Also called:** voronoi diagram

**Encodes.** A single continuous line that visits every cell of a grid (Hilbert, Peano, Z-order curves), preserving locality so nearby points on the line are nearby in space; Voronoi diagrams partition space by nearest point.

**Use when.** A computer science or math student is studying indexing, fractals, or spatial partitioning; also as a layout technique for long sequences (genomes, IP addresses). Good for visualising long sequences compactly, such as DNA or time series in a square.

**Avoid when.** A simple map or chart answers the question. Neighbouring cells on the grid are not always neighbours on the curve; explain locality limits.

**Visual grammar.** Grid; the curve drawn in order with colour gradient; recursion levels. Use a colour gradient along the curve to show order.

**Interactions.** Increase recursion order; hover a cell to show its sequence position; drag Voronoi seeds.

**Build notes.** Recursive generation in JS; d3-delaunay for Voronoi.

**Neighbors.** kolam grid: line around dots · heatmap [grids-tables]: grid of values · maze diagram: paths through a grid

**Corpus examples.** [More space-filling curve fun.](https://api.openverse.org/v1/images/d156f49f-b87e-44b3-bbaf-1b81e9c7672c/thumb/); [Space-Filling Curve Rounded Corner](https://api.openverse.org/v1/images/468d042f-d639-41ed-ad9f-3679e7b06c97/thumb/); [Space-Filling Curve](https://api.openverse.org/v1/images/da042203-9bc7-4afb-b8a0-b116b035c8e7/thumb/) (7 corpus records)

---

### alchemical symbol chart

**Tier:** precedent · **Data shape:** correspondence system, symbolic code / language · **Task:** identify / classify
**Also called:** alchemical emblem

**Encodes.** Symbols for substances, processes and planets used in alchemy, often arranged in tables of correspondences; alchemical emblems are allegorical images.

**Use when.** As precedent: history of chemistry, or how symbol systems evolve into modern notation (element symbols). Good for chemistry history lessons showing the transition from alchemy to chemistry.

**Avoid when.** Modern chemistry content. Symbols varied across authors; note sources.

**Visual grammar.** Symbols with names; grouped by category; correspondences across columns. Group by substances, processes and planets.

**Interactions.** Hover for meaning; link to modern element. Map each symbol to a modern element or compound.

**Build notes.** Unicode alchemical symbols block; HTML table.

**Neighbors.** periodic table [grids-tables]: modern elements · code reference chart [notation]: symbol lookup · geomantic figure chart: correspondence systems · pictogram [notation]: symbols for meanings

**Corpus examples.** [Marriage symbol (fixed width)](https://api.openverse.org/v1/images/0c03e309-e71e-41a6-972f-bb79916e0d40/thumb/); [Squared Circle (alchemical symbol)](https://api.openverse.org/v1/images/d56db06b-fc21-4079-b5b9-ff9a90f87509/thumb/); [Ecclesia Gnostica Christiana Universalis - Emblem color and white](https://api.openverse.org/v1/images/6773edb4-82db-4a10-ab7a-9f9f6a420d05/thumb/) (4 corpus records)

---

### geomantic figure chart

**Tier:** precedent · **Data shape:** correspondence system, classification · **Task:** read off a value
**Also called:** odu signature

**Encodes.** Divinatory figures made of one or two dots in four rows (sixteen figures in geomancy; Ifa odu signatures similarly), with charts relating each figure to meanings, elements and planets.

**Use when.** As precedent: binary combinatorics before computers, divination systems in anthropology, or how 4 binary rows yield 16 categories. Useful as a fun introduction to binary numbers and combinatorics.

**Avoid when.** A modern classification is needed. Present as historical practice, not science.

**Visual grammar.** Columns of dots; figure names; correspondences in a table. Use consistent dot sizes and spacing.

**Interactions.** Generate a random figure; show its binary value. Show binary equivalents for each figure.

**Build notes.** SVG dots; a lookup table.

**Neighbors.** table [grids-tables]: correspondence lookup · code reference chart [notation]: binary codes · alchemical symbol chart: symbol correspondences · karnaugh map [grids-tables]: binary grids

**Corpus examples.** [U+1CEE0](https://api.openverse.org/v1/images/2dc954d9-f839-4984-a2ea-8b5a703fafbe/thumb/); [U+1CEE8](https://api.openverse.org/v1/images/c088b3e6-07b9-45d8-9d30-dd9eccd5d819/thumb/); [U+1CEE1](https://api.openverse.org/v1/images/b51c0430-fcfe-4e0d-b0d5-c226b7a34fe6/thumb/) (50 corpus records)

---

### horoscope

**Tier:** precedent · **Data shape:** correspondence system, cycles & periodicity · **Task:** read off a value
**Also called:** astrological chart, horary chart

**Encodes.** An astrological chart: a wheel of twelve houses and zodiac signs with planets placed at their positions for a given moment and place, and aspect lines between them.

**Use when.** As precedent: a history of science, anthropology or design student is studying astrology's visual system, or wants a circular layout of positions on a cycle. Useful in critical thinking courses discussing pseudoscience and the Barnum effect.

**Avoid when.** Scientific astronomy (use a star chart or orrery). Not scientific; present as cultural or historical artefact.

**Visual grammar.** Concentric wheel; twelve sectors; glyphs for planets and signs; aspect lines across the centre. Use consistent glyphs with a legend.

**Interactions.** Set a date and see positions; hover glyphs for names. Compare chart positions with actual astronomical positions.

**Build notes.** astronomy-engine for positions; SVG wheel.

**Neighbors.** star chart [maps]: actual sky positions · zodiac man: astrology mapped onto the body · volvelle [instruments]: rotating cyclic lookup · orrery [instruments]: actual planetary motion

**Corpus examples.** [Relationship horoscope for Tom Hanks and Rita Wilson](https://api.openverse.org/v1/images/014a9b55-65da-4257-8bbf-5ac7ae2e96b5/thumb/); [Senyal FMB RDT horari](https://api.openverse.org/v1/images/11eb0c52-9f8c-44b4-9630-cc1dfa727b7c/thumb/); [Natal Chart -- Adam](https://api.openverse.org/v1/images/2f1fb254-4d85-4102-a8fb-8dd824bbf54c/thumb/) (5 corpus records)

---

### kolam grid

**Tier:** precedent · **Data shape:** symbolic code / language, physical structure / layout · **Task:** make or assemble
**Also called:** sona drawing, knotwork grid

**Encodes.** South Indian kolam drawings: continuous lines looping around a grid of dots, following rules that produce symmetric patterns; sona drawings from Angola and Celtic knotwork follow similar rules.

**Use when.** As inspiration for teaching algorithms, symmetry and graph theory (Eulerian paths) through cultural art, or for generative pattern tools. Good for computer science lessons on algorithms and recursion through art.

**Avoid when.** Data display is needed. Present with cultural context; kolam is a living practice.

**Visual grammar.** A dot grid; a single continuous line or few loops; rotational symmetry. Keep dot spacing consistent.

**Interactions.** Draw around dots with rules enforced; generate patterns by algorithm; animate the drawing path.

**Build notes.** SVG paths generated by a grammar or L-system.

**Neighbors.** girih pattern: rule-based tiling · space-filling curve: a line visiting every cell · maze diagram: paths in a grid

**Corpus examples.** [Kolam(Design)](https://api.openverse.org/v1/images/856e00a0-5d62-4cce-b99d-0b0fce05bc98/thumb/); [Pulli Kolam](https://api.openverse.org/v1/images/41d83628-f3ba-4c9b-990b-3600e3366b8c/thumb/); [India - Sights & Culture - Intricate kolam outside the Mylapore Temple](https://api.openverse.org/v1/images/5549189c-b01d-4de0-b765-574e7b307398/thumb/) (31 corpus records)

---

### mandala diagram

**Tier:** precedent · **Data shape:** correspondence system · **Task:** explain a mechanism
**Also called:** sandpainting

**Encodes.** A cosmological or spiritual order as a symmetrical concentric design: a centre (a deity or principle) surrounded by rings and gates representing realms, qualities or stages; Navajo sandpaintings carry similar ordered cosmologies.

**Use when.** As inspiration: a student wants to show something organised around a centre with layers moving outward (core values to actions, a self at the centre of relationships, a concept with layers of abstraction), or is studying religion and art history.

**Avoid when.** The relations are a network rather than concentric layers (use a concept map).

**Visual grammar.** Radial symmetry; a marked centre; concentric zones; four gates at cardinal points; consistent colours by direction or quality.

**Interactions.** Click a ring to reveal its meaning; build your own layers from the centre outward as a reflection exercise.

**Build notes.** SVG with rings and rotational repeats.

**Neighbors.** yantra: geometric meditation diagram · sefirot diagram: emanation structure · luopan diagram [instruments]: concentric rings of correspondences · mind map [node-link]: radial ideas around a centre

**Corpus examples.** [Tiered Offering Mandala of the Goddess of Wealth (Vasudhara)](https://www.artic.edu/iiif/2/3f5efc6f-52b0-d374-308b-34ca095d8624/full/600,/0/default.jpg); [Mandala of Surya, the Sun God, and Lesser Planetary Deities](https://www.artic.edu/iiif/2/d9f62419-dbbd-d939-7f2e-e1b90d71b921/full/600,/0/default.jpg); [Mandala By Psychonautic.s](https://archive.org/download/mandala-by-psychonautic.s_202008/__ia_thumb.jpg) (68 corpus records)

---

### sefirot diagram

**Tier:** precedent · **Data shape:** correspondence system, hierarchy · **Task:** explain a mechanism

**Encodes.** The Kabbalistic Tree of Life: ten nodes (sefirot) as divine attributes connected by 22 paths, arranged in three pillars.

**Use when.** As inspiration for showing a structured network of qualities in columns, or in religious studies. Useful for religious studies courses comparing cosmological diagrams across traditions.

**Avoid when.** Ordinary hierarchies (use a tree diagram). Present respectfully with context.

**Visual grammar.** Ten circles in three columns; connecting paths; names on nodes. Use consistent node sizes and label paths.

**Interactions.** Hover nodes and paths for meanings. Click a path to show its associated letter and meaning.

**Build notes.** SVG with fixed positions. Fixed-coordinate SVG layout.

**Neighbors.** network diagram [node-link]: general graph · mandala diagram: cosmological diagram · tree diagram [node-link]: hierarchy

**Corpus examples.** [El único sefirot que el dios de la Cábala tenía para mí.](https://api.openverse.org/v1/images/276d2c42-0cab-4c0f-9d63-3e78da17bb9a/thumb/); [Avi ten Sefirot](https://api.openverse.org/v1/images/0f0f0714-5e12-450b-890f-dd6b1355e418/thumb/); [Sefirot.](https://api.openverse.org/v1/images/d9d31eeb-4bcd-4953-8e05-9e3ca3e06a9e/thumb/) (10 corpus records)

---

### tonalamatl

**Tier:** precedent · **Data shape:** correspondence system, cycles & periodicity · **Task:** read off a value

**Encodes.** An Aztec divinatory calendar (as in the Codex Borgia): the 260-day ritual count of 20 day signs and 13 numbers, with deities governing periods, laid out in painted grids and figures.

**Use when.** As inspiration for showing interlocking cycles (13 by 20) or in Mesoamerican history. Useful in math courses exploring least common multiples through interlocking cycles (13 x 20 = 260).

**Avoid when.** Ordinary calendars. Present with Indigenous context and sources.

**Visual grammar.** Day signs in sequence; numbered dots; deity figures by period; boustrophedon reading paths. Show day signs with names and numbers clearly.

**Interactions.** Enter a date to find its day sign and number; animate the interlocking cycles.

**Build notes.** SVG grid with a cycle computation.

**Neighbors.** calendar [time-sequence]: modern calendars · volvelle [instruments]: rotating cycles · cycle diagram [node-link]: repeating processes · timeline [time-sequence]: linear time

**Corpus examples.** [Tlahuizcalpantecuhtli Codex Borgia](https://api.openverse.org/v1/images/1e26822c-5a58-47bf-8b32-fbfe451110b3/thumb/); [Movement Codex Borgia](https://api.openverse.org/v1/images/655356cd-a641-4d02-acc5-2cc39778448c/thumb/); [Codex borgia lámina 18 escena superior](https://api.openverse.org/v1/images/9d101d87-5cd1-49c6-8e26-91f6d1a86e64/thumb/) (3 corpus records)

---

### yantra

**Tier:** precedent · **Data shape:** correspondence system · **Task:** explain a mechanism

**Encodes.** A geometric diagram from Hindu and Tantric traditions (such as the Sri Yantra) of interlocking triangles, circles and lotus petals within a square enclosure, used as a focus for meditation and representing a cosmic structure.

**Use when.** As inspiration for geometry-based meditative or reflective visuals, or in religious studies and art history. Useful in art and math courses exploring sacred geometry and construction with compass and straightedge.

**Avoid when.** Data or explanations are needed. Treat with cultural respect and context.

**Visual grammar.** A central point (bindu); nested triangles; lotus petal rings; a square with gates; strict symmetry. Construct precisely; small errors spoil symmetry.

**Interactions.** Build the figure layer by layer; highlight each layer's meaning.

**Build notes.** SVG geometric construction. SVG with computed intersections; consider a construction animation.

**Neighbors.** mandala diagram: concentric cosmology · girih pattern: geometric construction · kolam grid: ritual geometric drawing

**Corpus examples.** [Yantra river](https://api.openverse.org/v1/images/0f58dd02-e070-4fd3-a8cc-e17ead19b0ac/thumb/); [Sri Yantra](https://api.openverse.org/v1/images/6963f248-134d-41c6-b35c-331ea21543c3/thumb/); [Bulgaria-0894 - Yantra River](https://api.openverse.org/v1/images/52dbc0f8-3313-4ec6-a225-841dd151e4de/thumb/) (24 corpus records)

---

### zodiac man

**Tier:** precedent · **Data shape:** correspondence system, physical structure / layout · **Task:** locate / navigate
**Also called:** meridian chart

**Encodes.** A medieval figure of the human body with each zodiac sign mapped to a body part, used to time medical treatments; acupuncture meridian charts similarly map channels and points onto the body.

**Use when.** As precedent in history of medicine, or for mapping categories onto body locations. Good for history of medicine courses showing how cosmology shaped treatment.

**Avoid when.** Modern anatomy is needed (use an anatomical illustration). Not valid medicine; present historically.

**Visual grammar.** A standing figure; signs placed on body parts; lines or labels; meridian charts with point names along lines. Use clear labels on body parts.

**Interactions.** Hover body regions for the associated sign or point. Compare with modern anatomy side by side.

**Build notes.** SVG figure with regions.

**Neighbors.** body diagram [pictorial]: modern body maps · anatomical illustration [pictorial]: modern anatomy · horoscope: astrological chart

**Corpus examples.** [Zodiac man](https://api.openverse.org/v1/images/62b7b312-1ba4-4040-a85a-0990d1ad6d61/thumb/); [zodiac man 2](https://api.openverse.org/v1/images/6cfd91db-02c8-4ef9-9bc9-a41aca563ba7/thumb/); [File:P. 26 'The Zodiac Man' a diagram of a human body and astrological symbols with instructions explaining th](https://api.openverse.org/v1/images/e924ab87-b4ac-4664-911b-e59b571c6a30/thumb/) (80 corpus records)

---
