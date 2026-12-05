# Methods: ways to perform a function



Every function gets three methods: a **direct** way on the graphic, a **fast** way for repeat use, and an accessible **fallback**. Ratings run from ○○○ (poor) to ●●● (strong).

| Method | Role | Discoverable | Fast | Accessible | Devices | Clutter |
| --- | --- | --- | --- | --- | --- | --- |
| Hover reveal | direct | ●●○ | ●●● | ●○○ | mouse | none |
| Click to select | direct | ●●● | ●●● | ●●○ | mouse, touch | none |
| On-mark control | direct | ●●● | ●●● | ●●○ | mouse, touch | transient |
| Ghost target | direct | ●●● | ●●● | ●●○ | mouse, touch | transient |
| Inline edit | direct | ●●○ | ●●● | ●●○ | mouse, touch, keyboard | none |
| Drag the mark | fast | ●●○ | ●●● | ●○○ | mouse, touch | none |
| Drag a handle | fast | ●●○ | ●●● | ●○○ | mouse, touch | transient |
| Scrub a number | fast | ●○○ | ●●● | ●●○ | mouse, keyboard | none |
| Brush or lasso | fast | ●○○ | ●●● | ●○○ | mouse, touch | none |
| Zoom and pan | fast | ●●○ | ●●● | ●○○ | mouse, touch | none |
| Selection popover | direct | ●●● | ●●○ | ●●● | mouse, touch, keyboard | transient |
| Context menu | fast | ●○○ | ●●○ | ●●○ | mouse | none |
| Keyboard shortcut | fast | ●○○ | ●●● | ●●● | keyboard | none |
| Keyboard focus on marks | fallback | ●●○ | ●●○ | ●●● | keyboard | none |
| Command bar | fast | ●●○ | ●●● | ●●● | keyboard | transient |
| Persistent control | fallback | ●●● | ●●○ | ●●● | mouse, touch, keyboard | persistent |
| List mirror | fallback | ●●○ | ●○○ | ●●● | keyboard, mouse, touch | persistent |
| Ask in words | fast | ●●○ | ●●○ | ●●● | keyboard | transient |

### Hover reveal

**Key:** `hover` · **Role:** direct · **Devices:** mouse

**How.** Pointer over a mark shows its tooltip or detail.

**Caveat.** Not available on touch or keyboard: always pair with focus or tap.

### Click to select

**Key:** `click-select` · **Role:** direct · **Devices:** mouse, touch

**How.** Click or tap a mark to select it; selection shows its actions.

**Caveat.** Give the selected state a visible ring or outline.

### On-mark control

**Key:** `on-mark-control` · **Role:** direct · **Devices:** mouse, touch

**How.** The mark itself is the control: click a link to switch it, a repeated mark to add one, a header to sort.

**Caveat.** Show a hover or focus state so the mark reads as clickable.

### Ghost target

**Key:** `ghost-target` · **Role:** direct · **Devices:** mouse, touch

**How.** Faint placeholders show where something could be added (a faint dot, a + between items, an empty slot).

**Caveat.** Keep ghosts quieter than real marks; reveal more on hover.

### Inline edit

**Key:** `inline-edit` · **Role:** direct · **Devices:** mouse, touch, keyboard

**How.** Double-click or press Enter on a label to edit it in place.

**Caveat.** Commit on Enter or blur, cancel on Escape.

### Drag the mark

**Key:** `drag-mark` · **Role:** fast · **Devices:** mouse, touch

**How.** Drag a mark to move or reorder it; show where it will land.

**Caveat.** Always pair with a keyboard way to do the same.

### Drag a handle

**Key:** `drag-handle` · **Role:** fast · **Devices:** mouse, touch

**How.** A small handle on the selected mark drags a value: a bar end, an interval edge, a radius.

**Caveat.** Show the value while dragging; snap to sensible steps.

### Scrub a number

**Key:** `scrub` · **Role:** fast · **Devices:** mouse, keyboard

**How.** Drag left or right on a number (or press arrow keys while focused) to change it.

**Caveat.** Pair with direct typing for exact values.

### Brush or lasso

**Key:** `brush` · **Role:** fast · **Devices:** mouse, touch

**How.** Drag across empty space to select a range or region.

**Caveat.** Reserve drag-on-empty-space for this or for panning, not both.

### Zoom and pan

**Key:** `zoom-pan` · **Role:** fast · **Devices:** mouse, touch

**How.** Scroll or pinch to zoom, drag to pan, double-click to zoom in.

**Caveat.** Offer a reset; do not hijack page scroll without a modifier.

### Selection popover

**Key:** `popover` · **Role:** direct · **Devices:** mouse, touch, keyboard

**How.** A small panel next to the selected mark holds its actions and fields; it closes on Escape or outside click.

**Caveat.** Place it beside the mark, never over it; one popover at a time.

### Context menu

**Key:** `context-menu` · **Role:** fast · **Devices:** mouse

**How.** Right-click or long-press a mark for its full action list.

**Caveat.** Never the only way to reach an action.

### Keyboard shortcut

**Key:** `shortcut` · **Role:** fast · **Devices:** keyboard

**How.** A single key or chord acts on the selection: for example Delete or +.

**Caveat.** List shortcuts in the help sheet and in control tooltips.

### Keyboard focus on marks

**Key:** `roving-focus` · **Role:** fallback · **Devices:** keyboard

**How.** Tab into the graphic, arrow keys move between marks in reading order, Enter selects.

**Caveat.** Visible focus ring; announce the mark's label and value.

### Command bar

**Key:** `command-bar` · **Role:** fast · **Devices:** keyboard

**How.** Press / to type an action or a name, in plain words. Autocomplete shows matches.

**Caveat.** Show what it understood before applying; accept plain names.

### Persistent control

**Key:** `control-zone` · **Role:** fallback · **Devices:** mouse, touch, keyboard

**How.** A control in one fixed place in the frame (a cartouche or a slim toolbar): detail level, date range, global toggles.

**Caveat.** Only for view-wide settings; per-mark actions belong on the mark.

### List mirror

**Key:** `list-mirror` · **Role:** fallback · **Devices:** keyboard, mouse, touch

**How.** An accessible list or table of the same elements with the same actions, collapsed by default.

**Caveat.** Keep it collapsed so it does not become a second panel.

### Ask in words

**Key:** `natural-language` · **Role:** fast · **Devices:** keyboard

**How.** A text box where a model turns a request into actions: a plain-language change.

**Caveat.** Preview the change and let the user confirm or undo.
