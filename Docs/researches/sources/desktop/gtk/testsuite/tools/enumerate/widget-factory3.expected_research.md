# Research: sources/desktop/gtk/testsuite/tools/enumerate/widget-factory3.expected

Source group: `group-010802-19a82a2de62b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/tools/enumerate/widget-factory2.ui`

**Purpose**
- Large GtkBuilder XML fixture used by GTK tests to instantiate a complex, callback-free demo UI surface.
- Explicitly documented as a copy of widget-factory UI with custom classes/callbacks removed so generic `GtkBuilder` loading works.

**Important Symbols / Configuration**
- Top-level menus/models: `gear_menu`, `dinner_menu`, `menu_bar_model`, `new_style_menu_model`, `new_style_context_menu_model`.
- Main window/root: `window` (`GtkApplicationWindow`) with `toplevel_stack` pages (`page1`, `page2`, `page3`).
- Shared models/state objects: `GtkAdjustment` (`adjustment1/2/3`, `pg_adjustment*`), `GtkListStore` (`liststore1`, `lrmodel`, `iconsmodel`), `GtkTreeStore` (`charlemodel`), text buffers/tags (`textbuffer1/2`, `tags`), completion (`name_completion`).
- Secondary UI shells: dialogs (`info_dialog`, `action_dialog`, `preference_dialog`, `selection_dialog`), popovers (`open_popover`, `notebook_info_popover*`, `new_style_menu`), size groups (`main-indicators`, `basement-indicators` + unnamed groups).
- Heavy use of action wiring (`app.*`, `win.*`) and translatable labels.

**Dependencies**
- GTK object types and GtkBuilder XML schema.
- Runtime action groups must provide referenced action names/targets for full behavior.
- Icon theme names (many `*-symbolic` icons) must resolve for visual coverage.
- Translation infrastructure (`translatable="yes"` strings) for i18n paths.

**Integration Role**
- Serves as high-coverage enumeration/instantiation fixture across menus, models, containers, controls, dialogs, popovers, selection widgets, and styling classes.
- Likely exercised by tools that walk built object graphs and verify object discovery/type mapping.

**Risks**
- Brittle to GTK API/object naming changes due to breadth and static IDs.
- Action-name drift can leave menu items non-functional while still parsing.
- Duplicate/odd layout properties (example: repeated `column`, repeated margins) may mask subtle builder warnings.
- Huge fixture size increases maintenance cost and review difficulty.

**Study Notes**
- Read as a catalog of GTK idioms: stack pages, model-view bindings, menu models, linked/circular style classes, popover/menu nesting.
- For debugging enumerate failures: start from root IDs (`window`, stacks/menus/models), then verify missing objects by ID/type class pairs.

---

## `sources/desktop/gtk/testsuite/tools/enumerate/widget-factory3.expected`

**Purpose**
- Golden expected output listing discovered objects as `id (GType)` for an enumeration test run.

**Important Symbols / Configuration**
- Format is plain ordered list under `Objects:`.
- Captures wide type coverage: `GtkApplicationWindow`, `GtkDialog` variants, `GtkPopover`, `GtkStack`, `GtkListStore`, `GtkTreeViewColumn`, renderers, `GMenu`, `GtkSizeGroup`, etc.
- Includes IDs from the UI fixture (`window`, `toplevel_stack`, `gear_menu`, `main-indicators`, `actionbar1`, etc.), validating both widgets and non-widget buildable objects.

**Dependencies**
- Coupled to GtkBuilder parse result and enumerator traversal/order behavior.
- Depends on stable object IDs and expected concrete classes in fixture XML.
- Depends on test harness diffing exact textual output.

**Integration Role**
- Regression oracle for “enumerate objects from builder-loaded UI” behavior.
- Detects additions/removals/type changes/order changes in builder graph or enumeration logic.

**Risks**
- Very sensitive to harmless ordering changes; can create noisy test churn.
- Filename pairing (`widget-factory3.expected` vs provided `widget-factory2.ui`) suggests possible multi-fixture/version coupling; easy to mismatch during updates.
- Manual maintenance risk when fixture evolves (IDs/classes must stay synchronized).

**Study Notes**
- When test breaks, classify diff quickly: missing ID, unexpected new ID, or type mismatch.
- Prioritize semantic mismatches (wrong type/missing critical object) over pure ordering drift if harness allows normalization.
- Keep this file updated atomically with fixture or traversal logic changes to avoid false regressions.

