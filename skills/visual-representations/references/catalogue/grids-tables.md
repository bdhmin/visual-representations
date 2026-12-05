# Grids, tables and matrices

Values or symbols placed in rows and columns; meaning comes from row x column.

14 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** classification chart, heatmap, periodic table, punnett square, table
- **Specialist:** decision table, door schedule, fmea table, go game record, karnaugh map, ledger, scoreboard
- **Precedent:** crossword grid, vigenere tableau

---

### classification chart

**Tier:** core · **Data shape:** classification · **Task:** identify / classify, organize ideas
**Also called:** historical classification chart

**Encodes.** A scheme that sorts items into named categories, usually as a grid, nested boxes or labelled list, often with defining features for each category.

**Use when.** A student is learning or creating a classification: types of rocks, kinds of logical fallacies, figures of speech, phyla, government types, chart types themselves. Students consolidate learning by building their own classification of examples, then comparing it with the accepted scheme.

**Avoid when.** Categories nest deeply (use a tree diagram); the classification is a sequence of questions (use a decision tree); categories overlap (use a Venn or Euler diagram). A chart can make fuzzy categories look crisp; note borderline examples.

**Visual grammar.** Category headings; defining features; examples per category; consistent cell format; an order that reflects the scheme's logic.

**Interactions.** Drag examples into categories to self-test; filter by feature; click a category for details.

**Build notes.** CSS grid of cards or an HTML table.

**Neighbors.** tree diagram [node-link]: nested categories · decision tree [node-link]: classification by questions · periodic table: ordered classification · identification plate [pictorial]: visual identification

