# Research: sources/desktop/gtk/gtk/inspector/variant-editor.c

Source group: `group-010600-8df58c423094`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/inspector/tree-data.c`
- **Purpose:** Implements `GtkInspectorTreeData`, an inspector page that visualizes `GtkTreeModel` column schemas and (optionally) row data.
- **Important symbols/config:** `GtkInspectorTreeData` struct; `gtk_inspector_tree_data_set_object()` gates visibility to `GTK_IS_TREE_MODEL`; `add_columns()` creates per-column `GtkTreeViewColumn`; `toggle_show()` switches between schema/data mode; template resource `/org/gtk/libgtk/inspector/tree-data.ui`.
- **Dependencies:** GTK inspector internals (`object-tree.h` for title helper), deprecated `GtkTreeView`/`GtkCellRendererText`, `GtkStack`, `GtkLabel`, `GtkToggleButton`.
- **Integration role:** Called from inspector window selection flow; updates page title and table columns when the selected object changes.
- **Risks:** `types` field is unused; `show_types()` currently sets model to `NULL` (no explicit type-model view); uses deprecated tree APIs; model pointer is not ref-held here (assumes external lifetime).
- **Study notes:** `cell_data_func()` uses `g_strdup_value_contents()` for generic rendering, trading correctness across types for potential per-cell allocation overhead.

### FILE: `sources/desktop/gtk/gtk/inspector/tree-data.h`
- **Purpose:** Public/internal type declaration and API for `GtkInspectorTreeData`.
- **Important symbols/config:** Type macros, `gtk_inspector_tree_data_get_type()`, `gtk_inspector_tree_data_set_object()`.
- **Dependencies:** `GtkWidget` base type, generic `GObject` input.
- **Integration role:** Used by `window.c` to push selected object into the Data tab.
- **Risks:** Legacy macro style instead of `G_DECLARE_*`; minimal API surface (no explicit lifecycle/state query).
- **Study notes:** Keep paired with `tree-data.ui` template IDs and callbacks.

### FILE: `sources/desktop/gtk/gtk/inspector/tree-data.ui`
- **Purpose:** UI template for the tree-data page.
- **Important symbols/config:** Toolbar `GtkBox`; `show_button` toggled signal to `toggle_show`; `object_title` label; `GtkScrolledWindow` containing `GtkTreeView`.
- **Dependencies:** Resource icon `/org/gtk/libgtk/icons/view-refresh-symbolic.svg`.
- **Integration role:** Bound by `gtk_widget_init_template()` in `tree-data.c`.
- **Risks:** “Show data” toggle icon suggests refresh; UX intent may be ambiguous without schema/data label state.
- **Study notes:** IDs (`box`, `swin`, `view`, `object_title`) must match template bindings in class init.

### FILE: `sources/desktop/gtk/gtk/inspector/type-info.c`
- **Purpose:** Implements `GtkInspectorTypePopover`, showing a type’s parent hierarchy and implemented interfaces.
- **Important symbols/config:** Private struct with `type`, `parents`, `interfaces`; `PROP_TYPE` (`GParamSpecGType` read/write); `gtk_inspector_type_popover_set_gtype()` repopulates list boxes.
- **Dependencies:** `GtkPopover`, `GtkListBox`, GType APIs (`g_type_parent`, `g_type_interfaces`, `g_type_name`), `GHashTable` for interface dedup.
- **Integration role:** Reusable popover component for type inspection in inspector UI.
- **Risks:** Interface list order is hash-table iteration order (non-deterministic); relies on runtime type metadata completeness.
- **Study notes:** Placeholder labels “None” are assigned via `gtk_list_box_set_placeholder()` for empty states.

### FILE: `sources/desktop/gtk/gtk/inspector/type-info.h`
- **Purpose:** Declares final popover type and setter API.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(...)` for `GtkInspectorTypePopover`; `gtk_inspector_type_popover_set_gtype()`.
- **Dependencies:** Full GTK include and `GtkPopover` inheritance.
- **Integration role:** Header for any inspector component that attaches type popovers.
- **Risks:** Narrow API (setter only), so property binding path is primary control surface.
- **Study notes:** Mirrors `PROP_TYPE` semantics in implementation.

### FILE: `sources/desktop/gtk/gtk/inspector/type-info.ui`
- **Purpose:** Template for type popover visual layout.
- **Important symbols/config:** Vertical box with two titled scrolled list boxes: `parents` and `interfaces`.
- **Dependencies:** Template IDs must match private child bindings in `type-info.c`.
- **Integration role:** Provides standardized inspector “Hierarchy / Implements” presentation.
- **Risks:** Fixed min widths/heights may feel constrained for long type/interface names.
- **Study notes:** `selection-mode=none` and non-activatable rows make this read-only diagnostic UI.

