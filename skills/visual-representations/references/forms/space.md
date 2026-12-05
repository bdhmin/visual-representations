# Space

Values tied to places, terrain or 3D coordinates. Corpus genre: map, drawing (1,111 exemplars).

13 forms.

## Contents

- **Core:** Choropleth map, Dot map, Flow map, Hexbin density map, Itinerary route map, Proportional symbol map, Shaded relief map, Strip map, Tile grid map
- **Specialist:** 3D scatterplot, Globe (orthographic projection), Minard-style flow map, Slice viewer

| Form | Data | Display | Composition | Channels |
| --- | --- | --- | --- | --- |
| Choropleth map | 3D | 2D | single | position, color value, enclosure |
| Dot map | 2D, 3D | 2D | layered | position, area |
| Flow map | nD | 2D | fused | position, connection, length |
| Hexbin density map | 2D | 2D | layered | position, color value |
| Itinerary route map | nD | 2D | fused | position, connection, shape, text, order |
| Proportional symbol map | 3D | 2D | layered | position, area |
| Shaded relief map | 3D | 2D | layered | position, color value, connection |
| Strip map | nD | 1D | fused | position, text, shape |
| Tile grid map | 3D | 2D | single | position, color value |
| 3D scatterplot | 3D | 3D | single | position, depth |
| Globe (orthographic projection) | 3D | 3D | layered | position, depth, color value |
| Minard-style flow map | nD | 2D | fused | position, length, color hue, text |
| Slice viewer | nD | 3D | layered | position, depth, color value |

---

### Choropleth map

**Id:** `choropleth` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** single
**Structure:** places · **Task:** compare, locate · **Channels:** position, color value, enclosure

**Encodes.** Rates per region map naturally to region fill.

**Use when.** A rate, share or per-capita value for each region.

**Visual grammar.** Normalize first (per capita, share). 5–7 class sequential ramp, or diverging around a meaningful midpoint.

**Interactions.** Hover a region or point for its value; zoom and pan; link to a sorted list.

**Build notes.** Data: region id or lat/lon plus value. d3-geo with TopoJSON boundaries, Vega-Lite geoshape, or Leaflet/MapLibre for tiles.

**Avoid.** Raw counts (they map population); Rainbow classes.

**Neighbors.** Proportional symbol map: for raw counts · Tile grid map: when small regions matter · Globe (orthographic projection): for world-scale views

**Corpus precedents.** choropleth map (9), land use map (12), geological map (13)

---

### Dot map

**Id:** `dot-map` · **Tier:** core · **Data:** 2D, 3D · **Display:** 2D · **Composition:** layered
**Structure:** places · **Task:** locate, distribution · **Channels:** position, area

**Encodes.** Individual locations shown where they are.

**Use when.** Individual locations with coordinates, up to about a thousand points.

**Visual grammar.** One dot per point; size by a measure if present (area-scaled); muted basemap.

**Interactions.** Hover a region or point for its value; zoom and pan; link to a sorted list.

**Build notes.** Data: region id or lat/lon plus value. d3-geo with TopoJSON boundaries, Vega-Lite geoshape, or Leaflet/MapLibre for tiles.

**Avoid.** Choropleth of point data.

**Neighbors.** Hexbin density map: for thousands of points · Proportional symbol map: for totals per place

**Corpus precedents.** map (297), interactive map (43), geospatial layer map (36)

---

### Flow map

**Id:** `flow-map` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** fused
**Structure:** places, links · **Task:** flow · **Channels:** position, connection, length

**Encodes.** Movement between places drawn as lines whose width encodes volume.

**Use when.** Movement or volume between places.

**Visual grammar.** Curved arcs origin to destination, width by volume, direction by taper or arrow; top flows only.

**Interactions.** Hover a link or node to highlight its paths and show its value; click a node to isolate its flows.

**Build notes.** Data: {source, target, value}. d3-sankey or d3-chord; Plotly sankey for quick builds.

**Avoid.** Hundreds of arcs.

**Neighbors.** Sankey diagram [relations]: when geography does not matter · Chord diagram [relations]: for exchanges within a group

**Corpus precedents.** flow map (2), transit map (62), isochrone map (14)

---

### Hexbin density map

**Id:** `hex-map` · **Tier:** core · **Data:** 2D · **Display:** 2D · **Composition:** layered
**Structure:** places · **Task:** distribution, locate · **Channels:** position, color value

**Encodes.** Thousands of points overplot; binning shows density.

**Use when.** Thousands of point locations where density is the question.

**Visual grammar.** Hex bins colored on a sequential ramp; normalize by population if comparing places.

**Interactions.** Hover a region or point for its value; zoom and pan; link to a sorted list.