**Corpus examples.** [File:Chart showing the basic elements of phrenology, physiognomy Wellcome V0009525.jpg](https://api.openverse.org/v1/images/4473ac73-d0f6-4c50-9e5a-c4f85b1ee8fd/thumb/); [Chart showing the basic elements of phrenology, physiognomy and palmistry, with diagrams of heads and hands, a](https://api.openverse.org/v1/images/e0a2082b-0618-4aca-ba79-d81f751e0137/thumb/) (9 corpus records)

---

### heatmap

**Tier:** core · **Data shape:** quantities by category, correlation / multivariate · **Task:** compare, identify / classify

**Encodes.** A matrix of values as coloured cells, rows and columns being two categorical or binned variables, so patterns and clusters appear as colour regions.

**Use when.** A student wants to see patterns in a two-way table: correlations among many variables, gene expression across samples, activity by hour and weekday, confusion matrices, attendance by student and week.

**Avoid when.** Exact values matter more than pattern (use a table, or annotate cells); there are only a few cells (use a bar chart).

**Visual grammar.** Sequential colour scale for magnitude, diverging for signed values around zero; a colour legend; rows and columns ordered by clustering or natural order; optional values in cells.

**Interactions.** Hover for value; reorder rows and columns by clustering; click a row to see its detail chart; adjust the colour range.

**Build notes.** Data in long format {row, col, value}. Vega-Lite rect, Plotly heatmap, seaborn clustermap in Python, or d3 with scaleBand.

**Neighbors.** table: exact values · calendar [time-sequence]: dates as a grid · chord diagram [proportion-flow]: matrix of flows as ribbons · scatterplot [axis-plots]: raw points instead of binned density

**Data forms.** Heatmap in `references/forms/quantities.md` · Series × time heatmap, Calendar heatmap in `references/forms/time.md` · Adjacency matrix in `references/forms/relations.md`

**Corpus examples.** [Normalized Linkage Matrix Heatmap](https://api.openverse.org/v1/images/24a901af-beb8-465b-9c7c-c235845b341a/thumb/); [Genomic Window Heatmap](https://api.openverse.org/v1/images/4b6d0951-fba6-472b-8ac8-7eeac78845e0/thumb/) (2 corpus records)

---

### periodic table

**Tier:** core · **Data shape:** classification · **Task:** identify / classify, find relationships, read off a value

**Encodes.** The chemical elements in a grid ordered by atomic number, with rows as periods and columns as groups, so position predicts properties.

**Use when.** A chemistry student is learning elements, trends (electronegativity, radius), electron configuration, or using it as a reference; also a model for any 'periodic table of X' that arranges items by two meaningful dimensions.

**Avoid when.** Items have no meaningful two-dimensional order (a periodic-table layout then becomes decoration; use a table or classification chart).

**Visual grammar.** Standard 18-column layout with lanthanides and actinides below; symbol, number and mass per cell; colour by block or category; a legend.

**Interactions.** Colour by a chosen property (a heatmap of trends); click an element for details; quiz mode; filter by state at a chosen temperature.

**Build notes.** CSS grid with element data from a JSON dataset such as Bowserinator's periodic table JSON.

**Neighbors.** classification chart: categories without periodic order · heatmap: values on a grid · table: rows of attributes

**Corpus examples.** [Simple Periodic Table of Elements](https://api.openverse.org/v1/images/2dc54aef-9abb-4e14-8631-cc61bc3b2fa4/thumb/); [Subshell Filling order in Periodic table](https://api.openverse.org/v1/images/4600fe09-768d-4379-bcd5-6aeecdf20cf7/thumb/) (15 corpus records)

---

### punnett square

**Tier:** core · **Data shape:** correlation / multivariate · **Task:** read off a value, explain a mechanism

**Encodes.** Every combination of two parents' gametes in a grid: one parent's alleles across the top, the other's down the side, each cell an offspring genotype, and the share of cells its probability.

**Use when.** A genetics student is predicting offspring ratios for a monohybrid or dihybrid cross or checking a test cross. Pairs with probability lessons: students see why 3:1 is an expectation, not a guarantee, by simulating crosses.

**Avoid when.** There are more than two genes (16+ cells become unreadable; use a probability tree); traits are polygenic or linked. Students often treat each offspring as fixed by the square; stress that it gives probabilities.

**Visual grammar.** Header row and column of alleles; genotypes in cells; colour by phenotype; a ratio summary beside the grid.

**Interactions.** Choose each parent's genotype and watch the grid refill; reveal the ratio only after the student predicts it.

**Build notes.** A 2x2 or 4x4 HTML table or CSS grid generated from two allele arrays; no library needed.

**Neighbors.** pedigree chart [node-link]: inheritance across real generations · decision tree [node-link]: probability branches · table: general contingency tables

**Corpus examples.** none with a public image (6 corpus records)

---

### table

**Tier:** core · **Data shape:** quantities by category, classification · **Task:** read off a value, compare
**Also called:** tables

**Encodes.** Values arranged in rows (items) and columns (attributes), so exact numbers or text can be looked up and compared along a row or down a column.

**Use when.** A student needs exact values or many attributes per item: comparing study methods on several criteria, a data summary, a comparison of theories, a glossary, results for a lab report. Often the best choice when the audience will look things up rather than see a pattern.

**Avoid when.** The point is a pattern, trend or shape (use a chart); there are hundreds of numeric cells (use a heatmap).

**Visual grammar.** Clear header row; one item per row; units in headers; numbers right-aligned with consistent decimals; light row separators; sorted by the most useful column.

**Interactions.** Sort by column; filter and search; highlight the best value per column; inline bars in cells; expand a row for details.

**Build notes.** A semantic HTML table; for interactivity, TanStack Table, Tabulator, or AG Grid. See the data table / grid interface pattern.

**Neighbors.** heatmap: colour instead of numbers · bar chart [axis-plots]: visual comparison of one column · classification chart: categories as a grid · decision table: rules as a grid

**Data forms.** Table in `references/forms/records.md`

**Corpus examples.** [Periodic table of beer](https://api.openverse.org/v1/images/6eb82c3c-0d30-4cd3-80fb-9b208f4f1ea7/thumb/); [Astrology chart: table to indicate lucky and unlucky periods, as well as the chances of undertakings. Chromoli](https://iiif.wellcomecollection.org/image/V0046110/full/600,/0/default.jpg); [The navigators chart table](https://api.openverse.org/v1/images/4014c766-e64a-44c3-b73b-c4ea0b503fa7/thumb/) (11 corpus records)

---

### decision table

**Tier:** specialist · **Data shape:** process / procedure · **Task:** read off a value

**Encodes.** Conditions and actions as a grid where each column is a rule: a combination of condition values and the actions that follow.

**Use when.** A student is specifying complex rules completely: eligibility criteria, grading policies, test cases for a program. Also useful for students writing software tests, since each rule column becomes a test case.

**Avoid when.** Decisions happen in sequence with early exits (use a decision tree or flowchart). Many conditions produce huge tables; collapse with don't-care values.

**Visual grammar.** Conditions in the upper rows; actions in the lower rows; one column per rule; Y, N and dash values. Number rules and shade conflicting columns.

**Interactions.** Enter condition values and highlight the matching rule; detect missing or conflicting rules. Generate test cases automatically from rules.

**Build notes.** An HTML table with simple evaluation logic.

**Neighbors.** decision tree [node-link]: sequential questions · table: general grid · karnaugh map: boolean simplification · flowchart [node-link]: the same logic as steps

**Corpus examples.** [Decision Table](https://api.openverse.org/v1/images/4dccdac6-77b7-4761-8bdc-6c8d1d35de59/thumb/) (1 corpus records)

---

### door schedule

**Tier:** specialist · **Data shape:** classification · **Task:** read off a value, make or assemble
**Also called:** cable schedule

**Encodes.** A construction schedule listing every door (or window, cable, or fixture) by id with its type, size, material, hardware and location, linked to tags on the drawings.

**Use when.** An architecture or construction student is specifying building components or connecting drawings to lists of parts. Useful for any project where items in a drawing need a matching specification list, such as lab equipment layouts.

**Avoid when.** Spatial position matters more than specification (use a floor plan). Mismatched tags between plan and schedule cause errors; validate ids.

**Visual grammar.** One row per item; tag ids matching the plan; standard columns; notes. Group items by type and keep consistent units.

**Interactions.** Click a row to highlight the item on a linked floor plan; filter by type. Search an id and jump to the item on the plan.

**Build notes.** An HTML table linked to an SVG plan by id.

**Neighbors.** floor plan [drawings]: where the items are · table: general grid · reflected ceiling plan [drawings]: ceiling items · data table / grid [interface-patterns]: interactive table behaviour

**Corpus examples.** [Door schedule, inch scale and full size, residence for Charles Millard Pratt (GGUSC-Pratt-215)](https://api.openverse.org/v1/images/2e4abc54-75d9-4612-a3e6-a29612563eaa/thumb/); [Lagos Assembly Hall Methodist Boys High School Nigeria 1979 Designed by Michael Olutusen Onafowokan Windows An](https://api.openverse.org/v1/images/8c2f53c6-0282-40ba-9c94-faefe4d40b2c/thumb/); [Ita Elewa Ikorodu Methodist Church Nigeria 1975 Designed by Michael Olutusen Onafowokan Windows And Doors Sche](https://api.openverse.org/v1/images/290ef9aa-7b1f-4fec-837b-c0e07b056463/thumb/) (14 corpus records)

---

### fmea table

**Tier:** specialist · **Data shape:** quantities by category · **Task:** identify / classify

**Encodes.** Failure mode and effects analysis: for each component or step, how it could fail, the effect, the cause, and ratings for severity, occurrence and detection multiplied into a risk priority number.

**Use when.** An engineering, health care or design student is assessing risk systematically before building or changing something. Valuable for capstone projects and research protocols to show risks were considered before data collection.

**Avoid when.** A quick overview of causes is enough (use an Ishikawa diagram). Ratings are subjective; agree on scales as a team and document them.

**Visual grammar.** Standard columns; ratings 1 to 10; RPN computed; high-risk rows highlighted; actions column. Colour RPN cells from low to high and freeze the header row.

**Interactions.** Edit ratings and see RPN and ranking update; sort by risk. Show a Pareto chart of the highest risks alongside the table.

**Build notes.** An editable HTML table or spreadsheet with formulas.

**Neighbors.** ishikawa diagram [node-link]: cause brainstorming · bow-tie diagram [node-link]: risk paths and barriers · table: general grid · heatmap: colour-coded matrix

**Corpus examples.** [IMG_3431 FMEA vs Pareto](https://api.openverse.org/v1/images/66a9295d-1ba9-4d4b-8447-1a7d4fd706ac/thumb/); [2012 Florida Music Educators Association -fmea- All-state Jazz Band And High School Honors Band R. Gary Langfo](https://api.openverse.org/v1/images/215d8d5b-f2dd-493f-b414-bbea00fe9002/thumb/); [2012 Florida Music Educators Association -fmea- All-state Elementary Chorus All-state Middle School Treble Cho](https://api.openverse.org/v1/images/beee32a1-de6f-4297-b03d-c6b6fc242113/thumb/) (20 corpus records)

---

### go game record

**Tier:** specialist · **Data shape:** events in time, physical structure / layout · **Task:** record / transcribe

**Encodes.** The sequence of moves in a board game recorded on a diagram of the board, with numbers on stones showing move order (the kifu in Go, notation sheets in chess).

**Use when.** A student is studying games, strategy, or how sequences can be recorded spatially. Also used in AI history lessons (AlphaGo) to show how moves were annotated and analysed.

**Avoid when.** Live play matters (use an interactive board). Move numbers on many stones clutter; show sequences in short segments.

**Visual grammar.** Board grid; stones or pieces; move numbers; captured stones noted at the side. Mark the last move and captured stones clearly.

**Interactions.** Step forward and back through moves; branch to variations. Show an engine's evaluation alongside moves.

**Build notes.** SGF format for Go with WGo.js or besogo; PGN for chess with chessboard.js.

**Neighbors.** playbook diagram [node-link]: planned movements · scoreboard: game state · timeline [time-sequence]: sequence in time

**Corpus examples.** [No Known Restrictions: Polo Grounds during World Series Game, 1913 from the Bain Collection (LOC)](https://api.openverse.org/v1/images/7d1fceda-fb9d-4316-ab51-fd3998e04d7e/thumb/); [No Known Restrictions: Baseball Fans at 7am Outside Polo Grounds from the Bain Collection, ca. 1908-1925 (LOC)](https://api.openverse.org/v1/images/44c8d12c-87bd-4a43-867b-63f44347b9b7/thumb/); [No Known Restrictions: John Peter (Honus) Wagner from Bain Collection, 1911 (LOC)](https://api.openverse.org/v1/images/3ea142f5-5c78-457f-bcde-4bb7cc8d8522/thumb/) (5 corpus records)

---

### karnaugh map

**Tier:** specialist · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** A boolean function's truth table arranged in a grid ordered by Gray code, so adjacent cells differ by one variable and groups of 1s reveal a simplified expression.

**Use when.** A digital logic or computer engineering student is simplifying logic expressions with up to four or five variables. Helps students designing simple digital circuits for robotics or Arduino projects check their logic.

**Avoid when.** There are more than about five variables (use algorithmic minimisation). Wrapping adjacency confuses beginners; highlight edge-wrapping groups explicitly.

**Visual grammar.** Rows and columns labelled in Gray code; 0, 1 and don't-care values; rectangular groups in powers of two, wrapping at edges. Use distinct colours for each group and show the resulting term beside it.

**Interactions.** Click cells to set values; draw groups and see the resulting term; check against the optimal answer.

**Build notes.** An HTML grid with a minimisation routine (Quine-McCluskey) in JS.

**Neighbors.** table: truth tables · decision table: rules · circuit diagram [schematics]: the resulting logic circuit · venn diagram [sets]: set regions for two or three variables

**Corpus examples.** none with a public image (10 corpus records)

---

### ledger

**Tier:** specialist · **Data shape:** quantities by category, events in time · **Task:** record / transcribe, read off a value

**Encodes.** A chronological record of transactions with date, description, debit, credit and running balance, the basis of bookkeeping.

**Use when.** An accounting or economics student is learning double-entry bookkeeping, or a history student is reading historical account books. Also helpful for personal budgeting projects or club treasurer roles, connecting accounting concepts to real life.

**Avoid when.** Trends in spending matter (use a line or bar chart). Errors compound in running balances; reconcile regularly and show checks.

**Visual grammar.** Date column; description; debit and credit columns; running balance; ruled lines. Right-align amounts with consistent decimals and highlight negative balances.

**Interactions.** Add entries and see the balance update; filter by account; flag unbalanced entries. Categorise transactions and see a linked chart of spending by category.

**Build notes.** An HTML table or spreadsheet with formulas.

**Neighbors.** table: general grid · scoreboard: running tallies · line chart [axis-plots]: balance over time · stacked bar chart [axis-plots]: spending by category over time

**Corpus examples.** [Ledger page from Franklin's GPO account book](https://api.openverse.org/v1/images/2ebd12b3-eead-4075-a901-f6cfe589bf64/thumb/) (2 corpus records)

---

### scoreboard

**Tier:** specialist · **Data shape:** quantities by category, events in time · **Task:** record / transcribe, read off a value
**Also called:** baseball scorecard

**Encodes.** The current state of a game or competition (scores, time, period, statistics); a baseball scorecard records every play in a grid of symbols for later reading.

**Use when.** A student is tracking a live competition, a class quiz game, or learning sports scoring notation. Effective in gamified class activities or quiz games to keep groups engaged.

**Avoid when.** The history of play over time matters (use a line chart of score difference). Public scoreboards can discourage low performers; consider team or self-referenced scores in learning contexts.

**Visual grammar.** Large, high-contrast numbers; team names; time; period; consistent layout. Keep the most important number largest; avoid clutter.

**Interactions.** Live updates; increment buttons; play-by-play log. Animate score changes briefly so updates are noticed.

**Build notes.** HTML and CSS with state in JS.

**Neighbors.** dashboard [instruments]: several live measures · departure board [time-sequence]: live status list · bracket chart [node-link]: tournament structure · table: full statistics

**Corpus examples.** [Fenway Scoreboard](https://api.openverse.org/v1/images/9460d15b-a25b-4bb9-a417-c52dd85984e2/thumb/); [Scoreboard](https://api.openverse.org/v1/images/d14f73a9-d8f3-4550-8c80-e765490c16f4/thumb/); [Tokyo Dome (score board)](https://api.openverse.org/v1/images/5e976cf2-5060-4e0c-9038-c05dcff550d9/thumb/) (60 corpus records)

---

### crossword grid

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** read off a value
**Also called:** nonogram

**Encodes.** A grid of cells where words interlock across and down, with numbered starting cells and clues; nonograms (picross) encode a picture through row and column counts.

**Use when.** As inspiration for vocabulary or concept review games, or logic puzzles in a course. Students can build their own crosswords from course vocabulary, which reinforces definitions through writing clues.

**Avoid when.** Content needs explanation rather than recall. Recall games do not build deep understanding alone; pair with explanation tasks.

**Visual grammar.** Square cells; black blocks; small numbers at word starts; clue lists beside. Keep clue numbering clear and cells large enough on mobile.

**Interactions.** Type into cells; check answers; reveal letters. Hint buttons that reveal a letter or the clue's source in the notes.

**Build notes.** Libraries such as react-crossword; or an HTML grid with keyboard handling. Crossword layout generators exist (crossword-layout-generator on npm).

**Neighbors.** table: grid · classification chart: category review · knitting chart [craft]: grid of symbols to follow

**Corpus examples.** [CrosswordJPN](https://api.openverse.org/v1/images/faaf78f7-595b-48ee-9f6a-84de49390ff0/thumb/); [British Cryptic Crossword Grid Blank](https://api.openverse.org/v1/images/dfbe7482-1b19-43da-bcdb-8d62d8f445b3/thumb/); [Alphabetical Jigsaw Crossword Grid Blank](https://api.openverse.org/v1/images/7547c540-b61e-49a5-a3f1-a4d8d08f7c56/thumb/) (28 corpus records)

---

### vigenere tableau

**Tier:** precedent · **Data shape:** symbolic code / language · **Task:** read off a value

**Encodes.** A square of alphabets, each shifted by one more letter, used to encrypt and decrypt the Vigenere cipher by looking up the key letter's row and the message letter's column.

**Use when.** As inspiration or for a cryptography lesson: showing how a lookup grid replaces calculation, or teaching modular arithmetic. Good for showing why polyalphabetic ciphers resist simple frequency analysis, in a math or history-of-computing lesson.

**Avoid when.** Modern encryption is the topic. Large grids are slow to scan; highlight the active row and column.

**Visual grammar.** A 26 by 26 grid of letters; header row and column; the lookup path highlighted. Use monospaced letters and light gridlines.

**Interactions.** Type a key and message and watch each letter's lookup animate. Attempt frequency analysis on ciphertext and compare with Caesar cipher results.

**Build notes.** An HTML grid generated in JS.

**Neighbors.** cipher wheel [instruments]: the same shift as a rotating disc · table: lookup grid · code reference chart [notation]: symbol lookups · heatmap: letter frequency grids

**Corpus examples.** [File:Graph vigenere.png](https://api.openverse.org/v1/images/0d0bc67e-b3de-4efc-a754-92222e804e85/thumb/); [Confederate cipher wheel (Vigenere), captured at the surrender of Mobile, Alabama, in May 1865 - National Cryp](https://api.openverse.org/v1/images/1021f2fc-8cab-4512-bf43-5dac7de5806a/thumb/); [Caesar Shift Cipher Wheel](https://api.openverse.org/v1/images/daafc8bb-6ee9-4c85-b441-682ad6383240/thumb/) (9 corpus records)

---
