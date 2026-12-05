# Catalogue routing

How to find a representation type in the catalogue: 262 types in 14 families, plus 13 interface patterns. Generated from data/types.json, data/forms.json and data/crosswalk.json by scripts/build_catalogue.py; edit the data, not this file.

Every family file is in this folder (`references/catalogue/`). Each entry is a level-three heading, so search a file for `### <type name>` instead of reading all of it.

## Families

| File | Family | How it encodes | Core types | Precedents |
| --- | --- | --- | --- | --- |
| axis-plots.md | Axis-based plots | Values placed by position on one or more quantitative axes. | bar chart, stacked bar chart, histogram, box plot, line chart, area chart, scatterplot, bubble chart, quadrant chart, population pyramid | — |
| proportion-flow.md | Proportion and flow | Encodes amounts as area, angle or band width; shows how a whole splits or moves. | pie chart, treemap, sankey diagram, chord diagram, isotype pictogram chart | — |
| time-sequence.md | Time and sequence | Lays events, steps or durations along a time axis or ordered track. | timeline, gantt chart, calendar, timetable, storyboard | canon table |
| node-link.md | Node-link diagrams | Entities as marks, relations as lines or arrows between them. | network diagram, concept map, mind map, semantic network, tree diagram, organizational chart, family tree, phylogenetic tree (cladogram), decision tree, skill tree, flowchart, process diagram, cycle diagram, state diagram, sequence diagram, dependency graph, food web, ecosystem diagram, ishikawa diagram, bracket chart | — |
| schematics.md | Schematics | Standardized symbols for components, wired together to show a system's structure. | circuit diagram, block diagram, architecture diagram | — |
| sets.md | Sets and containment | Membership and overlap shown by enclosure. | venn diagram, euler diagram | — |
| grids-tables.md | Grids, tables and matrices | Values or symbols placed in rows and columns; meaning comes from row x column. | table, heatmap, periodic table, classification chart, punnett square | vigenere tableau, crossword grid |
| maps.md | Maps | Geographic space as the base layer; other variables painted on it. | reference map, road map, transit map, topographic map, choropleth map, weather map, star chart | fire insurance map, nolli map, battle plan map, stick chart |
| drawings.md | Spatial plans and technical drawings | Scaled drawings of a physical object, building or site. | floor plan, plan drawing, cross-section, exploded view, evacuation plan | muqarnas plan, lines plan |
| craft.md | Craft and making charts | Instructions or templates for building, weaving, cutting or assembling by hand. | knitting chart, cross-stitch chart | ikat binding diagram, modulor |
| notation.md | Notation systems | Symbolic codes that write down sound, movement, language or play. | musical score, tablature, piano roll, code reference chart, phonetic chart, pictogram | gongche notation, neume notation, hieroglyphic sign list, cuneiform tablet, knotted cord record, heraldry |
| instruments.md | Dials, scales and instrument readouts | Readings off a scale, dial or trace, often computed by turning or aligning parts. | dashboard, signal trace, spectrogram, assessment scale | astrolabe, sundial face, slide rule scale, volvelle, equatorium, nocturnal instrument, orrery, cipher wheel, luopan diagram |
| pictorial.md | Pictorial and illustrative | Depicts the thing itself, labeled to explain its parts. | infographic, anatomical illustration, botanical plate, identification plate, cell diagram, eclipse diagram | — |
| cosmological.md | Symbolic, cosmological and pattern diagrams | Correspondence systems, sacred geometry and generative patterns. | — | mandala diagram, yantra, sefirot diagram, horoscope, geomantic figure chart, alchemical symbol chart, zodiac man, tonalamatl, kolam grid |
| interface-patterns.md | Interface patterns | Interaction techniques, not representation types — referenced from type entries. | data table / grid, calendar & scheduling UI, timeline UI, tree / outline UI, diagram editor workspace, guided data exploration, linked map and list, temporal map filtering, geospatial monitoring, interactive map, numbered procedural sequence, animated data visualization, wayfinding system | — |

## Routing table

