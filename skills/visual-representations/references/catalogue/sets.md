# Sets and containment

Membership and overlap shown by enclosure.

3 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** euler diagram, venn diagram
- **Specialist:** swiss cheese model

---

### euler diagram

**Tier:** core · **Data shape:** sets / overlap · **Task:** find relationships

**Encodes.** Sets as closed shapes where overlap, containment and separation show only the relationships that actually hold, so 'all A are B' is drawn as A inside B.

**Use when.** A student is reasoning about categories and logic (all mammals are animals, some animals fly), syllogisms, taxonomies, or overlapping definitions. Valuable in a logic or philosophy course for testing whether arguments are valid by drawing their premises.

**Avoid when.** The student needs to reason about every possible combination (use a Venn diagram); categories are strictly nested (use a tree diagram). Area-proportional versions can be impossible to draw exactly for some data; warn when the layout approximates.

**Visual grammar.** Shapes drawn only where relations exist; containment for subsets; separate shapes for disjoint sets; labels inside or beside shapes. Label each region with counts when sizes are approximate.

**Interactions.** Drag statements to check whether a diagram supports them; toggle area-proportional sizing; hover to list members. Students drag shapes to represent premises, then check if the conclusion holds.

**Build notes.** venn.js and eulerAPE support area-proportional layouts; simple cases in SVG.

**Neighbors.** venn diagram: all combinations shown · tree diagram [node-link]: strict nesting · treemap [proportion-flow]: nested parts with sizes

**Corpus examples.** [Venn and Euler diagrams of 3-ary Boolean relations](https://api.openverse.org/v1/images/dc512f66-72ab-4f47-983c-45097c132b91/thumb/) (10 corpus records)

---

### venn diagram

**Tier:** core · **Data shape:** sets / overlap · **Task:** find relationships, identify / classify

**Encodes.** Every possible logical relation between two or three sets as overlapping circles, so each region is a combination (only A, A and B, all three). Items or counts are written into regions.

**Use when.** A student is comparing and contrasting two or three things (two characters, prokaryotes and eukaryotes, two theories), teaching set theory and probability, or sorting examples by shared features.

**Avoid when.** There are more than three sets (use an Euler diagram or an UpSet-style matrix in a table); region sizes must be proportional to counts (use an area-proportional Euler diagram).

**Visual grammar.** Equal circles in the standard overlapping layout; every intersection present even if empty; set labels outside the circles; content inside regions.

**Interactions.** Drag items into regions to sort them, which makes a strong compare-and-contrast exercise; hover a region to list its members; click to highlight A-only or A-and-B.

**Build notes.** SVG circles with transparency; venn.js for area-proportional versions; simple three-set layouts are easy by hand.

**Neighbors.** euler diagram: only the overlaps that actually exist · table [grids-tables]: feature-by-item comparison · concept map [node-link]: relations between ideas · classification chart [grids-tables]: exclusive categories

**Data forms.** Venn diagram, UpSet plot in `references/forms/relations.md`

**Corpus examples.** [You & Me Venn Diagram Embroidery](https://api.openverse.org/v1/images/b66506b4-a0ec-4c74-9084-9477df9c4bcb/thumb/); [Venn and Euler diagrams of 3-ary Boolean relations; with graphs](https://api.openverse.org/v1/images/9e4636d8-a0e4-4190-8ac8-80a16fdc2e5f/thumb/); [Relation 0001 0110 (Euler diagram)](https://api.openverse.org/v1/images/4b4c7ac9-39cc-4afd-8876-420ff6d425fc/thumb/) (38 corpus records)

---

### swiss cheese model

**Tier:** specialist · **Data shape:** process / procedure · **Task:** explain a mechanism

**Encodes.** Layers of defence against failure drawn as slices of cheese with holes; an accident happens only when holes in every layer line up, so the model shows how multiple safeguards fail together.

**Use when.** A student in health care, engineering, aviation or public health is explaining layered risk control, accident causation, or why combined measures (masks, vaccines, ventilation) matter. Useful in courses on medical errors, cybersecurity or lab safety to discuss why single fixes are not enough.

**Avoid when.** The causal chain is the focus rather than defensive layers (use a bow-tie or Ishikawa diagram). Do not imply holes are fixed; they move over time as conditions change, which is part of the model.

**Visual grammar.** Several parallel slices in perspective; holes of varying size; an arrow passing through aligned holes; each layer labelled. Name what each hole represents (latent conditions, active failures).

**Interactions.** Move or resize holes per layer and see whether the hazard arrow gets through; add or remove layers.

**Build notes.** SVG slices with circular holes; a simple alignment check in JS. A simple SVG with a few circles is enough; avoid heavy 3D.

**Neighbors.** bow-tie diagram [node-link]: causes, barriers and consequences · ishikawa diagram [node-link]: categories of causes · block diagram [schematics]: system layers

**Corpus examples.** [Swiss cheese model textless](https://api.openverse.org/v1/images/720aba08-40da-4a73-8d0b-8ff17b11a789/thumb/); [Swiss cheese model](https://api.openverse.org/v1/images/34fdaedf-466a-4dea-ac85-10985d848c2e/thumb/); [Swiss Cheese Model of Accident Causation](https://api.openverse.org/v1/images/744b12fa-aab0-42a8-a21f-a8d991d12954/thumb/) (4 corpus records)

---