**Build notes.** Data: region id or lat/lon plus value. d3-geo with TopoJSON boundaries, Vega-Lite geoshape, or Leaflet/MapLibre for tiles.

**Avoid.** Overplotted dots.

**Neighbors.** Dot map: for fewer points · Choropleth map: for rates by region

**Corpus precedents.** hex map (15), light pollution map (6)

---

### Itinerary route map

**Id:** `route-beads` · **Tier:** core · **Data:** nD · **Display:** 2D · **Composition:** fused
**Structure:** places, intervals · **Task:** sequence, locate, flow · **Channels:** position, connection, shape, text, order

**Encodes.** A journey in one drawing: places where they are, the route in order, each unit of stay a bead at its place, and the timing written on the route.

**Use when.** A sequence of places where where, when, how long and how you move between them all matter.

**Visual grammar.** Route spine as a numbered line through places (line style for mode of travel); one bead per unit of stay clustered at each place; time labels on the route; notes as callouts.

**Interactions.** Click a place to adjust its stay in place; click a leg to switch its mode; click an empty place to add it; hover beads for the date.

**Build notes.** Data: a list of places with coordinates, stay, mode and note. Project with d3-geo; draw beads on a small arc around each place; place labels with simple collision avoidance.

**Avoid.** A map plus a separate calendar plus a separate list; Beads that overlap neighboring stops (offset the cluster).

**Neighbors.** Space-time path [time]: puts time on an axis for schedule-heavy trips · Strip map: straightens a long route into a band · Flow map: for many trips or volumes rather than one itinerary

**Corpus precedents.** strip map (20), transit map (62), road map (74), battle plan map (4)

---

### Proportional symbol map

**Id:** `symbol-map` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** layered
**Structure:** places · **Task:** compare, locate · **Channels:** position, area

**Encodes.** Raw totals belong in symbol area, not region fill.

**Use when.** A raw count or total for each region or place.

**Visual grammar.** Circle area proportional to value at region centroids; largest drawn first.

**Interactions.** Hover a region or point for its value; zoom and pan; link to a sorted list.

**Build notes.** Data: region id or lat/lon plus value. d3-geo with TopoJSON boundaries, Vega-Lite geoshape, or Leaflet/MapLibre for tiles.

**Avoid.** Choropleth of counts.

**Neighbors.** Choropleth map: for rates

**Corpus precedents.** map (297)

---

### Shaded relief map

**Id:** `terrain` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** layered
**Structure:** 3D coordinates, places · **Task:** shape of a surface, locate · **Channels:** position, color value, connection

**Encodes.** Elevation over lat/lon reads as landform through hillshade and contours on a flat map.

**Use when.** Elevation over geographic coordinates, where landform and slope matter.

**Visual grammar.** Hillshade from the northwest, hypsometric tint on a sequential ramp, contour lines at a round interval, labeled peaks.

**Interactions.** Hover for elevation; toggle contours and hillshade; switch to an interactive 3D view.

**Build notes.** Data: an elevation grid (DEM) or lat/lon/elevation samples. Compute hillshade and contours with d3-contour or GDAL; MapLibre terrain for 3D.

**Avoid.** Rainbow elevation tint.

**Neighbors.** Contour plot [quantities]: for non-geographic surfaces · Choropleth map: for values by region

**Corpus precedents.** topographic map (52), contour map (18), orienteering map (33)

---

### Strip map

**Id:** `strip-map` · **Tier:** core · **Data:** nD · **Display:** 1D · **Composition:** fused
**Structure:** places, a process or object · **Task:** sequence, locate · **Channels:** position, text, shape

**Encodes.** A long route straightened into a band, with what you meet along it marked in order; the oldest road-atlas form.

**Use when.** A long linear route where order and distance matter more than true geography.

**Visual grammar.** Route as a straight band with distance ticks; places and landmarks as symbols along it; side routes as stubs.

**Interactions.** Scroll along the strip; hover a stop for details; jump to a day.

**Build notes.** Data: [{name, km, kind}]. One linear scale for distance; draw in SVG; wrap into rows for long routes.

**Avoid.** Routes that loop back on themselves; Readers who need to see the route in its true position.

**Neighbors.** Itinerary route map: keeps true geography · Timeline [time]: for time instead of distance

**Corpus precedents.** strip map (20), road map (74), alignment profile (1)

---

### Tile grid map

**Id:** `tile-map` · **Tier:** core · **Data:** 3D · **Display:** 2D · **Composition:** single
**Structure:** places · **Task:** compare · **Channels:** position, color value

**Encodes.** Equal tiles stop large regions dominating.

