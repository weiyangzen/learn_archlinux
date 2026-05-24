# Research: sources/desktop/gtk/gtk/deprecated/gtkshortcutsshortcutprivate.h

Source group: `group-010578-1b58a84cdb1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshortcutsshortcut.c`
- Purpose: Implements `GtkShortcutsShortcut`, a deprecated `GtkWidget` representing one shortcut/gesture row inside `GtkShortcutsWindow`.
- Important symbols/config: GObject properties (`accelerator`, `icon`, `title`, `subtitle`, `direction`, `shortcut-type`, `action-name`, size-group internals), enum-driven defaults via `GtkShortcutType`, custom measure/snapshot/size_allocate, deprecation marker (4.18, removed in GTK 5).
- Dependencies: `GtkBox`, `GtkImage`, `GtkLabel`, `GtkShortcutLabel`, `GtkSizeGroup`, `GtkWindow`/`GtkApplication` for action accel lookup, i18n `_()`.
- Integration role: Leaf item in shortcuts UI tree; can auto-populate icon/subtitle for known gestures and resolve dynamic accelerator strings from application actions.
- Risks: Property interplay (`icon_set`/`subtitle_set` suppressing auto defaults) can cause stale UI if toggled incorrectly; action-name update depends on external window/app wiring; internal-only size-group properties should not be app-mutated.
- Study notes: Track `gtk_shortcuts_shortcut_update_accel()` call chain from window-level key updates; verify gesture icon names exist in theme resources.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshortcutsshortcut.h`
- Purpose: Public API declaration for deprecated `GtkShortcutsShortcut` type and `GtkShortcutType` enum.
- Important symbols/config: Type macros, opaque structs, enum values for accelerator/gesture variants, autoptr cleanup macro.
- Dependencies: `gdk/gdk.h` and GTK include-guard policy.
- Integration role: Defines ABI surface consumed by builders/apps and by deprecated shortcuts window stack.
- Risks: Enum may gain values over time (not exhaustive assumptions); deprecated API removal in GTK 5 affects consumers.
- Study notes: Match enum handling in implementation switches for future-proof default branches.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshortcutsshortcutprivate.h`
- Purpose: Private/internal declaration exposing `gtk_shortcuts_shortcut_update_accel()`.
- Important symbols/config: Internal helper taking `GtkShortcutsShortcut*` + `GtkWindow*`.
- Dependencies: public shortcut header + `gtkwindow.h`.
- Integration role: Bridge used by shortcuts window to refresh displayed accelerators from action mappings.
- Risks: Internal header usage outside GTK internals would couple to unstable API.
- Study notes: Confirm only deprecated shortcuts window internals call this.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshortcutswindow.c`
- Purpose: Implements deprecated `GtkShortcutsWindow`, a full window for browsing/searching app shortcuts and gestures.
- Important symbols/config: Properties (`section-name`, `view-name`), action signals (`close`, `search`) with keybindings (`Esc`, `Ctrl+F`/`Meta+F` on macOS), internal stacks (`stack`, `title_stack`), search keyword hash tables and dedupe hash, buildable interface override for section children.
- Dependencies: Broad widget stack (`GtkStack`, `GtkSearchBar`, `GtkListBox`, `GtkPopover`, `GtkHeaderBar`, `GtkShortcutsSection/Group/Shortcut`, `GtkSizeGroup`), i18n, window key-change hooks.
- Integration role: Container/controller coordinating sections, search index generation from shortcut leaves, view filtering, and action-accelerator refresh propagation.
- Risks: Search keyword key uses `"%s-%s-%s"` with nullable pieces (potential weak dedupe semantics); recursive traversal/indexing relies on current child hierarchy; deprecated lifecycle means limited forward maintenance.
- Study notes: Review `gtk_shortcuts_window_add_search_item()` and `gtk_shortcuts_window__entry__changed()` for performance/edge-case behavior on large trees.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshortcutswindow.h`
- Purpose: Public API for deprecated `GtkShortcutsWindow`.
- Important symbols/config: Type macros, `gtk_shortcuts_window_add_section()` (since 4.14, deprecated 4.18), autoptr cleanup.
- Dependencies: `gtkwindow.h`, deprecated `gtkshortcutssection.h`.
- Integration role: External entry point to add sections programmatically when not using `GtkBuilder`.
- Risks: Consumer migration needed before GTK 5 removal.
- Study notes: Ensure callers do not use `gtk_window_set_child()` directly for sections.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshortcutswindowprivate.h`
- Purpose: Internal header exposing `gtk_shortcuts_window_set_window()`.
- Important symbols/config: Binds shortcuts window to a real `GtkWindow` for action accelerator resolution.
- Dependencies: public shortcuts window header.
- Integration role: Enables internal linking between help window and app window key/action state.
- Risks: Internal-only API stability not guaranteed.
- Study notes: Follow usages around keymap change events.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshow.c`
- Purpose: Deprecated URI-launching helpers (`gtk_show_uri*`) with platform-specific async backends.
- Important symbols/config: `gtk_show_uri_full`, `_finish`, sync wrapper `gtk_show_uri`; Win32 branch (`gtk_show_uri_win32`), Android JNI/intent branch, generic GIO launch branch with exported parent handle (`PARENT_WINDOW_ID`).
- Dependencies: GDK/GTK windowing, `GTask`, `GAppInfo`, `GtkAlertDialog`, platform internals (Android JNI cache helpers).
- Integration role: Compatibility layer for launching external URI handlers while preserving parenting/cancellation semantics.
- Risks: Platform branches differ substantially; Android path assumes native parent/toplevel casting; deprecated in favor of `GtkUriLauncher`/`GtkFileLauncher`.
- Study notes: If debugging launch issues, isolate by platform macro path first.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkshow.h`
- Purpose: Public declarations for deprecated URI show APIs.
- Important symbols/config: Deprecation macros point to `gtk_uri_launcher_launch`.
- Dependencies: `gtkwindow.h`, async Gio types via includes chain.
- Integration role: ABI for legacy callers.
- Risks: API replacement required for GTK 5+ compatibility.
- Study notes: Migration target is launcher objects, not these free functions.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkstatusbar.c`
- Purpose: Implements deprecated `GtkStatusbar` message stack widget.
- Important symbols/config: Internal message struct (`text`, `context_id`, `message_id`), context-id registry via object data keys, signals `text-pushed`/`text-popped`, template-bound UI (`gtkstatusbar.ui`), push/pop/remove/remove_all APIs.
- Dependencies: `GtkLabel`, template/builder internals, `GSList`, marshalers.
- Integration role: Provides simple stack-based status messaging with per-context grouping semantics.
- Risks: Linear-list operations can degrade with many messages; context-description string keying is ad hoc; deprecated removal in GTK 5.
- Study notes: Understand top-of-stack display semantics vs context-specific removals (`pop` removes first matching context).

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkstatusbar.h`
- Purpose: Public API for deprecated status bar.
- Important symbols/config: Constructor and stack-manipulation methods (`get_context_id`, `push`, `pop`, `remove`, `remove_all`), type macros.
- Dependencies: `gtkwidget.h`.
- Integration role: Legacy app-facing interface.
- Risks: All primary APIs deprecated since 4.10; consumers should plan replacement patterns.
- Study notes: Keep message-id if using `remove`; context-only `pop` behavior differs.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkstylecontext.c`
- Purpose: Implements deprecated `GtkStyleContext` behavior around CSS node/cascade/state querying and mutation.
- Important symbols/config: Private fields (`display`, `cascade`, `cssnode`, `saved_nodes`), property `display`, provider add/remove, state/class/scale/display setters, save/restore stack via transient CSS nodes, style query helpers (`get_color/border/padding/margin`, `lookup_color`, `to_string`), internal cursor-color getter.
- Dependencies: GTK CSS internals (`GtkCssNode`, `GtkStyleCascade`, `GtkCssValue`, settings cascade), GDK display/settings.
- Integration role: Legacy adapter over GTK CSS engine, now largely superseded by widget-level APIs.
- Risks: Save/restore pairing errors produce warnings; internal cascade customization logic is subtle; heavy dependence on private CSS internals and deprecated rendering model.
- Study notes: For migration, map each function to widget-level replacement where available (`add_css_class`, `get_state_flags`, etc.).

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkstylecontext.h`
- Purpose: Public declaration of deprecated `GtkStyleContext` API.
- Important symbols/config: Class struct with reserved slots, deprecated mutation/query methods, print flags enum.
- Dependencies: CSS, border, style provider, GTK type headers.
- Integration role: Legacy style API surface for bindings/apps.
- Risks: Many methods explicitly “no replacement” or removed in GTK 5.
- Study notes: Treat as compatibility layer only; avoid new usage.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkstylecontextprivate.h`
- Purpose: Internal style-context helpers used by GTK core.
- Important symbols/config: Constructors/accessors for node-backed contexts, style lookup/peek helpers, save-to-node, cursor-color helper.
- Dependencies: private CSS/style headers.
- Integration role: Connects widget/style engine internals beyond public API.
- Risks: Tight coupling to private structs/layout; not stable for external consumers.
- Study notes: Useful entry points for tracing style resolution from widgets to CSS values.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreedatalist.c`
- Purpose: Shared low-level storage/sort helper for deprecated `GtkTreeStore`/`GtkListStore`.
- Important symbols/config: `GtkTreeDataList` allocation/free, type validation whitelist, GValue<->node conversion, typed copy semantics, default compare function by column fundamental type, sort-header list management.
- Dependencies: GType/GValue, boxed/object/variant memory ownership rules, tree model interfaces.
- Integration role: Core utility layer for typed cell storage and per-column sorting callbacks.
- Risks: Manual ownership handling is error-prone (string/object/boxed/variant branches); compare fallback warns and returns false-ish value on unsupported types.
- Study notes: Memory correctness depends on matching column headers/types exactly during free/copy/set.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreedatalistprivate.h`
- Purpose: Private declarations for tree data list and sort-header internals.
- Important symbols/config: `GtkTreeDataList` union payload, `GtkTreeDataSortHeader`, helper prototypes.
- Dependencies: deprecated tree model/sortable headers.
- Integration role: Shared contract between store implementations and helper C file.
- Risks: Internal ABI assumptions on union layout/type mapping.
- Study notes: Keep fundamental-type mapping aligned with implementation switch statements.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreednd.c`
- Purpose: Implements deprecated tree-model drag-and-drop interfaces and row drag payload helpers.
- Important symbols/config: Interface type registration for `GtkTreeDragSource`/`GtkTreeDragDest`, wrappers for iface vfuncs, boxed `GtkTreeRowData` (`model` + serialized path), helpers `gtk_tree_create_row_drag_content()` and `gtk_tree_get_row_drag_data()`.
- Dependencies: `GtkTreeModel`, `GtkTreePath`, `GdkContentProvider`, GObject boxed-type system.
- Integration role: High-level DND contract for tree views/models before widget-based DND patterns.
- Risks: Payload stores model pointer + string path; validity depends on model lifetime and path still resolving logically; deprecated replacement is widget DnD (`GtkDragSource`/`GtkDropTarget`).
- Study notes: DND operations rely on model implementations robustly handling stale paths.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreednd.h`
- Purpose: Public declarations for deprecated tree DND interfaces/helpers.
- Important symbols/config: Interface structs/vfunc signatures, `GTK_TYPE_TREE_ROW_DATA` boxed type, drag/drop helper APIs, deprecation replacement annotations.
- Dependencies: deprecated `gtktreemodel.h`.
- Integration role: ABI contract for tree models implementing drag source/destination.
- Risks: Interface-vfunc requirements are strict for wrappers that `g_return` if missing.
- Study notes: Verify iface implementations provide required callbacks (`drag_data_get`, `drag_data_delete`, etc.).

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreemodel.c`
- Purpose: Core deprecated `GtkTreeModel` interface implementation helpers, `GtkTreePath`/`GtkTreeIter`/`GtkTreeRowReference` boxed types, traversal and signal plumbing.
- Important symbols/config: Interface signal setup (`row-changed/inserted/deleted/reordered/...`), custom marshalers updating row refs before default handlers, path API (parse/serialize/navigation), iter wrappers, varargs value retrieval, depth-first foreach, row-reference bookkeeping via proxy object data key.
- Dependencies: GObject signals/closures/marshalers, tree view internals, GLib containers, path/iter boxed types.
- Integration role: Foundational compatibility layer used by all legacy tree/list models and views for navigation, mutation notifications, and stable row references.
- Risks: Row-reference correctness is subtle and signal-order dependent; varargs getters are type/column misuse-prone; deprecated API has large surface area with many legacy edge cases.
- Study notes: For debugging model/view inconsistencies, inspect emitted signal sequence and row-reference update paths first.

