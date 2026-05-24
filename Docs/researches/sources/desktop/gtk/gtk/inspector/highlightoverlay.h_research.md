# Research: sources/desktop/gtk/gtk/inspector/highlightoverlay.h

Source group: `group-010597-c96954f78d9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/inspector/general.c`
- **Purpose:** Implements the Inspector “General” page and its Markdown dump generator (`generate_dump()`), covering OS/app/env/display/monitor/input/GL/Vulkan diagnostics.
- **Important symbols/config:** `GtkInspectorGeneral`; paired `init_*()` and `dump_*()` functions; compile-time backend gates (`GDK_WINDOWING_*`, `GDK_RENDERING_VULKAN`); `gtk_inspector_general_set_display()`.
- **Dependencies:** Heavy GTK/GDK private APIs, platform backends (X11/Wayland/Win32/macOS/Broadway), Epoxy GL/EGL/GLX/WGL, optional Vulkan, IM/a11y/media internals.
- **Integration role:** Core runtime diagnostics surface for GTK Inspector UI and “copy as GitLab markdown” support; also exposed by `gtk_inspector_print_general_info()`.
- **Risks/study notes:** Must keep `init_*` and `dump_*` in sync; uses private struct fields (`display->vk_physical_device`, Wayland internals, `device->associated`), so fragile across refactors; environment dump can expose sensitive vars; potential null/format edge cases in driver strings and layout names; typo in env allowlist (`GSETINGS_SCHEMA_DIR`).

## `sources/desktop/gtk/gtk/inspector/general.h`
- **Purpose:** Public-ish inspector-local type/API declaration for `GtkInspectorGeneral`.
- **Important symbols/config:** `GTK_TYPE_INSPECTOR_GENERAL`, cast/check macros, `gtk_inspector_general_set_display()`.
- **Dependencies:** `GtkWidget` and `GdkDisplay`.
- **Integration role:** Contract used by inspector window/page wiring.
- **Risks/study notes:** Macro-style declaration (non-`G_DECLARE_*`) is older pattern; API surface is intentionally minimal.

## `sources/desktop/gtk/gtk/inspector/general.ui`
- **Purpose:** UI template for the General page, including copy button, grouped list boxes, expanders, searchable extension lists.
- **Important symbols/config:** Template children IDs match `general.c` bindings; `GtkBuilderListItemFactory` inline XML; `GtkStringList` + sort/filter models; copy button signal `gtk_inspector_general_clip`.
- **Dependencies:** GTK template/builder system, `GtkStringPair` model type, inspector icon resources.
- **Integration role:** Declares visual structure consumed by `gtk_widget_init_template()` and runtime population functions.
- **Risks/study notes:** Large template with many hard-linked IDs is maintenance-heavy; mismatch with C bindings will fail at runtime/class init.

## `sources/desktop/gtk/gtk/inspector/general.ui.h`
- **Purpose:** Translation extraction helper (`N_()` string catalog stubs).
- **Important symbols/config:** Legacy labels like `X display`, `RGBA visual`.
- **Dependencies:** gettext extraction workflow.
- **Integration role:** Ensures specific strings are available to translators even if not directly in C.
- **Risks/study notes:** Contains potentially stale terms vs current UI wording; should be kept aligned with template text.

## `sources/desktop/gtk/gtk/inspector/graphdata.c`
- **Purpose:** Fixed-size ring buffer object for numeric graph samples.
- **Important symbols/config:** `GraphData` (`n_values`, `offset`, `values`), `graph_data_prepend_value()`, min/max/value accessors.
- **Dependencies:** GObject + GLib memory utilities.
- **Integration role:** Backing data model for inspector graph widgets.
- **Risks/study notes:** `graph_data_get_property()` uses `g_value_set_boolean()` for `PROP_N_VALUES` (type mismatch; should be uint); no bounds checks in `graph_data_get_value()`.

## `sources/desktop/gtk/gtk/inspector/graphdata.h`
- **Purpose:** API for `GraphData`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, constructors/accessors.
- **Dependencies:** `glib-object`.
- **Integration role:** Shared model interface for graph renderers and stats pages.
- **Risks/study notes:** Caller must provide valid index to `graph_data_get_value()`.

## `sources/desktop/gtk/gtk/inspector/graphrenderer.c`
- **Purpose:** Custom `GtkWidget` that snapshots an area/line graph from `GraphData`.
- **Important symbols/config:** Props `data`, `minimum`, `maximum`; `graph_renderer_snapshot()`; min size constants.
- **Dependencies:** GTK snapshot/Cairo, `GraphData`.
- **Integration role:** Visual component for performance/statistical inspector panels.
- **Risks/study notes:** For `n_values == 1`, x-position uses `(n - 1)` divisor (division-by-zero risk); no data-change signal hookup, so external code must queue redraw when values mutate.

