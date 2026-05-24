# Research: sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory3.tab-backward

Source group: `group-010765-dab913737d27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory2.ui`

**Purpose**
- Large GtkBuilder fixture for focus-chain/testing scenarios, derived from `widget-factory.ui` with custom widget classes/callbacks removed so it is loadable in generic tests.
- Exercises a very broad GTK surface: menus, dialogs, popovers, stacks, notebooks, list/tree views, text views, entries, scales, buttons, model buttons, icon/list stores, etc.

**Important symbols/configuration**
- Top-level window: `GtkApplicationWindow` id `window`, with `GtkStack` (`toplevel_stack`) containing pages `page1`/`page2`/`page3`.
- Action-driven menu models: `gear_menu`, `dinner_menu`, `new_style_menu_model`, `new_style_context_menu_model`, `menu_bar_model` using many `app.*` and `win.*` actions.
- Shared data/config objects: multiple `GtkAdjustment`s, `GtkListStore` (`liststore1`, `iconsmodel`, `lrmodel`), `GtkTreeStore` (`charlemodel`), `GtkTextBuffer`s, `GtkEntryCompletion` (`name_completion`), `GtkSizeGroup`s.
- Auxiliary UI objects used by interaction tests: dialogs (`info_dialog`, `action_dialog`, `preference_dialog`, `selection_dialog`) and popovers (`open_popover`, `notebook_info_popover*`, `new_style_menu`).

**Dependencies**
- GTK4 builder XML object/property schema and widget type names.
- Test harness must register/provide referenced `GAction`s (`app.*`, `win.*`) for full behavior.
- Icon names depend on themed icon availability; text marked `translatable="yes"` depends on i18n pipeline if validated.

**Integration role**
- Canonical “kitchen sink” UI fixture used to validate keyboard focus traversal and interaction consistency across many widget classes/states (enabled/disabled, grouped, linked, nested, overlayed).

**Risks**
- Highly brittle fixture: small structural/property edits can shift focus order and break golden `.tab` expectations.
- Many action names are declarative only; missing bindings can make parts inert in tests.
- Large monolithic XML is hard to review; duplicated/typo-prone layout properties can hide regressions.

**Study notes**
- When debugging focus failures, map failing focus step to `id` in this file first, then inspect parent containers (`GtkBox`, `GtkGrid`, `GtkNotebook`, `GtkStack`) since container semantics drive traversal.
- Keep this fixture synchronized with corresponding `.tab`/`.tab-backward` golden files.

---

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory3.tab`

**Purpose**
- Golden expected forward Tab traversal sequence for a `widget-factory3` focus-chain test case.

**Important symbols/configuration**
- One focus target per line; mostly widget class names (`GtkTreeView`, `GtkNotebook`, `GtkToggleButton`, etc.).
- Composite lines like `GtkSpinButton GtkText` / `GtkEntry GtkText` indicate focus landing on an internal editable/text child.
- Trailing `WRAP` marks expected wrap-around to the beginning of the chain.
- Tokens `h`, `sv`, `a` are shorthand labels used by the test data format (need harness mapping to concrete widgets).

**Dependencies**
- Consumed by focus-chain test parser/runner in this directory.
- Depends on exact UI structure and focusability state in the paired `widget-factory3` fixture.

**Integration role**
- Regression oracle for forward keyboard navigation behavior.

**Risks**
- Fragile under legitimate GTK behavior/container changes.
- Opaque shorthand tokens (`h/sv/a`) reduce readability without harness context.

**Study notes**
- If this file changes, update backward file in lockstep and confirm `WRAP` still occurs at the same logical boundary.
- Decode shorthand tokens from test code before refactoring these expectations.

---

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory3.tab-backward`

**Purpose**
- Golden expected reverse traversal sequence (typically Shift+Tab) for the same `widget-factory3` focus-chain case.

**Important symbols/configuration**
- Reverse-ordered focus targets relative to forward sequence.
- Includes same mixed target notation (`GtkEntry GtkText`) and shorthand entries (`a`, `sv`, `h`).
- Ends with `WRAP`, asserting reverse traversal also wraps.

**Dependencies**
- Same parser/runner and same underlying UI fixture/state assumptions as forward `.tab`.

**Integration role**
- Complements forward chain to guarantee bidirectional keyboard navigation consistency.

**Risks**
- Forward/backward files can drift out of symmetry after UI edits.
- Any change in default focus widget or container internals can invalidate many lines at once.

**Study notes**
- Validate this file together with `widget-factory3.tab`; failures in only one direction often indicate container-specific reverse traversal logic changes rather than simple ordering drift.

