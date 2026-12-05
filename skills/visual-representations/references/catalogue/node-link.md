# Node-link diagrams

Entities as marks, relations as lines or arrows between them.

39 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** bracket chart, concept map, cycle diagram, decision tree, dependency graph, ecosystem diagram, family tree, flowchart, food web, ishikawa diagram, mind map, network diagram, organizational chart, phylogenetic tree (cladogram), process diagram, semantic network, sequence diagram, skill tree, state diagram, tree diagram
- **Specialist:** activity diagram, bow-tie diagram, bpmn diagram, citation network, data flow diagram, data structure diagram, deployment diagram, entity relationship diagram, idef0 diagram, language family tree, nassi-shneiderman diagram, pathway map, pedigree chart, petri net, playbook diagram, requirement diagram, revision graph, syntax tree, uml class diagram

---

### bracket chart

**Tier:** core · **Data shape:** hierarchy, events in time · **Task:** trace a path or flow, read off a value

**Encodes.** A single-elimination tournament as a tree that narrows round by round to one winner; also used for knockout comparisons such as 'best concept' brackets.

**Use when.** A student is following a tournament, or using pairwise elimination to prioritise options (ranking study topics or ideas head to head). A playful way to compare ideas or study topics through pairwise choices, which is easier than ranking many items at once.

**Avoid when.** Everyone plays everyone (use a table); options need multi-criteria scoring (use a quadrant chart or table). Single elimination can eliminate a strong option early by chance; mention the limitation.

**Visual grammar.** Rounds as columns; matches as paired lines; winners advancing; seeds labelled. Align rounds and keep match boxes the same size.

**Interactions.** Click to pick winners and advance them; show predictions against results. Show how the outcome would change if one early result flipped.

**Build notes.** Nested matches data; brackets-viewer.js or simple SVG.

**Neighbors.** tree diagram: general hierarchy · scoreboard [grids-tables]: live game state · table [grids-tables]: round-robin results · quadrant chart [axis-plots]: multi-criteria comparison