## `sources/desktop/gtk/gtk/inspector/graphrenderer.h`
- **Purpose:** Public header for `GraphRenderer`.
- **Important symbols/config:** `graph_renderer_new()`, `graph_renderer_set_data()`.
- **Dependencies:** `GtkWidget`, `GraphData`.
- **Integration role:** Used by inspector graph consumers.
- **Risks/study notes:** Minimal API; rendering range behavior controlled through properties, not dedicated setters.

## `sources/desktop/gtk/gtk/inspector/gtkdataviewer.c`
- **Purpose:** Generic “data preview” widget with lazy loading and async stream deserialization.
- **Important symbols/config:** Loading state enum; `load` signal; property `loading`; `gtk_data_viewer_load_value/stream/error/reset`.
- **Dependencies:** GIO async/cancellable, GDK content formats/deserializer, GTK widgets (`GtkLabel`, `GtkPicture`, color swatch, box).
- **Integration role:** Inspector component for clipboard/drag-data/object payload preview.
- **Risks/study notes:** Several `g_cancellable_cancel(self->cancellable)` calls without null guard can trigger criticals; `load_stream()` chooses first deserializable GType only; state transitions are subtle and depend on caller honoring signal contract.

## `sources/desktop/gtk/gtk/inspector/gtkdataviewer.h`
- **Purpose:** API for `GtkDataViewer`.
- **Important symbols/config:** Construction, loading-state query, reset/load helpers.
- **Dependencies:** `GtkWidget`, `GInputStream`, `GValue`, `GError`.
- **Integration role:** External inspector pages invoke loaders and watch `loading` notify.
- **Risks/study notes:** Ownership of `GError*` passed to `load_error()` transfers to widget internals.

## `sources/desktop/gtk/gtk/inspector/highlightoverlay.c`
- **Purpose:** Inspector overlay that paints a translucent highlight over a target widget’s bounds.
- **Important symbols/config:** `GtkHighlightOverlay`; `snapshot` and `queue_draw` vfuncs; mutable RGBA via `set_color()`.
- **Dependencies:** `GtkInspectorOverlay` abstraction, widget bounds computation.
- **Integration role:** Used by inspect-button flow and flashing/highlight interactions.
- **Risks/study notes:** Snapshot depends on `gtk_widget_compute_bounds()` success against current render root.

## `sources/desktop/gtk/gtk/inspector/highlightoverlay.h`
- **Purpose:** Type/API declaration for highlight overlay.
- **Important symbols/config:** constructor, getter for highlighted widget, color setter.
- **Dependencies:** `inspectoroverlay.h`.
- **Integration role:** Called from inspector interaction code.
- **Risks/study notes:** Color changes trigger redraw through overlay queue path.

## `sources/desktop/gtk/gtk/inspector/init.c`
- **Purpose:** Inspector subsystem bootstrap and extension-point registration.
- **Important symbols/config:** `gtk_inspector_init()`, `gtk_inspector_register_extension()`, `GIOExtensionPoint *extension_point`.
- **Dependencies:** All inspector page types, module loader path `_gtk_get_module_path("inspector")`, GTK CSS provider internals.
- **Integration role:** Central one-time initialization ensuring types are registered and optional inspector modules are loaded.
- **Risks/study notes:** Hardcoded eager `g_type_ensure()` list requires updates when adding pages; module loading behavior depends on runtime module paths.

## `sources/desktop/gtk/gtk/inspector/init.h`
- **Purpose:** Header for inspector initialization entrypoints.
- **Important symbols/config:** `gtk_inspector_init`, `gtk_inspector_register_extension`.
- **Dependencies:** GLib declaration macros.
- **Integration role:** Included where inspector startup is triggered.
- **Risks/study notes:** Small stable surface.

## `sources/desktop/gtk/gtk/inspector/inspect-button.c`
- **Purpose:** Implements “pick widget under pointer” behavior and flashing highlight.
- **Important symbols/config:** `find_widget_at_pointer()`, `handle_event()`, `gtk_inspector_on_inspect()`, `gtk_inspector_flash_widget()`.
- **Dependencies:** Native/surface/device APIs, inspector window/object tree, highlight overlay.
- **Integration role:** Bridges pointer/keyboard events to object selection in inspector tree.
- **Risks/study notes:** Relies on global event interception on inspector window and private-ish picking behavior; must avoid selecting inspector’s own widgets; timing/cleanup around flash timeout is stateful.

