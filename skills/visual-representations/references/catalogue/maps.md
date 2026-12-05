# Maps

Geographic space as the base layer; other variables painted on it.

25 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** choropleth map, reference map, road map, star chart, topographic map, transit map, weather map
- **Specialist:** approach plate, dungeon map, excavation plan, geological map, hydrological map, isochrone map, isogloss map, layered geospatial map, light pollution map, memory map, nautical chart, orienteering map, permaculture zone map, space syntax map
- **Precedent:** battle plan map, fire insurance map, nolli map, stick chart

---

### choropleth map

**Tier:** core · **Data shape:** geographic or celestial space, quantities by category · **Task:** compare

**Encodes.** A variable (usually a rate or proportion) shown by shading regions such as countries, states or counties.

**Use when.** A student is comparing a measure across regions: literacy rates by country, vote share by county, disease incidence by state, average income by neighbourhood. Useful for social science projects using census data, where students compare regions and discuss inequality.

**Avoid when.** The variable is a raw count (large regions dominate; normalise or use proportional symbols or a cartogram); regions differ hugely in size and population. Different classification schemes (quantiles, equal intervals) change the story; show which is used.

**Visual grammar.** A sequential palette for magnitudes, diverging for above or below a midpoint; classed bins stated in a legend; normalised values; boundaries thin and neutral.

**Interactions.** Hover for the value; a time slider; switch variables; click a region to show its trend in a linked chart.

**Build notes.** d3-geo with TopoJSON, Plotly choropleth, Vega-Lite geoshape, or Leaflet with GeoJSON; data joined by region code.

**Neighbors.** cartogram [proportion-flow]: regions sized by data · reference map: no data layer · heatmap [grids-tables]: non-geographic grid · layered geospatial map: several layers

**Data forms.** Choropleth map, Proportional symbol map in `references/forms/space.md`

