# Research: sources/desktop/gtk/demos/icon-editor/settings-symbolic.svg

Source group: `group-010395-19f10d7e951f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/icon-editor/paintable-editor.h`
- **Purpose:** Public API for `PaintableEditor`, a `GtkWidget` wrapper around editing a `PathPaintable`.
- **Important symbols/config:** `PAINTABLE_EDITOR_TYPE`, `paintable_editor_new()`, `set/get_paintable()`, `add_path()`.
- **Dependencies:** GTK (`gtk/gtk.h`), local model type `PathPaintable`.
- **Integration role:** Entry point other widgets/windows use to host the icon-level editor UI.
- **Risks:** Header-only view; behavior/contracts (ownership, nullability, property semantics) are defined elsewhere.
- **Study notes:** Confirm property/signal surface in the `.c` file when tracing dataflow from UI actions.

### `sources/desktop/gtk/demos/icon-editor/paintable-editor.ui`
- **Purpose:** Full template UI for `PaintableEditor`; combines metadata form, rendering preview, path list/actions, and raw XML editor.
- **Important symbols/config:** `GtkStack` pages (`controls`/`xml`), metadata entries (`author`, `license`, etc.), size/viewBox controls, `compat_check` bound to `compat-classes`, rendering preview images, `xml_buffer` tags (`unimplemented`, `ignored`, `error`), `xml_toggle`.
- **Dependencies:** Template callbacks (`author_changed`, `size_changed`, `xml_changed`, `query_tooltip_cb`, `xml_toggled`) and window actions (`win.add-path`, `win.edit-states`).
- **Integration role:** Defines most end-user interaction surface; C class binds and implements all handlers.
- **Risks:** Heavy visibility logic via bindings/expanders can desync if callbacks fail to keep model state coherent.
- **Study notes:** Map each `id` and signal to implementation to understand full editor behavior.

### `sources/desktop/gtk/demos/icon-editor/path-editor.c`
- **Purpose:** Implements `PathEditor`, editing either inline `GskPath` commands or clip-path IDs, with optional external SVG editing flow.
- **Important symbols/config:** GObject properties `path`, `width`, `height`, `id`; template children `path_cmds_*`, `external_edit_button`, `id_dropdown`; action `"set_id"`; helpers `path_to_svg_path()`, `edit_path_externally()`.
- **Dependencies:** GTK/GDK/GIO, GSK path APIs, internal SVG element APIs, `PathPaintable`.
- **Integration role:** Embedded by `ShapeEditor` for path geometry and clip-path references.
- **Risks:** `show_error()` uses literal `"title"` instead of `title` argument; file monitor lifetime/disconnect is not obvious; `path_editor_set_path()` assumes non-null `path`.
- **Study notes:** Follow transitions between label/entry stack states and how invalid input sets CSS/accessibility invalid state.

### `sources/desktop/gtk/demos/icon-editor/path-editor.h`
- **Purpose:** Public interface for `PathEditor`.
- **Important symbols/config:** Constructor with initial geometry bounds, paintable attachment, path/id getters/setters.
- **Dependencies:** GTK and `PathPaintable`.
- **Integration role:** Reused control for path and clip-path editing inside higher-level editors.
- **Risks:** API allows both `path` and `id`; caller must honor `paintable` requirement for ID mode.
- **Study notes:** Confirm ownership/ref semantics for `GskPath*` through setter/getter usage in callers.

### `sources/desktop/gtk/demos/icon-editor/path-editor.ui`
- **Purpose:** Template for compact path editor with display mode and edit mode.
- **Important symbols/config:** `GtkStack` (`label`/`entry`), clickable `path_cmds_label`, external edit button, `GtkEntry` with key/activate handlers, optional `id_dropdown`.
- **Dependencies:** Callbacks in `path-editor.c`: `path_cmds_clicked`, `path_cmds_activated`, `path_cmds_key`, `edit_path`.
- **Integration role:** Declarative UI backing `PathEditor` behavior.
- **Risks:** Placeholder menu items in `id_dropdown` rely on runtime replacement.
- **Study notes:** Good reference for the widget’s interaction model (click-to-edit, Escape-to-cancel, activate-to-commit).

