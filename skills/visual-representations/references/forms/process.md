# Process and objects

Steps, states, components, causes, and physical assemblies. Corpus genre: diagram (4,419 exemplars).

10 forms.

## Contents

- **Core:** Block / architecture diagram, Entity-relationship diagram, Exploded view, Flowchart, Ishikawa (fishbone) diagram, Isometric drawing, Mind map, Sequence diagram, State diagram, Swimlane / activity diagram

| Form | Data | Display | Composition | Channels |
| --- | --- | --- | --- | --- |
| Block / architecture diagram | relational | 2D | single | connection, enclosure |
| Entity-relationship diagram | relational | 2D | single | connection, text |
| Exploded view | relational | 3D | layered | position, depth, connection |
| Flowchart | relational | 2D | single | position, connection, shape |
| Ishikawa (fishbone) diagram | relational | 2D | single | connection, position |
| Isometric drawing | 3D | 3D | layered | position, depth |
| Mind map | relational | 2D | single | connection, position |
| Sequence diagram | relational | 2D | single | position, connection |
| State diagram | relational | 2D | single | connection, shape |
| Swimlane / activity diagram | relational | 2D | fused | position, connection, enclosure |

---

### Block / architecture diagram

**Id:** `block` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** a process or object · **Task:** structure, explain · **Channels:** connection, enclosure

**Encodes.** Components and connections at one level of abstraction.

**Use when.** Components of a system and how they connect at one level of abstraction.

**Visual grammar.** Boxes for components, arrows for data or control flow, group by tier.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** Mixing abstraction levels.

**Neighbors.** Entity-relationship diagram: for data models · Flowchart: for control flow

**Starter.**

```mermaid
flowchart LR
  Client --> API
  API --> DB[(Database)]
  API --> Queue
  Queue --> Worker
```

**Corpus precedents.** block diagram (75), architecture diagram (12), deployment diagram (25), data flow diagram (15), circuit diagram (54)

---

### Entity-relationship diagram

**Id:** `er` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** a process or object · **Task:** structure · **Channels:** connection, text

**Encodes.** Entities, attributes and cardinality of relationships.

**Use when.** Entities in a data model and the cardinality of their relationships.

**Visual grammar.** Crow's foot notation, keys marked, group by domain.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** Listing every column.

**Neighbors.** Block / architecture diagram: for system components

**Starter.**

```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ LINE_ITEM : contains
  PRODUCT ||--o{ LINE_ITEM : in
```

**Corpus precedents.** entity relationship diagram (21), uml class diagram (30), data structure diagram (9)

---

### Exploded view

**Id:** `exploded` · **Tier:** core · **Data:** relational · **Display:** 3D · **Composition:** layered
**Structure:** a process or object · **Task:** make or assemble, explain · **Channels:** position, depth, connection

**Encodes.** Shows how parts of an object assemble.

**Use when.** Showing how the parts of a physical object assemble.

**Visual grammar.** Parts offset along assembly axes, leader lines and numbered callouts with a parts list.

**Interactions.** Slide to explode and collapse; click a part to see its name and number.

**Build notes.** Model in CAD or three.js and offset parts along assembly axes; or draw in SVG with numbered leader lines.

**Avoid.** Photo without callouts.

**Neighbors.** Isometric drawing: for assembled objects

**Corpus precedents.** exploded view (10), cross-section drawing (40), patent drawing (18)

---

### Flowchart

**Id:** `flowchart` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** a process or object · **Task:** sequence, explain · **Channels:** position, connection, shape

**Encodes.** Steps and decisions in order.

**Use when.** A procedure with steps and decisions.

**Visual grammar.** Top-down, one start and end, diamonds only for decisions, labeled branches.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** Crossing arrows.

**Neighbors.** Swimlane / activity diagram: when several roles own steps · State diagram: for a state machine

**Starter.**

```mermaid
flowchart TD
  A[Start] --> B{Decision?}
  B -- Yes --> C[Do step]
  B -- No --> D[Other step]
  C --> E[End]
  D --> E
```

**Corpus precedents.** flowchart (53), process diagram (24), nassi-shneiderman diagram (9)

---

### Ishikawa (fishbone) diagram

**Id:** `ishikawa` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** a process or object · **Task:** explain · **Channels:** connection, position

**Encodes.** Organizes causes of one effect into categories.

**Use when.** Organizing possible causes of one problem into categories during root-cause analysis.

**Visual grammar.** Effect at the head, 4–6 cause categories as bones, causes as branches.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** Unstructured list.

