# Craft and making charts

Instructions or templates for building, weaving, cutting or assembling by hand.

12 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** cross-stitch chart, knitting chart
- **Specialist:** bookbinding diagram, brick bond diagram, grafting diagram, imposition scheme, knot board, pattern grading nest, quilt block draft, type specimen
- **Precedent:** ikat binding diagram, modulor

---

### cross-stitch chart

**Tier:** core · **Data shape:** symbolic code / language, physical structure / layout · **Task:** make or assemble

**Encodes.** An image as a grid of coloured symbols, each cell one cross stitch, with a key mapping symbols to thread colours.

**Use when.** A student is converting an image into a stitchable pattern, or teaching pixel grids and colour quantisation. Good for maker projects where students turn their own drawings or data visualizations into textile pieces.

**Avoid when.** Continuous-tone images are needed. Too many colours make charts impractical; limit the palette.

**Visual grammar.** Grid with every tenth line bold; symbols or colours per cell; a thread key; centre marks. Use symbols as well as colours so the chart works in black and white and for colour-blind stitchers.

**Interactions.** Upload an image and convert it with adjustable palette size; mark stitched cells. Preview fabric count to show finished size.

**Build notes.** Canvas pixelation and k-means colour quantisation in JS. Map colours to DMC thread numbers with a lookup table.

**Neighbors.** knitting chart: stitch symbols · heatmap [grids-tables]: coloured grid · kolam grid [cosmological]: patterns on dot grids