### FILE: `sources/desktop/gtk/gtk/inspector/updatesoverlay.c`
- **Purpose:** Inspector overlay that highlights recently updated render regions with fading red rectangles.
- **Important symbols/config:** `GDK_DRAW_REGION_MIN_DURATION` and `MAX_DURATION` (microseconds); per-widget `GtkWidgetUpdates` queue; diffing via `gsk_render_node_diff`; fade drawing in `gtk_updates_overlay_snapshot()`.
- **Dependencies:** `GtkInspectorOverlay` base, `GtkNative`/`GdkSurface` render queueing, cairo regions, private GSK diff API (`gskrendernodeprivate.h`).
- **Integration role:** Added/removed by Visual settings (`Show Graphic Updates`), then participates in render pipeline through inspector overlay hooks.
- **Risks:** Private API dependency increases fragility across GTK internals; diff/region bookkeeping adds per-frame overhead; only native widgets tracked.
- **Study notes:** Old queued regions are subtracted by newer regions to reduce overdraw noise before fade rendering.

### FILE: `sources/desktop/gtk/gtk/inspector/updatesoverlay.h`
- **Purpose:** Declares `GtkUpdatesOverlay` final type and constructor.
- **Important symbols/config:** `gtk_updates_overlay_new()` returning `GtkInspectorOverlay*`.
- **Dependencies:** `inspectoroverlay.h`.
- **Integration role:** Consumed by `visual.c` toggle handlers.
- **Risks:** No public tuning API for fade durations/visual style.
- **Study notes:** Constructor-only usage pattern keeps state internal.

### FILE: `sources/desktop/gtk/gtk/inspector/variant-editor.c`
- **Purpose:** Small dynamic editor widget for `GVariant` values (bool/string/generic text parse).
- **Important symbols/config:** `ensure_editor()` swaps editor control by `GVariantType`; callback typedef `GtkInspectorVariantEditorChanged`; `set_value/get_value` bridge between widgets and variants.
- **Dependencies:** `GtkCheckButton`, `GtkEntry`, `GtkBox`, `GVariant` parse/print.
- **Integration role:** Utility editor likely reused in inspector property/action tooling that manipulates variant payloads.
- **Risks:** `g_signal_handlers_disconnect_by_func()` uses `self->data` instead of `self` (likely mismatch with connected user data); blocking/unblocking handlers on `self->editor` misses child-entry handler in generic mode; parse failures return `NULL` without surfaced error.
- **Study notes:** Generic mode shows type signature label next to entry, aiding manual `g_variant_parse()` input.

### FILE: `sources/desktop/gtk/gtk/inspector/variant-editor.h`
- **Purpose:** Type/API declaration for variant editor widget.
- **Important symbols/config:** Type macros, constructor, `set_type`, `set_value`, `get_value`, change callback typedef.
- **Dependencies:** `GtkWidget`, `GVariantType`, `GVariant`.
- **Integration role:** Callers create editor with callback then drive value/type updates.
- **Risks:** Macro-style declaration (no `G_DECLARE_*`) and nullable returns from `get_value` require careful caller checks.
- **Study notes:** API is intentionally minimal and synchronous.

### FILE: `sources/desktop/gtk/gtk/inspector/visual.c`
- **Purpose:** Implements the inspector “Global > Settings” page controlling theme, font, motion, cursor/icon theme, and debug overlays.
- **Important symbols/config:** Large `GtkInspectorVisual` template-backed struct; overlay toggles (`fps`, `updates`, `layout`, `focus`, `a11y`, `subsurface`); bindings to `GtkSettings` properties (`gtk-theme-name`, `gtk-font-name`, `gtk-enable-animations`, etc.); slowdown via `_gtk_set_slowdown()`.
- **Dependencies:** Many GTK/GDK/GSK internals and private headers; platform-specific branches for X11/Wayland/macOS/Broadway; inspector overlay modules and `GtkInspectorWindow`.
- **Integration role:** Central runtime controls for visual debugging and environment overrides in inspected apps.
- **Risks:** Uses private APIs and backend-specific internals; text parsing checks (`g_strtod` endptr logic) are weak; global/static direction handling can couple instances; environment/compositor overrides replace controls with non-interactive labels.
- **Study notes:** Theme/icon/cursor discovery scans resource themes plus user/system data dirs and binds dropdown index↔name via custom `GBinding` transforms.

### FILE: `sources/desktop/gtk/gtk/inspector/visual.h`
- **Purpose:** Declares `GtkInspectorVisual` and display initialization API.
- **Important symbols/config:** `gtk_inspector_visual_set_display()` is the key entry point.
- **Dependencies:** `GtkWidget`, `GdkDisplay`.
- **Integration role:** Called from inspector window construction to initialize settings page with inspected display context.
- **Risks:** Single setter drives many side effects; callers must provide valid display before use.
- **Study notes:** API surface intentionally small; most behavior is template/callback driven.