## `sources/desktop/gtk/gtk/inspector/inspector.css`
- **Purpose:** Inspector-specific styling for list cells, debug color legends, and minor widget tweaks.
- **Important symbols/config:** `.list cell` rules, `.highlight` row background, `#css-*` color IDs, `scale.inline`.
- **Dependencies:** GTK CSS node/class naming.
- **Integration role:** Visual consistency for inspector controls and layout overlays.
- **Risks/study notes:** Two selectors miss commas (`dropdown`/`combobox` lines), likely unintended descendant selectors.

## `sources/desktop/gtk/gtk/inspector/inspectoroverlay.c`
- **Purpose:** Abstract base class for inspector overlays with snapshot and queue_draw hooks.
- **Important symbols/config:** `GtkInspectorOverlayClass` vfunc dispatch; debug push/pop around snapshot.
- **Dependencies:** GObject + `GtkSnapshot`.
- **Integration role:** Common interface implemented by highlight/layout overlays.
- **Risks/study notes:** Default no-op methods mean subclasses must provide behavior explicitly.

## `sources/desktop/gtk/gtk/inspector/inspectoroverlay.h`
- **Purpose:** Derivable overlay type declaration and virtual method contract.
- **Important symbols/config:** `snapshot` and `queue_draw` vfunc signatures.
- **Dependencies:** `gtksnapshot.h`.
- **Integration role:** Extensibility point for additional overlay renderers.
- **Risks/study notes:** Snapshot receives both `GskRenderNode *node` and `GtkWidget *widget`; callers/subclasses must keep coordinate spaces consistent.

## `sources/desktop/gtk/gtk/inspector/layoutoverlay.c`
- **Purpose:** Draws padding/border/CSS margin/widget margin overlays recursively for mapped widget trees.
- **Important symbols/config:** `recurse_child_widgets()`, CSS box extraction helpers, color legend ordering.
- **Dependencies:** Deep GTK private CSS/widget internals (`GtkCssStyle`, `child->priv->transform`).
- **Integration role:** Layout-debug visual overlay in inspector.
- **Risks/study notes:** Strong private-ABI coupling; recursion may be expensive on large trees; margin rounding strategy (`ceil`/`floor`) may hide subpixel detail.

## `sources/desktop/gtk/gtk/inspector/layoutoverlay.h`
- **Purpose:** Type/API declaration for layout overlay.
- **Important symbols/config:** `gtk_layout_overlay_new()`.
- **Dependencies:** `inspectoroverlay.h`.
- **Integration role:** Constructed by inspector when layout debug mode is enabled.
- **Risks/study notes:** No extra config surface; behavior fixed in C.

## `sources/desktop/gtk/gtk/inspector/list-data.c`
- **Purpose:** Inspector panel for `GListModel` objects, rendered in `GtkColumnView`.
- **Important symbols/config:** `gtk_inspector_list_data_set_object()`, list item factories (`setup_*`, `bind_*`, `bind_props`), “Properties” action button.
- **Dependencies:** `GtkColumnView`, `GtkNoSelection`, inspector window navigation API.
- **Integration role:** Object introspection aid for list-like models.
- **Risks/study notes:** Item count label is set once and not updated on `items-changed`; stores raw `sl->object` pointer without local ref (safe here but easy to misuse later).

## `sources/desktop/gtk/gtk/inspector/list-data.h`
- **Purpose:** API for List Data inspector page.
- **Important symbols/config:** final type declaration and `set_object`.
- **Dependencies:** GTK widget types.
- **Integration role:** Called by inspector window when selected object changes.
- **Risks/study notes:** Only supports `GListModel` objects.

## `sources/desktop/gtk/gtk/inspector/list-data.ui`
- **Purpose:** UI template for list-data page: header label + scrolled `GtkColumnView` with three columns.
- **Important symbols/config:** Column factories bound to C callbacks; list style class.
- **Dependencies:** GTK builder template system.
- **Integration role:** Structural counterpart of `list-data.c`.
- **Risks/study notes:** Column titles are hardcoded English in template.

## `sources/desktop/gtk/gtk/inspector/logs.c`
- **Purpose:** Inspector page to toggle GDK/GSK/GTK debug flags at runtime.
- **Important symbols/config:** `flag_toggled()`, `update_flag()`, `gtk_inspector_logs_set_display()`.
- **Dependencies:** `gdk_display_*_debug_flags`, `gsk_*_debug_flags`, `gtk_*_display_debug_flags`, toplevel window enumeration.
- **Integration role:** Live diagnostics control panel affecting rendering/event logging behavior.
- **Risks/study notes:** UI does not initialize check states from current flag values here; changes are global for selected display and can be noisy/perf-heavy.

