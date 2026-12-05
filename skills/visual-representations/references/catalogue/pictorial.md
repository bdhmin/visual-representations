# Pictorial and illustrative

Depicts the thing itself, labeled to explain its parts.

8 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** anatomical illustration, botanical plate, cell diagram, eclipse diagram, identification plate, infographic
- **Specialist:** body diagram, karyotype ideogram

---

### anatomical illustration

**Tier:** core · **Data shape:** physical structure / layout · **Task:** identify / classify, explain a mechanism
**Also called:** anatomical illustrations, anatomical illustrations of muscles, anatomical plate, medical illustration, dissection

**Encodes.** The structure of a body or organ drawn and labelled: layers, parts and their spatial relations, often as sections, dissections or cutaways.

**Use when.** A biology, medicine, physiology or art student is learning parts and positions: the brain's lobes, muscles of the arm, the heart's chambers, the eye.

**Avoid when.** Function over time is the focus (use a process or cycle diagram); the student needs positions on the body surface only (use a body diagram).

**Visual grammar.** A clear, simplified drawing; leader lines to labels; consistent colour conventions (arteries red, veins blue, nerves yellow); orientation markers (anterior, superior); scale.

**Interactions.** Hover or tap parts to label them; quiz mode with hidden labels; toggle layers (skin, muscle, bone); rotate a 3D model.

**Build notes.** SVG with each part as a named path for hover; open sources such as Servier Medical Art (CC BY) and Wikimedia; 3D via BioDigital or Three.js models.

**Neighbors.** cell diagram: microscopic structure · body diagram: positions on the body · cross-section [drawings]: internal layers · botanical plate: plant anatomy

