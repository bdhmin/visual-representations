# Patterns



26 reusable interaction designs. Each says which intents and targets it serves and which methods it combines.

| Pattern | Intents | Targets | Methods |
| --- | --- | --- | --- |
| Selection-scoped actions | Modify, Delete, Reorder, Annotate | mark, relation | Click to select, Selection popover, Keyboard shortcut |
| Ghost insertion points | Create | mark, relation | Ghost target, Click to select |
| Type to add | Create, Select, Filter | mark | Command bar |
| Insert after this | Create, Reorder | mark | Selection popover |
| Undo instead of confirm | Delete, Undo or redo | mark, relation, group, view | Keyboard shortcut, Selection popover |
| Drag off to remove | Delete | mark | Drag the mark |
| Drag along the spine | Reorder | mark | Drag the mark, Keyboard shortcut, Selection popover |
| Count by marks | Modify | mark | On-mark control, Keyboard shortcut, Selection popover |
| Toggle on the connection | Modify, Encode | relation | On-mark control, Keyboard shortcut |
| Edit the label in place | Modify, Annotate | mark, group, view | Inline edit, Selection popover |
| Scrubbable values | Modify | parameter, mark | Scrub a number, Drag a handle, Inline edit |
| Detail levels | Elaborate or abstract, Navigate | view | Persistent control, Keyboard shortcut, Zoom and pan |
| Label priority culling | Elaborate or abstract | mark | — |
| Highlight what connects | Connect, Inspect | mark, group | Hover reveal, Click to select, Keyboard focus on marks |
| Labels as filters | Filter, Connect | group | On-mark control, Keyboard shortcut |
| Brush to filter a range | Filter, Navigate | scale | Brush or lasso, Drag a handle, Persistent control |
| Zoom to fit and reset | Navigate | view | Zoom and pan, Keyboard shortcut, Persistent control |
| Keyboard path through the graphic | Select, Inspect, Navigate | mark | Keyboard focus on marks, Keyboard shortcut |
| Collapsed list mirror | Select, Modify, Delete, Reorder | mark | List mirror |
| Command palette | Create, Delete, Modify, Filter, Learn | mark, view, parameter | Command bar |
| Shortcut sheet | Learn | view | Keyboard shortcut, Persistent control |
| Hints that leave | Learn | view | Ghost target |
| Empty state that invites | Create, Learn | view | Ghost target, Command bar |
| Animate add and remove | Create, Delete, Reorder, Reconfigure | mark, group | — |
| Preview before commit | Modify, Reconfigure, Encode | view, parameter | Hover reveal, Scrub a number |
| Sort from the axis | Reconfigure | scale, group | On-mark control, Keyboard shortcut |

### Selection-scoped actions

**Key:** `selection-popover` · **Intents:** Modify, Delete, Reorder, Annotate · **Targets:** mark, relation · **Methods:** Click to select, Selection popover, Keyboard shortcut

**What.** Nothing editable is visible until a mark is selected; then its actions appear beside it.

**Use when.** Several actions apply to one mark.

**Avoid.** When there is only one action: make the mark itself the control.

**Build.** Keep one `selected` id in state; render the popover anchored to the mark's screen position; close on Escape and outside click.

### Ghost insertion points

**Key:** `ghost-insert` · **Intents:** Create · **Targets:** mark, relation · **Methods:** Ghost target, Click to select

**What.** Faint + targets show every valid place a new element can go: gray candidate marks, + between items, an empty slot at the end.

**Use when.** The set of valid places is small enough to show.

**Avoid.** Hundreds of candidates: use type-to-add instead.

**Build.** Draw candidates as low-opacity marks with a larger transparent hit area; reveal their label on hover or focus.

### Type to add

**Key:** `type-to-add` · **Intents:** Create, Select, Filter · **Targets:** mark · **Methods:** Command bar

**What.** Press / and type a name; matching items appear; Enter adds or jumps to it.

**Use when.** Many possible items, or the user knows the name.

**Avoid.** When the user must see positions to choose.

**Build.** A single input with fuzzy match over a known list; show the top 5 matches; parse a few verbs (add, remove, set).

### Insert after this

**Key:** `insert-after` · **Intents:** Create, Reorder · **Targets:** mark · **Methods:** Selection popover

**What.** The selected element's actions include 'add after', so new items land in the right place, not at the end.

**Use when.** Order matters.

**Avoid.** Unordered sets.

**Build.** Remember the insertion index; the next create uses it.

### Undo instead of confirm

**Key:** `undo-toast` · **Intents:** Delete, Undo or redo · **Targets:** mark, relation, group, view · **Methods:** Keyboard shortcut, Selection popover

