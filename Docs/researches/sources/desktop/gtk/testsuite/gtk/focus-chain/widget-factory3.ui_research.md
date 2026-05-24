# Research: sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory3.ui

Source group: `group-010766-cfa19b2739b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory3.ui`

### Purpose
Large `GtkBuilder` UI fixture used by GTK tests (focus-chain area) to instantiate a complex, callback-free widget hierarchy.  
The comment states it is a copy of `widget-factory.ui` with custom classes/callbacks removed so pure builder loading is possible.

### Important Symbols / Configuration
- Top-level objects:
  - `GtkApplicationWindow` `window` with `GtkHeaderBar`, `GtkStack` (`toplevel_stack`), and 3 major pages.
  - Multiple dialog/popover fixtures: `info_dialog`, `action_dialog`, `preference_dialog`, `selection_dialog`, `open_popover`, `notebook_info_popover*`, `new_style_menu`.
- Menu models:
  - `gear_menu`, `dinner_menu`, `menu_bar_model`, `new_style_menu_model`, `new_style_context_menu_model`.
  - Heavy use of `app.*` and `win.*` action names and action targets.
- Shared models/data:
  - `GtkAdjustment`s (`adjustment1/2/3`, `pg_adjustment*`) reused by scales/spin buttons.
  - `GtkListStore`/`GtkTreeStore` (`liststore1`, `iconsmodel`, `charlemodel`, `lrmodel`) and text buffers/tags (`textbuffer1/2`, `tags`).
- Focus-relevant state coverage:
  - Many widgets in normal, insensitive, inconsistent, active, grouped, linked, and nested container forms.
  - Includes notebook tabs, popovers, overlays/revealers, menu buttons, list/tree views, lock button, search bar, status bar, etc.

### Dependencies
- GTK builder XML schema and GTK4 widget classes/properties.
- Runtime action map providing all referenced `app.*` / `win.*` actions.
- Icon theme entries for numerous `*-symbolic` icon names.
- CSS style classes (`linked`, `circular`, `osd`, `view`, etc.) expected from GTK/theme styling.

### Integration Role
Acts as a stress/coverage fixture for keyboard focus traversal and widget behavior across:
- Deep nesting and mixed containers (`GtkStack`, `GtkOverlay`, `GtkNotebook`, `GtkPaned`, `GtkListBox`, `GtkTreeView`).
- Multiple interaction surfaces (menus, popovers, dialogs, toolbar-like rows, action bars).
- Realistic state matrix (enabled/disabled, grouped toggles, placeholders, selectable/non-selectable rows).

### Risks / Fragility
- Action names are declarative only; missing actions can disable/hide behavior and change effective focus paths.
- Icon name availability can affect rendering (less likely focus-critical, but changes visual/state cues).
- Fixture size and breadth increase maintenance cost; small property edits can alter focus order unexpectedly.
- Minor suspicious duplicates in XML (e.g., repeated layout/property keys in a few nodes) may rely on “last one wins” parsing semantics.

### Study Notes
- For focus-chain analysis, map traversal per major area: `page1` controls, `page2` overlay/menus/listbox, `page3` sidebars/popovers/notebooks.
- Prioritize widgets with explicit sensitivity/activatable/selectable toggles; these usually drive focus inclusion/exclusion.
- Track shared models (`liststore1`, `adjustment1`) to understand synchronized widget state across multiple controls.


