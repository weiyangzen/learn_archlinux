# Research: sources/desktop/gtk/demos/icon-editor/transform-symbolic.svg

Source group: `group-010396-417916485341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/demos/icon-editor/state-editor.c`
- **Purpose:** Implements `StateEditor` (`GtkWindow`) for editing per-shape SVG state bitmasks, state names, and initial state in the icon editor demo.
- **Important symbols/configuration:** `StateEditor` struct (`grid`, `initial_state`, `paintable`, `max_state`, `updating`), property `PROP_PAINTABLE`; key flows are `paths_changed()` -> `repopulate()` -> `create_paths()`, and UI callbacks `add_state`, `drop_state`, `update_one`, `update_all`, `initial_state_changed`.
- **State model:** Uses `uint64_t` bitmask per path (`G_MAXUINT64` treated as “All”), clamps editable state indices to `0..63`, derives max used state recursively via `find_max_state()`.
- **Dependencies:** `PathPaintable` APIs (`path_paintable_get_svg`, `*_set_path_states_by_id`, `path_paintable_changed`), GTK template/grid APIs, internal SVG element APIs (`gtksvgelementprivate.h`).
- **Integration role:** Bridge between UI grid controls and underlying SVG path-state metadata; reacts to `"paths-changed"` on `PathPaintable` and pushes edits back into paintable/SVG.
- **Risks:** `update_state_names()` writes `names[i + 1] = NULL`; with `max_state == 63`, this can index past `names[65]`. `update_one()` loops `for (i = 0; i < self->max_state; i++)`, which skips the highest visible state column (`<=` likely intended). Heavy full-grid rebuild (`repopulate`) on many actions may be costly for large SVGs.
- **Study notes:** Negative grid columns (`-3/-2/-1`) are intentionally used for icon/id/all columns before state columns. `updating` guard prevents feedback loops during programmatic UI changes.

## `sources/desktop/gtk/demos/icon-editor/state-editor.h`
- **Purpose:** Public type/API for `StateEditor`.
- **Important symbols/configuration:** `STATE_EDITOR_TYPE`, `G_DECLARE_FINAL_TYPE(..., GtkWindow)`, constructor `state_editor_new()`, paintable getter/setter.
- **Dependencies:** GTK and local `path-paintable.h`.
- **Integration role:** Exposes minimal surface for other editor components to attach a `PathPaintable`.
- **Risks:** No explicit ownership docs in header; callers must infer normal GObject ref semantics from implementation.
- **Study notes:** API is intentionally narrow; all behavior is driven by setting `"paintable"`.

## `sources/desktop/gtk/demos/icon-editor/state-editor.ui`
- **Purpose:** GtkBuilder template for the `StateEditor` modal window.
- **Important symbols/configuration:** Non-resizable modal window titled “States”; main `GtkGrid` (`id="grid"`), buttons wired to `add_state`/`drop_state`, `GtkSpinButton` (`initial_state`) range `0..63` with `value-changed` -> `initial_state_changed`.
- **Dependencies:** Callback names and template child IDs must match bindings in `state-editor.c`.
- **Integration role:** Defines static shell; dynamic path/state rows are populated in code.
- **Risks:** Both scrollbars set to `never`; larger content may clip instead of scroll.
- **Study notes:** Initial-state adjustment upper bound aligns with 64-bit mask limit.