Data shape, then task, then candidates. Core types are listed first; an asterisk marks a specialist type. The bracket names the family file. Precedent types are not routed here; find them in the families table above or in each family file's contents list.

- **quantities by category**
  - compare → bar chart [axis-plots] · bubble chart [axis-plots] · choropleth map [maps] · heatmap [grids-tables] · isotype pictogram chart [proportion-flow] · population pyramid [axis-plots] · stacked bar chart [axis-plots] · table [grids-tables] (+3 more)
  - rank → bar chart [axis-plots]
  - see trend → dashboard [instruments]
  - see distribution → population pyramid [axis-plots]
  - find relationships → bubble chart [axis-plots]
  - see part-whole → stacked bar chart [axis-plots]
  - trace a path or flow → input-output table* [proportion-flow]
  - locate / navigate → manhattan plot* [axis-plots]
  - read off a value → dashboard [instruments] · table [grids-tables] · input-output table* [proportion-flow] · isochrone map* [maps] · ledger* [grids-tables] · life table* [axis-plots] · scoreboard* [grids-tables]
  - identify / classify → heatmap [grids-tables] · fmea table* [grids-tables] · manhattan plot* [axis-plots]
  - record / transcribe → ledger* [grids-tables] · scoreboard* [grids-tables] · spray chart* [instruments]
  - explain a mechanism → infographic [pictorial]
- **change over time**
  - compare → line chart [axis-plots] · growth percentile chart* [axis-plots] · kaplan-meier survival curve* [axis-plots]
  - see trend → area chart [axis-plots] · dashboard [instruments] · line chart [axis-plots] · burndown chart* [axis-plots] · control chart* [axis-plots] · hydrograph* [axis-plots] · kaplan-meier survival curve* [axis-plots] · keeling curve* [axis-plots] (+3 more)
  - find relationships → phillips curve* [axis-plots]
  - see part-whole → area chart [axis-plots]
  - read off a value → dashboard [instruments] · signal trace [instruments] · spectrogram [instruments] · growth percentile chart* [axis-plots] · hydrograph* [axis-plots] · step chart* [axis-plots] · tone contour diagram* [notation]
  - identify / classify → signal trace [instruments] · spectrogram [instruments] · control chart* [axis-plots] · light curve* [axis-plots]
  - plan / schedule → burndown chart* [axis-plots]
  - explain a mechanism → keeling curve* [axis-plots] · phillips curve* [axis-plots]
- **distribution**
  - compare → box plot [axis-plots] · population pyramid [axis-plots] · forest plot* [axis-plots] · growth percentile chart* [axis-plots] · q-q plot* [axis-plots]
  - see distribution → box plot [axis-plots] · histogram [axis-plots] · population pyramid [axis-plots] · q-q plot* [axis-plots]
  - read off a value → growth percentile chart* [axis-plots] · lexis diagram* [axis-plots] · life table* [axis-plots]
  - identify / classify → ramachandran plot* [axis-plots]
- **correlation / multivariate**
  - compare → bubble chart [axis-plots] · heatmap [grids-tables] · quadrant chart [axis-plots] · ashby chart* [axis-plots] · bland-altman plot* [axis-plots] · ellingham diagram* [axis-plots] · roc curve* [axis-plots]
  - find relationships → bubble chart [axis-plots] · scatterplot [axis-plots] · hertzsprung-russell diagram* [axis-plots] · pca biplot* [axis-plots] · phillips curve* [axis-plots]
  - read off a value → punnett square [grids-tables] · bode plot* [axis-plots] · companion planting chart* [cosmological] · ellingham diagram* [axis-plots] · moody chart* [axis-plots] · nomogram* [axis-plots] · nyquist plot* [axis-plots] · psychrometric chart* [axis-plots] (+3 more)
  - identify / classify → heatmap [grids-tables] · quadrant chart [axis-plots] · ashby chart* [axis-plots] · funnel plot* [axis-plots] · hertzsprung-russell diagram* [axis-plots] · ramachandran plot* [axis-plots] · volcano plot* [axis-plots]
  - explain a mechanism → punnett square [grids-tables] · bode plot* [axis-plots] · hertzsprung-russell diagram* [axis-plots] · phillips curve* [axis-plots]
