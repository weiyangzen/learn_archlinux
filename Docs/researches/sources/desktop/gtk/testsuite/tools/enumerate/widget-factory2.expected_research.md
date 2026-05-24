# Research: sources/desktop/gtk/testsuite/tools/enumerate/widget-factory2.expected

Source group: `group-010801-0371e2e161eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/tools/enumerate/widget-factory.expected`

- **Purpose:** Golden output for object-enumeration tests; records the exact `GtkBuilder` object IDs and resolved GType names for `widget-factory.ui`.
- **Important symbols/config:** The file is a flat, ordered list of `id (Type)` pairs (widgets, models, menus, adjustments, popovers, dialogs, size groups, renderers).
- **Dependencies:** Depends on GTK builder parsing semantics and the enumerate tool’s traversal/order logic.
- **Integration role:** Used as a baseline in `testsuite/tools/enumerate` to detect regressions in object discovery, typing, or output ordering.
- **Risks:** Highly brittle to benign UI refactors (renames, added/removed widgets, reorder of object creation), GTK internal behavior changes, or builder parsing differences.
- **Study notes:** Coverage is broad (core widgets, models, internal helper objects). Treat ordering as part of the contract, not just membership.

---

### `sources/desktop/gtk/testsuite/tools/enumerate/widget-factory.ui`

- **Purpose:** Large GtkBuilder fixture (“custom classes/callbacks removed”) designed to exercise many GTK widgets and menu systems without app-specific code.
- **Important symbols/config:**  
  - Menus/models: `gear_menu`, `dinner_menu`, `menu_bar_model`, `new_style_menu_model`, `new_style_context_menu_model` using many `app.*`/`win.*` actions.  
  - Data models: `liststore1`, `iconsmodel`, `lrmodel`, `charlemodel`, `name_completion`.  
  - Numeric state: `adjustment1/2/3`, `pg_adjustment/pg_adjustment2`.  
  - Major containers: top `window` with `toplevel_stack` pages (`page1`, `page2`, `page3`), plus multiple dialogs/popovers/overlays.
- **Dependencies:** GTK4 object types, icon theme names, action group names (`app.*`, `win.*`), translation pipeline (`translatable="yes"`), and standard GtkBuilder XML schema.
- **Integration role:** Primary input fixture for enumeration tests; also implicitly checks builder support for complex composition (menus, stacks, notebooks, tree/list/icon views, dialogs, popovers, size groups).
- **Risks:**  
  - Action names are declarative only here; missing runtime actions are fine for loading but can affect behavioral tests elsewhere.  
  - Fixture staleness risk is explicitly noted by header comment (copied/stripped variant).  
  - Very large surface area increases maintenance burden and makes expected-output updates noisy.  
  - Minor duplicate properties exist in places (example: repeated `margin-start`, repeated `column` entry), which may hide accidental edits.
- **Study notes:** Best read by subsystem: menus/actions, shared models, page-level layout, then dialogs/popovers. Maintain an ID map when correlating with `.expected`.

---

### `sources/desktop/gtk/testsuite/tools/enumerate/widget-factory2.expected`

- **Purpose:** Second golden enumeration snapshot for a companion widget-factory input; validates another run/path with the same expected object graph.
- **Important symbols/config:** Same ordered `id (Type)` structure and content as `widget-factory.expected`.
- **Dependencies:** Same as the first expected file: GTK builder behavior plus enumerate tool output format/order.
- **Integration role:** Cross-checks determinism/equivalence between two fixture variants in the enumerate test suite.
- **Risks:** Dual goldens can drift if only one is updated; since they are effectively identical, divergence usually signals update process issues rather than intended behavior.
- **Study notes:** Keep both expected files synchronized; if enumeration legitimately changes, update both and verify no accidental one-off differences.