**Use when.** Values per region where small regions matter as much as large ones.

**Visual grammar.** One equal square per region in approximate position, sequential fill, labels in tiles.

**Interactions.** Hover a region or point for its value; zoom and pan; link to a sorted list.

**Build notes.** Data: region id or lat/lon plus value. d3-geo with TopoJSON boundaries, Vega-Lite geoshape, or Leaflet/MapLibre for tiles.

**Avoid.** Geographic choropleth when small regions matter.

**Neighbors.** Choropleth map: when geographic shape matters

**Corpus precedents.** cartogram (21)

---

### 3D scatterplot

**Id:** `scatter-3d` · **Tier:** specialist · **Data:** 3D · **Display:** 3D · **Composition:** single
**Structure:** 3D coordinates · **Task:** relationship, locate · **Channels:** position, depth

**Encodes.** Points with three real spatial coordinates, explored by rotating.

**Use when.** Points with three genuine spatial coordinates.

**Visual grammar.** x, y, z on three axes with a visible floor grid and drop lines; rotate on drag; color by one category (max 3).

**Interactions.** Drag to rotate, scroll to zoom, reset view; hover a point for coordinates; offer a 2D projection toggle.

**Build notes.** Plotly scatter3d/surface or three.js; for terrain, deck.gl or MapLibre terrain. Always ship a 2D fallback image.

**Avoid.** Static 3D scatter in print; 3D for data that is not spatial.

**Neighbors.** Bubble chart [quantities]: when the third value is a magnitude, not a coordinate · Small multiples [quantities]: as three 2D projections for print

**Corpus precedents.** scientific visualization (7), star chart (41)

---

### Globe (orthographic projection)

**Id:** `globe` · **Tier:** specialist · **Data:** 3D · **Display:** 3D · **Composition:** layered
**Structure:** places · **Task:** locate, compare · **Channels:** position, depth, color value

**Encodes.** A world-scale view without the area distortion of flat projections; rotate to bring any region forward.

**Use when.** World-scale data where the reader would otherwise be misled by a flat projection's area distortion.

**Visual grammar.** Orthographic projection, graticule, sequential fill or symbols, drag to rotate; pair with an equal-area flat map for printing.

**Interactions.** Hover a region or point for its value; zoom and pan; link to a sorted list.

**Build notes.** d3.geoOrthographic with drag-to-rotate (versor dragging) and TopoJSON world boundaries.

**Avoid.** Mercator for comparing areas.

**Neighbors.** Choropleth map: for a flat equal-area map

**Corpus precedents.** map projection (18), world map (3), armillary sphere (5)

---

### Minard-style flow map

**Id:** `route-flow` · **Tier:** specialist · **Data:** nD · **Display:** 2D · **Composition:** fused
**Structure:** places, links, numbers over time · **Task:** flow, change, sequence · **Channels:** position, length, color hue, text

**Encodes.** A route whose width is a quantity that changes along it, with direction by color and time or a second measure tied to the path.

**Use when.** A quantity that travels along a route and shrinks or grows on the way.

**Visual grammar.** Band along the route, width proportional to the quantity at each point; direction as hue; a linked line or labels below the band for time or a second measure.

**Interactions.** Hover the band for the quantity and date at that point; scrub time to animate.

**Build notes.** Data: [{lat, lon, quantity, direction, date}]. Draw segments as polygons offset by half-width along the normal.

**Avoid.** Quantities that do not move along a route; Many crossing routes.

**Neighbors.** Sankey diagram [relations]: drops geography · Flow map: for many separate flows

**Corpus precedents.** flow map (2), battle plan map (4), sankey diagram (41)

---

### Slice viewer

**Id:** `volume-slices` · **Tier:** specialist · **Data:** nD · **Display:** 3D · **Composition:** layered
**Structure:** 3D coordinates · **Task:** locate, explain · **Channels:** position, depth, color value

**Encodes.** A value throughout a volume (scans, simulations) is read slice by slice, with an optional 3D rendering for context.

**Use when.** A value defined throughout a 3D volume.

**Visual grammar.** Three orthogonal slice planes with a shared sequential ramp and a slider per axis; a small 3D overview shows slice positions.

**Interactions.** Drag a slider per axis to move the slice; click a point to set all three slices through it.

**Build notes.** Data: a 3D array (x, y, z -> value). Render slices as canvas images with a shared color scale; vtk.js or three.js for volume rendering.

**Avoid.** A single opaque 3D blob.

**Neighbors.** Contour plot [quantities]: for a single 2D slice · 3D scatterplot: for sparse point samples

**Corpus precedents.** radiograph (8), sonogram (6), cross-section drawing (40)

---