- **part-to-whole**
  - compare → stacked bar chart [axis-plots] · treemap [proportion-flow] · piper diagram* [axis-plots]
  - see trend → area chart [axis-plots]
  - see part-whole → area chart [axis-plots] · pie chart [proportion-flow] · sankey diagram [proportion-flow] · stacked bar chart [axis-plots] · treemap [proportion-flow] · flame graph* [proportion-flow]
  - trace a path or flow → sankey diagram [proportion-flow]
  - read off a value → soil texture triangle* [axis-plots]
  - identify / classify → flame graph* [proportion-flow] · piper diagram* [axis-plots] · soil texture triangle* [axis-plots]
- **flow / transfer**
  - find relationships → chord diagram [proportion-flow] · food web [node-link]
  - see part-whole → sankey diagram [proportion-flow]
  - trace a path or flow → chord diagram [proportion-flow] · sankey diagram [proportion-flow] · data flow diagram* [node-link] · input-output table* [proportion-flow]
  - read off a value → input-output table* [proportion-flow]
  - explain a mechanism → food web [node-link] · signal flow graph* [schematics]
- **hierarchy**
  - compare → treemap [proportion-flow]
  - find relationships → family tree [node-link] · organizational chart [node-link] · phylogenetic tree (cladogram) [node-link] · tree diagram [node-link] · language family tree* [node-link]
  - see part-whole → treemap [proportion-flow] · flame graph* [proportion-flow]
  - trace a path or flow → bracket chart [node-link] · family tree [node-link] · pedigree chart* [node-link]
  - locate / navigate → organizational chart [node-link]
  - make or assemble → decision tree [node-link]
  - read off a value → bracket chart [node-link]
  - identify / classify → decision tree [node-link] · phylogenetic tree (cladogram) [node-link] · flame graph* [proportion-flow] · pedigree chart* [node-link]
  - plan / schedule → skill tree [node-link]
  - organize ideas → ishikawa diagram [node-link] · mind map [node-link] · tree diagram [node-link]
  - explain a mechanism → ishikawa diagram [node-link] · data structure diagram* [node-link] · roman numeral analysis* [notation] · syntax tree* [node-link]
- **network / relations**
  - find relationships → chord diagram [proportion-flow] · concept map [node-link] · dependency graph [node-link] · family tree [node-link] · food web [node-link] · network diagram [node-link] · semantic network [node-link] · citation network* [node-link] (+5 more)
  - trace a path or flow → chord diagram [proportion-flow] · dependency graph [node-link] · family tree [node-link] · network diagram [node-link] · transit map [maps] · pathway map* [node-link] · revision graph* [node-link]
  - locate / navigate → transit map [maps]
  - make or assemble → circuit diagram [schematics] · riser diagram* [schematics] · wiring diagram* [schematics]
  - read off a value → piping and instrumentation diagram* [schematics] · signalling diagram* [schematics] · single line diagram* [schematics] · space syntax map* [maps]
  - organize ideas → concept map [node-link] · mind map [node-link] · semantic network [node-link]
  - explain a mechanism → architecture diagram [schematics] · block diagram [schematics] · circuit diagram [schematics] · concept map [node-link] · ecosystem diagram [node-link] · food web [node-link] · data structure diagram* [node-link] · pathway map* [node-link]
- **process / procedure**
  - trace a path or flow → flowchart [node-link] · sequence diagram [node-link] · state diagram [node-link] · approach plate* [maps] · bpmn diagram* [node-link] · data flow diagram* [node-link] · pathway map* [node-link]
  - make or assemble → decision tree [node-link] · flowchart [node-link] · bookbinding diagram* [craft] · bpmn diagram* [node-link] · grafting diagram* [craft] · knot board* [craft]
  - read off a value → approach plate* [maps] · decision table* [grids-tables]
  - identify / classify → decision tree [node-link] · knot board* [craft]
  - plan / schedule → skill tree [node-link] · storyboard [time-sequence] · playbook diagram* [node-link]
  - explain a mechanism → block diagram [schematics] · cycle diagram [node-link] · flowchart [node-link] · infographic [pictorial] · process diagram [node-link] · sequence diagram [node-link] · state diagram [node-link] · storyboard [time-sequence] (+8 more)