## `sources/desktop/gtk/demos/icon-editor/transform-editor.c`
- **Purpose:** Implements `TransformEditor` (`GtkWidget`) to edit a single SVG primitive transform via dropdown + numeric controls.
- **Important symbols/configuration:** Property `PROP_TRANSFORM` (`SvgValue` boxed); callbacks `transform_type_changed()` (UI mode/reset) and `transform_changed()` (rebuild transform value); `transform_get_icon()` maps dropdown positions to resource SVG icons.
- **Transform coverage:** Handles `none`, `translate`, `scale`, `rotate`, `skewX`, `skewY`, `matrix`; unsupported 3D/other transform enum values assert.
- **Dependencies:** GTK widget/template APIs; private GTK SVG internals (`gtksvgvalueprivate.h`, `gtksvgtransformprivate.h`), `SvgValue`, `TransformType`, `svg_transform_*` constructors/parsers.
- **Integration role:** UI adapter from user input to canonical `SvgValue`; setter syncs widget state from external transform values and emits property notify.
- **Risks:** `svg_transform_get_primitive(value, 0, ...)` only reflects first primitive if transform lists are compound. Implementation relies on internal widget hierarchy/type name (`"GtkBuiltinIcon"`) to hide builtin visuals, which is brittle across GTK internals. Minor UX typo: rotate branch sets Y tooltip text to `"Center X"`.
- **Study notes:** `unbutton_spin()` removes visible spin steppers for compact layout while keeping numeric input behavior.

## `sources/desktop/gtk/demos/icon-editor/transform-editor.h`
- **Purpose:** Public type/API for `TransformEditor`.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE(..., GtkWidget)`, `transform_editor_new()`, getter/setter for `SvgValue *` transform.
- **Dependencies:** GTK plus private SVG header `gtk/svg/gtksvgprivate.h` for `SvgValue`.
- **Integration role:** Allows parent editors to treat transform editing as a reusable widget with property-like API.
- **Risks:** Header exposes dependency on private GTK SVG types, limiting portability/stability outside this demo/internal tree.
- **Study notes:** API suggests ownership managed via internal ref/unref; callers pass borrowed/owned `SvgValue` safely through setter.

## `sources/desktop/gtk/demos/icon-editor/transform-editor.ui`
- **Purpose:** GtkBuilder template for transform editing controls.
- **Important symbols/configuration:** `GtkDropDown` with 7 transform modes; `notify::selected` -> `transform_type_changed`; spin buttons’ `notify::value` -> `transform_changed`; dropdown factories use closure `transform_get_icon` to render symbolic icons in list and selected view.
- **Dependencies:** Callback/function names must match `transform-editor.c`; icon resources must exist at `/org/gtk/Shaper/*-symbolic.svg`.
- **Integration role:** Declarative UI layout enabling code-side mode switching (show/hide angle/center/matrix groups).
- **Risks:** Very wide numeric bounds (`-300000` to `3000000`) may allow unrealistic values unless constrained elsewhere.
- **Study notes:** Two factory definitions differentiate popup row (icon+label) from selected button content (icon with tooltip).

## `sources/desktop/gtk/demos/icon-editor/transform-symbolic.svg`
- **Purpose:** Symbolic icon asset representing general transform/matrix-like operation in transform dropdown.
- **Important symbols/configuration:** Monochrome path (`fill="#222222"`) sized for small UI (`16x16` viewbox).
- **Dependencies:** Loaded by `transform_get_icon()` through resource path `/org/gtk/Shaper/transform-symbolic.svg`.
- **Integration role:** Visual affordance in transform mode selector.
- **Risks:** Hardcoded dark fill may rely on preprocessing/theming behavior; if not recolored by style pipeline, contrast/theme mismatch is possible.
- **Study notes:** Dense single-path geometry, consistent with symbolic icon conventions.

## `sources/desktop/gtk/demos/icon-editor/translate-symbolic.svg`
- **Purpose:** Symbolic icon asset for translate transform mode.
- **Important symbols/configuration:** Single path arrow-cross motif, near-16px canvas (`16 x 15.980469`), dark fill `#222222`.
- **Dependencies:** Used by `transform_get_icon()` via `/org/gtk/Shaper/translate-symbolic.svg`.
- **Integration role:** Dropdown icon for `TRANSFORM_TRANSLATE`.
- **Risks:** Same theming caveat as other symbolic assets if fill is not dynamically recolored.
- **Study notes:** Geometry clearly encodes bidirectional movement, matching transform semantics.