### `sources/desktop/gtk/demos/icon-editor/path-paintable.c`
- **Purpose:** Core model/render bridge: wraps `GtkSvg` as `GdkPaintable` + `GtkSymbolicPaintable`, plus editing-oriented SVG/path utilities.
- **Important symbols/config:** Properties `state`, `weight`, `playing`, construct-only `resource`; signals `changed`, `paths-changed`; lazy `render_paintable`; compatibility analysis (`GTK_4_0/4_20/4_22`); shape/path lookup and mutation helpers.
- **Dependencies:** GTK internals (`gtksvg*private.h`, `SvgElement`, `SvgValue` families), GSK/GDK, GIO for temp file/icon paintable generation.
- **Integration role:** Shared data model used by editor widgets; authoritative source for serialization/rendering/state changes.
- **Risks:** Uses GTK private/internal APIs (fragile across GTK internals changes); several `g_error()` hard-fail paths for malformed resources; temp-file icon workflow depends on cleanup hooks.
- **Study notes:** Treat this file as the central mutation/event contract (`changed` vs `paths-changed`) when debugging update propagation.

### `sources/desktop/gtk/demos/icon-editor/path-paintable.h`
- **Purpose:** API surface for `PathPaintable` model utilities and paintable behavior.
- **Important symbols/config:** type declaration, constructors/from-bytes/resource, state/weight/playing/frame clock controls, shape/path lookup, compatibility check, change-signal triggers, ID generation.
- **Dependencies:** GTK private SVG headers and internal `SvgElement`/`SvgValue` types.
- **Integration role:** Primary include for editor components that mutate/query SVG structures.
- **Risks:** Exposes internal SVG types widely, increasing coupling across the demo.
- **Study notes:** Distinguish “rendering state” methods (`set_state`, `set_weight`) from structural change methods (`*_changed`, shape/path APIs).

### `sources/desktop/gtk/demos/icon-editor/plus-symbolic.svg`
- **Purpose:** Icon asset (plus) used in UI actions (e.g., duplicate/add controls).
- **Important symbols/config:** Single `<path>`, `16x16`, `fill="#222222"`.
- **Dependencies:** Loaded via `GtkIconPaintable` resource paths in UI templates.
- **Integration role:** Visual affordance for shape operations.
- **Risks:** Hardcoded fill may not automatically adapt to theme unless treated as symbolic by loader/context.
- **Study notes:** Keep asset style consistent with other symbolic icons.

### `sources/desktop/gtk/demos/icon-editor/rotate-symbolic.svg`
- **Purpose:** Rotate tool icon asset.
- **Important symbols/config:** Complex single-path `16x16` symbolic-style drawing.
- **Dependencies:** Consumed by UI resource references.
- **Integration role:** Tooling affordance in transform-related UI.
- **Risks:** Dense path data is hard to hand-edit; accidental corruption easy.
- **Study notes:** Prefer editing in vector tools, not manual path edits.

### `sources/desktop/gtk/demos/icon-editor/scale-symbolic.svg`
- **Purpose:** Scale tool icon asset.
- **Important symbols/config:** Single-path `16x16`, dark fill.
- **Dependencies:** Resource usage from UI templates.
- **Integration role:** Represents scale transform action visually.
- **Risks:** Same theme/adaptivity caveat as other hard-filled symbolic assets.
- **Study notes:** Verify visual consistency at small pixel sizes.

### `sources/desktop/gtk/demos/icon-editor/settings-symbolic.svg`
- **Purpose:** Settings/gear icon asset for editor controls.
- **Important symbols/config:** Single long path; `16x16`, fill `#222222`.
- **Dependencies:** Referenced as resource in UI.
- **Integration role:** Entry point affordance for configuration actions.
- **Risks:** Very long compact path string reduces maintainability.
- **Study notes:** Keep source SVG from design tool for future edits.