- **events in time**
  - see trend → timeline [time-sequence] · burndown chart* [axis-plots]
  - trace a path or flow → bracket chart [node-link] · sequence diagram [node-link] · revision graph* [node-link]
  - locate / navigate → calendar [time-sequence]
  - read off a value → bracket chart [node-link] · musical score [notation] · piano roll [notation] · timetable [time-sequence] · departure board* [time-sequence] · geological section* [drawings] · ledger* [grids-tables] · lexis diagram* [axis-plots] (+2 more)
  - record / transcribe → musical score [notation] · dance notation* [notation] · go game record* [grids-tables] · ledger* [grids-tables] · medication chart* [instruments] · scoreboard* [grids-tables]
  - plan / schedule → calendar [time-sequence] · gantt chart [time-sequence] · storyboard [time-sequence] · timetable [time-sequence] · burndown chart* [axis-plots] · line of balance* [time-sequence] · planting calendar* [time-sequence]
  - organize ideas → timeline [time-sequence]
  - explain a mechanism → sequence diagram [node-link] · storyboard [time-sequence] · timeline [time-sequence] · timing chart* [time-sequence]
- **sets / overlap**
  - find relationships → euler diagram [sets] · venn diagram [sets]
  - identify / classify → venn diagram [sets]
- **geographic or celestial space**
  - compare → choropleth map [maps] · cartogram* [proportion-flow] · isogloss map* [maps] · light pollution map* [maps]
  - find relationships → layered geospatial map* [maps]
  - trace a path or flow → road map [maps] · transit map [maps] · approach plate* [maps] · nautical chart* [maps] · orienteering map* [maps]
  - locate / navigate → reference map [maps] · road map [maps] · star chart [maps] · topographic map [maps] · transit map [maps] · hydrological map* [maps] · nautical chart* [maps]
  - read off a value → topographic map [maps] · weather map [maps] · approach plate* [maps] · isochrone map* [maps] · radiation pattern diagram* [instruments] · space syntax map* [maps] · stereonet* [instruments]
  - identify / classify → star chart [maps] · geological map* [maps]
  - record / transcribe → excavation plan* [maps] · range card* [drawings]
  - plan / schedule → permaculture zone map* [maps]
- **physical structure / layout**
  - find relationships → deployment diagram* [node-link]
  - trace a path or flow → evacuation plan [drawings] · maze diagram* [cosmological]
  - locate / navigate → evacuation plan [drawings] · floor plan [drawings] · plan drawing [drawings] · body diagram* [pictorial] · dungeon map* [maps] · karyotype ideogram* [pictorial]
  - make or assemble → circuit diagram [schematics] · cross-stitch chart [craft] · exploded view [drawings] · knitting chart [craft] · bookbinding diagram* [craft] · brick bond diagram* [craft] · framing plan* [drawings] · girih pattern* [cosmological] (+8 more)
  - read off a value → geological section* [drawings] · memory map* [maps] · piping and instrumentation diagram* [schematics] · shadow study* [drawings] · signalling diagram* [schematics] · visual field chart* [instruments]
  - identify / classify → anatomical illustration [pictorial] · botanical plate [pictorial] · cell diagram [pictorial] · identification plate [pictorial] · girih pattern* [cosmological] · knot board* [craft] · radiograph* [instruments]
  - record / transcribe → crime scene sketch* [drawings] · excavation plan* [maps] · go game record* [grids-tables] · odontogram* [instruments] · range card* [drawings] · spray chart* [instruments]
  - plan / schedule → floor plan [drawings] · dungeon map* [maps] · permaculture zone map* [maps] · playbook diagram* [node-link] · stage plot* [drawings]
  - explain a mechanism → anatomical illustration [pictorial] · cell diagram [pictorial] · circuit diagram [schematics] · cross-section [drawings] · eclipse diagram [pictorial] · exploded view [drawings] · patent drawing* [drawings] · playbook diagram* [node-link] (+3 more)
