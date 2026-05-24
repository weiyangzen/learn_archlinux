# Research: sources/desktop/gnome-shell/src/st/st-generic-accessible.h

Source group: `group-010306-3ada389f8b1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-010306-3ada389f8b1c`

### `sources/desktop/gnome-shell/src/st/meson.build`
- Purpose: Defines build graph for `st` library (sources, generated headers/enums, GIR, tests).
- Important symbols/configuration: `st_headers`/`st_sources`/`croco_sources`; generated umbrella header `st.h` via `configure_file`; `st_enums` via `gnome.mkenums_simple`; GLSL header generation (`data-to-c.py`); `libst = shared_library('st-' + mutter_api_version, ...)`.
- Dependencies: `mtk_dep`, `clutter_dep`, `mutter_dep`, `gdk_pixbuf_dep`, `pango_dep`, plus `libxml`, `m`, `schemas`.
- Integration role: Produces installable shared library and introspection data (`St-<api>.gir`), and optional CSS test binary (`test-theme`) when tests + Xwayland are enabled.
- Risks/study notes: Manual sorted lists are policy-sensitive; missing files in lists silently drop code from build/introspection; compile flags enable experimental Clutter/Cogl APIs, so upstream API churn is a maintenance risk.

### `sources/desktop/gnome-shell/src/st/st-adjustment.c`
- Purpose: Implements `StAdjustment`, a bounded numeric model (value/lower/upper/page/step) with clamping and transition support.
- Important symbols/configuration: Properties `actor/lower/upper/value/step-increment/page-increment/page-size`; signal `changed` (emitted for non-`value` range-property changes); `is_constructing` gate to defer clamping during construction.
- Dependencies: GObject, Clutter (`ClutterAnimatable`, `ClutterTransition`, timelines), math (`pow`).
- Integration role: Core state model used by scrollable/viewport-like widgets and animation transitions tied to a `ClutterActor`.
- Risks/study notes: Transition map lifecycle is manual and subtle; `st_adjustment_adjust_for_scroll_event()` uses GTK-like nonlinear scaling (`page_size^(2/3)`), so behavior tuning depends on page-size validity.

### `sources/desktop/gnome-shell/src/st/st-adjustment.h`
- Purpose: Public API for `StAdjustment`.
- Important symbols/configuration: `G_DECLARE_DERIVABLE_TYPE`; full setter/getter surface including bulk `set_values/get_values`, transition APIs, and actor binding.
- Dependencies: `glib-object.h`, `clutter/clutter.h`.
- Integration role: Contract consumed by other `st` widgets and exposed to introspection bindings.
- Risks/study notes: Include restriction (`ST_H_INSIDE`/`ST_COMPILATION`) enforces umbrella include discipline.

### `sources/desktop/gnome-shell/src/st/st-bin.c`
- Purpose: Implements `StBin`, a one-child container widget.
- Important symbols/configuration: Single `child` property; hooks `child_added`/`child_removed`; weak child pointer tracking; `CLUTTER_TYPE_BIN_LAYOUT`.
- Dependencies: Clutter actor lifecycle/layout APIs, `StWidget` focus/popup delegation.
- Integration role: Base container class reused by higher widgets (`StButton` etc.).
- Risks/study notes: Adding children directly via actor APIs can trigger warnings and replacement behavior; focus navigation forwards to child when self isn’t focusable.

### `sources/desktop/gnome-shell/src/st/st-bin.h`
- Purpose: Public API for one-child `StBin`.
- Important symbols/configuration: `st_bin_new`, `st_bin_set_child`, `st_bin_get_child`.
- Dependencies: `st-types.h`, `st-widget.h`.
- Integration role: Minimal container primitive in `st` type hierarchy.
- Risks/study notes: Same include policy guard as other public headers.

### `sources/desktop/gnome-shell/src/st/st-border-image.c`
- Purpose: Immutable-ish object carrying image file + border slice widths (+ scale factor).
- Important symbols/configuration: Fields `file`, `border_*`, `scale_factor`; `st_border_image_get_borders()` returns scaled border values.
- Dependencies: GObject, GIO `GFile`.
- Integration role: Used by theme/border rendering paths to represent 9-slice-ish border image metadata.
- Risks/study notes: `st_border_image_equal()` compares borders + file but not `scale_factor`, which can treat different scaled assets as equal.

