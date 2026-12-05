# Schematics

Standardized symbols for components, wired together to show a system's structure.

11 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** architecture diagram, block diagram, circuit diagram
- **Specialist:** network topology diagram, packet diagram, piping and instrumentation diagram, riser diagram, signal flow graph, signalling diagram, single line diagram, wiring diagram

---

### architecture diagram

**Tier:** core · **Data shape:** network / relations · **Task:** explain a mechanism

**Encodes.** The major components of a software system (services, databases, queues, clients, external APIs) and how they communicate, at a chosen level of abstraction (the C4 model levels: context, containers, components).

**Use when.** A student is designing or explaining an app for a project, documenting a research software pipeline, or comparing system designs. Valuable in research software and hackathon projects for onboarding teammates quickly.

**Avoid when.** The order of calls matters (use a sequence diagram); data schema matters (use an entity relationship diagram). Mixing abstraction levels in one picture (a database and a function name side by side) causes confusion.

**Visual grammar.** Boxes for components with type labels; arrows labelled with protocol or data; boundaries for systems or trust zones; a consistent level of detail.

**Interactions.** Zoom between C4 levels; click a component for details; trace a request path.

**Build notes.** Mermaid flowchart or C4 syntax, Structurizr, or diagrams-as-code (Python diagrams library).

**Neighbors.** block diagram: functional blocks · deployment diagram [node-link]: where it runs · data flow diagram [node-link]: data movement · sequence diagram [node-link]: interactions over time

**Data forms.** Block / architecture diagram in `references/forms/process.md`

**Corpus examples.** none with a public image (12 corpus records)

---

### block diagram

**Tier:** core · **Data shape:** network / relations, process / procedure · **Task:** explain a mechanism

**Encodes.** A system as functional blocks connected by arrows for signals or flows, hiding internal detail so the overall architecture and signal path are clear.

**Use when.** A student is explaining how a system works at a high level: a signal-processing pipeline (filter, amplify, digitise), a control loop, a machine learning pipeline, a radio, the human visual pathway.

**Avoid when.** Component-level detail is needed (use a circuit diagram); the system is software with many interacting services (use an architecture diagram).

**Visual grammar.** Rectangles for functions; arrows labelled with what flows; inputs on the left and outputs on the right; feedback loops returning below; summing junctions as circles.

**Interactions.** Click a block to expand its inside; animate a signal moving through; hover arrows for signal type.

**Build notes.** Mermaid block or flowchart LR; SVG; schemdraw has a flow module.

**Neighbors.** circuit diagram: component detail · architecture diagram: software systems · signal flow graph: mathematical form · process diagram [node-link]: stages of making something

**Data forms.** Block / architecture diagram in `references/forms/process.md`