- **states & dynamics**
  - trace a path or flow → state diagram [node-link]
  - read off a value → mohr's circle* [axis-plots] · phase diagram* [axis-plots] · pourbaix diagram* [axis-plots]
  - explain a mechanism → state diagram [node-link] · bifurcation diagram* [axis-plots] · hodograph* [axis-plots] · mohr's circle* [axis-plots] · petri net* [node-link] · phase diagram* [axis-plots] · phase portrait* [axis-plots] · root locus* [axis-plots] (+1 more)
- **symbolic code / language**
  - locate / navigate → karyotype ideogram* [pictorial]
  - make or assemble → cross-stitch chart [craft] · knitting chart [craft] · tablature [notation]
  - read off a value → code reference chart [notation] · musical score [notation] · piano roll [notation] · tablature [notation] · blissymbolics chart* [notation] · braille music* [notation] · jianpu notation* [notation] · karnaugh map* [grids-tables] (+4 more)
  - identify / classify → code reference chart [notation] · phonetic chart [notation] · pictogram [notation] · care symbol chart* [notation] · military symbology* [notation] · type specimen* [craft]
  - record / transcribe → musical score [notation] · dance notation* [notation] · sign language notation* [notation]
  - explain a mechanism → graphic score* [notation] · interlinear gloss* [notation] · roman numeral analysis* [notation] · syntax tree* [node-link] · vowel quadrilateral* [notation]
- **cycles & periodicity**
  - locate / navigate → calendar [time-sequence]
  - read off a value → shadow study* [drawings]
  - plan / schedule → calendar [time-sequence] · planting calendar* [time-sequence]
  - explain a mechanism → cycle diagram [node-link] · eclipse diagram [pictorial]
- **classification**
  - compare → quadrant chart [axis-plots] · table [grids-tables] · ashby chart* [axis-plots] · isogloss map* [maps] · piper diagram* [axis-plots]
  - find relationships → periodic table [grids-tables] · phylogenetic tree (cladogram) [node-link] · semantic network [node-link] · hertzsprung-russell diagram* [axis-plots] · language family tree* [node-link] · uml class diagram* [node-link]
  - make or assemble → door schedule* [grids-tables] · girih pattern* [cosmological]
  - read off a value → assessment scale [instruments] · periodic table [grids-tables] · table [grids-tables] · door schedule* [grids-tables] · phase diagram* [axis-plots] · pourbaix diagram* [axis-plots] · soil texture triangle* [axis-plots]
  - identify / classify → classification chart [grids-tables] · identification plate [pictorial] · periodic table [grids-tables] · phonetic chart [notation] · phylogenetic tree (cladogram) [node-link] · quadrant chart [axis-plots] · ashby chart* [axis-plots] · fingerprint classification chart* [notation] (+6 more)
  - organize ideas → classification chart [grids-tables] · semantic network [node-link]
  - explain a mechanism → hertzsprung-russell diagram* [axis-plots] · phase diagram* [axis-plots]
- **measured signal**
  - see trend → control chart* [axis-plots] · light curve* [axis-plots]
  - read off a value → signal trace [instruments] · spectrogram [instruments] · weather map [maps] · audiogram* [instruments] · bode plot* [axis-plots] · instrument panel* [instruments] · nyquist plot* [axis-plots] · skew-t diagram* [axis-plots] (+2 more)
  - identify / classify → signal trace [instruments] · spectrogram [instruments] · control chart* [axis-plots] · light curve* [axis-plots] · particle track record* [instruments]
  - explain a mechanism → bode plot* [axis-plots] · timing chart* [time-sequence]

## Data forms and catalogue types

