# Research: sources/desktop/gtk/testsuite/tools/enumerate/widget-factory3.ui

Source group: `group-010803-c56aa2bfa268`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/testsuite/tools/enumerate/widget-factory3.ui`

**Purpose**
- Large GTK Builder XML fixture for Widget Factory testing/demo coverage.
- Explicitly a sanitized copy of `widget-factory.ui` with custom widget classes and callbacks removed, so plain `GtkBuilder` can load it.
- Exercises broad GTK widget surface (controls, containers, views, dialogs, menus, popovers, actions, stack/notebook variants, model-driven views).

**Important symbols/configuration**
- Top-level menus/models: `gear_menu`, `dinner_menu`, `new_style_menu_model`, `new_style_context_menu_model`, `menu_bar_model`; heavily action-driven (`app.*`, `win.*`).
- Shared data models:
  - `GtkAdjustment`: `adjustment1/2/3`, `pg_adjustment`, `pg_adjustment2`.
  - `GtkListStore`: `liststore1` (people rows), `lrmodel` (Left/Middle/Right), `iconsmodel` (symbolic icon names).
  - `GtkTreeStore`: `charlemodel` (declared schema, no inline data).
  - Text infra: `GtkTextTagTable` (`bold`, `italic`, `underline`), `textbuffer1`, `textbuffer2`.
  - Completion: `name_completion` bound to `liststore1`.
- Main window graph:
  - `GtkApplicationWindow id="window"` with `GtkHeaderBar`, `GtkStackSwitcher`, and `GtkStack id="toplevel_stack"` pages `page1/page2/page3`.
  - Very broad widget permutations (enabled/disabled/inconsistent/linked/inverted/vertical/etc.) for state rendering tests.
- Secondary UI objects:
  - Dialogs: `info_dialog`, `action_dialog`, `preference_dialog`, `selection_dialog`.
  - Popovers: `open_popover`, `notebook_info_popover*`, `new_style_menu`.
  - `GtkSizeGroup` instances for alignment consistency.

**Dependencies**
- GTK4 builder object types and properties throughout (`GtkApplicationWindow`, `GtkStackPage`, `GtkPopoverMenuBar`, `GtkModelButton`, etc.).
- GAction namespace contract: referenced actions must be installed by runtime code (`app.*`/`win.*`) for full behavior.
- Theme/icon availability: many `*-symbolic` icon names and style classes (`linked`, `circular`, `osd`, `app-notification`, etc.).
- Translation pipeline: many `translatable="yes"` strings and mnemonic markers.

**Integration role**
- Serves as a canonical UI corpus for enumerate/tests tooling under `testsuite/tools/enumerate`.
- Validates GtkBuilder parsing, object construction, property handling, menu-model semantics, and widget/style combinations without requiring app-specific custom types/callback hookups.
- Likely paired with harness code that binds actions, fills runtime models (e.g., `charlemodel`, `munsell`, `selection_flowbox`), and drives interactions.

**Risks**
- High coupling to action IDs; missing action registrations can make significant portions inert.
- Fixture brittleness: property/API deprecations or GTK behavior changes can break loading/expectations.
- Large monolithic UI file increases maintenance and diff noise.
- Icon/style-class assumptions can produce visual/test variance across themes/platforms.
- Some declared models are empty by design; tests must avoid assuming inline data presence.

**Study notes**
- Treat this as a “coverage matrix” fixture, not product UI architecture.
- Map IDs to harness code first (`window`, `toplevel_stack`, dialogs/popovers, key models) to understand dynamic behavior.
- For action-flow analysis, index all unique `app.*` and `win.*` names and trace registrations in the corresponding test executable.