**What.** Delete acts at once and shows 'Removed X · Undo' for a few seconds; Ctrl+Z also undoes.

**Use when.** Any removal or bulk change.

**Avoid.** Irreversible external actions (sending, paying): those need a real confirmation step.

**Build.** Keep a history stack of state snapshots; the toast's Undo pops it.

### Drag off to remove

**Key:** `drag-off-delete` · **Intents:** Delete · **Targets:** mark · **Methods:** Drag the mark

**What.** Dragging a mark outside the frame or onto a bin removes it, with undo.

**Use when.** Elements are already draggable.

**Avoid.** As the only way to delete.

**Build.** Track drag end position; animate the mark out; push history.

### Drag along the spine

**Key:** `drag-reorder` · **Intents:** Reorder · **Targets:** mark · **Methods:** Drag the mark, Keyboard shortcut, Selection popover

**What.** Drag an element along the sequence; a marker shows where it will land. [ and ] move the selection earlier or later.

**Use when.** Ordered sequences.

**Avoid.** When position is measured data (do not let users drag data values by accident).

**Build.** Compute the nearest slot during drag; commit on drop; keyboard moves swap neighbors.

### Count by marks

**Key:** `count-beads` · **Intents:** Modify · **Targets:** mark · **Methods:** On-mark control, Keyboard shortcut, Selection popover

**What.** A count shown as repeated marks is changed by clicking a ghost bead to add one and the last bead to remove one; + and - do the same.

**Use when.** Small integer counts that the graphic already shows as marks.

**Avoid.** Counts above about 15.

**Build.** Render n beads plus one ghost; clicks change n; clamp to a min and max.

### Toggle on the connection

**Key:** `toggle-on-connection` · **Intents:** Modify, Encode · **Targets:** relation · **Methods:** On-mark control, Keyboard shortcut

**What.** A two-state attribute of a link (mode, status, direction) switches when the link or its label is clicked.

**Use when.** Binary attributes of relations.

**Avoid.** More than two states: use a popover.

**Build.** Make the link label a button; restyle the link (dash, color) immediately.

### Edit the label in place

**Key:** `inline-label-edit` · **Intents:** Modify, Annotate · **Targets:** mark, group, view · **Methods:** Inline edit, Selection popover

**What.** Titles, names and notes are edited where they are shown.

**Use when.** Text that is already on the graphic.

**Avoid.** Long text: open a field in the popover.

**Build.** Swap the text for an input of the same size; keep position stable; commit on Enter or blur.

### Scrubbable values

**Key:** `scrub-value` · **Intents:** Modify · **Targets:** parameter, mark · **Methods:** Scrub a number, Drag a handle, Inline edit

**What.** Numbers shown on the graphic can be dragged to change them, and clicked to type an exact value.

**Use when.** Continuous parameters and what-if exploration.

**Avoid.** Values that are measured data, not choices.

**Build.** Pointer capture on the number; map horizontal movement to steps; arrow keys for fine steps.

### Detail levels

**Key:** `semantic-zoom` · **Intents:** Elaborate or abstract, Navigate · **Targets:** view · **Methods:** Persistent control, Keyboard shortcut, Zoom and pan

**What.** One control (or zoom level) moves the whole graphic between Overview, Standard and Full detail, adding labels and notes as space allows.

**Use when.** The graphic has more text than fits at once.

**Avoid.** When every label is essential.

**Build.** Give every text element a priority; each level shows priorities up to its cutoff; 1, 2, 3 as shortcuts.

### Label priority culling

**Key:** `label-culling` · **Intents:** Elaborate or abstract · **Targets:** mark · **Methods:** —

**What.** When labels collide, keep higher-priority labels, shorten or hide lower ones, and reveal hidden ones on hover or select.

**Use when.** Dense marks.

**Avoid.** Hiding labels the reader needs to identify the spine.

**Build.** Place labels in priority order with collision boxes; try alternate positions, then a shorter form, then hide.

### Highlight what connects

**Key:** `focus-highlight` · **Intents:** Connect, Inspect · **Targets:** mark, group · **Methods:** Hover reveal, Click to select, Keyboard focus on marks

**What.** Hovering or selecting an element dims everything unrelated and emphasizes its links, series or group.

**Use when.** Networks, multi-series charts, routes.

**Avoid.** Flicker: debounce hover.

**Build.** Compute the related set; set opacity on others; restore on leave.

### Labels as filters

**Key:** `legend-filter` · **Intents:** Filter, Connect · **Targets:** group · **Methods:** On-mark control, Keyboard shortcut

**What.** Direct labels or legend items toggle their series; Alt-click isolates one.

**Use when.** Several series or categories.