87 of the 106 data forms that `scripts/pathfind.py` and the decision path pick have a catalogue type to match. When a choice lands on one of these, read both entries: the data form for dimensions, channels, encoding and composition, the catalogue type for tier, neighbors, interactions and corpus examples. *same* means the two name the same form; *close* means the data form is a variant of the type or its nearest relative.

| Data form | Its entry | Catalogue type | Match |
| --- | --- | --- | --- |
| Audiogram | choosing/specialists.md | audiogram [instruments] | same |
| Bland–Altman plot | choosing/specialists.md | bland-altman plot [axis-plots] | same |
| Bode plot | choosing/specialists.md | bode plot [axis-plots] | same |
| Flame graph | choosing/specialists.md | flame graph [proportion-flow] | same |
| Forest plot | choosing/specialists.md | forest plot [axis-plots] | same |
| Funnel plot | choosing/specialists.md | funnel plot [axis-plots] | same |
| Growth percentile chart | choosing/specialists.md | growth percentile chart [axis-plots] | same |
| Hertzsprung–Russell diagram | choosing/specialists.md | hertzsprung-russell diagram [axis-plots] | same |
| Kaplan–Meier survival curve | choosing/specialists.md | kaplan-meier survival curve [axis-plots] | same |
| Light curve | choosing/specialists.md | light curve [axis-plots] | same |
| Manhattan plot | choosing/specialists.md | manhattan plot [axis-plots] | same |
| Mohr's circle | choosing/specialists.md | mohr's circle [axis-plots] | same |
| PCA biplot | choosing/specialists.md | pca biplot [axis-plots] | same |
| Phase portrait | choosing/specialists.md | phase portrait [axis-plots] | same |
| Piper / Stiff diagram | choosing/specialists.md | piper diagram [axis-plots] | same |
| Population pyramid | choosing/specialists.md | population pyramid [axis-plots] | same |
| Psychrometric chart | choosing/specialists.md | psychrometric chart [axis-plots] | same |
| Q-Q plot | choosing/specialists.md | q-q plot [axis-plots] | same |
| Ramachandran plot | choosing/specialists.md | ramachandran plot [axis-plots] | same |
| Rating curve / hydrograph | choosing/specialists.md | hydrograph [axis-plots] | same |
| Rating curve / hydrograph | choosing/specialists.md | rating curve [axis-plots] | same |
| ROC curve | choosing/specialists.md | roc curve [axis-plots] | same |
| Skew-T log-P diagram | choosing/specialists.md | skew-t diagram [axis-plots] | close |
| Soil texture triangle | choosing/specialists.md | soil texture triangle [axis-plots] | same |
| Spectrogram | choosing/specialists.md | spectrogram [instruments] | same |
| Stereonet | choosing/specialists.md | stereonet [instruments] | same |
| Volcano plot | choosing/specialists.md | volcano plot [axis-plots] | same |
| Block / architecture diagram | forms/process.md | architecture diagram [schematics] | same |
| Block / architecture diagram | forms/process.md | block diagram [schematics] | close |
| Entity-relationship diagram | forms/process.md | entity relationship diagram [node-link] | same |
| Exploded view | forms/process.md | exploded view [drawings] | same |
| Flowchart | forms/process.md | flowchart [node-link] | same |
| Ishikawa (fishbone) diagram | forms/process.md | ishikawa diagram [node-link] | same |
| Isometric drawing | forms/process.md | exploded view [drawings] | close |
| Isometric drawing | forms/process.md | orthographic projection [drawings] | close |
| Mind map | forms/process.md | mind map [node-link] | same |
| Sequence diagram | forms/process.md | sequence diagram [node-link] | same |
| State diagram | forms/process.md | state diagram [node-link] | same |
| Swimlane / activity diagram | forms/process.md | activity diagram [node-link] | same |
| 100% stacked bars | forms/quantities.md | stacked bar chart [axis-plots] | close |
| Bar chart of shares | forms/quantities.md | bar chart [axis-plots] | close |
| Box plot with points | forms/quantities.md | box plot [axis-plots] | close |
| Bubble chart | forms/quantities.md | bubble chart [axis-plots] | same |
| Contour plot | forms/quantities.md | topographic map [maps] | close |
| Diverging bar chart | forms/quantities.md | bar chart [axis-plots] | close |
| Diverging stacked bar | forms/quantities.md | stacked bar chart [axis-plots] | close |
| Faceted scatterplot | forms/quantities.md | scatterplot [axis-plots] | close |
| Grouped bar chart | forms/quantities.md | bar chart [axis-plots] | close |
| Heatmap | forms/quantities.md | heatmap [grids-tables] | same |
| Hexbin density plot | forms/quantities.md | scatterplot [axis-plots] | close |
| Histogram | forms/quantities.md | histogram [axis-plots] | same |
| Scatterplot | forms/quantities.md | scatterplot [axis-plots] | same |
| Scatterplot matrix | forms/quantities.md | scatterplot [axis-plots] | close |
| Single stacked bar | forms/quantities.md | stacked bar chart [axis-plots] | close |
| Sorted bar chart | forms/quantities.md | bar chart [axis-plots] | close |
| Top-N bar + Other | forms/quantities.md | bar chart [axis-plots] | close |
| Table | forms/records.md | table [grids-tables] | same |
| Adjacency matrix | forms/relations.md | heatmap [grids-tables] | close |
| Adjacency matrix | forms/relations.md | network diagram [node-link] | close |
| Alluvial (parallel sets) | forms/relations.md | sankey diagram [proportion-flow] | close |
| Chord diagram | forms/relations.md | chord diagram [proportion-flow] | same |
| Family tree / cladogram | forms/relations.md | family tree [node-link] | same |
| Family tree / cladogram | forms/relations.md | phylogenetic tree (cladogram) [node-link] | same |
| Node-link diagram | forms/relations.md | network diagram [node-link] | close |
| Org chart | forms/relations.md | organizational chart [node-link] | same |
| Sankey diagram | forms/relations.md | sankey diagram [proportion-flow] | same |
| Tree diagram | forms/relations.md | tree diagram [node-link] | same |
| Treemap | forms/relations.md | treemap [proportion-flow] | same |
| UpSet plot | forms/relations.md | venn diagram [sets] | close |
| Venn diagram | forms/relations.md | venn diagram [sets] | same |
| Choropleth map | forms/space.md | choropleth map [maps] | same |
| Itinerary route map | forms/space.md | road map [maps] | close |
| Proportional symbol map | forms/space.md | choropleth map [maps] | close |
| Shaded relief map | forms/space.md | topographic map [maps] | close |
| Slice viewer | forms/space.md | cross-section [drawings] | close |
| Strip map | forms/space.md | transit map [maps] | same |
| Tile grid map | forms/space.md | cartogram [proportion-flow] | close |
| Annotated trend | forms/time.md | line chart [axis-plots] | close |
| Bump chart | forms/time.md | line chart [axis-plots] | close |
| Burndown chart | forms/time.md | burndown chart [axis-plots] | same |
| Calendar heatmap | forms/time.md | calendar [time-sequence] | close |
| Calendar heatmap | forms/time.md | heatmap [grids-tables] | close |
| Column chart over time | forms/time.md | bar chart [axis-plots] | close |
| Control chart | forms/time.md | control chart [axis-plots] | same |
| Emphasis line chart | forms/time.md | line chart [axis-plots] | close |
| Gantt chart | forms/time.md | gantt chart [time-sequence] | same |
| Kaplan–Meier curve | forms/time.md | kaplan-meier survival curve [axis-plots] | close |
| Line chart | forms/time.md | line chart [axis-plots] | same |
| Multi-line chart | forms/time.md | line chart [axis-plots] | close |
| Series × time heatmap | forms/time.md | heatmap [grids-tables] | close |
| Slope chart | forms/time.md | line chart [axis-plots] | close |
| Stacked area chart | forms/time.md | area chart [axis-plots] | close |
| Timeline | forms/time.md | timeline [time-sequence] | same |
