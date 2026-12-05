# UI contract: map every function to working UI

The usual way a control ends up dead is that the button and the code were written separately. This contract makes that hard: a control can only name an action, and an action is code. `assets/starter.html` is a working page that follows all of it, and `scripts/verify_ui.py` proves it in a browser.

## 1. One action table

Every function in the interaction plan becomes one entry:

```js
const ACTIONS = {
  remove: {
    label: "Remove the selected item",     // shown in the ? sheet
    keys: ["Delete"],                      // every shortcut, tested one by one
    setup: [["select", 1]],                // actions to run before testing the key
    when: () => state.sel != null,         // when it applies; no-ops otherwise
    run(arg) { edit(() => { /* ... */ }); }
  }
};
function act(name, arg) { const a = ACTIONS[name]; if (!a) throw new Error("Unknown action " + name); if (a.when && !a.when()) return; a.run(arg); }
```

Set `alsoOnControl: true` only on a page not built with `data-action`, for a key whose action also has a control. Use `effect: "external"` only when an action changes nothing the page can observe in `state()`, such as copying or opening a dialog.

## 2. Controls only name actions

- Buttons and marks: `data-action="remove"`, with `data-arg="3"` for a value.
- Fields: `data-change="rename"`; the action receives the value.
- No `onclick` and no per-element listeners. One `click`, one `change` and one `keydown` dispatcher call `act()`.
- Set `aria-pressed="true"` on the active option or selected mark, so re-selecting it is not reported as dead.
- Disable a control when its action cannot run, and keep it reachable: Undo starts disabled and must become enabled after an edit.

## 3. Publish the contract

```js
window.__viz = {
  actions: ACTIONS, act,
  state: () => state,            // every meaningful value, JSON-serializable
  stress: [                      // the fullest states: each is measured for clutter and screenshotted
    { name: "everything completed", setup: [["complete", "a"], ["complete", "b"]] },
    { name: "most connected selected", setup: [["select", "hub"]] }
  ],
  reveal: [                      // the field map: every field in the data, and how it opens from the stem
    { field: "name",  at: "rest",   expect: "Item 1" },
    { field: "notes", at: "select", setup: [["select", 1]], expect: "first note text" },
    { field: "parts", at: "expand", setup: [["expand", 1]], expect: "Part A" }
  ],
  // linked: "reason",          // only when the user asked for a dashboard; otherwise more than one chart fails
  gestures: [                    // drag, double-click, wheel, hover: anything a click cannot test
    { name: "drag to reorder", setup: [], steps: [{ type: "drag", from: '[data-arg="1"].mark', to: '[data-arg="3"].mark' }] },
    { name: "double-click to edit", setup: [], steps: [{ type: "dblclick", target: ".label" }] }
  ]
};
```

Gesture steps: `dblclick` and `hover` and `contextmenu` and `wheel` take `target`; `drag` takes `from` and either `to` or `dx`/`dy`. Add a `setup` when the gesture needs a prior selection. Keep state in that one object so every view and `state()` read the same truth, and render from it.

## 4. Generate the ? sheet from the table

Build the help sheet from `ACTIONS`, so it cannot list a shortcut that does not exist.

## 5. What the checker reports

| Result | Meaning | Usual fix |
| --- | --- | --- |
| DEAD | Clicking changed nothing | Wire it to an action, or remove it |
| BLOCKED | Something covers all of it, or it is off-screen | Move the covering element; draw hit targets on top |
| ERROR | A JavaScript error fired | Fix the code |
| NEVER ENABLED | Stayed disabled on every path tested | Fix the `when` logic or the path that enables it |
| GONE / UNREACHABLE | It vanished, or the path to it would not repeat | Give it a stable `data-` or `id`; do not rebuild it on hover |
| NO WAY TO RUN | An action has no control and no key | Add a control, or delete the action |
| DEAD KEY / DEAD GESTURE | The input did nothing | Fix the dispatcher, or the `setup` |
| OVERFLOW | The page is wider than the window | Contain the wide part in its own scroller |
| CLUTTER | Lines through marks, too many crossings, more lines than marks, or labels colliding, in the state named | Show less in that state, reroute, or change the form. See `clutter.md` |
| DASHBOARD | More than one chart is on screen | Fold the extra chart into the main one, or make it a mode that replaces the view. Wrap small multiples in `data-facets` |
| HIDDEN DATA | A field's `expect` text did not appear after its setup | Wire the interaction that reveals it, or fix the field map |
| NOT PROGRESSIVE (warn) | A field marked for an interaction already shows at rest | Move it out of the stem, or mark it `at: "rest"` |
| NO FIELD MAP (warn) | No `reveal` declared, so reachability of data was not checked | Declare `reveal` |
| NO STRESS STATES (warn) | Only the resting view was measured | Declare `stress` |
| NO EFFECT (warn) | A field changed nothing else on the page | Fine for fields read later by a button; otherwise wire it |
| hit area (warn) | Under 24 px | Enlarge the target |

## 6. What it cannot prove

It proves that a control does something, not that it does the right thing. Read `state()` after important actions, and check correctness by hand: the right item was removed, and the number is right. Its clutter measures catch tangles and collisions, not taste, so open the screenshots from `--shots` before delivering. Network and Claude-dependent features need a stub or a real run. Repeated marks are sampled unless you pass `--all`.
