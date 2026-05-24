# Research: sources/desktop/gtk/gtk/gtklayoutmanagerprivate.h

Source group: `group-010536-77737b2b152a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/gtklabel.c`

- **Purpose**
  - Full `GtkLabel` implementation: text/markup parsing, layout/measurement, rendering, selection, link handling, mnemonics, context menu/actions, and accessibility interfaces.
- **Important symbols/configuration**
  - Core structs: `GtkLabel`, `GtkLabelClass`, `GtkLabelSelectionInfo`, `GtkLabelLink`.
  - GObject properties (`PROP_*`): label text, markup/underline toggles, wrapping/ellipsize/lines, alignment, tabs, selectable, mnemonic target, extra menu.
  - Signals (`MOVE_CURSOR`, `COPY_CLIPBOARD`, `ACTIVATE_LINK`, `ACTIVATE_CURRENT_LINK`) and widget actions (`clipboard.*`, `selection.*`, `link.*`, `menu.popup`).
  - Layout pipeline: `gtk_label_ensure_layout()`, `gtk_label_update_layout_attributes()`, request-mode/measure methods (`get_static_size`, `get_height_for_width`, `get_width_for_height`).
  - Markup/link parser path: `parse_uri_markup()` + `pango_parse_markup()`; links become CSS subnodes and optional accessible hyperlinks.
- **Dependencies**
  - Heavy coupling to GTK internals (`GtkWidget`, CSS nodes/style, event controllers/gestures, popovers, clipboard, shortcuts), Pango text layout/attrs, GDK input/clipboard/drag, and accessibility private interfaces.
- **Integration role**
  - Acts as a central text primitive widget in GTK, exposing stable public API while coordinating input, rendering, style state, and a11y behavior.
  - Integrates with GtkBuilder via custom `<attributes>` parsing and with URI/file launcher APIs for default link activation.
- **Risks / sharp edges**
  - Mixed indexing domains (UTF-8 character offsets vs byte indices vs Pango layout indices) are error-prone.
  - Complex state machine between selection/link focus/active link/ellipsis can cause subtle regressions.
  - Frequent layout invalidation (`clear_layout`, resize/queue_draw) can impact performance in dynamic UIs.
  - Markup parsing failures are warning-based; invalid external markup can silently degrade behavior.
- **Study notes**
  - Trace three flows end-to-end: `set_*text/markup` -> `recalculate` -> `ensure_layout`; pointer/key events -> selection/link activation; accessibility text/hypertext queries.
  - Focus on `gtk_label_select_region_index()` and `range_is_in_ellipsis_full()` for correctness-critical behavior.
  - Compare action enablement logic in `gtk_label_update_actions()` with context menu construction.

### FILE: `sources/desktop/gtk/gtk/gtklabel.h`

- **Purpose**
  - Public API contract for `GtkLabel`.
- **Important symbols/configuration**
  - Type macros and forward declaration for `GtkLabel`.
  - Public constructors, text/markup/mnemonic APIs, layout controls (wrap/ellipsize/width-chars/lines/tabs), selection APIs, alignment APIs, and context-menu extension API.
  - Version guards (`GDK_AVAILABLE_IN_4_6`, `GDK_AVAILABLE_IN_4_8`) document feature introduction.
- **Dependencies**
  - Public GTK/Pango types (`GtkWidget`, `GtkJustification`, `PangoAttrList`, `PangoLayout`, `PangoTabArray`, `GMenuModel`).
- **Integration role**
  - Stable surface used by applications and bindings; maps directly onto the implementation in `gtklabel.c`.
- **Risks**
  - API breadth implies many interacting options (e.g., markup + underline + attrs + wrapping), making misuse possible.
- **Study notes**
  - Map each public setter/getter to its internal state field and recalculation path in `gtklabel.c`.

### FILE: `sources/desktop/gtk/gtk/gtklabelprivate.h`

- **Purpose**
  - Internal/private helpers for label internals not exposed in public API.
- **Important symbols/configuration**
  - Internal cursor/selection-bound getters: `_gtk_label_get_cursor_position()`, `_gtk_label_get_selection_bound()`.
  - Internal layout positioning helper: `gtk_label_get_layout_location()`.
- **Dependencies**
  - Includes public `gtklabel.h`; used by internal GTK modules (not app code).
- **Integration role**
  - Bridges `GtkLabel` internals with internal accessibility/text subsystems.
- **Risks**
  - Private headers can drift if internal assumptions change; must stay synchronized with `gtklabel.c`.
- **Study notes**
  - Track callers in accessibility code paths to understand why byte/char conversion helpers are split.

### FILE: `sources/desktop/gtk/gtk/gtklayoutchild.c`

