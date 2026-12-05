# Vocabulary



Classify every function with these facets before choosing methods.

## Intents

| Intent | The user is asking | Examples |
| --- | --- | --- |
| `inspect` Inspect | What exactly is this? | Read a value, a date, a full label |
| `select` Select | Mark this as the thing I am working on | Pick a mark |
| `navigate` Navigate | Show me a different part | Zoom, pan, scroll a timeline |
| `filter` Filter | Show only what matters | Hide series, limit dates, search |
| `reconfigure` Reconfigure | Arrange it differently | Sort, change layout, swap axes |
| `encode` Encode | Show it another way | Switch absolute and percent, change color-by |
| `elaborate` Elaborate or abstract | Show more or less detail | Expand a group, change detail level |
| `connect` Connect | What is related to this? | Highlight a node's links, a series across views |
| `create` Create | Add a new element | Add an element |
| `delete` Delete | Remove an element | Remove an element |
| `modify` Modify | Change a value or attribute | Edit a number, switch a mode, rename |
| `reorder` Reorder | Change the sequence | Move an element earlier or later |
| `annotate` Annotate | Add my words to it | Notes, callouts, comments |
| `history` Undo or redo | Take that back | Undo a delete, redo a change |
| `learn` Learn | How do I use this? | Shortcuts, hints, empty-state guidance |

## Targets

| Target | Examples |
| --- | --- |
| `mark` A mark | A bar, point, node or cell |
| `relation` A relation | A link or edge |
| `group` A group or series | A line, a category, a cluster |
| `scale` An axis or scale | A time range, a value axis |
| `view` The whole view | Detail level, layout, theme |
| `parameter` A parameter | A single number or date that drives the view |

## Values

| Value | Examples |
| --- | --- |
| `none` No value | Select, delete, undo |
| `toggle` Two states | On or off |
| `few` A few choices (3 to 5) | Detail level, chart mode |
| `many` Many choices | One item from a long list |
| `count` A small count | A small whole number |
| `continuous` A continuous number | A threshold, a weight, a percentage |
| `date` A date or time | A date |
| `text` Free text | A note, a title, a label |
| `position` A position or order | Where in the sequence, where on the canvas |

## Frequency

`high`, `medium`, `low`

## Risk

`safe`, `reversible`, `destructive`. `reversible` and `destructive` changes get undo, not a confirmation dialog, unless they leave the page (send, pay, delete for everyone).