### FILE: `sources/desktop/gtk/gtk/inspector/visual.ui`
- **Purpose:** Defines full settings/debug UI for the Visual page.
- **Important symbols/config:** Grouped `GtkListBox` sections (`visual_box`, `font_box`, `debug_box`, `misc_box`, `inspector_box`); controls for themes, motion, direction, font scale/rendering, slowdown, overlay switches; size groups enforce alignment.
- **Dependencies:** Signal handlers mapped to `visual.c` callbacks; icons loaded via resource `GtkSvg`.
- **Integration role:** Template consumed by `GtkInspectorVisual`, exposing all bound controls.
- **Risks:** Large static template increases maintenance burden; translations and handler names must stay synchronized with code.
- **Study notes:** Rows are designed to be keyboard-activatable/toggleable via shared `row_activated` logic in code.

### FILE: `sources/desktop/gtk/gtk/inspector/visual.ui.h`
- **Purpose:** Translation extraction helper strings for visual page.
- **Important symbols/config:** `N_()` catalog entries, including legacy labels.
- **Dependencies:** gettext workflow.
- **Integration role:** Ensures translatable strings are retained even if not directly parseable from current UI XML.
- **Risks:** Contains strings that appear outdated relative to current `visual.ui` (“Dark Variant”, “GL Rendering”, etc.), which can create translation drift.
- **Study notes:** Compare periodically against active UI to prune stale entries.

### FILE: `sources/desktop/gtk/gtk/inspector/window.c`
- **Purpose:** Core inspector window controller: page wiring, object navigation, overlay integration, recorder/event hooks, and display setup.
- **Important symbols/config:** `GtkInspectorWindow` type; construct-only `inspected-display` property; custom `event` signal; `ChildData` stack for navigation; env vars `GTK_INSPECTOR_DISPLAY` and `GTK_INSPECTOR_RENDERER`; global `any_inspector_window_constructed` fast-path.
- **Dependencies:** Most inspector submodules (`prop-list`, `css-editor`, `visual`, `tree-data`, recorder, etc.), GIO extension point `gtk-inspector-page`, GSK renderer internals, template `/org/gtk/libgtk/inspector/window.ui`.
- **Integration role:** Orchestrates selected object propagation across tabs; injects overlays during render (`gtk_inspector_prepare_render()`); records events/frames and handles inspector shortcuts.
- **Risks:** `objects` stack stores raw `GObject*` without ref/weak tracking (possible stale pointers if inspected objects die); extensive cross-module coupling; fallback to default display can cause “spillover” effects by design.
- **Study notes:** `gtk_inspector_prepare_render()` appends overlay snapshots on top of app render nodes with native surface transform compensation.

### FILE: `sources/desktop/gtk/gtk/inspector/window.h`
- **Purpose:** Main inspector window struct and API declarations.
- **Important symbols/config:** Full struct field map of template children; overlay management APIs; object navigation APIs (`push/pop/replace/set`); render/event recorder hooks; `ChildKind` enum.
- **Dependencies:** `GtkWindow`, `GtkInspectorOverlay`, GSK/GDK event/render types.
- **Integration role:** Shared contract across inspector modules for navigation and instrumentation.
- **Risks:** Large exposed struct in header increases internal coupling; macro-based type declarations are legacy style.
- **Study notes:** `TREE_TEXT_SCALE`/`TREE_CHECKBOX_SIZE` constants suggest shared sizing conventions across tree-like inspector views.

### FILE: `sources/desktop/gtk/gtk/inspector/window.ui`
- **Purpose:** Top-level inspector window template (Objects/Global/CSS/Recorder tabs plus headers and sidebars).
- **Important symbols/config:** `top_stack` tabbed main content; `button_stack` synced to visible page; object tree/details stacks; global settings stacks; recorder + CSS pages; navigation buttons and sidebar revealer.
- **Dependencies:** Many custom inspector widgets (`GtkInspectorObjectTree`, `GtkInspectorPropList`, `GtkInspectorVisual`, etc.) and callback bindings in `window.c`.
- **Integration role:** Structural backbone connecting all inspector features.
- **Risks:** High template complexity with many cross-stack bindings; ID/handler drift can break runtime initialization.
- **Study notes:** Uses stack-visible-child property bindings heavily to keep header controls context-sensitive.

### FILE: `sources/desktop/gtk/gtk/inspector/window.ui.h`
- **Purpose:** Translation extraction helper for window-related labels.
- **Important symbols/config:** `N_()` strings for tabs/panels/tooltips.
- **Dependencies:** gettext/i18n tooling.
- **Integration role:** Supplements UI extraction for strings that may not be directly captured.
- **Risks:** Appears to include legacy names (“Signals”, “Child Properties”, “Gestures”) that may not exactly match active template terms.
- **Study notes:** Useful to audit against `window.ui` during localization maintenance.