**Avoid.** When hiding a series would change the frame's meaning (part-to-whole).

**Build.** Visibility set in state; keep color assignments fixed when series hide.

### Brush to filter a range

**Key:** `brush-range` · **Intents:** Filter, Navigate · **Targets:** scale · **Methods:** Brush or lasso, Drag a handle, Persistent control

**What.** Drag across an axis to limit the range; handles adjust it; a clear button resets.

**Use when.** Long time ranges, dense scatterplots.

**Avoid.** Small data that fits at once.

**Build.** d3-brush or pointer events on the axis; keep the selection as [start, end] in state.

### Zoom to fit and reset

**Key:** `zoom-to-fit` · **Intents:** Navigate · **Targets:** view · **Methods:** Zoom and pan, Keyboard shortcut, Persistent control

**What.** Zoom and pan freely; one key or button fits everything back in view.

**Use when.** Maps, large networks, long timelines.

**Avoid.** Small graphics that fit at once.

**Build.** Store a transform; compute the fit transform from the data bounds; 0 or F to reset.

### Keyboard path through the graphic

**Key:** `keyboard-map` · **Intents:** Select, Inspect, Navigate · **Targets:** mark · **Methods:** Keyboard focus on marks, Keyboard shortcut

**What.** Every mark is reachable by keyboard in reading order, and every action has a key.

**Use when.** Always.

**Avoid.** Trapping focus inside the graphic: Tab leaves it.

**Build.** One tabindex=0 entry; arrow keys move a focused index; aria-label with name and value.

### Collapsed list mirror

**Key:** `list-mirror` · **Intents:** Select, Modify, Delete, Reorder · **Targets:** mark · **Methods:** List mirror

**What.** A collapsed 'All items' disclosure lists every element with the same actions, for screen readers and precise edits.

**Use when.** Editable graphics.

**Avoid.** Leaving it expanded as a second panel.

**Build.** A details/summary element rendered from the same state; actions call the same functions.

### Command palette

**Key:** `command-palette` · **Intents:** Create, Delete, Modify, Filter, Learn · **Targets:** mark, view, parameter · **Methods:** Command bar

**What.** One input accepts actions in words and lists the available commands as you type.

**Use when.** More than about 6 actions, or keyboard-heavy users.

**Avoid.** As the only way to do something.

**Build.** A small grammar: verb + target + value; show the parsed action before Enter.

### Shortcut sheet

**Key:** `help-sheet` · **Intents:** Learn · **Targets:** view · **Methods:** Keyboard shortcut, Persistent control

**What.** ? opens a short list of what can be clicked, dragged and typed.

**Use when.** Any graphic with more than three actions.

**Avoid.** A permanent instructions block.

**Build.** A dialog generated from the same action table the code uses.

### Hints that leave

**Key:** `first-run-hint` · **Intents:** Learn · **Targets:** view · **Methods:** Ghost target

**What.** One short hint points at the main affordance and disappears after the first successful use.

**Use when.** Non-obvious direct manipulation.

**Avoid.** Several hints at once.

**Build.** Track which actions were used in memory; hide the hint after the first.

### Empty state that invites

**Key:** `empty-state` · **Intents:** Create, Learn · **Targets:** view · **Methods:** Ghost target, Command bar

**What.** An empty graphic shows where to click or what to type to add the first element.

**Use when.** Editors that can be emptied.

**Avoid.** A blank frame.

**Build.** Render ghosts and one sentence when the element list is empty.

### Animate add and remove

**Key:** `animated-change` · **Intents:** Create, Delete, Reorder, Reconfigure · **Targets:** mark, group · **Methods:** —

**What.** New elements grow in, removed ones shrink out, moved ones travel, so the reader sees what changed.

**Use when.** Any edit or re-layout.

**Avoid.** Long animations; honor reduced motion.

**Build.** Key marks by id; transition 150 to 250 ms; skip when prefers-reduced-motion.

### Preview before commit

**Key:** `preview-commit` · **Intents:** Modify, Reconfigure, Encode · **Targets:** view, parameter · **Methods:** Hover reveal, Scrub a number

**What.** Hovering an option or dragging a value previews the result; release or Enter commits; Escape reverts.

**Use when.** Changes with large visual effects.

**Avoid.** Slow renders.

**Build.** Render from a draft state; copy to the real state on commit.

### Sort from the axis

**Key:** `sort-by-axis` · **Intents:** Reconfigure · **Targets:** scale, group · **Methods:** On-mark control, Keyboard shortcut

**What.** Clicking an axis title or column header cycles the sort.

**Use when.** Bar charts, tables, heatmaps.

**Avoid.** Time axes (never sort time by value).

**Build.** Sort key in state; animate bars to new positions.