**Neighbors.** Mind map: for unstructured ideas · Tree diagram [relations]: for fault trees

**Starter.**

```mermaid
mindmap
  root((Late deliveries))
    People
      Understaffed
    Process
      Manual handoff
    Tools
      No tracking
```

**Corpus precedents.** ishikawa diagram (15), bow-tie diagram (3), swiss cheese model (4)

---

### Isometric drawing

**Id:** `isometric` · **Tier:** core · **Data:** 3D · **Display:** 3D · **Composition:** layered
**Structure:** a process or object, 3D coordinates · **Task:** make or assemble, explain · **Channels:** position, depth

**Encodes.** A physical object or space projected so three axes stay measurable at once.

**Use when.** A physical object, room or piping run where three dimensions must be measurable in one drawing.

**Visual grammar.** 30-degree axonometric projection, true lengths along each axis, hidden lines omitted or dashed, callouts with a parts list.

**Interactions.** Click a part for its callout; toggle hidden lines; rotate between isometric and orthographic views.

**Build notes.** Draw in SVG with an isometric transform, or model in three.js with an orthographic camera.

**Avoid.** Perspective when measurement matters.

**Neighbors.** Exploded view: to show assembly · Block / architecture diagram: for logical rather than physical structure

**Corpus precedents.** plumbing isometric (11), isometric drawing (1), orthographic projection (5)

---

### Mind map

**Id:** `mindmap` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** a process or object · **Task:** structure, explain · **Channels:** connection, position

**Encodes.** Ideas radiating from one topic.

**Use when.** Brainstorming or summarizing ideas around one central topic.

**Visual grammar.** Central topic, first-level branches by theme, short labels.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** Deep trees in radial form.

**Neighbors.** Tree diagram [relations]: for strict hierarchies · Node-link diagram [relations]: for cross-links among ideas

**Starter.**

```mermaid
mindmap
  root((Topic))
    Idea A
      Detail
    Idea B
    Idea C
```

**Corpus precedents.** mind map (38), concept map (2), memory map (19)

---

### Sequence diagram

**Id:** `sequence` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** a process or object · **Task:** sequence, explain · **Channels:** position, connection

**Encodes.** Messages between parties ordered in time.

**Use when.** Messages between parties in time order.

**Visual grammar.** Participants across the top, time down, solid calls, dashed returns.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** More than 7 participants.

**Neighbors.** Swimlane / activity diagram: for business processes

**Starter.**

```mermaid
sequenceDiagram
  participant U as User
  participant A as App
  participant S as Server
  U->>A: Click save
  A->>S: POST /save
  S-->>A: 200 OK
  A-->>U: Saved
```

**Corpus precedents.** sequence diagram (74), timing diagram (2), signalling diagram (28)

---

### State diagram

**Id:** `state` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** single
**Structure:** a process or object · **Task:** explain, sequence · **Channels:** connection, shape

**Encodes.** States and the events that move between them.

**Use when.** A thing that moves between states on events.

**Visual grammar.** Rounded states, transitions labeled with event, start and end markers.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** Flowchart for state machines.

**Neighbors.** Flowchart: for procedures rather than states

**Starter.**

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Review: submit
  Review --> Published: approve
  Review --> Draft: reject
  Published --> [*]
```

**Corpus precedents.** state diagram (68), petri net (22)

---

### Swimlane / activity diagram

**Id:** `swimlane` · **Tier:** core · **Data:** relational · **Display:** 2D · **Composition:** fused
**Structure:** a process or object · **Task:** sequence, explain · **Channels:** position, connection, enclosure

**Encodes.** Lanes show who owns each step.

**Use when.** A process where several roles or systems each own steps and hand off work.

**Visual grammar.** One lane per actor, time flows left to right, handoffs cross lanes.

**Interactions.** Click a step to show details; highlight a path; step through in order.

**Build notes.** Write the structure as Mermaid (flowchart, stateDiagram, sequenceDiagram, erDiagram, mindmap) or use draw.io/Excalidraw for freeform.

**Avoid.** Unlabeled handoffs.

**Neighbors.** Flowchart: for one actor · Sequence diagram: for messages over time

**Starter.**

```mermaid
flowchart LR
  subgraph Customer
    A[Submit request]
  end
  subgraph Team
    B[Review] --> C[Approve]
  end
  A --> B
```

**Corpus precedents.** activity diagram (40), bpmn diagram (11), idef0 diagram (3)

---
