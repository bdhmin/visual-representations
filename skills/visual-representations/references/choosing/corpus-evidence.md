# Corpus evidence

The taxonomy is grounded in the *Visual Representation Corpus*: 14,115 exemplars organized into a 1,389-category hierarchy (1,043 terminal categories, up to 7 levels deep), running genre → family → mechanism → measured visible structure. 430 distinct mechanisms appear.

## How the corpus maps onto the path

The corpus is organized by **what an artifact is**. This skill reorganizes the same forms by **what the data is like**, so a user can arrive at a form from their data rather than from a name they already know.

| Pathfinder family | Corpus genre(s) | Exemplars | Most common mechanisms |
|---|---|---|---|
| quantities | data-graphic | 3,515 | chart (230), statistical chart (152), bar chart (71), HR diagram (56), Bode plot (38), Q-Q plot (27) |
| time | data-graphic: timeline, calendar, timekeeping | (within data-graphic) | timeline (159), calendar (64), Gantt chart (44), burndown (15) |
| space | map | 1,111 | map (297), road map (74), transit map (62), floor plan (59), topographic map (52) |
| relations | knowledge-representation, network diagrams | 796 | genealogy (48), organizational chart (42), Sankey (41), node-link (40), Venn (37) |
| process | diagram | 4,419 | block diagram (75), sequence diagram (74), state diagram (68), flowchart (53), circuit diagram (54) |
| records | notation, instrument-readout, other forms | 1,439 + 455 + 270 | timetable (29), scoreboard (38), FMEA table (20), departure board (19) |

Each leaf in `data/forms.json` lists its `corpus` precedents as `[mechanism, count]`, using the corpus's own mechanism names.

## Specialist forms

The corpus's main contribution beyond the standard chart vocabulary is its long tail of domain forms: 400+ mechanisms appear fewer than 60 times each. The 31 entries in `specialists` were selected where (a) the form encodes a specific data shape and (b) column names reliably signal that shape. Three entries (candlestick, waterfall, funnel chart) are established forms absent from the corpus and carry a count of 0.

## Measured visual signature

5,474 of 14,115 images (39%) carry measured features on 16 axes (orthogonality, textLike, ink share, colourfulness, brightness, symmetry, etc.). Medians that inform the style targets in SKILL.md:

| Group | n measured | Orthogonality | Text-like | Ink share | Bright share | Colourfulness |
|---|---|---|---|---|---|---|
| Rendered data graphics (crops) | 455 | 0.66 | 0.45 | 0.145 | 0.81 | 27.6 |
| Rendered diagrams (crops) | 522 | 0.72 | 0.39 | 0.107 | 0.86 | 19.6 |
| All data-graphic genre | 565 | 0.52 | 0.62 | 0.270 | 0.01 | 27.0 |
| All diagram genre | 1,270 | 0.59 | 0.64 | 0.186 | 0.01 | 12.8 |
| Instrument readouts | 278 | 0.57 | 0.52 | 0.230 | 0.00 | 54.0 |

The cropped, rendered exemplars (modern screen graphics) are much brighter and sparser than the genre as a whole, which is dominated by photographed print artifacts. Use the rendered rows as targets.

## Limits

- Counts measure what was collected (mostly open-licensed archives), not how effective a form is. A form's frequency is a precedent, not a vote.
- Effectiveness rules (length beats angle, series caps, rates on choropleths) come from perceptual research and the dataviz skill, not from the corpus.
- 61% of exemplars have no measured image features, so visual medians come from a subset.