### `sources/desktop/gnome-shell/src/st/st-border-image.h`
- Purpose: Public API for `StBorderImage`.
- Important symbols/configuration: Final GObject type; constructor + getters + equality helper.
- Dependencies: GLib object system, GIO.
- Integration role: Value object passed through theme/render code.
- Risks/study notes: Header lacks `ST_H_INSIDE` guard unlike most `st` public headers (intentional or legacy inconsistency).

### `sources/desktop/gnome-shell/src/st/st-box-layout.c`
- Purpose: `StViewport` subclass exposing box layout behavior with style-driven spacing.
- Important symbols/configuration: Properties `orientation` and deprecated `vertical`; `style_changed` reads CSS `spacing`; notify bridge from layout-manager’s `orientation`.
- Dependencies: Clutter box layout APIs, theme node APIs, `StViewport`.
- Integration role: General-purpose linear layout widget in shell UI tree.
- Risks/study notes: Connects to `notify::layout-manager` and then `notify::orientation`; if layout manager changes repeatedly, review for duplicate signal hookups.

### `sources/desktop/gnome-shell/src/st/st-box-layout.h`
- Purpose: Public API/types for `StBoxLayout`.
- Important symbols/configuration: Final type declaration, orientation getters/setters, deprecated vertical convenience APIs.
- Dependencies: `st-widget.h`, `st-viewport.h`.
- Integration role: API surface for JS/C consumers needing horizontal/vertical arrangement.
- Risks/study notes: Private pointer embedded in public struct is legacy-style and constrains ABI evolution.

### `sources/desktop/gnome-shell/src/st/st-button.c`
- Purpose: Implements clickable/toggle button widget with label/icon modes and accessibility.
- Important symbols/configuration: Properties `label/icon-name/button-mask/toggle-mode/checked/pressed`; signal `clicked(int clicked_button)`; click gesture + keyboard activation (`space/enter`); pseudo-classes `active` and `checked`.
- Dependencies: Clutter gestures/events, Pango text, `StBin`, `StIcon`, `StWidgetAccessible`.
- Integration role: Core interactive control used across shell UI; bridges pointer/keyboard/ATK semantics.
- Risks/study notes: Child switches between `ClutterText` and `StIcon`, so external code assuming stable child type can break; button-mask gating means keyboard activation effectively relies on `ST_BUTTON_ONE`.

### `sources/desktop/gnome-shell/src/st/st-button.h`
- Purpose: Public API for `StButton`.
- Important symbols/configuration: Constructors, label/icon/toggle/checked/pressed APIs, `StButtonMask` enum and mask macro.
- Dependencies: `st-bin.h`.
- Integration role: Public control widget contract for shell code and bindings.
- Risks/study notes: `ST_BUTTON_MASK_FROM_BUTTON(button)` assumes 1-based button indices.

### `sources/desktop/gnome-shell/src/st/st-clipboard.c`
- Purpose: Shell-side clipboard abstraction over Mutter `MetaSelection`.
- Important symbols/configuration: Singleton `st_clipboard_get_default`; type conversion (`PRIMARY`/`CLIPBOARD`); async transfer callbacks for text and bytes; setter via `meta_selection_source_memory_new`.
- Dependencies: Mutter selection APIs (`meta-selection*`), GLib streams/bytes.
- Integration role: Central clipboard bridge used by widgets like `StEntry` and other shell components.
- Risks/study notes: Global `meta_selection` must be initialized via `st_clipboard_set_selection()` before use; `transfer_bytes_cb()` does not free `TransferData`, suggesting leak risk.

### `sources/desktop/gnome-shell/src/st/st-clipboard.h`
- Purpose: Public API for clipboard access.
- Important symbols/configuration: `StClipboardType`, async callback typedefs, text/content get/set functions.
- Dependencies: GObject + Mutter selection type forward use.
- Integration role: Defines clipboard contract used in C and introspected bindings.
- Risks/study notes: Strongly async read model; callers must handle `NULL` callback data paths.