**Corpus examples.** [2026 Farrer by election SA2 vote map](https://api.openverse.org/v1/images/9f258b1b-cda0-40fb-a10c-07cc16858d35/thumb/); [Mapa de artistas PortAmérica](https://api.openverse.org/v1/images/51c817d1-0f4c-4b50-bf89-ff7d11894f71/thumb/) (9 corpus records)

---

### reference map

**Tier:** core · **Data shape:** geographic or celestial space · **Task:** locate / navigate
**Also called:** world map, bird's-eye view map, map projection

**Encodes.** Geographic space (coastlines, borders, places, features) projected onto a flat surface so locations and spatial relations can be read; world maps and regional maps, with the projection shaping what is distorted.

**Use when.** A student needs to show where things are: places in a history or literature unit, field sites for a project, countries in a case study, or to discuss map projections and their biases.

**Avoid when.** A variable should be compared across regions (use a choropleth map); routes matter more than geography (use a transit map); size should reflect data (use a cartogram).

**Visual grammar.** A stated projection suited to the area (equal-area for comparing sizes); a scale bar and north arrow at regional scale; restrained base colours; labels without overlap.

**Interactions.** Pan and zoom; click places for information; switch projections to show distortion; toggle layers.

**Build notes.** Leaflet or MapLibre for slippy maps with OpenStreetMap tiles; d3-geo with TopoJSON (world-atlas) for projections in SVG.

**Neighbors.** choropleth map: data by region · topographic map: terrain · cartogram [proportion-flow]: data-sized regions · star chart: the sky as a map

**Corpus examples.** [Circular world map](https://api.openverse.org/v1/images/e3eb2624-21c6-4ba1-bd8f-a1710683eab6/thumb/); [Map - IMG_1529](https://api.openverse.org/v1/images/a97b27b6-7b35-4c0f-9e0f-b86cae529340/thumb/); [Map - IMG_1530](https://api.openverse.org/v1/images/481b6326-ebbb-4eaf-959d-bdaf51345585/thumb/) (21 corpus records)

---

### road map

**Tier:** core · **Data shape:** geographic or celestial space · **Task:** locate / navigate, trace a path or flow
**Also called:** route map

**Encodes.** Roads, routes and places for navigation, with road classes by colour and width, distances, and points of interest; route maps highlight one journey.

**Use when.** A student is planning a trip or field visit, mapping a historical journey (a migration, an expedition), or explaining a route in a story. Literature and history students mapping journeys (Odysseus, Lewis and Clark, a novel's road trip) gain spatial understanding.

**Avoid when.** A public-transport network matters more than geography (use a transit map); terrain matters (use a topographic map). Historical routes are often uncertain; mark uncertain segments with dashed lines.

**Visual grammar.** Road hierarchy by colour and weight; labelled places; the route highlighted; a scale bar; a legend.

**Interactions.** Animate along the route; click stops for details; compute distances.

**Build notes.** Leaflet or MapLibre with GeoJSON lines; routing via OSRM or similar. Store routes as GeoJSON LineStrings with properties for dates.

**Neighbors.** transit map: schematic network · reference map: general geography · orienteering map: navigation on foot

**Data forms.** Itinerary route map in `references/forms/space.md`

**Corpus examples.** [Cyprus Road Map highways](https://api.openverse.org/v1/images/aaf41ad7-b8b5-48bb-ad0d-ed7d2d070484/thumb/); [Couple consulting a road map in front of the Trans-Canada highway sign, Ottawa, Ontario / Couple en train de c](https://api.openverse.org/v1/images/e089f7e1-3986-4536-91b9-2b27ad50c4f4/thumb/); [1955 British Columbia Government Road Map](https://api.openverse.org/v1/images/b4a1158a-3e2a-4101-ac0b-dd2433ff5dc4/thumb/) (77 corpus records)

---

### star chart

**Tier:** core · **Data shape:** geographic or celestial space · **Task:** locate / navigate, identify / classify

**Encodes.** Positions of stars, constellations and celestial objects on the sky, projected with coordinates (right ascension and declination) and magnitude shown by dot size.

**Use when.** An astronomy student is finding objects, learning constellations, planning observations, or studying how cultures mapped the sky. Also useful for cultural astronomy, comparing constellation systems from different cultures.

**Avoid when.** Physical properties of stars are the question (use a Hertzsprung-Russell diagram). Charts are for a latitude and time; using the wrong settings causes confusion outdoors.

**Visual grammar.** Stars sized by brightness; constellation lines and names; a coordinate grid; the horizon for a given time and place. Show the horizon and cardinal directions for observation planning.

**Interactions.** Set date, time and location; drag to rotate the sky; click objects for information.

**Build notes.** d3-celestial or Stellarium Web; HYG database for star positions.

**Neighbors.** reference map: maps of Earth · hertzsprung-russell diagram [axis-plots]: stellar properties · astrolabe [instruments]: instrument for sky positions · horoscope [cosmological]: astrological sky charts

**Corpus examples.** [Surrounding the base is a terrazzo floor, inlaid with a star chart, or celestial map. The chart preserves for ](https://api.openverse.org/v1/images/6fe19364-fecd-42fa-bf3e-55231b461792/thumb/); [From Urania's Mirror: Perseus and Caput Medusæ, 1825](https://api.openverse.org/v1/images/379453f6-999e-4b92-a538-ba8f0226e650/thumb/); [Sidney Hall&rsquo;s (1831) astronomical chart illustration of Gloria Frederici, Andromeda. Original from Libra](https://api.openverse.org/v1/images/055cff82-95c7-41ab-a933-368349590bd6/thumb/) (40 corpus records)

---

### topographic map

**Tier:** core · **Data shape:** geographic or celestial space · **Task:** locate / navigate, read off a value
**Also called:** contour map

**Encodes.** The shape of the land using contour lines (lines of equal elevation), with spacing showing slope, plus water, vegetation and human features.

**Use when.** A geography, geology, environmental or outdoor-education student is reading terrain, planning a hike or field site, or learning how contours represent 3D shape. Students planning fieldwork or hikes can calculate gradients and choose safe routes.

**Avoid when.** Only locations matter (use a reference map); a non-specialist audience needs to sense relief quickly (add hillshading or a 3D view). Beginners misread closely spaced lines; explain that close means steep.

**Visual grammar.** Contour lines at a stated interval with index contours labelled; hillshading optional; standard symbols; scale and grid.

**Interactions.** Hover for elevation; draw a line and see its elevation profile; toggle 3D terrain; flood the map to a chosen level.

**Build notes.** MapLibre with terrain tiles; d3-contour to generate contours from elevation grids; USGS and national map services provide data.

**Neighbors.** geological map: rock types · cross-section [drawings]: profile through the terrain · orienteering map: navigation detail · reference map: general geography

**Data forms.** Contour plot in `references/forms/quantities.md` · Shaded relief map in `references/forms/space.md`

**Corpus examples.** [Contour plan of a portion of the City of Vancouver](https://api.openverse.org/v1/images/797a24bd-21c0-46aa-8cad-b845ab41fb77/thumb/); [Last Glacial Maximum topo contours of Europe 1](https://api.openverse.org/v1/images/445096ff-d7c6-4a45-8498-b883ab57f42b/thumb/); [Aegean sea and Western Anatolia regions large topographic basemap](https://api.openverse.org/v1/images/a82c049a-31ad-4e48-8b41-e3374d0a0aaf/thumb/) (140 corpus records)

---

### transit map

**Tier:** core · **Data shape:** geographic or celestial space, network / relations · **Task:** trace a path or flow, locate / navigate
**Also called:** spider map, strip map

**Encodes.** A public transport network as a schematic diagram: lines straightened to horizontal, vertical and 45-degree angles, stations evenly spaced, geography distorted so connections and interchanges are clear (the London Underground model).

**Use when.** A student is navigating or designing a transport network, or using the metro-map metaphor to show any set of parallel paths that share stops: a curriculum (courses as stations, pathways as lines), a project's workstreams, themes running through a book.

**Avoid when.** Real distances or geography matter (use a road or reference map).

**Visual grammar.** Lines in distinct colours; stations as ticks; interchanges as circles; 45-degree angles; a legend; spider maps show all routes from one stop.

**Interactions.** Highlight a line; click a station for connections; plan a route between two stations.

**Build notes.** SVG drawn by hand from a station list, or metro-map layout tools (Metro Map Maker); d3 for interactivity.

**Neighbors.** road map: geographic routes · network diagram [node-link]: general connections · signalling diagram [schematics]: rail operations · timeline [time-sequence]: parallel threads over time

**Data forms.** Strip map in `references/forms/space.md`

**Corpus examples.** [San Francisco Municipal Railway Transit System Location Map (1966)](https://api.openverse.org/v1/images/efe61011-fc0c-4393-89eb-edffeb0525ed/thumb/); [Proposed Rapid Transit Lines, San Francisco (1935)](https://api.openverse.org/v1/images/ca90ea5f-449a-4374-b0f4-d3c83e7a711e/thumb/); [Map of Proposed Rapid Transit Routes for San Francisco (1936)](https://api.openverse.org/v1/images/19acdfca-1728-45dc-91f8-9dcdb27b642e/thumb/) (170 corpus records)

---

### weather map

**Tier:** core · **Data shape:** geographic or celestial space, measured signal · **Task:** read off a value
**Also called:** forecast cone map, station model plot

**Encodes.** The state of the atmosphere at a time over a region: pressure isobars, fronts, highs and lows, precipitation and temperature; station model plots pack many observations into a glyph at each station; forecast cone maps show storm track uncertainty.

**Use when.** A geography or meteorology student is interpreting fronts and pressure systems, or explaining a forecast. Also useful for connecting daily weather to forecasts in geography classes, using live data.

**Avoid when.** One location's conditions over time are the question (use a line chart). Mixing too many layers makes the map illegible; show pressure and fronts first.

**Visual grammar.** Isobars labelled in hPa; front symbols (triangles and semicircles); H and L centres; colour for precipitation or temperature; time stamp. Use standard front symbols and a legend for precipitation intensity.

**Interactions.** Animate through time; toggle layers; hover for local values.

**Build notes.** Leaflet with weather tile layers; MetPy for station models; NOAA and ECMWF open data.

**Neighbors.** skew-t diagram [axis-plots]: vertical profile · topographic map: contours · choropleth map: values by region

**Corpus examples.** [Matthew cone of uncertainty and forecast projection](https://api.openverse.org/v1/images/64b44f2e-9c58-48fc-a794-4ef7b2e61e09/thumb/); [10 Years Later: Forecast Improvements -- Hurricane Katrina Cone of Uncertainty, 2005 vs. Today](https://api.openverse.org/v1/images/b8fabd1d-383f-4582-b9a7-fec585b6198a/thumb/) (16 corpus records)

---

### approach plate

**Tier:** specialist · **Data shape:** geographic or celestial space, process / procedure · **Task:** trace a path or flow, read off a value
**Also called:** airport diagram

**Encodes.** An aviation chart for landing at an airport by instruments: a plan view of the approach path, a profile view of the descent, minimum altitudes, frequencies and missed-approach steps; airport diagrams show taxiways and runways.

**Use when.** An aviation student is learning instrument procedures, or as a precedent for combining plan and profile views with procedural text. Also useful in human factors courses for analysing information density and error-prone layouts.

**Avoid when.** General navigation is the topic (use a road or nautical chart). Teaching versions must never be used for real navigation.

**Visual grammar.** Plan view, profile view and minimums in fixed boxes; standard symbols; headings and altitudes. Keep the standard layout; pilots rely on consistent positions.

**Interactions.** Step through the procedure; highlight current segment.

**Build notes.** FAA publishes plates as PDFs; recreate as SVG for teaching.

**Neighbors.** cross-section [drawings]: profile views · road map: route navigation · flowchart [node-link]: procedural steps · timeline [time-sequence]: the procedure as a sequence

**Corpus examples.** [Approach Plate](https://api.openverse.org/v1/images/dba6b9d8-e249-41e3-9304-07ae04b94f5e/thumb/); [Approach Plate (250505122)](https://api.openverse.org/v1/images/137046f3-dc43-4ae7-92f8-527e003b0853/thumb/); [Halifax airport diagram](https://api.openverse.org/v1/images/c7e0bc28-7ceb-4d5a-ad9a-14871bd56ce7/thumb/) (25 corpus records)

---

### dungeon map

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** locate / navigate, plan / schedule
**Also called:** hex map

**Encodes.** A game world's rooms and corridors on a square or hex grid, with doors, traps and features, used for tabletop role-playing and level design.

**Use when.** A student is designing a game level, mapping a fictional world from a novel, or as a playful model for exploring connected spaces. Students writing interactive fiction or designing games learn about spatial pacing and navigation.

**Avoid when.** Real-world geography is involved (use a reference map). Overly complex layouts frustrate players; consider readability.

**Visual grammar.** Grid; rooms and corridors; door and trap symbols; numbered rooms keyed to descriptions. Use consistent symbols with a key and keep the grid visible.

**Interactions.** Fog of war reveal; click rooms for descriptions; move a token. Pathfinding demo between two rooms.

**Build notes.** SVG or canvas grid; hex grids via honeycomb-grid.

**Neighbors.** floor plan [drawings]: real buildings · maze diagram [cosmological]: paths and dead ends · network diagram [node-link]: room connectivity

**Corpus examples.** [Hand-Drawn Dungeon Map with Crosshatch Pattern](https://api.openverse.org/v1/images/d89f9859-b7ae-4e76-a1c4-84b214eabbc6/thumb/); [Goblyn Dungeon Map Icons](https://api.openverse.org/v1/images/51b30591-ce6d-4836-b5e3-50cc07b211b5/thumb/); [Goblyn Dungeon Map Template and Map Symbols](https://api.openverse.org/v1/images/c12f1949-73a7-4669-b295-19ca5fc2cdfc/thumb/) (29 corpus records)

---

### excavation plan

**Tier:** specialist · **Data shape:** physical structure / layout, geographic or celestial space · **Task:** record / transcribe

**Encodes.** An archaeological site's trenches, features and finds recorded on a grid, with context numbers and elevations.

**Use when.** An archaeology or anthropology student is recording or interpreting a dig, or learning stratigraphic recording. Useful in archaeology field schools for teaching recording standards, and in history to connect objects to locations.

**Avoid when.** The vertical sequence matters (use a geological section, the archaeological section drawing). Plans show one moment of excavation; link them to sections for the full picture.

**Visual grammar.** Site grid with coordinates; feature outlines; find spots; context numbers; scale and north. Use consistent symbols for feature types and show datum points.

**Interactions.** Toggle layers by context or period; click finds for details. Toggle finds by material type.

**Build notes.** SVG on a grid, or QGIS exports.

**Neighbors.** geological section [drawings]: vertical layers · plan drawing [drawings]: site plans · crime scene sketch [drawings]: recording a scene · layered geospatial map: GIS layers

**Corpus examples.** [Vrokastro, Crete. Plan of Site As Excavated, 1910](https://api.openverse.org/v1/images/7a078b36-c062-406a-be38-518b0568377e/thumb/); [Zygouries-General plan of the excavations](https://api.openverse.org/v1/images/a7068447-08a9-4a4d-961a-48b728c29bf6/thumb/); [WWII Bunker - Cracroft Caverns](https://api.openverse.org/v1/images/03b6c893-ad8a-4452-95dc-50cfca3ba5a8/thumb/) (3 corpus records)

---

### geological map

**Tier:** specialist · **Data shape:** geographic or celestial space, classification · **Task:** identify / classify
**Also called:** soil map, land use map, forest stand map

**Encodes.** The rock units, soil types or land uses exposed at the surface, as coloured areas, with structural symbols (strike and dip, faults, folds).

**Use when.** A geology, earth science, soil or land-use student is interpreting what lies beneath, planning fieldwork, or relating geology to landscape. Students on field courses use them to predict what rocks they will find and to interpret landscape features.

**Avoid when.** The vertical sequence of layers matters (use a geological section or stratigraphic column). Map colours follow conventions that differ by country; include a legend.

**Visual grammar.** Standard colours and codes per unit; a legend in age order; structural symbols; contacts and faults as lines. Order the legend by age, youngest at top.

**Interactions.** Click a unit for its description; overlay topography; draw a section line and generate a profile.

**Build notes.** Macrostrat API and national surveys; Leaflet or MapLibre with vector layers.

**Neighbors.** geological section [drawings]: layers in profile · topographic map: terrain · choropleth map: statistics by region · cross-section [drawings]: profile through the area

**Corpus examples.** [Fossils that helped develop the first geological map](https://api.openverse.org/v1/images/c5bcd73d-9d32-4f59-b99e-5b62a62e2808/thumb/); [Geological map - William Smith, 1815 - BL](https://api.openverse.org/v1/images/51fd25cf-b45d-42c4-bfe5-c236f3805f7a/thumb/); [New index geological map British](https://api.openverse.org/v1/images/96dfbade-ab2c-487c-9f7e-1cb633e3208a/thumb/) (32 corpus records)

---

### hydrological map

**Tier:** specialist · **Data shape:** geographic or celestial space · **Task:** locate / navigate
**Also called:** hydrologic unit map

**Encodes.** Water features and watersheds: rivers, lakes, drainage basins and boundaries, often with flow direction or stream order.

**Use when.** An environmental, geography or civil engineering student is studying a watershed, pollution spread, or flood risk. Useful for projects on water quality, where students trace pollutants from source to river.

**Avoid when.** Flow quantity over time matters (use a hydrograph). Watershed boundaries cross political borders; do not clip at administrative boundaries.

**Visual grammar.** Rivers in blue with width by order; basin boundaries; gauges marked; a legend. Use river width or tone for stream order and mark basin outlets.

**Interactions.** Click a point to trace downstream or delineate its upstream catchment. Click a pollution source and highlight everything downstream.

**Build notes.** USGS Watershed Boundary Dataset or HydroSHEDS; MapLibre.

**Neighbors.** hydrograph [axis-plots]: flow over time · topographic map: terrain · reference map: general geography · choropleth map: statistics by basin

**Corpus examples.** [File:Map of the Susquehanna River watershed with Juniata River watershed highlighted.png](https://api.openverse.org/v1/images/cc7218f8-33a5-4725-a229-5034c7d860f0/thumb/); [Klamath Basin map](https://api.openverse.org/v1/images/44d842e9-ecef-4975-bfb1-27c410345671/thumb/); [Indus River basin map](https://api.openverse.org/v1/images/e183dbdf-fd24-4628-a9e5-b61ee40ccd2a/thumb/) (17 corpus records)

---

### isochrone map

**Tier:** specialist · **Data shape:** geographic or celestial space, quantities by category · **Task:** read off a value

**Encodes.** Zones reachable from a point within given travel times, drawn as contour-like bands.

**Use when.** A student is analysing access (how far students live from campus within 30 minutes, hospital access, food deserts) or urban planning. Good for equity projects, such as which neighbourhoods can reach a clinic or library within 20 minutes by transit.

**Avoid when.** Straight-line distance is enough (use rings on a reference map). Results depend on time of day and data quality; state assumptions.

**Visual grammar.** Origin marked; nested bands by time interval; a sequential palette; mode of travel stated. Use a light-to-dark sequence from near to far and keep the base map muted.

**Interactions.** Move the origin; switch travel mode; adjust time thresholds. Compare two origins side by side.

**Build notes.** Isochrone APIs (openrouteservice, Mapbox) with Leaflet or MapLibre.

**Neighbors.** topographic map: contours of elevation · choropleth map: values by region · road map: routes

**Corpus examples.** [Section of Austro-Hungarian Empire Railway Network 1912 Isochrone Map](https://api.openverse.org/v1/images/1760f2cf-16ca-4285-8fff-e3d28042cf1b/thumb/); [automobile isochron map](https://api.openverse.org/v1/images/c88193d5-17de-4ecc-b8b0-e1b97e71ef0d/thumb/); [2018_08_300103 - Isochronic Map of Austria-Hungary](https://api.openverse.org/v1/images/a735315b-7cf5-4519-a93f-0fd25edcc205/thumb/) (13 corpus records)

---

### isogloss map

**Tier:** specialist · **Data shape:** geographic or celestial space, classification · **Task:** compare

**Encodes.** Boundaries between areas where different words or pronunciations are used (for example soda versus pop), drawn as lines on a map; bundles of isoglosses mark dialect regions.

**Use when.** A linguistics student is studying dialects, language variation, or language contact. Students can run their own small survey (what do you call a soft drink) and map results.

**Avoid when.** Language ancestry matters (use a language family tree). Isoglosses rarely form crisp lines; show gradients or point data where possible.

**Visual grammar.** Lines or shaded areas by variant; a legend of words; bundles highlighted. Use distinct line styles for different features so bundles are visible.

**Interactions.** Switch the word shown; hover for local variant; overlay survey points. Play recordings of local speakers at survey points.

**Build notes.** Survey data as points; interpolate regions or draw choropleths by area.

**Neighbors.** choropleth map: values by region · language family tree [node-link]: descent of languages · phonetic chart [notation]: sounds · layered geospatial map: multiple features

**Corpus examples.** [Isogloss map of the word Füße in Hesse](https://api.openverse.org/v1/images/537581c5-de2d-48a1-906b-af409dc2fcc6/thumb/); [Dat-das-Isogloss](https://api.openverse.org/v1/images/b0f17b23-cc39-41b5-8744-859117936210/thumb/); [Patat Friet Isogloss](https://api.openverse.org/v1/images/d168b576-14e6-4d10-8625-7e0f05d5b244/thumb/) (12 corpus records)

---

### layered geospatial map

**Tier:** specialist · **Data shape:** geographic or celestial space · **Task:** find relationships
**Also called:** geospatial layer map

**Encodes.** Several geographic data layers stacked on one base map (points, lines, polygons, rasters), each toggleable, as in GIS.

**Use when.** A student is analysing how spatial factors overlap: schools and transit and income, habitat and roads, sampling sites and pollution. Effective for community-based research projects combining student-collected points with public datasets.

**Avoid when.** One variable is the message (use a choropleth or single-layer map). Layer order and opacity strongly affect what is visible; set sensible defaults.

**Visual grammar.** A neutral base map; distinct symbology per layer; a layer list with legend; transparency for overlaps. Give each layer a distinct visual channel (points, lines, fills).

**Interactions.** Toggle and reorder layers; adjust opacity; click features for attributes; filter by attribute.

**Build notes.** Leaflet or MapLibre with GeoJSON layers; kepler.gl for large datasets.

**Neighbors.** choropleth map: one shaded variable · reference map: base geography · linked map and list [interface-patterns]: map plus synced list · interactive map [interface-patterns]: pan and zoom behaviour

**Corpus examples.** none with a public image (36 corpus records)

---

### light pollution map

**Tier:** specialist · **Data shape:** geographic or celestial space, quantities by category · **Task:** compare

**Encodes.** Artificial sky brightness from satellite data as a continuous colour layer over geography.

**Use when.** An environmental or astronomy student is studying light pollution, choosing dark-sky sites, or relating it to urbanisation. Students can relate brightness to population and plan stargazing trips; also good for environmental justice discussion.

**Avoid when.** A statistic by administrative region is needed (use a choropleth map). Satellite data miss some light (blue LEDs); note sensor limits.

**Visual grammar.** A dark base; a sequential palette from dark to bright; a legend in sky brightness units. Use a perceptually uniform palette with a clear legend.

**Interactions.** Pan, zoom; click for local sky quality; compare years. A slider comparing years to see growth of light pollution.

**Build notes.** VIIRS night-light data as raster tiles in MapLibre or Leaflet.

**Neighbors.** choropleth map: regions shaded · layered geospatial map: multiple layers · star chart: what you can see · reference map: base geography

**Corpus examples.** [Small part of the new light pollution map (iau1510d)](https://api.openverse.org/v1/images/d36e6c79-72ba-421b-9969-e2ec7241b98a/thumb/); [Earth - Global Elevation Model with Satellite Imagery (Version 6)](https://api.openverse.org/v1/images/1cfd929e-8b83-4197-bb39-fb988ae70264/thumb/); [Landscape in glass](https://api.openverse.org/v1/images/8bc1f128-f43a-4cbc-9d9d-ed505c70db37/thumb/) (6 corpus records)

---

### memory map

**Tier:** specialist · **Data shape:** physical structure / layout · **Task:** read off a value

**Encodes.** A map of a computer's address space (which ranges hold code, data, stack, heap, peripherals) drawn as a vertical stack of regions with addresses.

**Use when.** A computer architecture or embedded systems student is learning how memory is organised or debugging a microcontroller program. Helps students understand stack overflow, buffer overflows and why pointers can corrupt data.

**Avoid when.** Data structures, not address ranges, are the focus (use a data structure diagram). Address direction conventions differ; label high and low addresses.

**Visual grammar.** Addresses increasing in one direction (state which); regions sized proportionally or labelled with sizes; colour by type. Use consistent colours for code, data, stack and heap across diagrams.

**Interactions.** Hover a region for its range and use; animate stack and heap growth. Run a small program and show allocations appearing.

**Build notes.** SVG or an HTML stacked layout.

**Neighbors.** data structure diagram [node-link]: structures in memory · packet diagram [schematics]: bit layouts · block diagram [schematics]: hardware blocks · table [grids-tables]: address ranges as rows

**Corpus examples.** [Abraham Lincoln Brigade Memorial - Map](https://api.openverse.org/v1/images/6b818750-4250-49f0-9750-6119d817f2a3/thumb/); [Computer-memory-map](https://api.openverse.org/v1/images/3ea7b78d-de25-4514-828a-03d41b8cb0e6/thumb/); [Cathays memorial map with proposed site for National Museum and Library](https://api.openverse.org/v1/images/1103fa2e-d6ca-4c18-ac27-aacd7a2edc47/thumb/) (19 corpus records)

---

### nautical chart

**Tier:** specialist · **Data shape:** geographic or celestial space · **Task:** locate / navigate, trace a path or flow
**Also called:** bathymetric chart

**Encodes.** Water depths (soundings and bathymetric contours), hazards, navigation aids, channels and coastline for safe navigation by sea.

**Use when.** A student is studying marine navigation, ocean floor topography, coastal geography, or historical exploration. History of exploration and climate units (sea-level rise) use charts to connect depth and coastline change.

**Avoid when.** Land features are the focus (use a topographic map). Charts use different depth datums; never use teaching charts for navigation.

**Visual grammar.** Depth soundings; depth contours and shading; standard symbols for buoys and lights; a compass rose; Mercator projection for constant bearings. Use blue tints for shallow water and labelled depth contours.

**Interactions.** Measure bearings and distances; toggle depth shading; plot a course. Overlay a historic chart to compare coastlines.

**Build notes.** NOAA ENC data; OpenSeaMap layers on Leaflet; GEBCO for bathymetry.

**Neighbors.** topographic map: land relief · stick chart: Marshallese navigation charts · reference map: general geography · star chart: celestial navigation

**Corpus examples.** [iPhone Background - Nautical Storm](https://api.openverse.org/v1/images/241782dc-3536-413d-92cc-65782a1228cc/thumb/); [NOAA Nautical Chart: Tampa Bay, Florida](https://api.openverse.org/v1/images/a76fae4f-d1a3-4615-914c-0e53c9936db8/thumb/); [Survey Launch Vessel](https://api.openverse.org/v1/images/db68e08e-c861-4a64-86a6-c31cf36a24a4/thumb/) (39 corpus records)

---

### orienteering map

**Tier:** specialist · **Data shape:** geographic or celestial space · **Task:** trace a path or flow
**Also called:** piste map

**Encodes.** Terrain detail for navigation on foot: runnability of vegetation by colour, rock, water, paths and contours, with a course of control points.

**Use when.** A student is learning map reading and navigation, or as precedent for colour-coding how passable terrain is. Good for physical education or field courses teaching spatial reasoning and map-to-terrain matching.

**Avoid when.** General geography is needed (use a reference or topographic map). Symbols are specialised; provide a legend for newcomers.

**Visual grammar.** ISOM standard colours (white forest runnable, green slower); magnetic north lines; course in purple with numbered circles. Use the ISOM colour conventions so maps feel familiar to practitioners.

**Interactions.** Plan a route between controls; compare route choices; piste maps for ski runs work similarly. Record a GPS track and overlay it on the map to compare route choices.

**Build notes.** OpenOrienteering Mapper; or SVG courses on a base map.

**Neighbors.** topographic map: terrain · road map: road navigation · transit map: schematic routes

**Corpus examples.** [Land forms orienteering map](https://api.openverse.org/v1/images/eb173702-b085-4bbd-b352-451341c0300e/thumb/); [Where tall buildings could improve orientation for travel (1971)](https://api.openverse.org/v1/images/caa2ae9d-cfb9-475a-be47-9ea00ea511aa/thumb/); [Lo siento, pero esta es la realidad de los países musulmanes de oriente medio 😢😢😢 #Repost @covanne_turkey Than](https://api.openverse.org/v1/images/eb065355-cbdd-4b17-9f88-f46c311e61f4/thumb/) (41 corpus records)

---

### permaculture zone map

**Tier:** specialist · **Data shape:** geographic or celestial space, physical structure / layout · **Task:** plan / schedule

**Encodes.** A site plan divided into concentric zones by how often each area needs attention (zone 0 the house, outward to zone 5 wild land), with sectors for sun, wind and water.

**Use when.** An environmental design or agriculture student is planning a garden, farm or campus green space. Good for school garden or campus sustainability projects with real sites students can visit.

**Avoid when.** Precise construction layout is needed (use a plan drawing). Zones are guidelines, not strict rules; adapt to the site.

**Visual grammar.** Concentric zones; sector wedges; planting and features; north arrow. Use soft fills for zones and arrows or wedges for sun and wind sectors.

**Interactions.** Drag features between zones; toggle sectors. Adjust zone boundaries and see which plants or features move zone.

**Build notes.** SVG over an aerial image.

**Neighbors.** plan drawing [drawings]: site plan · planting calendar [time-sequence]: when to plant · companion planting chart [cosmological]: what grows together · floor plan [drawings]: building interior

**Corpus examples.** [Zone Map of 100 Acadia (after)](https://api.openverse.org/v1/images/6bdbb289-475a-4f66-9eae-3a265dc174bd/thumb/); [Zone Map of 100 Acadia (before)](https://api.openverse.org/v1/images/ad9b26d7-9444-4f77-ab88-e151d8b31a12/thumb/); [Permaculture Zones](https://api.openverse.org/v1/images/d1ac1ade-14eb-4acf-95f4-fa1845f4a1f6/thumb/) (7 corpus records)

---

### space syntax map

**Tier:** specialist · **Data shape:** geographic or celestial space, network / relations · **Task:** read off a value

**Encodes.** How integrated or connected each street or space is within a city network, by colouring street segments from warm (well connected) to cool (segregated).

**Use when.** An architecture, urban planning or cognitive science student is studying wayfinding, pedestrian movement or why some streets are busy. Helpful for cognitive science students studying spatial cognition and navigation in real environments.

**Avoid when.** Simple locations are needed (use a reference map). Measures depend on analysis radius; explain the choice.

**Visual grammar.** Street axial lines coloured by a measure; a legend; a neutral base. Use a warm-to-cool palette consistently and keep thin lines for low values.

**Interactions.** Switch measures (integration, choice); change radius; click streets. Compare predicted movement with observed counts.

**Build notes.** depthmapX for analysis; export lines to GeoJSON for MapLibre.

**Neighbors.** nolli map: figure-ground · network diagram [node-link]: graph analysis · road map: navigation · heatmap [grids-tables]: density surfaces

**Corpus examples.** [Trafalgar Square in tweets](https://api.openverse.org/v1/images/d2dee974-3be1-4652-92c9-b37d39934d01/thumb/) (2 corpus records)

---

### battle plan map

**Tier:** precedent · **Data shape:** geographic or celestial space, process / procedure · **Task:** explain a mechanism

**Encodes.** Military positions and movements on a map: units as symbols, arrows for advances and retreats, phases in sequence.

**Use when.** A history student is explaining a battle or campaign, or as precedent for showing movement and strategy on a map. Effective in history classes to connect geography with strategy, logistics and outcomes.

**Avoid when.** The timeline of the war matters more than space (use a timeline). Arrows suggest more precision than sources support; cite sources and mark uncertainty.

**Visual grammar.** Base terrain; unit symbols coloured by side; arrows with phases numbered; dates. Use consistent colours for each side and date each phase.

**Interactions.** Step through phases; animate movements; click units for details.

**Build notes.** Leaflet or SVG with animated paths; military symbols via milsymbol.js. Store phases as a list of features with timestamps for animation.

**Neighbors.** military symbology [notation]: standard unit symbols · playbook diagram [node-link]: planned movements · timeline [time-sequence]: events in time

**Corpus examples.** [Adwa Map Italians movements during battle of Adwa](https://api.openverse.org/v1/images/054b117c-717c-40c3-92cb-6eaa422b24a4/thumb/); [Vijayabahu I's battle plan](https://api.openverse.org/v1/images/05e153f4-0bce-463f-b738-0b6e19ec8161/thumb/); [Passchendaele Barrage Map](https://api.openverse.org/v1/images/e2ad9494-d297-4ef8-831a-e23f003162af/thumb/) (4 corpus records)

---

### fire insurance map

**Tier:** precedent · **Data shape:** geographic or celestial space, physical structure / layout · **Task:** locate / navigate

**Encodes.** Detailed historical town plans (Sanborn maps) showing each building's footprint, construction material by colour, number of storeys, and use, made to assess fire risk.

**Use when.** As a source or precedent: a history, urban studies or architecture student is reconstructing a neighbourhood's past, or as a model for encoding several building attributes on a footprint. Students can trace how a familiar neighbourhood changed, which makes local history tangible.

**Avoid when.** Current conditions are needed (use a modern plan or map). Historic maps reflect insurers' concerns, not complete social reality; discuss what is missing.

**Visual grammar.** Building footprints; colour codes for material; numbers for storeys; street names and widths; a key. Provide the original colour key alongside modern annotations.

**Interactions.** Slider to compare the historical map with a modern one; click buildings for attributes.

**Build notes.** Library of Congress Sanborn collection images; georeference and overlay in Leaflet.

**Neighbors.** nolli map: figure-ground city plans · floor plan [drawings]: building interior · layered geospatial map: modern GIS

**Corpus examples.** [Sanborn Fire Insurance Map from Brooklyn, Kings County, New York (1888) by Sanborn Map Company. Original from ](https://api.openverse.org/v1/images/2f2e8a94-6369-4271-8672-878af9d0d59e/thumb/); [Sanborn Fire Insurance Map Paris](https://api.openverse.org/v1/images/162040e8-d366-4503-972e-7fbcf5bc0475/thumb/); [Sanborn Fire Insurance Map Brooklyn](https://api.openverse.org/v1/images/4c16528d-e0b5-4105-a134-039e3f4730c6/thumb/) (22 corpus records)

---

### nolli map

**Tier:** precedent · **Data shape:** geographic or celestial space, physical structure / layout · **Task:** locate / navigate

**Encodes.** A figure-ground city plan (Giambattista Nolli's 1748 Rome): buildings in black, public space in white, including the interiors of churches and public buildings as open space.

**Use when.** As precedent for showing the relation between built form and public space in urban design or architecture, or for any figure-ground contrast. Useful in urban design studios for analysing public space and how cities invite or exclude movement.

**Avoid when.** Building uses or attributes matter (use a fire insurance map or land-use map). Two tones hide land use and building height; add other maps for those questions.

**Visual grammar.** Two tones only; publicly accessible interiors left white; fine detail. Keep line work consistent at one scale; label key spaces lightly.

**Interactions.** Toggle public interiors; compare cities at the same scale. Overlay pedestrian counts to test whether open space attracts movement.

**Build notes.** Building footprints from OpenStreetMap rendered in black on white.

**Neighbors.** fire insurance map: building attributes · space syntax map: street connectivity · floor plan [drawings]: interior layout · reference map: general geography

**Corpus examples.** [La pianta grande di Roma (The Large Plan of Rome), also known as The Nolli Map by Pietro Campana, Carlo Nolli,](https://api.openverse.org/v1/images/0e0c3bbf-f14a-42af-b65a-43b5909f572b/thumb/); [La pianta grande di Roma](https://api.openverse.org/v1/images/88834927-1d77-436e-a471-04ecf0ef0c2a/thumb/); [Nuova pianta di Roma data](https://api.openverse.org/v1/images/b966d165-76e7-439d-97ca-fce51fa2c0a2/thumb/) (21 corpus records)

---

### stick chart

**Tier:** precedent · **Data shape:** geographic or celestial space · **Task:** locate / navigate

**Encodes.** Marshall Islands navigation charts made of sticks and shells: curved sticks show ocean swell patterns and how they bend around islands, shells mark islands; memorised before voyages.

**Use when.** As inspiration for representing invisible forces or patterns rather than land, or in anthropology and history of navigation. Valuable in courses on indigenous knowledge systems and alternative ways of representing information.

**Avoid when.** Precise geography is needed. Present respectfully with cultural context; avoid treating it as merely primitive.

**Visual grammar.** Lattice of sticks; curves for swells; shells as islands; no fixed scale. Explain what sticks and shells represent in a key.

**Interactions.** A modern version: hover sticks to show the swell they represent; animate waves refracting.

**Build notes.** SVG paths with animation.

**Neighbors.** nautical chart: modern sea charts · reference map: geography · knotted cord record [notation]: tactile record-keeping · topographic map: western terrain representation

**Corpus examples.** [Micronesian Stick chart](https://api.openverse.org/v1/images/5d075261-087d-4588-9d52-b6ced81dd456/thumb/); [File:Micronesian Stick chart (2403011624).jpg](https://api.openverse.org/v1/images/717c648f-34fe-44bb-9069-23e154d15899/thumb/); [Stick chart used for navigation, Marshall Islands, undated - Ethnological Museum, Berlin - DSC01161](https://api.openverse.org/v1/images/2307fb1b-c60a-4e51-a34e-d55963ee9083/thumb/) (6 corpus records)

---