**Corpus examples.** [Just made the best cross stitch chart ever](https://api.openverse.org/v1/images/92b17bfe-680e-4fef-8ba7-64951bd59147/thumb/); [Ohm Sweet Ohm pillow with dog](https://api.openverse.org/v1/images/4b7e3597-6e11-40c5-9c23-c0e99749d933/thumb/); [Miississippi in Minneapolis Chart](https://api.openverse.org/v1/images/24bd2336-c281-47fd-a533-25d6bd0724ea/thumb/) (11 corpus records)

---

### knitting chart

**Tier:** core · **Data shape:** symbolic code / language, physical structure / layout · **Task:** make or assemble

**Encodes.** A knitted fabric as a grid where each cell is one stitch, with symbols for stitch type (knit, purl, cable, increase) or colours for colourwork; rows are read from the bottom, alternating direction.

**Use when.** A student is designing or following a knitting pattern, or as precedent for any grid of instructions read cell by cell: a pixel design, a seating plan, a mosaic. Also useful as a bridge to programming concepts such as loops and repeats, since pattern repeats are literal loops.

**Avoid when.** The pattern is simple enough for written row instructions. Beginners misread the direction of rows; label the reading direction and starting corner.

**Visual grammar.** Square or knitting-proportioned cells; row numbers alternating sides; a symbol legend; repeat boxes outlined.

**Interactions.** Click cells to change stitches; highlight the current row; preview the fabric. Animate the knitting row by row to show how the fabric builds.

**Build notes.** An HTML or SVG grid generated from a 2D array; Stitch Fiddle style editors.

**Neighbors.** cross-stitch chart: embroidery grid · heatmap [grids-tables]: coloured grid of values · table [grids-tables]: grid of values

**Corpus examples.** none with a public image (15 corpus records)

---

### bookbinding diagram

**Tier:** specialist · **Data shape:** process / procedure, physical structure / layout · **Task:** make or assemble

**Encodes.** Step-by-step folding, sewing and binding of a book, showing sections, stitch paths and order.

**Use when.** A student is making a book or zine, or as precedent for procedural craft instructions. Good for art, design or library science students making zines, sketchbooks or research journals.

**Avoid when.** No physical making is involved. Too many steps on one page overwhelm; split into stages.

**Visual grammar.** Numbered steps; arrows for folds and thread paths; hole positions; dashed fold lines. Use consistent arrow styles for folds versus thread paths and number steps.

**Interactions.** Step through with animation; 3D fold preview. Step through with animated folds.

**Build notes.** SVG steps; CSS 3D transforms for folds.

**Neighbors.** imposition scheme: page layout on sheets · process diagram [node-link]: steps · exploded view [drawings]: assembly · numbered procedural sequence [interface-patterns]: step-by-step UI

**Corpus examples.** [3 section unsupported sewing](https://api.openverse.org/v1/images/b6a819e7-62dc-4566-b555-569df2c3b2d1/thumb/); [Sun Stone](https://api.openverse.org/v1/images/198397e1-e0d0-4cb8-8d54-e2a5386099f3/thumb/); [circlebook](https://api.openverse.org/v1/images/8a92f1c4-b699-4945-a4b7-793b6621ea29/thumb/) (13 corpus records)

---

### brick bond diagram

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** The pattern in which bricks are laid (stretcher, English, Flemish bond), showing alternating courses and how joints are staggered for strength.

**Use when.** An architecture or construction student is learning masonry, or as a precedent for repeating patterns with rules. Good for architecture students analysing historic buildings and dating construction.

**Avoid when.** Structural loads are the topic. Bond patterns vary regionally; label regional names.

**Visual grammar.** Elevation of courses; headers and stretchers distinguished; course labels. Shade headers and stretchers differently and show course numbers.

**Interactions.** Switch bonds; highlight joints that align; build wall by courses. Toggle between bonds and compare their strength and appearance.

**Build notes.** SVG rectangles from a pattern rule. Generate courses with a simple pattern rule in JS.

**Neighbors.** framing plan [drawings]: timber structure · girih pattern [cosmological]: tiling rules · knitting chart: pattern repeats

**Corpus examples.** [Brickwork eng 1 th](https://api.openverse.org/v1/images/9a776c02-96cf-4198-825a-a432787fd87f/thumb/); [Brickwork eng 2 th](https://api.openverse.org/v1/images/80d6f345-588b-43b9-95bd-86798827d237/thumb/); [Brickwork eng 1.5 th](https://api.openverse.org/v1/images/b4fdfd60-7040-4405-a7b2-98c8800ffac5/thumb/) (19 corpus records)

---

### grafting diagram

**Tier:** specialist · **Data shape:** process / procedure · **Task:** make or assemble

**Encodes.** How to join plant parts (scion and rootstock) by cut type (whip, cleft, bud graft), with cut angles and alignment of cambium layers.

**Use when.** A horticulture or biology student is learning propagation techniques. Useful for school gardens or agriculture courses doing hands-on propagation.

**Avoid when.** Plant physiology rather than technique is the focus. Diagrams cannot replace demonstration; pair with video.

**Visual grammar.** Sequential steps; cut lines; cambium highlighted; tying and sealing shown. Highlight the cambium layer in a contrasting colour across steps.

**Interactions.** Step through; hover to label tissues. Show success rates or timing for different graft types.

**Build notes.** SVG step illustrations.

**Neighbors.** process diagram [node-link]: steps · botanical plate [pictorial]: plant structure · cross-section [drawings]: stem tissues · numbered procedural sequence [interface-patterns]: step-by-step UI

**Corpus examples.** [2002. Grafting diagrams. Dorena Genetic Resource Center. Cottage Grove, Oregon.](https://api.openverse.org/v1/images/531e86ea-cf0d-4fbd-b7e0-748ab05b0b14/thumb/); [Graft-chimaeras in plants diagram](https://api.openverse.org/v1/images/7579b6b2-6e72-4b30-ae15-9143fef232f4/thumb/) (1 corpus records)

---

### imposition scheme

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** How pages are arranged on a printing sheet so that, after folding and cutting, they appear in the right order and orientation.

**Use when.** A design or print student is making a zine or booklet, or as precedent for showing how a flat layout maps to a folded result. Helps students printing zines or programmes at low cost on standard paper.

**Avoid when.** Digital-only publishing. Printer duplex settings vary; test with a dummy first.

**Visual grammar.** Sheet with page numbers placed and rotated; fold lines; front and back sides. Show page numbers large and rotated as they will print.

**Interactions.** Fold the sheet in 3D to check page order. Generate a printable PDF from page order.

**Build notes.** SVG with CSS 3D folding. pdf-lib in JS can impose pages automatically.

**Neighbors.** bookbinding diagram: binding steps · muqarnas plan [drawings]: flat plan for a 3D form · exploded view [drawings]: assembly order

**Corpus examples.** none with a public image (1 corpus records)

---

### knot board

**Tier:** specialist · **Data shape:** process / procedure, physical structure / layout · **Task:** make or assemble, identify / classify

**Encodes.** A display or chart of knots, each tied and labelled with name and use, sometimes with step-by-step tying diagrams.

**Use when.** A student is learning knots (sailing, climbing, scouting), or as precedent for step-by-step manipulative instructions. Good for outdoor education, sailing clubs or climbing courses.

**Avoid when.** Abstract knot theory is the topic. Static diagrams can mislead for complex knots; use animations or video.

**Visual grammar.** Each knot with name; arrows for the working end; numbered steps. Use two colours for working and standing ends.

**Interactions.** Animated tying steps; filter by use. Filter by strength or ease of untying.

**Build notes.** SVG or Lottie animations; Animated Knots-style step images.

**Neighbors.** identification plate [pictorial]: items compared visually · process diagram [node-link]: steps · knotted cord record [notation]: knots as data · numbered procedural sequence [interface-patterns]: step-by-step UI

**Corpus examples.** [Knot board on board the Mir Port of Tallinn 22 September 2018](https://api.openverse.org/v1/images/270c1014-21e1-483a-9285-eebf0fca7a98/thumb/); [Knot Board](https://api.openverse.org/v1/images/84978aa5-3df9-4bb1-86af-b19200384a7d/thumb/); [Knot board 02](https://api.openverse.org/v1/images/4d608bf1-1806-493c-a120-7fbf92e0ea6f/thumb/) (9 corpus records)

---

### pattern grading nest

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** A garment pattern piece in all sizes nested on top of each other, showing how each point moves between sizes.

**Use when.** A fashion design student is grading patterns, or as precedent for showing a family of shapes changing with a parameter. Also a model for showing parametric design, where one shape changes with a variable.

**Avoid when.** Only one size is needed. Too many sizes overlap and become unreadable; show a subset.

**Visual grammar.** Outlines for each size with distinct line styles; size labels; grain lines and notches. Use a colour gradient from small to large sizes.

**Interactions.** Select a size to highlight; morph between sizes with a slider. Show measurement tables linked to each size.

**Build notes.** SVG paths interpolated between sizes.

**Neighbors.** quilt block draft: pieced patterns · orthographic projection [drawings]: precise drawings · line chart [axis-plots]: families of curves

**Corpus examples.** [Linham pattern grading machine - Eperon d'Or](https://api.openverse.org/v1/images/78299a72-a13c-4218-b204-673cd0422534/thumb/); [Poultry 101: A guide to understanding USDA poultry grades](https://api.openverse.org/v1/images/d98b517b-fa28-4b5d-8451-67f8f28176f7/thumb/); [Certified Egg Facts - web](https://api.openverse.org/v1/images/b6f6834b-363d-46a4-8361-c0678088c30e/thumb/) (3 corpus records)

---

### quilt block draft

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** make or assemble
**Also called:** pattern block draft

**Encodes.** A quilt block's geometric construction on a grid (for example a nine-patch), showing pieces, seam lines and colour placement; pattern block drafts in sewing show garment pieces drafted from body measurements.

**Use when.** A student is designing a quilt or garment, or teaching geometry through tiling and fractions. Effective for teaching fractions, area and symmetry to students who learn through making.

**Avoid when.** The finished look matters more than construction (use an illustration). Seam allowances are often forgotten; show them separately from finished size.

**Visual grammar.** Grid divisions; piece outlines; seam allowances; colour or value labels; piece counts. Use value contrast (light, medium, dark) labels as well as colours.

**Interactions.** Recolour pieces; tile the block into a quilt preview; resize. Rotate and reflect blocks to explore symmetry groups.

**Build notes.** SVG polygons on a grid.

**Neighbors.** girih pattern [cosmological]: geometric tiling · pattern grading nest: sized garment pieces · plan drawing [drawings]: measured layouts

**Corpus examples.** [Quilt Block](https://api.openverse.org/v1/images/741270c0-8162-4892-996d-56191e3398a3/thumb/); [Tree Quilt Block Progress](https://api.openverse.org/v1/images/6dee45ee-41b4-46c9-8b0e-db5df8e2a66c/thumb/); [Wonky Stars Quilt Block](https://api.openverse.org/v1/images/b83a8d1a-43b8-4c48-ac0c-930e93337781/thumb/) (44 corpus records)

---

### type specimen

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** identify / classify

**Encodes.** A sheet showing a typeface in all its weights, styles, sizes and characters, with sample text, to choose and compare fonts.

**Use when.** A design student is choosing or presenting a typeface, or studying typography. Also helpful for accessibility testing, comparing legibility of fonts at small sizes.

**Avoid when.** Content matters more than its typography. Specimens show the font, not how it works in long text; test with real content.

**Visual grammar.** Name and designer; alphabet and numerals; size ramps; weights; sample paragraphs. Use consistent sample text across fonts for comparison.

**Interactions.** Type custom text; adjust size and weight; compare two fonts. Toggle dyslexia-friendly fonts and spacing.

**Build notes.** HTML with web fonts (Google Fonts). Use variable fonts to show weight changes smoothly.

**Neighbors.** identification plate [pictorial]: items side by side · code reference chart [notation]: character sets · table [grids-tables]: comparing attributes

**Corpus examples.** [Publicity Initials Type Specimen](https://api.openverse.org/v1/images/40cdaf6c-a359-45ec-aad7-31895c47fa74/thumb/); [Raleigh Condensed Type Specimen](https://api.openverse.org/v1/images/1a2f3d68-ff1d-4fdd-93e9-9b8179c17fc1/thumb/); [Univers 73 Type Specimen](https://api.openverse.org/v1/images/a1de2fa7-dc2b-4fb7-b165-076cd0e874d9/thumb/) (20 corpus records)

---

### ikat binding diagram

**Tier:** precedent · **Data shape:** physical structure / layout · **Task:** make or assemble

**Encodes.** Where threads are bound before dyeing in ikat weaving, so the resist pattern appears when woven; a planning diagram that maps a final image back onto the threads.

**Use when.** As inspiration for showing how a hidden encoding becomes a visible result, in textile history or design. Useful in textile history and design courses comparing resist-dye techniques across cultures.

**Avoid when.** Modern quantitative display is needed. Present with cultural context; avoid treating it as only a technical diagram.

**Visual grammar.** Warp threads as lines; bound sections marked; the resulting pattern beside. Show bound segments clearly with a contrasting colour.

**Interactions.** Toggle bindings and preview the woven result.

**Build notes.** SVG lines with a preview generated from bindings. SVG with a simple preview algorithm.

**Neighbors.** knitting chart: textile grid instructions · imposition scheme: layout that becomes a result after folding · cross-stitch chart: image to grid

**Corpus examples.** [<div class='fn'> Ikat tiraz</div>](https://api.openverse.org/v1/images/6da3685f-12fe-4f06-b31f-3d2dd5dea39d/thumb/); [Ikat tiraz 960–980](https://api.openverse.org/v1/images/21184e12-eae5-4d7b-851f-689516deb76a/thumb/); [Ikat tiraz 900s](https://api.openverse.org/v1/images/a855f4f5-fe28-4c5b-8742-a9f025c66d43/thumb/) (13 corpus records)

---

### modulor

**Tier:** precedent · **Data shape:** physical structure / layout · **Task:** read off a value

**Encodes.** Le Corbusier's scale of proportions based on human body heights and the golden ratio, drawn as a figure beside two interlocking number series.

**Use when.** As inspiration in architecture or design for proportion systems, ergonomics, or linking body and measurement. Useful for discussing whose bodies design standards are based on, in ergonomics or design ethics.

**Avoid when.** Modern ergonomic data are needed. Based on one male body; not suitable as a universal standard.

**Visual grammar.** A standing figure with raised arm; red and blue series of dimensions; spiral or bar scales. Show the figure alongside numeric series clearly.

**Interactions.** Enter a height and generate the series. Compare with ergonomic data for diverse body sizes.

**Build notes.** SVG; simple golden ratio computations.

**Neighbors.** nomogram [axis-plots]: scales for calculation · anatomical illustration [pictorial]: the body · plan drawing [drawings]: proportioned layouts · box plot [axis-plots]: distributions of body measurements

**Corpus examples.** [Kim Chung-up's Modulor Sketches](https://api.openverse.org/v1/images/b1ba8520-cd04-41d4-84af-decb0c8909cd/thumb/); [Image-2D and 3D modulor Origami](https://api.openverse.org/v1/images/88624872-befe-41ea-a4f0-2e40c57da627/thumb/); [Modulor measurements](https://api.openverse.org/v1/images/29c7129f-c00b-4dbb-83c2-ab3806d40ae0/thumb/) (21 corpus records)

---