### `sources/desktop/gnome-shell/src/st/st-dnd-start-gesture.c`
- Purpose: Custom `ClutterGesture` that recognizes drag-start with threshold/time/manual modes.
- Important symbols/configuration: Properties `manual-mode`, `timeout-threshold`; tracks `point_begin_event` and `drag_triggering_event`; `st_dnd_start_gesture_start_drag()` transitions gesture to completed.
- Dependencies: Clutter gesture/event/input device APIs; `StSettings` (`drag-threshold`); `StThemeContext` scale factor.
- Integration role: Shared drag-start recognizer for DND interactions with DPI-aware thresholding.
- Risks/study notes: Touch behavior differs from pointer (may require timeout before start); state/event ownership is manual, so lifecycle bugs are possible if reused unexpectedly.

### `sources/desktop/gnome-shell/src/st/st-dnd-start-gesture.h`
- Purpose: Public API for drag-start gesture object.
- Important symbols/configuration: Start method, event accessors, manual mode and timeout accessors.
- Dependencies: Clutter + `st-types.h`.
- Integration role: Exposes reusable gesture for drag-capable widgets.
- Risks/study notes: Type macro is named `SHELL_TYPE_DND_START_GESTURE` (not `ST_TYPE...`), a naming inconsistency to watch when grepping/porting.

### `sources/desktop/gnome-shell/src/st/st-drawing-area.c`
- Purpose: `StWidget` subclass providing Cairo-based custom drawing with dynamic size and scaling.
- Important symbols/configuration: `repaint` signal; backing `CoglBitmap`/`CoglTexture`; `queue_repaint()` regenerates buffer and emits repaint; `get_context()` only valid during repaint.
- Dependencies: Cairo, Cogl, Clutter paint/allocation/resource-scale APIs.
- Integration role: Escape hatch for custom drawing in shell widgets while staying in Clutter scene graph.
- Risks/study notes: Repaint is emitted synchronously from `queue_repaint()`; heavy handlers can be costly. Buffer upload fallback path uses `priv->height` in size calc while surface uses `real_height`, worth auditing for scaling correctness.

### `sources/desktop/gnome-shell/src/st/st-drawing-area.h`
- Purpose: Public API for drawing area widget.
- Important symbols/configuration: Derivable type; virtual `repaint`; context/surface-size/query APIs.
- Dependencies: `st-widget.h`, Cairo.
- Integration role: Contract for custom drawing components and language bindings.
- Risks/study notes: Caller discipline required: `get_context()`/`get_surface_size()` only during repaint signal handling.

### `sources/desktop/gnome-shell/src/st/st-entry.c`
- Purpose: Text-entry widget around internal `ClutterText`, with icons, hint actor/text, styling, clipboard shortcuts, and accessibility relations.
- Important symbols/configuration: Properties for `clutter-text`, icons, hints, text, input purpose/hints; icon-click signals; pseudo-classes `focus` and `indeterminate`; custom allocation for icons/hint/text.
- Dependencies: Clutter text/input/events, Pango, theme/shadow helpers, `StClipboard`, `StSettings`, ATK via `StWidgetAccessible`.
- Integration role: Primary editable text control in shell UI, including keyboard shortcuts and visual theming.
- Risks/study notes: Entry actor proxies focus to internal `ClutterText`; custom key handlers implement copy/cut/paste/delete-line behavior and may diverge from toolkit defaults. Accessibility relationship maintenance is nontrivial and sensitive to actor replacement.

### `sources/desktop/gnome-shell/src/st/st-entry.h`
- Purpose: Public API for `StEntry`.
- Important symbols/configuration: Text/hint/icon/input-purpose/input-hints getters/setters; exposes internal `ClutterText`.
- Dependencies: `st-widget.h`.
- Integration role: Interface used by shell components and JS bindings for text input.
- Risks/study notes: Exposing internal `ClutterText` gives flexibility but can bypass `StEntry` invariants if mutated directly.