### `sources/desktop/gtk/demos/icon-editor/shape-editor.c`
- **Purpose:** Main per-shape inspector/editor: geometry, styling, animation/transition, attachment, masking, transform/filter, classes/style, and child-shape recursion.
- **Important symbols/config:** Large `ShapeEditor` state struct; properties `path-image`, `update-counter`, `paintable`; extensive callbacks (`shape_changed`, `stroke_changed`, `fill_changed`, `transform_changed`, etc.); dynamic model repopulation for attach/mask targets.
- **Dependencies:** `PathPaintable`, `PathEditor`, `NumberEditor`, `ColorEditor`, `AlphaEditor`, `MiniGraph`, `TransformEditor`, many GTK internal SVG APIs.
- **Integration role:** Primary editing engine bound to `shape-editor.ui`; drives most structural/style mutations and emits paintable updates.
- **Risks:** High complexity and many bidirectional UI bindings; likely defects visible in code (e.g., `mask_type_changed` writing `SVG_PROPERTY_STROKE_LINECAP`, `rect_ry` auto branch sets `rect_rx`, `origin` field typed `GtkDropDown*` but used as range/scale).
- **Study notes:** Use `self->updating` guard and `update-counter` patterns as key to avoiding feedback loops while tracing behavior.

### `sources/desktop/gtk/demos/icon-editor/shape-editor.h`
- **Purpose:** Public declaration for `ShapeEditor`.
- **Important symbols/config:** `SHAPE_EDITOR_TYPE`, `shape_editor_new(PathPaintable*, SvgElement*)`.
- **Dependencies:** GTK plus `PathPaintable` and internal `SvgElement`.
- **Integration role:** Factory used when building editors for each SVG element (including nested children).
- **Risks:** Minimal API means most behavior is implicit in template callbacks and internals.
- **Study notes:** Read with `.ui` and `.c` together; header alone is intentionally thin.

### `sources/desktop/gtk/demos/icon-editor/shape-editor.ui`
- **Purpose:** Large declarative form for shape editing, with conditional visibility based on shape type/expander state.
- **Important symbols/config:** Core expander with preview and ID label; shape type dropdown; geometry sections per type; path/clip editors; transition/animation controls; fill/stroke/opacity/paint order; transform/filter/mask/class/style; many closure bindings (`bb_and_*` helpers) using `update-counter`.
- **Dependencies:** Almost every callback/helper in `shape-editor.c`; custom widgets (`PathEditor`, `NumberEditor`, `ColorEditor`, `AlphaEditor`, `MiniGraph`).
- **Integration role:** Defines UX and conditional logic surface; C code mostly mutates model + synchronization state.
- **Risks:** Very dense binding graph makes regressions easy when adding fields; row numbering and repeated sections increase maintenance overhead.
- **Study notes:** Best approached by feature slice (geometry, paint, GPA animation, effects) rather than linear scan.

### `sources/desktop/gtk/demos/icon-editor/shear-x-symbolic.svg`
- **Purpose:** Shear-X transform icon asset.
- **Important symbols/config:** 3-path grouped icon with partial opacity element; `16x16`.
- **Dependencies:** UI resource loading as icon paintable.
- **Integration role:** Transform tool visual indicator.
- **Risks:** Multiple subpaths/opacity details can render differently across rasterization contexts.
- **Study notes:** Compare with `shear-y-symbolic.svg` to ensure directional consistency.

### `sources/desktop/gtk/demos/icon-editor/shear-y-symbolic.svg`
- **Purpose:** Shear-Y transform icon asset.
- **Important symbols/config:** Similar geometry to shear-x, rotated via group transform; includes Inkscape/sodipodi metadata.
- **Dependencies:** Resource pipeline should ignore editor metadata and render paths.
- **Integration role:** Complementary transform icon for Y-axis shear.
- **Risks:** Extra metadata bloats file and can create noisy diffs; transform-based orientation can be less obvious for manual edits.
- **Study notes:** Could be normalized/minified if repo policy prefers clean SVG assets.