**Corpus examples.** [Anatomical Illustration](https://iiif.wellcomecollection.org/image/L0043665/full/600,/0/default.jpg); [Japanese manuscript with anatomical illustrations.](https://iiif.wellcomecollection.org/image/L0027032/full/600,/0/default.jpg); [M0017308: Anatomical illustrations of the heart, 1849](https://iiif.wellcomecollection.org/image/M0017308/full/600,/0/default.jpg) (57 corpus records)

---

### botanical plate

**Tier:** core · **Data shape:** physical structure / layout · **Task:** identify / classify
**Also called:** herbal plate

**Encodes.** A scientific illustration of a plant species: habit, leaves, flowers, fruits and dissected parts at stated magnifications, arranged on one plate for identification and description.

**Use when.** A botany or ecology student is learning plant morphology, identifying species, or creating a field guide entry. Useful for art and science courses combining observation and drawing.

**Avoid when.** Distinguishing similar species is the goal (use an identification plate comparing them); the life cycle matters (use a cycle diagram). Illustrations idealise; real specimens vary.

**Visual grammar.** Main habit drawing; numbered details with magnification; consistent light source; species name and author. Keep scale bars consistent across details.

**Interactions.** Hover numbered parts for names; zoom; compare with a photo.

**Build notes.** High-resolution images from the Biodiversity Heritage Library; SVG hotspots for labels.

**Neighbors.** identification plate: several species to compare · anatomical illustration: animal anatomy · cell diagram: plant cells

**Corpus examples.** [Plantes médicinales planche 2 - Medicinal plants, medical herbs, botanical illustrations, plate 2 - Public dom](https://api.openverse.org/v1/images/c1960e8e-ac25-4b8e-b9b4-87d9de0562d8/thumb/); [Plantes médicinales planche 1 - Medicinal plants, medical herbs, botanical illustrations, plate 1 - Public dom](https://api.openverse.org/v1/images/325232c0-2e68-473f-9691-b0cd624f5048/thumb/); [Sketches towards Hortus botanicus americanus](https://api.openverse.org/v1/images/434c01f9-b50d-403f-9b82-d66005280766/thumb/) (15 corpus records)

---

### cell diagram

**Tier:** core · **Data shape:** physical structure / layout · **Task:** identify / classify, explain a mechanism

**Encodes.** The structure of a cell and its organelles as a labelled, simplified drawing, usually a cutaway of an idealised animal, plant or bacterial cell.

**Use when.** A biology student is learning organelles and their functions or comparing cell types. Good for comparing prokaryotic and eukaryotic cells side by side.

**Avoid when.** Processes such as respiration are the focus (use a pathway map or process diagram). Simplified diagrams omit many structures; mention this.

**Visual grammar.** Organelles with consistent shapes and colours; labels with leader lines; a scale note; plant versus animal differences highlighted. Use consistent organelle colours across diagrams.

**Interactions.** Hover organelles for function; quiz labels; compare animal and plant cells side by side.

**Build notes.** SVG with named paths; open illustrations from Servier Medical Art or Wikimedia.

**Neighbors.** anatomical illustration: organ-level structure · venn diagram [sets]: comparing cell types · pathway map [node-link]: processes inside the cell

**Corpus examples.** [Autophagy diagram PLoS Biology](https://api.openverse.org/v1/images/cae6ea29-d503-4328-8562-03a71e1c4ef0/thumb/); [File:Paramecium diagram.svg](https://api.openverse.org/v1/images/98baa663-5422-45b5-bc70-e9c077feab11/thumb/); [Paramecium diagram-es](https://api.openverse.org/v1/images/7e923d4e-a3a5-4abe-8a8a-57957d5dd75b/thumb/) (3 corpus records)

---

### eclipse diagram

**Tier:** core · **Data shape:** cycles & periodicity, physical structure / layout · **Task:** explain a mechanism
**Also called:** analemma

**Encodes.** The geometry of the Sun, Earth and Moon (or other bodies) that produces eclipses and phases, showing light rays, shadows (umbra and penumbra) and positions; analemma diagrams trace the Sun's position through the year.

**Use when.** An astronomy or physics student is explaining eclipses, moon phases, seasons, or the equation of time. Good for explaining upcoming eclipses with real dates and locations.

**Avoid when.** Star positions in the sky are the question (use a star chart). Not to scale; misconceptions about distances arise.

**Visual grammar.** Bodies on a line (not to scale, stated); rays; shaded shadow cones; labels for umbra and penumbra. Show umbra and penumbra with distinct shading.

**Interactions.** Drag the Moon around its orbit and see the phase and shadow change; animate the year.

**Build notes.** SVG geometry; Three.js for 3D.

**Neighbors.** orrery [instruments]: mechanical model of the solar system · star chart [maps]: the sky · cycle diagram [node-link]: repeating phases

**Corpus examples.** [Lunar eclipse diagram](https://api.openverse.org/v1/images/3fc5a4bb-07d4-416d-9cff-e35673497fb5/thumb/); [Analemma pattern in the sky](https://api.openverse.org/v1/images/8cbe6c07-bb51-40c1-bf66-edcc4cc91ad4/thumb/); [Analemma fishburn](https://api.openverse.org/v1/images/352ac865-1c48-4efe-984f-d0eca362c797/thumb/) (45 corpus records)

---

### identification plate

**Tier:** core · **Data shape:** physical structure / layout, classification · **Task:** identify / classify
**Also called:** specimen plate

**Encodes.** Several similar species or objects illustrated side by side in consistent poses with key distinguishing features marked, as in field guides.

**Use when.** A student is learning to tell similar things apart: birds, insects, minerals, leaves, cloud types, rock textures, fingerprint patterns. Effective for field courses and citizen science projects such as bird counts.

**Avoid when.** Only one species is described (use a botanical plate or anatomical illustration). Plates show typical forms; variation exists.

**Visual grammar.** Same scale and pose across items; arrows to distinguishing marks; names and short notes; grouping by similarity. Use consistent pose and scale across species.

**Interactions.** Quiz mode; filter by features; click to compare two items side by side.

**Build notes.** A CSS grid of images with annotation overlays; data from iNaturalist or museum collections.

**Neighbors.** botanical plate: one species in depth · decision tree [node-link]: dichotomous key · classification chart [grids-tables]: categories

**Corpus examples.** [Bird range Calyptorhynchus funereus-2](https://api.openverse.org/v1/images/4c22cec2-6a7f-4afc-bc79-f0c4b5aeedce/thumb/) (2 corpus records)

---

### infographic

**Tier:** core · **Data shape:** quantities by category, process / procedure · **Task:** explain a mechanism
**Also called:** information graphic

**Encodes.** A composed explanation that mixes text, numbers, small charts, icons and illustrations in one layout, guiding a general reader through a message or story.

**Use when.** A student is communicating a topic to a broad audience (a poster, a social media explainer, a public health message, a summary of a research paper) where engagement matters as much as precision.

**Avoid when.** The audience needs to explore data themselves (use a dashboard); precise comparison is the goal (use a single well-made chart); there is no clear message.

**Visual grammar.** One headline message; a reading path from top to bottom; a few key numbers; consistent icons and palette; sources cited.

**Interactions.** Scroll-driven reveals (scrollytelling); hover for detail; tap to expand sections.

**Build notes.** HTML and CSS with SVG charts; Scrollama for scrollytelling; keep charts as real data marks rather than images.

**Neighbors.** isotype pictogram chart [proportion-flow]: counts as icons · dashboard [instruments]: exploration of live data · process diagram [node-link]: explaining steps · anatomical illustration: explaining structure

**Corpus examples.** [La définition de la gouvernance de l'information se fait selon trois axes : L'organisation, le cycle de vie et](https://upload.wikimedia.org/wikipedia/commons/e/e4/3org_Conseil_-_IG_Synoptique_de_synth%C3%A8se.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [L'information est un concept complexe qui peut se définir selon un certain nombre de critères. cette informati](https://upload.wikimedia.org/wikipedia/commons/5/54/3org_Conseil_-_l%27information_V2.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [An infographic providing information on the potential "swing states" in the 2016 U.S. Presidential Election.](https://upload.wikimedia.org/wikipedia/commons/7/73/2016_Swing_States.jpeg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled) (495 corpus records)

---

### body diagram

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** locate / navigate
**Also called:** dermatome map

**Encodes.** An outline of the human body on which locations are marked: pain, injuries, symptoms, dermatomes (skin areas served by each spinal nerve) or measurement sites.

**Use when.** A health science or physiotherapy student is recording or explaining where something occurs on the body, or learning dermatomes. Useful in physical therapy and sports science for tracking injury locations over time.

**Avoid when.** Internal structure is the focus (use an anatomical illustration). Simplified outlines may not fit all bodies; consider diversity.

**Visual grammar.** Front and back outlines; regions shaded or marked; a legend; consistent left and right orientation. Use clear front and back views with consistent orientation.

**Interactions.** Tap regions to mark them; hover a dermatome for its nerve root. Overlay records over time to show change.

**Build notes.** SVG outlines with clickable regions.

**Neighbors.** anatomical illustration: internal structure · zodiac man [cosmological]: historical body correspondences · odontogram [instruments]: teeth charting

**Corpus examples.** [Mood Free-Body Diagram](https://api.openverse.org/v1/images/5bbbcedc-4a61-4c5b-8799-4f8fa0862c5e/thumb/); [Leavitt bulldog body Diagram](https://api.openverse.org/v1/images/18afd1da-90f5-4bcb-9512-e58f61e2f4c3/thumb/); [Body Diagram](https://api.openverse.org/v1/images/d20eb970-642c-43a7-926a-ac97d94d4982/thumb/) (32 corpus records)

---

### karyotype ideogram

**Tier:** specialist · **Data shape:** physical structure / layout, symbolic code / language · **Task:** locate / navigate
**Also called:** plasmid map

**Encodes.** Chromosomes drawn as standardised banded bars ordered by size, used to locate genes and structural changes; plasmid maps show a circular DNA molecule with genes and sites around it.

**Use when.** A genetics student is locating a gene, interpreting chromosomal abnormalities, or designing a cloning experiment with a plasmid. Useful for genetics students discussing conditions such as Down syndrome or translocations.

**Avoid when.** Association statistics across the genome matter (use a Manhattan plot). Band resolution varies; note the level used.

**Visual grammar.** Chromosomes with centromeres and G-bands; band labels; markers for genes or changes; circular map with labelled features for plasmids. Use consistent band shading and labels.

**Interactions.** Click a band to see genes; highlight a gene's position; zoom.

**Build notes.** ideogram.js for chromosomes; SnapGene viewer or simple SVG for plasmids.

**Neighbors.** manhattan plot [axis-plots]: genome-wide statistics · pedigree chart [node-link]: inheritance in families · cell diagram: where chromosomes are · table [grids-tables]: gene lists by location

**Corpus examples.** [Karyotype](https://api.openverse.org/v1/images/60e98f93-deb7-4c6a-a5ff-e91a12f70b07/thumb/); [Female Karyotype, 2014](https://api.openverse.org/v1/images/2cebf040-8ee0-4c87-925a-4235c99615bc/thumb/); [Amniocentesis results showing 47, XYY karyotype](https://api.openverse.org/v1/images/aa4f7411-e90d-41c7-adcd-626b5182b649/thumb/) (60 corpus records)

---