**Corpus examples.** [DSC_2014.jpg](https://api.openverse.org/v1/images/e6452283-56ef-4598-8640-12b6633aedc8/thumb/) (1 corpus records)

---

### concept map

**Tier:** core · **Data shape:** network / relations · **Task:** organize ideas, explain a mechanism, find relationships

**Encodes.** Concepts as nodes connected by labelled links that read as propositions (photosynthesis - produces - glucose), usually arranged from general at the top to specific below, with cross-links between branches.

**Use when.** A student is organising and explaining understanding of a topic: how ideas in a unit relate, revising for an exam, showing misconceptions, or reflecting on what they have learned. Strong evidence supports concept mapping as a learning activity.

**Avoid when.** Relations are unlabelled associations from one centre (use a mind map); it is a strict hierarchy (use a tree diagram); the student needs a process with steps (use a flowchart).

**Visual grammar.** Concepts in boxes or ovals; directed links with short verb labels; the most general concept at the top; cross-links highlighted because they show integration.

**Interactions.** Let the student add, connect and label concepts themselves; collapse branches; compare their map with an expert map; quiz mode where link labels are hidden.

**Build notes.** Data is nodes plus labelled edges. Cytoscape.js with edge labels, React Flow for editable maps, or Mermaid flowchart with labelled edges for static ones.

**Neighbors.** mind map: radial and unlabelled branches · semantic network: formal typed relations · network diagram: unlabelled links · tree diagram: strict hierarchy

**Corpus examples.** none with a public image (2 corpus records)

---

### cycle diagram

**Tier:** core · **Data shape:** process / procedure, cycles & periodicity · **Task:** explain a mechanism

**Encodes.** A process that repeats, as stages arranged in a loop with arrows: the water cycle, the cell cycle, the Krebs cycle, the product life cycle, the learning cycle.

**Use when.** A student is explaining any repeating process where the end feeds back into the start. Also useful for self-regulated learning cycles (plan, monitor, reflect), which students can annotate with their own experience.

**Avoid when.** The process has a clear beginning and end (use a process diagram); branches and decisions matter (use a flowchart or state diagram). Real cycles often have side branches and exits; avoid implying a perfect closed loop when that is misleading.

**Visual grammar.** Stages evenly around a circle; arrows all in one direction; the starting stage marked; inputs and outputs of each stage noted outside the ring.

**Interactions.** Step around the cycle; click a stage for details; animate the cycle; quiz by blanking a stage.

**Build notes.** SVG with stages placed by angle; simple trigonometry.

**Neighbors.** process diagram: linear process · state diagram: discrete states with conditions · volvelle [instruments]: rotate rings to explore cycles · food web: energy flows in ecosystems

**Corpus examples.** [Water cycle diagram](https://api.openverse.org/v1/images/91730a28-a94a-4c67-ae73-01b63afdc58d/thumb/); [Water cycle diagram-vi](https://api.openverse.org/v1/images/57777426-f4f0-4d21-81de-09ff0791b6a9/thumb/); [nitrogencycle](https://api.openverse.org/v1/images/dd4ffd8d-d540-4abe-a473-d880f291d1ea/thumb/) (22 corpus records)

---

### decision tree

**Tier:** core · **Data shape:** process / procedure, hierarchy · **Task:** make or assemble, identify / classify

**Encodes.** A sequence of questions or choices branching to outcomes, so following one path from the root gives a classification or a decision; in decision analysis, branches carry probabilities and payoffs.

**Use when.** A student is learning to identify things (a dichotomous key for plants or rocks), choosing a statistical test, explaining a machine-learning classifier, or analysing a decision under uncertainty.

**Avoid when.** Steps loop or run in parallel (use a flowchart); there is no sequence of questions (use a table).

**Visual grammar.** Root question at top or left; yes/no or option labels on branches; leaves as outcomes; probabilities and values on branches for decision analysis.

**Interactions.** Step through by answering questions; highlight the active path; for decision analysis, edit probabilities and see expected values update.

**Build notes.** Nested data with branch labels; Mermaid flowchart, d3.tree, or scikit-learn plot_tree for ML models.

**Neighbors.** flowchart: loops and processes · tree diagram: hierarchy without decisions · decision table [grids-tables]: the same logic as a grid · classification chart [grids-tables]: categories without questions

**Corpus examples.** [Decision Tree Diagram for Parents (Personal Hygiene)](https://api.openverse.org/v1/images/5f4a13f2-45f6-4244-9ad8-371e4924c638/thumb/); [Decision Tree Diagram for Parents (Clothes)](https://api.openverse.org/v1/images/3ef37a5b-c2c7-4486-8aaa-3738b990ae93/thumb/); [4-el permutation counting decisions](https://api.openverse.org/v1/images/f6485cf6-51cc-4237-8ceb-90899ee94fc5/thumb/) (5 corpus records)

---

### dependency graph

**Tier:** core · **Data shape:** network / relations · **Task:** trace a path or flow, find relationships

**Encodes.** What depends on what, as a directed graph: software packages, course prerequisites, tasks, spreadsheet cells, or sentence words in dependency grammar.

**Use when.** A student is figuring out an order to do things (a topological sort), the impact of changing one item, or the structure of a codebase or curriculum. Students planning a degree can map course prerequisites and find the shortest path to graduation.

**Avoid when.** Relationships are undirected associations (use a network diagram); dates matter (use a gantt chart). Large graphs become tangled; collapse by group or show a local neighbourhood.

**Visual grammar.** Arrows from dependency to dependent (state the direction); layered left-to-right layout; cycles highlighted as errors. State arrow direction in a legend, since conventions differ.

**Interactions.** Select a node to highlight everything upstream and downstream; filter by depth; show a valid order.

**Build notes.** dagre, ELK or Graphviz dot for layered layout; Cytoscape.js for interaction.

**Neighbors.** skill tree: learning prerequisites · network diagram: undirected relations · gantt chart [time-sequence]: scheduling · syntax tree: grammatical structure

**Corpus examples.** [File:Ann dependency (graph).svg](https://api.openverse.org/v1/images/970cc714-ab7e-4524-9c2b-50af969e5958/thumb/); [Program-dependency-graph](https://api.openverse.org/v1/images/f21677c6-aba8-423a-b8de-e99de15665b2/thumb/); [Gentoo--equery-g-dependency-graph](https://api.openverse.org/v1/images/a6da7cc8-1b70-4cd7-b4f1-ecd28728a3d6/thumb/) (20 corpus records)

---

### ecosystem diagram

**Tier:** core · **Data shape:** network / relations · **Task:** explain a mechanism

**Encodes.** The living and non-living parts of an ecosystem and how they interact, combining an illustrated scene with arrows for flows of energy, water and nutrients.

**Use when.** A science student is explaining a habitat, a biome, or human impacts on an environment to a general audience. Good for introductory classes and outreach where students need a holistic picture before analysing details.

**Avoid when.** Precise feeding relations are needed (use a food web). Illustrations can imply false precision; keep arrows qualitative unless quantities are known.

**Visual grammar.** A labelled scene; arrows coloured by flow type; callouts for organisms; a legend. Use consistent arrow colours for energy, water and nutrients with a legend.

**Interactions.** Click organisms for information; toggle flows (energy, water, carbon); simulate a disturbance. Toggle seasons to show how the ecosystem changes.

**Build notes.** An illustrated SVG with overlay paths and hotspots.

**Neighbors.** food web: feeding relations only · cycle diagram: one nutrient cycle · infographic [pictorial]: explanatory layout

**Corpus examples.** [Key components of the TIMES energy system model ecosystem](https://api.openverse.org/v1/images/31427c7f-031a-4612-96f1-c7671b523174/thumb/); [FoodWebSimple](https://api.openverse.org/v1/images/c25f9c6e-655f-4702-a108-b4ae556fd6b3/thumb/); [FoodWebSimple-es](https://api.openverse.org/v1/images/59fb3b55-4af8-4f7d-855e-71f136359912/thumb/) (3 corpus records)

---

### family tree

**Tier:** core · **Data shape:** hierarchy, network / relations · **Task:** trace a path or flow, find relationships
**Also called:** genealogy

**Encodes.** Kinship over generations: individuals connected by marriage or partnership and by parent-child descent, arranged by generation.

**Use when.** A student is researching genealogy, mapping a dynasty or royal family in history, following characters in a novel or myth, or understanding inheritance in a family story. Literature students tracking large casts (for example One Hundred Years of Solitude or Game of Thrones-style sagas) benefit greatly.

**Avoid when.** Inheritance of a genetic trait is the focus (use a pedigree chart with standard symbols); the relationships are not kinship (use a network diagram). Remarriages and complex families break simple trees; plan for multiple partners and non-biological relations.

**Visual grammar.** Generations in rows; couples joined by a horizontal line; children hanging from it; names with birth and death years; optional photos. Use dashed lines for adoption or uncertain links.

**Interactions.** Expand ancestors and descendants; click a person for a biography; highlight a line of descent; filter by branch.

**Build notes.** Data as individuals plus family units (GEDCOM is the standard format). family-chart, dTree, or Graphviz for static layouts.

**Neighbors.** pedigree chart: standardised for genetics · tree diagram: generic hierarchy · organizational chart: roles rather than kin · timeline [time-sequence]: lives over time

**Data forms.** Family tree / cladogram in `references/forms/relations.md`

**Corpus examples.** [The Buendía family tree, according to Marquez (100 years of solitude)](https://upload.wikimedia.org/wikipedia/commons/c/cd/100annos-FamilytTree.PNG?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Alias_famille](https://upload.wikimedia.org/wikipedia/commons/7/79/Alias_famille.PNG?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Amber genealogy according to Theodore Krulik in "Complete Amber Sourcebook"](https://upload.wikimedia.org/wikipedia/commons/thumb/b/b6/Amber_Genealogy_Theodore_Krulik.svg/1280px-Amber_Genealogy_Theodore_Krulik.svg.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail) (333 corpus records)

---

### flowchart

**Tier:** core · **Data shape:** process / procedure · **Task:** make or assemble, trace a path or flow, explain a mechanism
**Also called:** flow diagram

**Encodes.** A process or algorithm as steps (boxes) and decisions (diamonds) connected by arrows, including branches and loops.

**Use when.** A student is explaining how a procedure or algorithm works, planning code, describing a lab protocol with decision points, or mapping an administrative process. Students can also use flowcharts to externalise their own problem-solving process and compare with peers.

**Avoid when.** The steps are a straight line with no branching (a numbered list is clearer); quantities flow through (use a sankey diagram); timing between actors matters (use a sequence diagram). Very large flowcharts become spaghetti; split into sub-processes.

**Visual grammar.** Rounded start and end; rectangles for actions; diamonds for decisions with labelled exits; arrows in one main direction; few crossings.

**Interactions.** Step through with a highlight; click a decision to choose a branch; collapse sub-processes.

**Build notes.** Mermaid flowchart is the fastest; React Flow or JointJS for editable diagrams; ELK or dagre for automatic layout.

**Neighbors.** process diagram: stages without decision logic · decision tree: branching without loops · state diagram: states and transitions · bpmn diagram: formal business process notation

**Data forms.** Flowchart in `references/forms/process.md`

**Corpus examples.** [Flowchart Showing Driving to a Goal](https://api.openverse.org/v1/images/dc73bf1a-ddb6-49cd-b720-32467130f1f0/thumb/); [Flowchart Showing Driving to a Goal he](https://api.openverse.org/v1/images/c5eedd37-264c-45ac-9d81-a07bef0bb8ae/thumb/); [PRiSM Flowchart](https://api.openverse.org/v1/images/124be98d-8129-4537-aaee-177c21b34860/thumb/) (289 corpus records)

---

### food web

**Tier:** core · **Data shape:** network / relations, flow / transfer · **Task:** find relationships, explain a mechanism

**Encodes.** Feeding relationships in an ecosystem as arrows from food to eater (the direction of energy flow), arranged roughly by trophic level.

**Use when.** A biology or ecology student is explaining energy flow, trophic levels, or the effects of removing a species. Effective for discussing invasive species, extinction cascades and keystone species with real local ecosystems.

**Avoid when.** One linear chain is enough (use a process diagram); energy amounts matter (use a sankey diagram or energy pyramid). Real food webs are dense; simplify to key species while saying so.

**Visual grammar.** Producers at the bottom; consumers above by level; arrows pointing to the consumer; organism images or names. Colour by trophic level and make arrow direction obvious.

**Interactions.** Remove a species and highlight affected ones; hover for diet; filter by trophic level.

**Build notes.** A layered directed graph; d3-force with a y constraint by trophic level, or Cytoscape.js.

**Neighbors.** ecosystem diagram: a pictorial ecosystem · network diagram: general relations · sankey diagram [proportion-flow]: quantified energy flow · cycle diagram: nutrient cycles

**Corpus examples.** [Food web of the Venice lagoon](https://api.openverse.org/v1/images/852a6a76-855f-4530-ac20-1cb4d5df95bc/thumb/) (1 corpus records)

---

### ishikawa diagram

**Tier:** core · **Data shape:** hierarchy · **Task:** explain a mechanism, organize ideas

**Encodes.** Possible causes of a problem grouped into categories (people, methods, machines, materials, measurement, environment) as bones branching from a spine leading to the effect at the head; also called a fishbone diagram.

**Use when.** A student is analysing why something went wrong (a failed experiment, low grades, a project delay) or brainstorming causes in a quality or engineering course. Effective as a group activity in project retrospectives or lab post-mortems.

**Avoid when.** Causes interact in chains or loops (use a network diagram or causal loop diagram); quantities matter (use a bar chart of cause frequency). Listing causes is not verifying them; follow up with data on the most likely ones.

**Visual grammar.** Effect at the right; a horizontal spine; category bones at angles; causes as sub-branches; concise labels.

**Interactions.** Add causes to categories; vote on likely causes; collapse categories.

**Build notes.** SVG with angled branches; Mermaid has a fishbone-style workaround; simple to draw by hand in code.

**Neighbors.** bow-tie diagram: causes and consequences around a hazard · mind map: free brainstorming · tree diagram: hierarchical breakdown · swiss cheese model [sets]: layered defences

**Data forms.** Ishikawa (fishbone) diagram in `references/forms/process.md`

**Corpus examples.** [Ishikawa Fishbone Diagram](https://api.openverse.org/v1/images/124251e7-cf83-4f3c-b9f4-c24b12b2e59b/thumb/); [​​Problem solving với Ishikawa diagram](https://api.openverse.org/v1/images/225c8f5f-9acd-430a-84fb-724fd4d3c7ed/thumb/); [Ishikawa Fishbone Diagram cz](https://api.openverse.org/v1/images/7a2bcc8c-53f4-410e-8303-b8aa39170af0/thumb/) (14 corpus records)

---

### mind map

**Tier:** core · **Data shape:** hierarchy, network / relations · **Task:** organize ideas

**Encodes.** One central topic with branches radiating outward into subtopics and details, using keywords, colour and images; relations are association rather than labelled propositions.

**Use when.** A student is brainstorming, taking notes, planning an essay, or getting a quick overview of a topic before studying it in depth.

**Avoid when.** Ideas link across branches in important ways (use a concept map); the content is a process (use a flowchart); the hierarchy needs to be formal and exhaustive (use a tree diagram).

**Visual grammar.** A central node; thick main branches tapering to thin sub-branches; one keyword per branch; colour per main branch; images welcome.

**Interactions.** Add and edit branches inline; collapse and expand; drag to rearrange; export as an outline.

**Build notes.** Data is nested {name, children}. markmap turns markdown outlines into mind maps; Mermaid mindmap; or d3.tree with a radial layout.

**Neighbors.** concept map: labelled cross-links · tree diagram: formal hierarchy · tree / outline UI [interface-patterns]: the same hierarchy as an editable outline

**Data forms.** Mind map in `references/forms/process.md`

**Corpus examples.** none with a public image (38 corpus records)

---

### network diagram

**Tier:** core · **Data shape:** network / relations · **Task:** find relationships, trace a path or flow
**Also called:** node-link graph, network graph

**Encodes.** Entities as nodes and relationships as links, laid out so connected things sit near each other. Size, colour and link weight can add measures such as degree or strength.

**Use when.** A student is exploring how things connect when there is no single hierarchy: characters in a novel, friendships in a class, neurons or brain regions, protein interactions, airline routes, ideas that cite each other.

**Avoid when.** Relations form a strict hierarchy (use a tree diagram); there are thousands of nodes with dense links (it becomes a hairball; use a heatmap of the adjacency matrix or filter); link labels matter more than structure (use a concept map).

**Visual grammar.** Nodes as circles labelled with names; links as lines (arrows if directed); force-directed or clustered layout; node size by degree or importance; colour by community.

**Interactions.** Drag nodes; hover to highlight a node's neighbours; click to show details; filter by link strength; search; run community detection and colour clusters.

**Build notes.** Data is {nodes:[{id}], links:[{source,target,weight}]}. d3-force, Cytoscape.js, vis-network, or sigma.js for large graphs; NetworkX in Python for analysis.

**Neighbors.** concept map: labelled relations between ideas · tree diagram: strict hierarchy · chord diagram [proportion-flow]: weighted flows among few groups · heatmap [grids-tables]: adjacency matrix for dense graphs

**Data forms.** Node-link diagram, Adjacency matrix in `references/forms/relations.md`

**Corpus examples.** [Automatically Switched Optical Network (ASON) logical structure 1. Client Device (AP Router, ATM Switch), 2. C](https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/ASON_Logical_Structure.svg/1280px-ASON_Logical_Structure.svg.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail); [ATM-Network](https://upload.wikimedia.org/wikipedia/commons/4/41/ATM-Netzwerk.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Network diagram of interlocking directorates between the board of American International Group and other U.S. ](https://upload.wikimedia.org/wikipedia/commons/4/45/AIG-Interlocks-2004.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled) (363 corpus records)

---

### organizational chart

**Tier:** core · **Data shape:** hierarchy · **Task:** locate / navigate, find relationships
**Also called:** org chart

**Encodes.** The structure of an organisation as a hierarchy of roles or people, with lines for reporting relationships.

**Use when.** A student is describing how a company, government, school or club is organised, or a history student is mapping a court or administration. Also helps students in civics classes understand branches of government or how a lab or club is structured before joining.

**Avoid when.** Informal influence or collaboration matters (use a network diagram); roles change over time (use a timeline). Org charts show formal authority only; real communication often differs, which is worth discussing.

**Visual grammar.** Top role at the top; boxes with role and name; vertical reporting lines; dotted lines for secondary reporting; departments grouped. Keep box sizes uniform and show vacancies or acting roles distinctly.

**Interactions.** Collapse departments; search for a person; hover for contact or role details. Click a person or role to see responsibilities and who they collaborate with.

**Build notes.** Data with id and manager id. d3-org-chart, OrgChart.js, or Mermaid flowchart.

**Neighbors.** tree diagram: general hierarchy · family tree: kinship rather than roles · network diagram: informal ties

**Data forms.** Org chart in `references/forms/relations.md`

**Corpus examples.** [Organisational chart in ARIS Express 3](https://api.openverse.org/v1/images/1de64b10-c50a-412f-a2ec-a2aed20adec1/thumb/); [Organisational Chart in ARIS Express](https://api.openverse.org/v1/images/f3f89068-dcef-4486-8a7d-896788e76f45/thumb/); [Organisational chart in ARIS Express 1](https://api.openverse.org/v1/images/2fb43ecc-3825-46ed-aaf4-a5e0d9c253bf/thumb/) (43 corpus records)

---

### phylogenetic tree (cladogram)

**Tier:** core · **Data shape:** hierarchy, classification · **Task:** find relationships, identify / classify
**Also called:** cladogram, evolutionary tree

**Encodes.** Hypothesised evolutionary relationships: taxa at the tips, shared ancestors at branch points, and branches that group organisms by shared derived characters. Branch lengths may encode change or time.

**Use when.** A biology student is learning evolution and common descent, reading tree-thinking problems, or comparing species by traits or DNA. Also used for language families and manuscript traditions. Also addresses the common misconception that humans evolved from modern chimpanzees, since tips are cousins, not ancestors.

**Avoid when.** The categories are a filing system without ancestry (use a classification chart or tree diagram). Students often read the tree left to right as a ladder of progress; arrange tips to discourage that.

**Visual grammar.** Tips labelled with taxa; nodes as common ancestors; rectangular or circular layout; a scale bar if lengths mean something; clades shaded.

**Interactions.** Rotate branches to show that order at a node does not matter (a common misconception); collapse clades; map traits onto branches.

**Build notes.** Data in Newick format. phylotree.js, ETE Toolkit, or iTOL; d3.cluster for simple ones. Open Tree of Life API provides real trees for any set of species.

**Neighbors.** tree diagram: generic hierarchy · language family tree: the same logic for languages · classification chart [grids-tables]: categories without ancestry

**Data forms.** Family tree / cladogram in `references/forms/relations.md`

**Corpus examples.** [File:Area Cladogram of Charis butterflies (Horizontal).png](https://api.openverse.org/v1/images/a3025a17-de56-4c68-b07a-906fcd78ae47/thumb/); [Cladogram of ancient dog breeds](https://api.openverse.org/v1/images/a75a3073-bead-4a5f-bd0c-07abfb20efb9/thumb/); [Phylogenetic tree of Antispila - ZooKeys-170-029-g010](https://api.openverse.org/v1/images/faa5ca64-cd64-466f-9e60-325bf7a1b330/thumb/) (16 corpus records)

---

### process diagram

**Tier:** core · **Data shape:** process / procedure · **Task:** explain a mechanism

**Encodes.** The stages of a process (manufacturing, a biological pathway, the scientific method, the water cycle) as boxes or icons connected in order, often with inputs and outputs at each stage.

**Use when.** A student is explaining how something is made or happens step by step, especially in science and engineering classes: how paper is made, how a vaccine is developed, how a bill becomes law. Effective for explaining industrial or biological processes to younger students with icons per stage.

**Avoid when.** Decisions and branching are central (use a flowchart); the process repeats in a loop (use a cycle diagram). Hiding inputs and outputs makes the process look magic; show what enters and leaves each step.

**Visual grammar.** Stages in reading order; arrows between; short labels; inputs and outputs at the side; icons or small illustrations. Keep consistent icon style and arrow direction.

**Interactions.** Step-by-step reveal; click a stage for detail; animate material moving through.

**Build notes.** SVG boxes and arrows or Mermaid flowchart LR; React Flow for interactivity.

**Neighbors.** flowchart: with decisions · cycle diagram: repeating process · storyboard [time-sequence]: scenes with pictures · pathway map: biochemical pathways

**Corpus examples.** [Diagram showing the changes which occur in the centrosomes and nucleus of a cell in the process of mitotic div](https://upload.wikimedia.org/wikipedia/commons/f/f5/Anaphase.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Acquisition Process](https://upload.wikimedia.org/wikipedia/commons/9/9e/Acquisition_Process.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Czochralski process, silicon monocrystal fabrication](https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/Czochralski_Process_DE.svg/1280px-Czochralski_Process_DE.svg.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail) (94 corpus records)

---

### semantic network

**Tier:** core · **Data shape:** network / relations, classification · **Task:** find relationships, organize ideas
**Also called:** knowledge graph

**Encodes.** Knowledge as a graph of concepts connected by typed relations (is-a, part-of, causes, has-property), the structure behind knowledge graphs and early AI.

**Use when.** A cognitive science or AI student is modelling how knowledge is represented, studying spreading activation, or building a small knowledge graph of a domain. Pairs well with lessons on how memory retrieval works, since spreading activation can be shown moving through the network.

**Avoid when.** The goal is personal study notes (use a concept map, which is looser and easier). Too many relation types make it unreadable; limit to a small vocabulary for teaching.

**Visual grammar.** Nodes for concepts; edges labelled with relation types from a fixed vocabulary; inheritance via is-a links; colour by relation type. Use a legend for relation types and a consistent colour per type.

**Interactions.** Query mode: click a node and follow typed links; simulate spreading activation; filter relation types.

**Build notes.** Data as subject-predicate-object triples; Cytoscape.js or a graph database (Neo4j) with its browser. Store triples as a simple array; export to RDF or JSON-LD if needed.

**Neighbors.** concept map: informal labelled links · network diagram: untyped links · uml class diagram: formal classes and associations · tree diagram: is-a hierarchy alone

**Corpus examples.** [ERROS Semantic network images](https://api.openverse.org/v1/images/d4805c68-fb46-454c-8f89-55549d0e88ab/thumb/); [The Semantic Genesis](https://api.openverse.org/v1/images/a3dfa3ad-5da4-4fc5-b2c9-3bf62eee54f3/thumb/); [Brin-page-1998-pagerank-algorithm](https://api.openverse.org/v1/images/fb2ca9c2-e2a4-4de1-bea3-9ceb10d31323/thumb/) (5 corpus records)

---

### sequence diagram

**Tier:** core · **Data shape:** process / procedure, events in time · **Task:** explain a mechanism, trace a path or flow

**Encodes.** Messages exchanged between participants over time: participants as vertical lifelines across the top, messages as horizontal arrows in order going down.

**Use when.** A computer science student is explaining a protocol, an API call, or how components interact; also explaining any exchange such as a doctor-patient-pharmacy process or a negotiation. Helps students understand web requests (browser, server, database) or biological signalling cascades as message passing.

**Avoid when.** Only the structure of the system matters (use a block or architecture diagram); there is a single actor (use a flowchart). Too many participants make it wide and hard to read; group them.

**Visual grammar.** Participants left to right; lifelines down; solid arrows for calls, dashed for returns; activation bars; loop and alt frames. Number messages and keep vertical spacing consistent.

**Interactions.** Step through messages one at a time; highlight one participant's messages; collapse frames.

**Build notes.** Mermaid sequenceDiagram or PlantUML; both are text-based and easy to generate.

**Neighbors.** timing chart [time-sequence]: signal states over time · flowchart: one actor's steps · activity diagram: workflow with swimlanes · architecture diagram [schematics]: system structure

**Data forms.** Sequence diagram in `references/forms/process.md`

**Corpus examples.** [Chess Sequence Diagram](https://api.openverse.org/v1/images/dd5292ff-f8f8-4abd-aee9-eb5f09d893e9/thumb/); [Diagram of sequences of events in apoptosis](https://api.openverse.org/v1/images/ae879fa7-7e35-4fb2-a7f7-637574d269ee/thumb/); [Restaurant UML SEQ](https://api.openverse.org/v1/images/926df97f-6ac3-48b4-b7c7-8ea2a2dc855b/thumb/) (74 corpus records)

---

### skill tree

**Tier:** core · **Data shape:** hierarchy, process / procedure · **Task:** plan / schedule

**Encodes.** Abilities or topics as nodes where unlocking one requires completing its prerequisites, borrowed from video games; it shows a learning path and dependencies.

**Use when.** A student is planning what to learn next, mapping prerequisites in a course or degree, or tracking mastery of skills. Effective for self-directed learners planning a path through a large subject such as machine learning or a degree programme.

**Avoid when.** There are no prerequisites (use a checklist); the dates matter more than dependencies (use a gantt chart). Rigid trees can discourage exploration; show optional and alternative routes.

**Visual grammar.** Nodes for skills; arrows from prerequisites; locked, available and mastered states by style; tiers or branches by area. Show progress counts per branch and estimated effort per skill.

**Interactions.** Click to mark a skill mastered and unlock the next; hover for resources; filter by area.

**Build notes.** A directed acyclic graph; dagre or ELK for layered layout; React Flow for interactivity. Store as JSON with prerequisites; persist mastered state so students can return.

**Neighbors.** dependency graph: general prerequisites · tree diagram: one-parent hierarchy · gantt chart [time-sequence]: scheduling in time

**Corpus examples.** [Soft Skills Sketchnote](https://api.openverse.org/v1/images/4844b6ce-f8ee-414b-b716-ab17694bd8c5/thumb/); [Starfield - skill tree](https://api.openverse.org/v1/images/2e004847-133c-4301-819c-86a47d37ddf4/thumb/); [Application [critical thinking skills]](https://api.openverse.org/v1/images/6b734edd-482a-4f2a-8558-86b89fce8b8c/thumb/) (7 corpus records)

---

### state diagram

**Tier:** core · **Data shape:** states & dynamics, process / procedure · **Task:** explain a mechanism, trace a path or flow

**Encodes.** A system's possible states as nodes and the events that move it between them as labelled arrows; a finite-state machine.

**Use when.** A computer science, engineering or cognitive science student is modelling behaviour that depends on history: a vending machine, a traffic light, a parser, a user interface, sleep stages, a door lock. Also useful in cognitive science for modelling task states or in UX for designing app screens and transitions.

**Avoid when.** The system's variables change continuously (use a phase portrait); the order of steps matters more than states (use a flowchart). Large state spaces explode; use hierarchical (nested) states.

**Visual grammar.** Rounded nodes for states; a start arrow; double circles for accepting states; arrows labelled with event and optional action. Label every transition with its trigger to avoid ambiguity.

**Interactions.** Simulate by clicking events and watching the current state move; feed an input string and trace the path.

**Build notes.** Mermaid stateDiagram, XState with its visualiser, or Graphviz.

**Neighbors.** flowchart: procedural steps · petri net: concurrent states · timing chart [time-sequence]: states along time · cycle diagram: a fixed repeating loop

**Data forms.** State diagram in `references/forms/process.md`

**Corpus examples.** [Border Gateway Protocol Finite State Machine diagram](https://api.openverse.org/v1/images/8a49753b-4117-4e94-b3ec-5fa1991c8dab/thumb/); [UML-RT State Machine Diagram](https://api.openverse.org/v1/images/0b838903-d7f5-41bc-8478-a423df82966f/thumb/); [State diagram 3 state busy beaver 2B](https://api.openverse.org/v1/images/b010a99b-8006-4895-8ca3-82411dd518e7/thumb/) (68 corpus records)

---

### tree diagram

**Tier:** core · **Data shape:** hierarchy · **Task:** organize ideas, find relationships
**Also called:** hierarchy diagram, hierarchy chart

**Encodes.** A hierarchy with one root and branching levels, each child having exactly one parent: categories and subcategories, a file system, a classification, a document outline.

**Use when.** A student is showing how something breaks down into parts or kinds: the structure of a topic, the levels of biological classification, the sections of an argument, a recursive algorithm's calls.

**Avoid when.** Items have more than one parent or cross-links (use a network diagram or concept map); sizes of parts matter (use a treemap); choices and outcomes are the point (use a decision tree).

**Visual grammar.** Root at top or left; levels aligned; straight or elbow connectors; consistent spacing; labels at every node.

**Interactions.** Collapse and expand branches; search to reveal a path; highlight the path from root to a node; zoom on large trees.

**Build notes.** Data is nested {name, children}. d3.tree or d3.cluster, Mermaid flowchart TD, or ECharts tree.

**Neighbors.** mind map: radial and informal · treemap [proportion-flow]: hierarchy with sizes · organizational chart: people and reporting lines · phylogenetic tree (cladogram): evolutionary relationships

**Data forms.** Tree diagram in `references/forms/relations.md`

**Corpus examples.** [This figure shows two different derivation trees for the same grammar, thus proving that the grammar is ambigu](https://upload.wikimedia.org/wikipedia/commons/9/9e/Ambiguous_grammar1_IPL.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [A hash tree with 8 leaf nodes and a hash calendar after 7 seconds.](https://upload.wikimedia.org/wikipedia/commons/8/8c/A_hash_tree_with_8_leaf_nodes_and_a_hash_calendar_after_7_seconds.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [An example of a junction tree on a given set](https://upload.wikimedia.org/wikipedia/commons/7/7c/An_example_of_a_junction_tree_on_a_given_set.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled) (347 corpus records)

---

### activity diagram

**Tier:** specialist · **Data shape:** process / procedure · **Task:** explain a mechanism

**Encodes.** A UML workflow with actions, decisions, parallel forks and joins, often divided into swimlanes for who does what.

**Use when.** A software engineering student is modelling a use case or business workflow with parallel steps and multiple roles. Good for documenting group project workflows where several people work in parallel, such as data collection and analysis.

**Avoid when.** There is one actor and no concurrency (use a flowchart). Notation details (pins, object flows) distract beginners; use a simplified subset.

**Visual grammar.** Rounded actions; diamonds for decisions; bars for fork and join; swimlanes per role; start and end nodes. Keep swimlanes ordered by how often they interact and minimise crossing arrows.

**Interactions.** Step through with tokens; highlight a swimlane. Click a lane to highlight that role's responsibilities.

**Build notes.** PlantUML activity diagrams or Mermaid flowchart with subgraphs as lanes.

**Neighbors.** flowchart: simpler single-lane version · bpmn diagram: business process standard · sequence diagram: messages between actors · swiss cheese model [sets]: layered safeguards

**Data forms.** Swimlane / activity diagram in `references/forms/process.md`

**Corpus examples.** none with a public image (40 corpus records)

---

### bow-tie diagram

**Tier:** specialist · **Data shape:** process / procedure · **Task:** explain a mechanism

**Encodes.** Risk around a central hazardous event: threats on the left leading in through preventive barriers, consequences on the right leading out through mitigating barriers.

**Use when.** A student in safety, public health or engineering is analysing a risk and the controls before and after an event. Useful in public health or engineering ethics units analysing real incidents such as industrial accidents or outbreaks.

**Avoid when.** Only causes matter (use an Ishikawa diagram). Overloaded diagrams with dozens of barriers lose clarity; focus on the most important paths.

**Visual grammar.** Central event knot; threats and consequences fanning out; barrier blocks on each path; colour for barrier strength. Distinguish preventive (left) and mitigating (right) barriers by colour.

**Interactions.** Toggle barriers on and off to see which paths are open; hover for barrier details. Click a barrier to see evidence about its effectiveness.

**Build notes.** SVG with mirrored fans.

**Neighbors.** ishikawa diagram: causes only · swiss cheese model [sets]: layers of defence · flowchart: procedural response · fmea table [grids-tables]: systematic risk ratings

**Corpus examples.** [Bow-tie diagram concept](https://api.openverse.org/v1/images/137c4ddf-d5ed-42be-a6e7-deb72ef3a481/thumb/); [Bow-tie diagram example](https://api.openverse.org/v1/images/a4acc691-3232-4749-9fec-ed70b6c65800/thumb/); [PM optical fibres](https://api.openverse.org/v1/images/20d55861-6b7f-4e21-b7b8-aa9f8565981d/thumb/) (2 corpus records)

---

### bpmn diagram

**Tier:** specialist · **Data shape:** process / procedure · **Task:** make or assemble, trace a path or flow

**Encodes.** A business process in the standard BPMN notation: events (circles), activities (rounded boxes), gateways (diamonds), and pools and lanes for organisations and roles.

**Use when.** A business, operations or information systems student is modelling or improving a workflow for an organisation. Valuable for students in operations, healthcare administration or HCI mapping real workflows they observed in fieldwork.

**Avoid when.** The audience is not trained in BPMN (use a plain flowchart). Full BPMN has over 100 symbols; restrict to a core subset for learning.

**Visual grammar.** Standard symbols; lanes per role; message flows between pools; start and end events. Keep lanes horizontal and the main path left to right.

**Interactions.** Token simulation; click an activity for details. Highlight bottlenecks with timing data overlaid on activities.

**Build notes.** bpmn-js renders and edits BPMN XML.

**Neighbors.** flowchart: informal version · activity diagram: UML equivalent · idef0 diagram: function modelling

**Corpus examples.** [A simple BPMN diagram that depicts the interaction between two parties](https://api.openverse.org/v1/images/02534288-75cf-4b32-90eb-728c80f771d9/thumb/); [File:FlexDiagrams BPMN edit diagram.png](https://api.openverse.org/v1/images/9dcee464-ba6d-422d-a966-c3d3e1a881c3/thumb/); [File:YEd-screenshot-process normal flow-bpmn.png](https://api.openverse.org/v1/images/db7ce91b-0041-40c5-9e6d-f8160406e7b5/thumb/) (11 corpus records)

---

### citation network

**Tier:** specialist · **Data shape:** network / relations · **Task:** find relationships

**Encodes.** Papers as nodes and citations as directed links, revealing influential works, research communities and how a field developed.

**Use when.** A student is doing a literature review, finding the key papers in a field, or seeing how research threads connect. Also helps students judge how central or isolated a paper is when evaluating sources.

**Avoid when.** A ranked reading list is all that is needed (use a table). Citation counts reward older papers; normalise by age or colour by year.

**Visual grammar.** Nodes sized by citation count; colour by year or cluster; arrows from citing to cited; time optionally on one axis. Lay out by time on one axis to show lineage.

**Interactions.** Click a paper for its abstract; expand its references or citers; filter by year; highlight clusters.

**Build notes.** Data from Semantic Scholar or OpenAlex APIs; Cytoscape.js or sigma.js; tools like Connected Papers show the idea. OpenAlex is free and has no key requirement for moderate use.

**Neighbors.** network diagram: general graph · dependency graph: directed dependencies · timeline [time-sequence]: research over time

**Corpus examples.** [Eigenfactor: Visualizing Information Flow in Science](https://api.openverse.org/v1/images/889725cc-c8c2-4263-93df-61318b67d098/thumb/) (1 corpus records)

---

### data flow diagram

**Tier:** specialist · **Data shape:** flow / transfer, process / procedure · **Task:** trace a path or flow

**Encodes.** How data moves through a system: external entities, processes that transform data, data stores, and labelled flows between them.

**Use when.** A student is analysing an information system, privacy and data handling, or designing an application's data pipeline. Useful in ethics or privacy units to map where personal data goes in an app.

**Avoid when.** Control logic is the focus (use a flowchart); quantities matter (use a sankey diagram). Mixing control flow arrows with data flows breaks the notation; keep arrows for data only.

**Visual grammar.** Rectangles for external entities; circles or rounded boxes for processes; open rectangles for stores; arrows labelled with the data. Number processes and level them (context diagram, then level 1).

**Interactions.** Click a flow to see the data fields; drill into a process for a lower-level diagram. Toggle sensitive data to highlight where it flows and is stored.

**Build notes.** Mermaid flowchart with shapes, or draw.io-style libraries.

**Neighbors.** flowchart: control flow · architecture diagram [schematics]: components · block diagram [schematics]: system blocks · sankey diagram [proportion-flow]: quantified flows

**Corpus examples.** [Data-flow-diagram-example](https://api.openverse.org/v1/images/a716b603-bf1f-4630-b532-eef3943dea0a/thumb/); [Pure-data-flow-diagram-add-func-example](https://api.openverse.org/v1/images/01c73177-6b9b-4cf2-916b-b912685f19e7/thumb/); [Pure-data-flow-diagram-example](https://api.openverse.org/v1/images/fbe2057b-bb71-4b8b-bd85-503fee3e6537/thumb/) (15 corpus records)

---

### data structure diagram

**Tier:** specialist · **Data shape:** hierarchy, network / relations · **Task:** explain a mechanism
**Also called:** b-tree diagram

**Encodes.** How data is organised in memory: arrays as rows of cells, linked lists as boxes and pointers, trees and B-trees as nodes with keys, hash tables as buckets.

**Use when.** A computer science student is learning data structures and algorithms or debugging pointer logic. Effective when students write code and see the structure change live, which builds a mental model of pointers and references.

**Avoid when.** The database schema is the topic (use an entity relationship diagram). Static pictures cannot show operations; prefer animations of insertions and deletions.

**Visual grammar.** Cells and boxes with values; arrows for pointers; null markers; indices labelled. Use consistent box and arrow styles across structures so students can compare.

**Interactions.** Animate operations (insert, delete, rotate) step by step; let the student perform the operation. Step through an algorithm with a highlighted current node.

**Build notes.** SVG with d3 transitions; VisuAlgo-style animation; Python Tutor for code-driven views.

**Neighbors.** tree diagram: hierarchies · entity relationship diagram: database structure · network diagram: general graphs · memory map [maps]: address-level memory layout

**Corpus examples.** [Red-black tree example (B-tree analogy)](https://api.openverse.org/v1/images/684187b9-cd35-4fe6-b916-37990de95587/thumb/); [B-tree example](https://api.openverse.org/v1/images/baf59107-98a9-4910-97b5-390652c0c735/thumb/); [PostgreSQL B-tree](https://api.openverse.org/v1/images/21111ff2-2983-4e08-ace7-125460762fef/thumb/) (16 corpus records)

---

### deployment diagram

**Tier:** specialist · **Data shape:** network / relations, physical structure / layout · **Task:** find relationships

**Encodes.** Where software runs: hardware nodes, servers, containers and the components deployed on them, with network connections.

**Use when.** A software or IT student is documenting how an application is hosted or planning infrastructure. Helps students publishing a web app see what runs locally, in the cloud, and in the browser.

**Avoid when.** The logical design matters more than where it runs (use an architecture diagram). Listing every server instance overwhelms; group by environment and role.

**Visual grammar.** 3D boxes for nodes; components inside; connections labelled with protocols. Use consistent icons for nodes and draw boundaries for networks and cloud regions.

**Interactions.** Hover nodes for specs; toggle environments (dev, prod). Highlight the path a request takes from user to database.

**Build notes.** PlantUML deployment diagrams or the C4 model tools. Mermaid flowchart with subgraphs is a lightweight alternative.

**Neighbors.** architecture diagram [schematics]: logical components · network topology diagram [schematics]: network layout · block diagram [schematics]: generic blocks

**Corpus examples.** none with a public image (25 corpus records)

---

### entity relationship diagram

**Tier:** specialist · **Data shape:** network / relations · **Task:** find relationships

**Encodes.** The structure of a database: entities (tables) with attributes, and relationships with cardinality (one-to-many, many-to-many).

**Use when.** A student is designing a database for a project, learning normalisation, or understanding how data in an app is organised. Students designing a survey or research database can catch design errors early by drawing the ERD first.

**Avoid when.** The system's behaviour is the question (use a flowchart or sequence diagram). Mixing conceptual and physical models confuses; decide which level the diagram shows.

**Visual grammar.** Entity boxes listing attributes with keys marked; crow's-foot notation for cardinality; relationship labels. Mark primary and foreign keys clearly and keep relationship lines short.

**Interactions.** Hover a relationship for its cardinality in words; click to show sample rows. Generate the SQL CREATE TABLE statements from the diagram.

**Build notes.** Mermaid erDiagram, dbdiagram.io syntax, or PlantUML.

**Neighbors.** uml class diagram: object-oriented classes · table [grids-tables]: the data itself · data structure diagram: in-memory structures · semantic network: conceptual relations

**Data forms.** Entity-relationship diagram in `references/forms/process.md`

**Corpus examples.** [Entity Relationship metamodel](https://api.openverse.org/v1/images/02c61156-15aa-4d17-a260-42d1203964a6/thumb/); [Gene Ontology Entity Relationship diagram by Florian Leitner](https://api.openverse.org/v1/images/4ef2546e-0a40-4a37-b0a2-9e9696531eba/thumb/); [ChEBI Entity Relationship Diagram](https://api.openverse.org/v1/images/a5aa508e-13d8-4bbe-9af8-b64a50bec898/thumb/) (20 corpus records)

---

### idef0 diagram

**Tier:** specialist · **Data shape:** process / procedure · **Task:** explain a mechanism

**Encodes.** A system's functions as boxes with four arrow roles: inputs from the left, outputs to the right, controls from above, mechanisms from below; boxes decompose into child diagrams.

**Use when.** A systems or manufacturing engineering student is modelling what a system does and what governs each function. Helps engineering students separate what a function needs (inputs, controls) from what does it (mechanisms).

**Avoid when.** Sequence and timing matter (use a flowchart or sequence diagram). The strict layout rules feel unfamiliar; provide a worked example first.

**Visual grammar.** Boxes in a diagonal staircase; arrow positions fixed by role; numbering for decomposition. Keep three to six boxes per diagram and label every arrow.

**Interactions.** Click a box to open its child diagram; hover arrows for their role. Hover an arrow to show its role in plain words (control = a rule that governs the function).

**Build notes.** SVG; no common library, but the layout rules are simple.

**Neighbors.** block diagram [schematics]: general blocks · bpmn diagram: process flows · data flow diagram: data movement

**Corpus examples.** [IDEF0 diagram software](https://api.openverse.org/v1/images/f0b0ed33-e108-4f38-8de8-f34c3ba947a6/thumb/); [DrawiIDEF Diagram Example-ar](https://api.openverse.org/v1/images/b98695df-048b-4d50-8c76-6cedf04daf72/thumb/); [File:IDEF0 basis processtap.png](https://api.openverse.org/v1/images/1c3dc91b-a97f-4ade-b3aa-22304cb06bf2/thumb/) (3 corpus records)

---

### language family tree

**Tier:** specialist · **Data shape:** hierarchy, classification · **Task:** find relationships

**Encodes.** How languages descend from common ancestors (Proto-Indo-European to Latin to Spanish and French), as a branching tree.

**Use when.** A linguistics or language student is explaining why languages resemble each other, cognates, or historical sound change. Pairs well with language-learning motivation: students see which languages are close cousins of ones they know.

**Avoid when.** Borrowing and contact matter as much as descent (use a network diagram or map). Trees imply clean splits; dialect continua and creoles do not fit neatly.

**Visual grammar.** Proto-languages at the root; branches by subfamily; living languages at the tips; extinct languages marked. Use time depth on one axis where dates are reasonably known, and mark proposed families with dashed lines.

**Interactions.** Click a language for sample cognates; collapse subfamilies; link to a map of where each is spoken. Play audio of the same word in related languages.

**Build notes.** Nested data; d3.tree or a radial cluster layout.

**Neighbors.** phylogenetic tree (cladogram): the same method in biology · isogloss map [maps]: dialect boundaries on a map · tree diagram: generic hierarchy

**Corpus examples.** [Indo-European tree diagram according to Gray and Atkinson (2003) (with 'PSIE') (2)](https://api.openverse.org/v1/images/fedd8058-546a-47cf-a28c-29688909e1ef/thumb/); [Indo-European tree diagram according to Bouckaert et al. 2012](https://api.openverse.org/v1/images/bed3c0c7-4eaa-418f-8c67-def73dffa843/thumb/); [Who’s Your Daddy?](https://api.openverse.org/v1/images/ea402eba-6b91-407c-9cc4-34f51130a728/thumb/) (3 corpus records)

---

### nassi-shneiderman diagram

**Tier:** specialist · **Data shape:** process / procedure · **Task:** explain a mechanism

**Encodes.** Structured program logic as nested rectangles: sequences stacked, conditions as split triangles, loops as enclosing bands; no arrows and so no goto.

**Use when.** A programming student is learning structured control flow or planning nested logic. Useful for students who struggle with indentation and nesting in code, since the blocks make nesting visible.

**Avoid when.** Logic has unstructured jumps or the audience expects flowcharts. Hard to edit by hand for long programs; generate from code instead.

**Visual grammar.** Full-width blocks for statements; triangular headers for if; L-shaped bands for loops; nesting by containment. Use consistent colours for loop and condition blocks.

**Interactions.** Collapse blocks; step through execution with a highlight. Generate the diagram from pasted pseudocode and highlight the line being executed.

**Build notes.** Nested HTML divs with CSS; Structorizer generates them.

**Neighbors.** flowchart: the arrow-based version · decision table [grids-tables]: conditions as a grid · syntax tree: program structure

**Corpus examples.** [Nassi-Shneiderman diagram - InsertionSort](https://api.openverse.org/v1/images/c48b58c5-b72b-43de-951d-a7d2e1ce8781/thumb/); [nassi-shneiderman-diagram](https://api.openverse.org/v1/images/9e57028b-a0e5-4186-8ff9-7e174cedf910/thumb/); [Multiple Branching](https://api.openverse.org/v1/images/8f295646-5611-499a-8673-99e9047656da/thumb/) (9 corpus records)

---

### pathway map

**Tier:** specialist · **Data shape:** network / relations, process / procedure · **Task:** trace a path or flow, explain a mechanism

**Encodes.** Biochemical or signalling pathways: molecules as nodes and reactions or interactions as arrows, with enzymes labelled on arrows; KEGG and Reactome maps are standards.

**Use when.** A biology or medicine student is learning metabolism (glycolysis), signal transduction, or where a drug acts. Useful for pharmacology students tracing where a drug or toxin interrupts a pathway.

**Avoid when.** Only a short linear sequence matters (use a process diagram). Full metabolic maps overwhelm; focus on the pathway in question and link out.

**Visual grammar.** Metabolites as nodes; enzyme labels on reactions; arrows for direction; compartments (membrane, mitochondria) as regions; standard notation such as SBGN. Use SBGN or a consistent shape vocabulary for molecules, enzymes and reactions.

**Interactions.** Click an enzyme for details; highlight the path from a substrate to a product; overlay expression data as colour.

**Build notes.** Escher builds metabolic maps; Cytoscape.js with SBGN styles; Reactome provides diagrams.

**Neighbors.** process diagram: simple linear steps · cycle diagram: the Krebs cycle style · network diagram: interaction networks · petri net: formal reaction modelling

**Corpus examples.** [Vintage Science Shelfs, old biochemical pathway map](https://api.openverse.org/v1/images/44b18c31-cb17-47ce-b807-138a5041c7a2/thumb/); [Jonny Goldstein Notes of Dan Roam's Talk at IFVP 2010](https://api.openverse.org/v1/images/93162858-d936-4f3c-b543-124458224a45/thumb/) (5 corpus records)

---

### pedigree chart

**Tier:** specialist · **Data shape:** hierarchy · **Task:** trace a path or flow, identify / classify

**Encodes.** Inheritance of a trait through a family using standard symbols: squares for males, circles for females, shading for affected individuals, half-shading for carriers, and generations numbered with Roman numerals.

**Use when.** A genetics student is working out whether a trait is dominant, recessive or sex-linked, or a genetic counselling student is assessing risk. Works well as a puzzle: give students a pedigree and ask them to infer the inheritance mode before revealing it.

**Avoid when.** The purpose is genealogy rather than a trait (use a family tree). Small families can be consistent with several modes; teach that conclusions are probabilistic.

**Visual grammar.** Standard symbols and line conventions; Roman-numeral generations and individual numbers; the proband marked with an arrow; a legend. Follow the standard NSGC nomenclature so charts are readable by clinicians.

**Interactions.** Toggle the inheritance mode and check consistency; click individuals to set genotype; compute carrier probabilities.

**Build notes.** SVG with the standard symbols; R kinship2 or the pedigreejs library.

**Neighbors.** family tree: genealogy · punnett square [grids-tables]: one cross's probabilities · karyotype ideogram [pictorial]: chromosomes

**Corpus examples.** [Family tree of SHEIKH HAMZA MAKHDOOM](https://api.openverse.org/v1/images/1e8eb748-8b30-4d2a-925c-aff15292166c/thumb/) (8 corpus records)

---

### petri net

**Tier:** specialist · **Data shape:** states & dynamics, process / procedure · **Task:** explain a mechanism

**Encodes.** Concurrent processes as places (circles) holding tokens and transitions (bars) that fire when inputs have tokens, moving tokens to outputs; it models resources, synchronisation and deadlock.

**Use when.** A computer science or systems student is modelling concurrency, workflows with shared resources, or biochemical reaction networks. Also models biological systems (gene regulation, metabolic networks) and manufacturing with shared machines.

**Avoid when.** There is no concurrency (use a state diagram or flowchart). Unbounded token growth or complex weights confuse beginners; start with safe nets (one token per place).

**Visual grammar.** Circles for places with dots as tokens; bars for transitions; arcs with weights; initial marking shown. Show enabled transitions highlighted so students know what can fire.

**Interactions.** Fire enabled transitions by clicking and watch tokens move; detect deadlock.

**Build notes.** SVG with a small simulator; tools such as PIPE or snakes for analysis. Store as places, transitions and arcs with weights; a firing rule is a few lines of code.

**Neighbors.** state diagram: single sequential machine · flowchart: procedural steps · pathway map: biochemical networks

**Corpus examples.** [Animated Petri net commons](https://api.openverse.org/v1/images/37e09516-c9ff-443a-8377-b6fb99016051/thumb/); [Detailed petri net](https://api.openverse.org/v1/images/d878117b-3849-481d-92c5-41a5435495be/thumb/); [Reachability graph for petri net](https://api.openverse.org/v1/images/36e98519-2efb-49fa-8e3d-f335bb828534/thumb/) (22 corpus records)

---

### playbook diagram

**Tier:** specialist · **Data shape:** process / procedure, physical structure / layout · **Task:** plan / schedule, explain a mechanism
**Also called:** tactics board

**Encodes.** Planned movements of players in a sport or game on a top view of the field, with symbols for players and arrows for runs, passes and blocks; tactics boards are the reusable version.

**Use when.** A student is analysing or explaining sports tactics, choreographing a group movement, or teaching a procedure involving people moving in space. Also useful in drama or dance classes for blocking movement on stage.

**Avoid when.** Movement must be precise in time (use an animation or storyboard). Dense plays with many arrows are hard to read; split into phases.

**Visual grammar.** Field outline to scale; Xs and Os or numbered tokens; solid arrows for runs, dashed for passes; phases numbered. Number arrows by phase and use different line styles for different actions.

**Interactions.** Drag players; animate the play step by step; save phases.

**Build notes.** SVG field with draggable tokens and path animation.

**Neighbors.** storyboard [time-sequence]: scenes in sequence · floor plan [drawings]: static spatial layout · spray chart [instruments]: where events occurred · dance notation [notation]: notated movement over time

**Corpus examples.** [Brian Little's tactics board](https://api.openverse.org/v1/images/75c26dcf-70b8-4100-91da-19d59a2fcc78/thumb/); [Tactics board in the Arsenal Locker room](https://api.openverse.org/v1/images/1108efd8-2d84-4332-821f-b10bb6fbff66/thumb/); [Football Tactics Board - Strategy](https://api.openverse.org/v1/images/f594f073-d92e-4f8b-918f-85a47975afad/thumb/) (4 corpus records)

---

### requirement diagram

**Tier:** specialist · **Data shape:** network / relations · **Task:** find relationships

**Encodes.** Requirements of a system and how they relate (derives, satisfies, verifies) to each other and to design elements, from SysML.

**Use when.** A systems engineering or design student is tracing requirements to features and tests. Useful for capstone or engineering design projects that must show how each requirement was met and tested.

**Avoid when.** A simple list or table of requirements is enough. For small projects, a requirements table is clearer and faster.

**Visual grammar.** Requirement boxes with id and text; typed arrows; links to elements and tests. Colour requirements by status (met, partial, unverified).

**Interactions.** Click a requirement to trace to its tests; filter unverified ones. Generate a traceability matrix table from the diagram.

**Build notes.** Mermaid requirementDiagram.

**Neighbors.** table [grids-tables]: requirements list · dependency graph: general dependencies · uml class diagram: system structure · decision table [grids-tables]: rules as a grid

**Corpus examples.** none with a public image (7 corpus records)

---

### revision graph

**Tier:** specialist · **Data shape:** network / relations, events in time · **Task:** trace a path or flow

**Encodes.** The history of a document or codebase as a graph of versions: commits as nodes, parent links, and branches and merges as diverging and joining lines.

**Use when.** A student is learning git, collaborating on code or writing, or explaining how versions of a document evolved. Writing students can see how an essay evolved through drafts, supporting reflection on revision.

**Avoid when.** History is linear with no branches (use a timeline). Many branches confuse beginners; show only main branches by default.

**Visual grammar.** Commits in time order; one colour per branch; merge points; labels for tags and branch heads. Show commit messages on hover rather than on the graph.

**Interactions.** Click a commit to see changes; filter branches; animate history. Click two commits to compare their differences side by side.

**Build notes.** Mermaid gitGraph or gitgraph.js.

**Neighbors.** timeline [time-sequence]: linear history · dependency graph: general directed graph · tree diagram: branching only

**Corpus examples.** none with a public image (25 corpus records)

---

### syntax tree

**Tier:** specialist · **Data shape:** hierarchy, symbolic code / language · **Task:** explain a mechanism

**Encodes.** The grammatical structure of a sentence or program as a tree: phrases and constituents (S, NP, VP) or expressions and statements, with words or tokens at the leaves.

**Use when.** A linguistics student is parsing sentences or explaining ambiguity; a computer science student is learning parsing, compilers or expression evaluation. Effective for showing structural ambiguity: 'I saw the man with the telescope' has two trees.

**Avoid when.** Word-to-word relations matter more than constituents (use a dependency graph). Different theories draw trees differently; state the framework used.

**Visual grammar.** Root at top; category labels at nodes; words at the bottom in order; no crossing lines. Keep triangles for unanalysed phrases to reduce clutter.

**Interactions.** Type a sentence and parse it; compare two parses of an ambiguous sentence; collapse phrases. Drag words to build the tree, then check against a parser.

**Build notes.** Labelled bracket notation rendered with d3.tree; spaCy and Stanza produce parses; RSyntaxTree is a ready tool.

**Neighbors.** dependency graph: word-to-word relations · tree diagram: generic hierarchy · interlinear gloss [notation]: word-by-word translation

**Corpus examples.** [Abstract syntax tree for Euclidean algorithm](https://api.openverse.org/v1/images/467ec961-5f12-4004-a0fb-13628b5e6e05/thumb/); [X-Bar Syntax Tree](https://api.openverse.org/v1/images/833d5fab-4254-439a-9c06-7683154f8a09/thumb/); [Syntax tree of arithmetic expression wrt Chomsky normal form grammar](https://api.openverse.org/v1/images/8b8a2e25-0dd5-4deb-a8a0-4d9becba0def/thumb/) (24 corpus records)

---

### uml class diagram

**Tier:** specialist · **Data shape:** network / relations, classification · **Task:** find relationships

**Encodes.** The structure of an object-oriented system: classes as boxes with attributes and methods, and relationships (inheritance, association, composition) as typed lines.

**Use when.** A computer science student is designing software, explaining inheritance, or documenting a codebase. Also helpful for modelling a domain before coding, such as a library system or a lab inventory app.

**Avoid when.** The audience needs behaviour over time (use a sequence or state diagram); the domain is a database (use an entity relationship diagram). Showing every attribute and method overwhelms; show only those relevant to the question.

**Visual grammar.** Three-part boxes (name, attributes, methods); hollow triangles for inheritance; diamonds for composition; multiplicities on lines. Group related classes visually and use consistent line notation with a legend for beginners.

**Interactions.** Click a class to highlight its relations; collapse members; generate from code. Hover a relationship to read it as a sentence (a Student has many Courses).

**Build notes.** Mermaid classDiagram or PlantUML.

**Neighbors.** entity relationship diagram: database tables · semantic network: concept relations · architecture diagram [schematics]: system components · concept map: informal concept relations

**Corpus examples.** [Visitor UML class diagram](https://api.openverse.org/v1/images/4e18e44f-c3c1-4549-9395-f88c5b6de4cb/thumb/); [Interpreter UML class diagram](https://api.openverse.org/v1/images/a2cc72e9-ee97-4949-96f1-5d70c693e085/thumb/); [Interpreter UML class diagram de](https://api.openverse.org/v1/images/59472e4f-a91d-4174-9647-02e00cea2c6a/thumb/) (30 corpus records)

---