## `sources/desktop/gtk/gtk/inspector/logs.h`
- **Purpose:** Type/API declaration for logs panel.
- **Important symbols/config:** cast macros, `set_display`.
- **Dependencies:** `GtkWidget`, `GdkDisplay`.
- **Integration role:** Inspector window injects inspected display.
- **Risks/study notes:** Minimal API; assumes template wiring handles controls.

## `sources/desktop/gtk/gtk/inspector/logs.ui`
- **Purpose:** Template for debug flag checkboxes grouped by subsystem (GDK/GSK/GTK).
- **Important symbols/config:** `toggled -> flag_toggled` for each checkbutton.
- **Dependencies:** GTK builder widgets.
- **Integration role:** Frontend for `logs.c` bitflag synchronization logic.
- **Risks/study notes:** Labels are static and non-dynamic with respect to platform/backend feature availability.

## `sources/desktop/gtk/gtk/inspector/magnifier.c`
- **Purpose:** Inspector magnifier page wrapper around internal `GtkMagnifier`.
- **Important symbols/config:** construct-only `adjustment` property; `gtk_inspector_magnifier_set_object()`; binds adjustment `value` to magnification.
- **Dependencies:** `GtkMagnifier` private API, stack page visibility handling.
- **Integration role:** Visual zoom tool for currently selected visible widget.
- **Risks/study notes:** `get_property()` uses `g_value_take_object()` on internal pointer (ownership semantics are unusual for getter); `set_property()` stores adjustment without ref management.

## `sources/desktop/gtk/gtk/inspector/magnifier.h`
- **Purpose:** Legacy-style type declaration for magnifier page.
- **Important symbols/config:** manual macro suite and explicit struct definitions.
- **Dependencies:** `GtkBox`.
- **Integration role:** Used by inspector window/page registration.
- **Risks/study notes:** Older GObject style increases boilerplate and maintenance burden vs `G_DECLARE_*`.

## `sources/desktop/gtk/gtk/inspector/magnifier.ui`
- **Purpose:** Template containing scrolled `GtkMagnifier`.
- **Important symbols/config:** `GtkMagnifier` id `magnifier`, `resize=True`.
- **Dependencies:** GTK template engine.
- **Integration role:** UI shell bound by `magnifier.c`.
- **Risks/study notes:** Minimal structure; behavior controlled fully in C.

## `sources/desktop/gtk/gtk/inspector/measuregraph.c`
- **Purpose:** Paintable object that measures widget min/nat sizes across constraints and renders a size-relationship texture.
- **Important symbols/config:** `MAX_SIZES=2048`; arrays `width_for_height[]`, `height_for_width[]`; lazy `ensure_texture()`.
- **Dependencies:** GObject + `GdkPaintable` interface, Cairo, internal `gdk_texture_new_for_surface()`.
- **Integration role:** Diagnostic artifact for layout/measure analysis in inspector.
- **Risks/study notes:** O(MAX_SIZES) measurement/render loops are potentially expensive; hard cap truncates very large size domains; depends on private texture helper.

## `sources/desktop/gtk/gtk/inspector/measuregraph.h`
- **Purpose:** API for creating/measuring/clearing measure graph and retrieving texture.
- **Important symbols/config:** `gtk_inspector_measure_graph_measure()`, `get_texture()`.
- **Dependencies:** GTK/GDK types.
- **Integration role:** Consumed by inspector UI that displays measurement diagnostics.
- **Risks/study notes:** `get_texture()` can return `NULL` when graph resolves to empty paintable.

## `sources/desktop/gtk/gtk/inspector/menu.c`
- **Purpose:** Inspector panel for visualizing `GMenuModel` hierarchies in a tree column view.
- **Important symbols/config:** internal `MenuItem` object; `create_model()` for tree children; `gtk_inspector_menu_set_object()`.
- **Dependencies:** `GtkTreeListModel`, `GtkColumnView`, `GMenuModel` attributes/links.
- **Integration role:** Lets developers inspect labels/actions/targets of app menus and submenus.
- **Risks/study notes:** `icon` field exists but is never populated/used; model is populated snapshot-style (no observed live change subscription to menu updates).

## `sources/desktop/gtk/gtk/inspector/menu.h`
- **Purpose:** Header for menu inspector page type/API.
- **Important symbols/config:** manual macro suite, `set_object`.
- **Dependencies:** `GtkBox`.
- **Integration role:** Used by inspector page switching/object binding.
- **Risks/study notes:** Legacy declaration style; no explicit API for refresh or live updates.