### `sources/desktop/gnome-shell/src/st/st-focus-manager.c`
- Purpose: Stage-level keyboard focus navigation manager.
- Important symbols/configuration: Per-stage singleton via object data key `"st-focus-manager"`; handles arrow/tab keypresses; group table (`root widget -> refcount`) for scoped navigation.
- Dependencies: Clutter stage/event APIs; `st_widget_navigate_focus`.
- Integration role: Central routing for keyboard navigation inside registered focus groups.
- Risks/study notes: Group lifecycle depends on explicit add/remove plus destroy signal hookup; repeated `add_group` increments refcount, so mismatched remove calls can leave stale registrations.

### `sources/desktop/gnome-shell/src/st/st-focus-manager.h`
- Purpose: Public API for focus manager.
- Important symbols/configuration: Stage getter, group add/remove/get, `navigate_from_event`.
- Dependencies: `st-types.h`, `st-widget.h`.
- Integration role: Formal entry point for focus group orchestration.
- Risks/study notes: Include-guard policy enforces umbrella usage.

### `sources/desktop/gnome-shell/src/st/st-generic-accessible.c`
- Purpose: Accessibility proxy object (`StWidgetAccessible` + `AtkValue`) that forwards value ops through signals.
- Important symbols/configuration: Signals `get-current/max/min/minimum-increment`, `set-current-value`; AtkValue interface methods emit/consume doubles.
- Dependencies: ATK, GObject, Clutter actor accessibility integration.
- Integration role: Designed for GJS interoperability where direct `GValue` virtual method implementation was problematic.
- Risks/study notes: `set_current_value` always returns `TRUE`, so callers cannot detect failed writes via return value.

### `sources/desktop/gnome-shell/src/st/st-generic-accessible.h`
- Purpose: Public declaration of generic accessible helper.
- Important symbols/configuration: Final type + `st_generic_accessible_new_for_actor`.
- Dependencies: Clutter, `st-widget-accessible.h`.
- Integration role: Utility for custom widgets needing ATK proxy object.
- Risks/study notes: Include discipline via `ST_H_INSIDE` guard.

### `sources/desktop/gnome-shell/src/st/st-icon-cache.c`
- Purpose: Low-level reader for `icon-theme.cache` binary format (historically from GTK icon cache code).
- Important symbols/configuration: Memory-mapped cache buffer, endian read macros, hash-chain lookup, directory index lookup, pixdata decode to `GdkPixbuf`.
- Dependencies: GLib file APIs, POSIX fd/stat, `gdk-pixbuf` + deprecated pixdata deserialize path.
- Integration role: Fast icon existence/flags/pixbuf retrieval for icon-theme loading paths.
- Risks/study notes: Binary parsing uses raw offsets with minimal structural validation, so malformed cache data could misbehave; uses deprecated pixdata APIs; mtime-based freshness check is heuristic.

### `sources/desktop/gnome-shell/src/st/st-icon-cache.h`
- Purpose: Public API for icon cache reader/refcounting.
- Important symbols/configuration: Constructors from memory/path, lookup helpers, ref/unref.
- Dependencies: `gdk-pixbuf`.
- Integration role: Shared utility interface for icon theme subsystem.
- Risks/study notes: API exposes raw directory-index integer coupling between calls.

### `sources/desktop/gnome-shell/src/st/st-icon-colors.c`
- Purpose: Implements boxed/reference-counted `StIconColors` value type for symbolic icon recoloring.
- Important symbols/configuration: RC-box lifecycle (`new/ref/unref`), deep copy, equality across four `CoglColor` fields, boxed type registration.
- Dependencies: GLib atomic RC box, Cogl color comparison.
- Integration role: Lightweight immutable-ish color bundle passed through icon rendering/theme paths.
- Risks/study notes: `copy` is needed before mutation; `ref` shares storage.

### `sources/desktop/gnome-shell/src/st/st-icon-colors.h`
- Purpose: Public struct/API for icon color bundles.
- Important symbols/configuration: Struct fields `foreground/warning/error/success`; boxed type getter and lifecycle/equality APIs.
- Dependencies: Clutter/Cogl color types.
- Integration role: Public semantic color container for symbolic icon theming.
- Risks/study notes: Public struct layout is ABI-visible; field changes are breaking.