**Corpus examples.** [DSP block diagram](https://api.openverse.org/v1/images/bfdc49a4-ffa9-4fe2-9773-f8e6f5cce172/thumb/); [20220726 Feedbacks affecting global warming and climate change - block diagram](https://api.openverse.org/v1/images/a3b3fd6e-4af0-482a-b369-c1c0fb369be0/thumb/); [Allen Telescope Array Block Diagram](https://api.openverse.org/v1/images/b2d2aa4c-47c4-4b47-a654-407bf8d23119/thumb/) (321 corpus records)

---

### circuit diagram

**Tier:** core · **Data shape:** network / relations, physical structure / layout · **Task:** explain a mechanism, make or assemble

**Encodes.** An electrical circuit with standard symbols for components (resistors, capacitors, sources, transistors, switches) connected by lines for wires. Topology is exact; physical layout is not.

**Use when.** A physics or electrical engineering student is analysing current and voltage, building a lab circuit, learning Ohm's and Kirchhoff's laws, or explaining a sensor setup (an EMG amplifier, an Arduino project).

**Avoid when.** The student needs the physical wiring to assemble hardware (use a wiring diagram); the circuit is a large system best shown as functional blocks (use a block diagram).

**Visual grammar.** Standard IEC or ANSI symbols; straight wires with right angles; dots at junctions; component labels and values; ground and supply symbols; signal flow left to right.

**Interactions.** Simulate: toggle switches, change component values and see currents animate; hover nodes for voltages; build mode where students drag components and wire them.

**Build notes.** Static: schemdraw (Python), CircuitikZ (LaTeX), or SVG symbols. Interactive simulation: CircuitJS (Falstad) embeds well; PhET has teaching circuits.

**Neighbors.** wiring diagram: physical connections for assembly · block diagram: functional blocks · single line diagram: power systems simplified · signal flow graph: the algebra of a system

**Corpus examples.** [MC68705 Programmer Circuit](https://api.openverse.org/v1/images/8b644d17-c572-4827-b273-0ba176c8eae3/thumb/); [Low noise preamp circuit board](https://api.openverse.org/v1/images/23d070ab-42d3-480f-8538-2a7fe58b4134/thumb/); [106. Circuits](https://api.openverse.org/v1/images/2f3f4f1c-df18-493e-9e4e-6dc633f3c662/thumb/) (407 corpus records)

---

### network topology diagram

**Tier:** specialist · **Data shape:** network / relations · **Task:** find relationships

**Encodes.** How computers and network devices connect: routers, switches, servers, firewalls and links, with IP ranges or speeds.

**Use when.** An IT or computer science student is designing a network, learning topologies (star, mesh, bus), or troubleshooting connectivity. Also useful for explaining how home Wi-Fi, campus networks and the internet connect, for non-technical students.

**Avoid when.** The software architecture is the topic (use an architecture diagram); the relations are social or abstract (use a network diagram). Mixing physical and logical topology confuses; choose one per diagram.

**Visual grammar.** Device icons; links labelled with bandwidth or protocol; subnets grouped in zones; the internet as a cloud. Group devices by subnet with labelled boundaries.

**Interactions.** Ping simulation along a path; hover devices for configuration; fail a link and see rerouting.

**Build notes.** SVG with device icons; vis-network; draw.io icon sets. Tools such as Graphviz handle automatic layout for larger networks.

**Neighbors.** network diagram [node-link]: abstract graphs · deployment diagram [node-link]: software on hardware · architecture diagram: logical components

**Corpus examples.** [Hub network diagram](https://api.openverse.org/v1/images/6ad819cd-888f-4695-9608-bb56d058ea68/thumb/); [IXP Topology L3](https://api.openverse.org/v1/images/b47c324a-c3a8-43aa-a072-f96c6d66e880/thumb/); [Star Topology](https://api.openverse.org/v1/images/355e9b33-19b4-4b27-9b57-0f498c3ada20/thumb/) (4 corpus records)

---

### packet diagram

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** The bit-level layout of a data packet or file header: fields as boxes in rows, each row a fixed number of bits wide.

**Use when.** A networking or systems student is learning protocol headers (TCP, IP) or binary file formats. Helps students understand file formats such as WAV or EDF headers when parsing data in neuroscience or audio projects.

**Avoid when.** The exchange of messages matters more than their format (use a sequence diagram). Byte order (endianness) is easy to get wrong; state it clearly.

**Visual grammar.** Rows of 32 bits with a bit ruler on top; field widths to scale; field names inside. Use alternating shades for adjacent fields and show bit offsets.

**Interactions.** Hover a field for its meaning; enter a hex dump and decode it into fields. Highlight the field under the cursor in a linked hex view.

**Build notes.** Mermaid packet-beta or an HTML table with colspan.

**Neighbors.** table [grids-tables]: rows and columns · sequence diagram [node-link]: messages over time · data structure diagram [node-link]: in-memory layout

**Corpus examples.** none with a public image (2 corpus records)

---

### piping and instrumentation diagram

**Tier:** specialist · **Data shape:** network / relations, physical structure / layout · **Task:** read off a value

**Encodes.** A process plant's pipes, vessels, pumps, valves and the instruments and controls that measure and regulate them, using ISA symbols and tags.

**Use when.** A chemical or process engineering student is designing or operating a plant process, or learning control loops in industry. Helps students in lab courses understand pilot-plant rigs before operating them.

**Avoid when.** A simple overview of process stages is enough (use a process diagram). Real P&IDs are dense; teaching versions should show one loop at a time.

**Visual grammar.** Standard equipment symbols; process lines with arrows; instrument bubbles with tag codes; control signals dashed. Use the ISA tag format (FIC-101) with a legend for letters.

**Interactions.** Hover tags to decode them; trace a control loop; simulate valve states. Hover an instrument tag to show what it measures and controls.

**Build notes.** SVG symbol sets; DEXPI is the data standard.

**Neighbors.** process diagram [node-link]: simplified flow · block diagram: functional view · riser diagram: building plumbing

**Corpus examples.** [Pump with tank pid en](https://api.openverse.org/v1/images/9c5aa8bf-cbb1-488d-910e-c5492d3bc547/thumb/); [Pump with tank pid de](https://api.openverse.org/v1/images/826e399b-1e5d-4fc7-ad32-efedd695b2e2/thumb/); [PID-Tank](https://api.openverse.org/v1/images/c5c2c9ef-2f64-4698-9ba6-b2e8534b17b9/thumb/) (7 corpus records)

---

### riser diagram

**Tier:** specialist · **Data shape:** physical structure / layout, network / relations · **Task:** make or assemble
**Also called:** plumbing isometric

**Encodes.** Vertical distribution of building services (plumbing, electrical, HVAC) through floors, often as an isometric view showing pipes and risers with sizes.

**Use when.** An architecture, building services or construction student is designing or reading how services run through a multi-storey building. Students in building design studios use them to coordinate services with structure and avoid clashes.

**Avoid when.** Room layout matters more than services (use a floor plan). Not to scale horizontally; do not use for room layout.

**Visual grammar.** Floors as horizontal levels; risers as vertical lines; branches to fixtures; sizes and flows labelled; isometric angles for plumbing. Use consistent pipe or cable symbols and show sizes along each run.

**Interactions.** Select a floor to highlight its connections; hover for pipe sizes. Toggle service types (water, drainage, electrical) on and off.

**Build notes.** SVG; BIM tools export these. BIM exports (IFC) can be parsed for teaching examples.

**Neighbors.** floor plan [drawings]: room layout · piping and instrumentation diagram: process plants · cross-section [drawings]: building section

**Corpus examples.** [El Gâla the standpipe system riser diagram and the standpipes Tenjin 1-chōme Chūō-ku Fukuoka 20251107](https://api.openverse.org/v1/images/cef9d05f-41ad-44cd-9e48-11c456aa8e53/thumb/); [Casting riser types](https://api.openverse.org/v1/images/5b5369a9-67bf-4984-8760-2ce45176b841/thumb/); [Coffee bike food cart plumbing diagram](https://api.openverse.org/v1/images/e719a3d6-0cc9-4897-88d5-45ede6dc2258/thumb/) (12 corpus records)

---

### signal flow graph

**Tier:** specialist · **Data shape:** flow / transfer · **Task:** explain a mechanism

**Encodes.** A system of linear equations as nodes (variables) and directed branches weighted by gains, allowing overall transfer functions to be computed (Mason's gain formula).

**Use when.** A control systems or signal processing student is deriving a transfer function or simplifying a block diagram. Bridges block diagrams and algebra for students who find manipulating equations abstract.

**Avoid when.** The audience needs an intuitive overview (use a block diagram). Many crossing branches become unreadable; redraw with forward paths left to right.

**Visual grammar.** Small nodes for variables; directed branches with gain labels; forward paths and loops identifiable. Label every branch gain and mark loops with arcs.

**Interactions.** Highlight forward paths and loops; compute the gain step by step. Click a loop to compute its loop gain and show it in the formula.

**Build notes.** SVG or Graphviz; SymPy to compute the formula. Store as edge list with gains; use SymPy to verify Mason's formula.

**Neighbors.** block diagram: functional blocks · data flow diagram [node-link]: data movement · bode plot [axis-plots]: the frequency response that results

**Corpus examples.** [Block-diagram Signal-flow graph](https://api.openverse.org/v1/images/e9794112-e234-406a-b084-9b8437e1981c/thumb/); [Mental Model](https://api.openverse.org/v1/images/54dc0d58-ac83-432a-a2e8-d7bbebbc2341/thumb/) (1 corpus records)

---

### signalling diagram

**Tier:** specialist · **Data shape:** network / relations, physical structure / layout · **Task:** read off a value

**Encodes.** A railway layout schematic showing tracks, points (switches), signals and block sections, used to plan and interlock train movements.

**Use when.** A transport engineering student or rail enthusiast is studying how signals protect train paths; also a good precedent for explaining interlocking logic. Good for computer science students learning about safety-critical systems and interlocking logic.

**Avoid when.** A passenger-facing route view is needed (use a transit map). Passengers do not need it; it is an operations view.

**Visual grammar.** Straightened tracks; points as diverging lines; signal symbols with ids; block boundaries; station platforms. Use consistent signal aspects (red, yellow, green) and number blocks.

**Interactions.** Set routes and see signals change; simulate trains occupying blocks. Set a route and show conflicting routes locked out.

**Build notes.** SVG schematic with state logic in JS.

**Neighbors.** transit map [maps]: passenger view · state diagram [node-link]: interlocking logic · circuit diagram: schematic conventions

**Corpus examples.** [Old signalling diagram at Ribblehead railway station](https://api.openverse.org/v1/images/cfd0e947-b5db-46cb-84d1-ab761de4c37b/thumb/); [Melbourne 2 Aspect Signalling Diagram](https://api.openverse.org/v1/images/c3fdc545-7e3e-422a-b945-241f6346e60a/thumb/); [Signalling diagram - Treno della Sila](https://api.openverse.org/v1/images/8d16baa1-22a4-4084-aa07-40f144f5e97b/thumb/) (28 corpus records)

---

### single line diagram

**Tier:** specialist · **Data shape:** network / relations · **Task:** read off a value

**Encodes.** A three-phase power system simplified to single lines: generators, transformers, breakers, buses and loads, using standard symbols.

**Use when.** An electrical engineering student is studying power distribution, grid stability or a building's electrical service. Also useful for sustainability projects analysing campus solar, batteries and grid connections.

**Avoid when.** Detailed control wiring is needed (use a wiring diagram). It hides three-phase detail; do not use for wiring or protection settings.

**Visual grammar.** Horizontal buses; vertical feeders; standard symbols; ratings labelled. Use consistent IEC or ANSI symbols with a legend and show voltage levels by colour.

**Interactions.** Open and close breakers and see which loads lose power; power flow overlay. Simulate a fault and show which breakers trip.

**Build notes.** SVG with symbol libraries; pandapower for analysis. pandapower can compute power flow results to overlay on the diagram.

**Neighbors.** circuit diagram: detailed circuits · block diagram: functional overview · network topology diagram: communication networks

**Corpus examples.** [Bellubrunnus diagram](https://api.openverse.org/v1/images/6a5332b9-66ce-4687-a2c6-7ee4d5cc994d/thumb/); [Bellubrunnus skull diagram](https://api.openverse.org/v1/images/54a1629a-7459-4314-bcf9-9cc28eaac175/thumb/); [Withdrawal from Tobruk, 1 December 1941](https://api.openverse.org/v1/images/b7c99504-5c31-4431-92dd-922d3e4065af/thumb/) (9 corpus records)

---

### wiring diagram

**Tier:** specialist · **Data shape:** network / relations, physical structure / layout · **Task:** make or assemble

**Encodes.** The physical connections between devices: actual terminals, wire colours and routes, connectors and their pin numbers, as an installer would wire them.

**Use when.** A student is building or repairing hardware (a robotics project, an electrode setup, a car or household circuit) and needs to know what plugs into what. Especially useful in student teams (robotics, neurotech) where several people must assemble identical rigs reliably.

**Avoid when.** The student needs to understand how the circuit works electrically (use a circuit diagram). Wire colour alone is not accessible to colour-blind readers; also label wires.

**Visual grammar.** Device outlines resembling the real parts; labelled terminals and pins; wire colours matching reality; connector numbering; a legend.

**Interactions.** Hover a wire to highlight both ends; step-by-step assembly mode; toggle between wiring and schematic views. Toggle a photo overlay of the real build so students can match the diagram to hardware.

**Build notes.** Fritzing produces breadboard views; WireViz generates harness diagrams from YAML; SVG for custom ones.

**Neighbors.** circuit diagram: electrical logic · exploded view [drawings]: mechanical assembly · riser diagram: building services routes

**Corpus examples.** [The Controls Cavity Wiring Diagram](https://api.openverse.org/v1/images/c762fa74-c47d-478b-9d33-1696a060c4a6/thumb/); [Doorbell Wiring Pictorial Diagram](https://api.openverse.org/v1/images/6f21ab2f-5dd0-429f-b259-a80344214c97/thumb/); [Beck's early attempt at a tube map, like a wiring diagram](https://api.openverse.org/v1/images/78b6f19a-e84b-4497-b410-4f2086b66a4a/thumb/) (24 corpus records)

---