- **Purpose**
  - Base class implementation for per-child layout metadata objects (`GtkLayoutChild`).
- **Important symbols/configuration**
  - Private state: `manager` and `widget`.
  - Construct-only properties: `layout-manager`, `child-widget`.
  - `constructed()` hard-checks required properties and logs critical errors if missing.
- **Dependencies**
  - Depends on `GtkLayoutManager` and `GtkWidget` types; plain GObject subclass.
- **Integration role**
  - Used by layout-manager subclasses to store child-specific layout properties (packing/span/etc.).
- **Risks**
  - If subclass creation path forgets mandatory construct properties, runtime criticals occur and layout behavior may degrade.
- **Study notes**
  - Verify custom layout child subclasses always call `g_object_new(... "layout-manager", ... "child-widget", ...)`.

### FILE: `sources/desktop/gtk/gtk/gtklayoutchild.h`

- **Purpose**
  - Public declaration for `GtkLayoutChild` derivable base type.
- **Important symbols/configuration**
  - `G_DECLARE_DERIVABLE_TYPE`, minimal class struct, and accessors for manager/child widget.
- **Dependencies**
  - Uses GTK core type declarations from `gtktypes.h`.
- **Integration role**
  - Extension point for layout managers exposing per-child properties.
- **Risks**
  - Minimal API means correctness relies on subclass discipline and manager-side lifecycle.
- **Study notes**
  - Read alongside `gtklayoutmanager.c` caching logic to understand object lifetime guarantees.

### FILE: `sources/desktop/gtk/gtk/gtklayoutmanager.c`

- **Purpose**
  - Abstract base implementation for widget layout policy objects (`GtkLayoutManager`).
- **Important symbols/configuration**
  - Private fields: associated `widget`, current `root`, hash table caching `child -> GtkLayoutChild`.
  - Virtual defaults: request mode heuristic (`real_get_request_mode`), no-op/root hooks, warning fallbacks for unimplemented `measure/allocate`.
  - Core APIs: `measure`, `allocate`, `get_request_mode`, `layout_changed`, `get_layout_child`.
  - Internal lifecycle hooks: `set_widget`, `set_root`, `remove_layout_child`.
- **Dependencies**
  - Tight integration with widget tree internals and auxiliary native children (`GtkPopover`, `GtkTextHandle`, tooltip window).
- **Integration role**
  - Central mediator between `GtkWidget` sizing/allocation and concrete layout subclasses; owns per-child layout-object cache.
- **Risks**
  - Reuse of one manager across multiple widgets is rejected at runtime (critical path).
  - Incorrect `create_layout_child` implementation can return wrong type/null and break layout property model.
  - Parent/manager mismatch in `get_layout_child` produces critical and null, potentially surfacing hard-to-debug UI failures.
- **Study notes**
  - Follow cache lifecycle: child add -> `get_layout_child` create/cache -> child removal -> `remove_layout_child`.
  - Inspect subclasses for proper `measure/allocate` overrides; default behavior is intentionally minimal.

### FILE: `sources/desktop/gtk/gtk/gtklayoutmanager.h`

- **Purpose**
  - Public API and subclass contract for `GtkLayoutManager`.
- **Important symbols/configuration**
  - `GtkLayoutManagerClass` virtuals: `get_request_mode`, `measure`, `allocate`, `create_layout_child`, `root`, `unroot`; plus `layout_child_type`.
  - Public methods for measuring, allocating, retrieving request mode/widget, invalidation, and per-child layout object retrieval.
- **Dependencies**
  - Exposes relationships with `GtkWidget` and `GtkLayoutChild`.
- **Integration role**
  - Defines the canonical layout extension mechanism for GTK widgets.
- **Risks**
  - Subclass ABI contract is strict; bad virtual implementations propagate directly into widget geometry behavior.
- **Study notes**
  - Use this header as checklist when reviewing any custom layout manager implementation.

### FILE: `sources/desktop/gtk/gtk/gtklayoutmanagerprivate.h`

- **Purpose**
  - Private/internal hooks for widget-side lifecycle management of layout managers.
- **Important symbols/configuration**
  - Internal functions: `gtk_layout_manager_set_widget`, `gtk_layout_manager_remove_layout_child`, `gtk_layout_manager_set_root`.
- **Dependencies**
  - Depends on public `gtklayoutmanager.h`; intended for GTK internals only.
- **Integration role**
  - Enables `GtkWidget` internals to maintain manager back-pointers and per-child cache correctness during reparent/root transitions.
- **Risks**
  - Misordered calls could leave stale root/widget pointers or stale cached layout children.
- **Study notes**
  - Audit call order in widget internals during set/unset layout manager and child removal paths.

