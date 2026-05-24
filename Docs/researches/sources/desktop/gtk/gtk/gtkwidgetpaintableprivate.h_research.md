# Research: sources/desktop/gtk/gtk/gtkwidgetpaintableprivate.h

Source group: `group-010562-8814ead83839`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtktreeexpander.c`
- **Purpose:** Implements `GtkTreeExpander`, a `GtkWidget` wrapper for expanding/collapsing `GtkTreeListRow` items in tree-like list UIs.
- **Important symbols/config:** `GtkTreeExpander` fields (`list_row`, `child`, `expander_icon`, indent/hide booleans, `expand_timer`); actions `listitem.expand|collapse|toggle-expand`; keybindings (`+`, `-`, arrows with modifiers, `Ctrl+Space`); drag auto-expand timeout (`TIMEOUT_EXPAND=500`).
- **Dependencies:** `GtkTreeListRow` API, event controllers (`GtkGestureClick`, `GtkDropControllerMotion`), accessibility state/property APIs, builtin icon widgets (`expander`/`indent` CSS nodes).
- **Integration role:** Bridges model row state to row UI/interaction and accessibility; expected to be used with `GtkListView` + non-passthrough `GtkTreeListModel`.
- **Risks:** Notify callback has string-name comparisons and mixed accessible state update targets (`self` vs `self->expander_icon`) that are easy to regress; child/sibling insertion-removal logic is order-sensitive.
- **Study notes:** Focus behavior is intentionally delegated to child first; row changes trigger full icon/indent rebuilds; hide-expander only affects visuals, not actions.

## `sources/desktop/gtk/gtk/gtktreeexpander.h`
- **Purpose:** Public API for `GtkTreeExpander`.
- **Important symbols/config:** Final type declaration; child/list-row/item getters; appearance toggles `indent-for-depth`, `indent-for-icon`, `hide-expander` with version guards (`4.6`, `4.10`).
- **Dependencies:** Includes `gtktreelistmodel.h` and `gtkwidget.h`; guarded for `<gtk/gtk.h>` inclusion discipline.
- **Integration role:** Consumer-facing contract used by list item factories and tree UIs.
- **Risks:** ABI/API versioning annotations must stay aligned with implementation behavior.
- **Study notes:** `get_item()` is convenience forwarding from current list row.

## `sources/desktop/gtk/gtk/gtktreelistmodel.c`
- **Purpose:** Implements hierarchical flattening model (`GtkTreeListModel`) plus row handle object (`GtkTreeListRow`) for expansion/collapse and navigation.
- **Important symbols/config:** Internal `TreeNode` + augmented red-black tree (`GtkRbTree`) with `TreeAugment` (`n_items`, `n_local`); properties `autoexpand`, `passthrough`, `n-items`, `item-type`; row props (`depth`, `expandable`, `expanded`, `children`, `item`).
- **Dependencies:** `GListModel` interface, private `gtkrbtreeprivate.h`, callback `GtkTreeListModelCreateModelFunc` for lazy child model creation.
- **Integration role:** Core data structure behind tree list presentation; feeds `GtkListView`, `GtkTreeExpander`, tree-aware sorter/selection stacks.
- **Risks:** Complex positional math and augment maintenance are correctness-critical; lazy `create_func` probing in `is_expandable()` may trigger side effects; collapse/expand sequencing must preserve item-changed signals.
- **Study notes:** `passthrough=FALSE` returns persistent `GtkTreeListRow`; `passthrough=TRUE` returns original items, with row retrieval via `get_row()`.

## `sources/desktop/gtk/gtk/gtktreelistmodel.h`
- **Purpose:** Public API for `GtkTreeListModel` and `GtkTreeListRow`.
- **Important symbols/config:** Type declarations, constructor with `create_func`, passthrough/autoexpand accessors, row navigation and expansion APIs.
- **Dependencies:** `gio/gio.h` (`GListModel`) and GTK base types.
- **Integration role:** Defines the canonical GTK tree-list contract used by expanders/sorters/views.
- **Risks:** `create_func` semantics (`NULL` means guaranteed leaf) are subtle and affect long-term expandability behavior.
- **Study notes:** Header documents two operational modes clearly: row-wrapper mode vs passthrough mode.

## `sources/desktop/gtk/gtk/gtktreelistrowsorter.c`
- **Purpose:** Implements `GtkTreeListRowSorter`, a `GtkSorter` that applies sibling-level sorting while preserving tree semantics.
- **Important symbols/config:** Underlying `sorter` property; key-building via custom `GtkSortKeys` subclass (`GtkTreeListRowSortKeys`), `MAX_KEY_DEPTH=8`, per-row cache with ref-counted key payloads.
- **Dependencies:** `GtkTreeListRow` parent/depth/position APIs, `GtkSorter`/`GtkSortKeys` private machinery.
- **Integration role:** Enables sorted presentation of `GtkTreeListModel` rows (typically through `GtkSortListModel`) without flattening-parent/child constraints.
- **Risks:** `is_compatible()` currently hardcoded `FALSE` (explicit FIXME), likely forcing conservative resort behavior; tie-breaking by row position is mandatory for total order and easy to break.
- **Study notes:** Comparator climbs ancestors to align depth/common parent; non-row items are ordered deterministically as fallback.

## `sources/desktop/gtk/gtk/gtktreelistrowsorter.h`
- **Purpose:** Public API for `GtkTreeListRowSorter`.
- **Important symbols/config:** Final type, constructor accepting optional base sorter, getter/setter for underlying sorter.
- **Dependencies:** `gtksorter.h` and GTK expression/sorter stack headers.
- **Integration role:** Public entrypoint for tree-aware sorting in list model pipelines.
- **Risks:** Requires non-passthrough tree model usage in practice (implementation assumes rows).
- **Study notes:** Setter triggers resort notifications through changed signals.

## `sources/desktop/gtk/gtk/gtktypebuiltins.c.template`
- **Purpose:** Codegen template for enum/flags GType registration C output.
- **Important symbols/config:** Generation markers (`BEGIN/END` blocks), placeholder tokens (`@enum_name@`, `@VALUENAME@`, etc.), one-time init with `g_once_init_enter/leave`.
- **Dependencies:** Build-time generator; runtime GLib type registration APIs.
- **Integration role:** Produces `*_get_type()` bodies used across GTK type macros.
- **Risks:** Template token mismatch can break generated compilation globally.
- **Study notes:** Uses static value tables and interned type names for efficient registration.

## `sources/desktop/gtk/gtk/gtktypebuiltins.h.template`
- **Purpose:** Header template paired with typebuiltins C generation.
- **Important symbols/config:** Generates `*_get_type()` declarations and `FOO_TYPE_BAR` macros for enums/flags.
- **Dependencies:** GLib/GObject, GDK availability macros, generator substitution tokens.
- **Integration role:** Centralizes compile-time enum type declarations consumed by public/internal headers.
- **Risks:** Availability macro/version mistakes propagate to broad API surface.
- **Study notes:** Strict direct-include guard enforces `<gtk/gtk.h>` policy.

## `sources/desktop/gtk/gtk/gtktypes.h`
- **Purpose:** Central forward-declaration header for core GTK types and shared typedefs.
- **Important symbols/config:** Forward declarations for major GTK structs; `GtkSnapshot` alias to `GdkSnapshot`; `GTK_INVALID_LIST_POSITION`.
- **Dependencies:** `gdk/gdk.h`.
- **Integration role:** Reduces include coupling and compile cost across API headers.
- **Risks:** Any incorrect forward declaration causes widespread type/ABI breakage.
- **Study notes:** This file is foundational plumbing, not behavior logic.

## `sources/desktop/gtk/gtk/gtkunixprint.h`
- **Purpose:** Unix-print umbrella header.
- **Important symbols/config:** Temporary `__GTK_UNIX_PRINT_H_INSIDE__` define and inclusion of print-related headers.
- **Dependencies:** `gtk/print/*` headers.
- **Integration role:** Convenience include entrypoint for Unix printing APIs.
- **Risks:** Mostly organizational; incorrect include guards can expose/private-scope issues.
- **Study notes:** No runtime code, purely aggregation.

## `sources/desktop/gtk/gtk/gtkurilauncher.c`
- **Purpose:** Implements async URI launching object (`GtkUriLauncher`) with portal/non-portal backends.
- **Important symbols/config:** Property `uri`; async methods `launch`/`launch_finish`; capability check `can_launch` (since 4.20); portal path (`gtk_openuri_portal_*`) vs deprecated show URI fallback.
- **Dependencies:** `GTask`, URI validation (`g_uri_is_valid`), app info resolution, display portal policy checks, dialog error domain mapping.
- **Integration role:** Modern GTK wrapper to open URIs with chooser/default handler behavior abstracted from app code.
- **Risks:** Platform branching (`#ifndef G_OS_WIN32`) and deprecated fallback path require careful maintenance; error mapping to `GTK_DIALOG_ERROR` may hide backend-specific detail.
- **Study notes:** `launch` sets `g_task_set_check_cancellable(FALSE)` and does explicit cancellation/error translation in completion callbacks.

## `sources/desktop/gtk/gtk/gtkurilauncher.h`
- **Purpose:** Public API for `GtkUriLauncher`.
- **Important symbols/config:** Type declaration; URI getter/setter; async launch API; `can_launch` availability in `4.20`.
- **Dependencies:** `Gdk`, `GtkWindow`, `GAsyncResult`/`GCancellable`.
- **Integration role:** Consumer-facing launcher API replacing ad-hoc URI-open calls.
- **Risks:** Async contract requires correct finish-call pairing by callers.
- **Study notes:** Constructor allows nullable URI but launch then fails if unset.

## `sources/desktop/gtk/gtk/gtkversion.c`
- **Purpose:** Runtime version/reporting helpers and compatibility check.
- **Important symbols/config:** `gtk_get_*_version`, `gtk_get_binary_age`, `gtk_get_interface_age`, `gtk_check_version`.
- **Dependencies:** Compile-time version macros from generated version header.
- **Integration role:** Used by modules/apps to compare compile-time vs runtime GTK compatibility.
- **Risks:** `gtk_check_version` logic is subtle (`effective_micro` and `GTK_BINARY_AGE`) and must stay aligned with release/versioning policy.
- **Study notes:** Returns static mismatch strings; `NULL` means compatible.

## `sources/desktop/gtk/gtk/gtkversion.h.in`
- **Purpose:** Template for generated public GTK version header.
- **Important symbols/config:** Macro constants (`GTK_MAJOR_VERSION`, etc.), `GTK_CHECK_VERSION` macro, declarations for runtime version functions.
- **Dependencies:** Build-system substitution (`@GTK_*@`), GDK availability annotations.
- **Integration role:** Compile-time version source used throughout API consumers.
- **Risks:** Incorrect substituted values break compatibility checks globally.
- **Study notes:** Distinguishes header version (compile-time) from library version (runtime functions).

## `sources/desktop/gtk/gtk/gtkvideo.c`
- **Purpose:** Implements `GtkVideo` widget around `GtkMediaStream` with built-in controls, overlay state icon, autoplay/loop, and optional graphics offload.
- **Important symbols/config:** Properties `autoplay`, `file`, `loop`, `media-stream`, `graphics-offload`; template children from `/org/gtk/libgtk/ui/gtkvideo.ui`; hide/reveal timers for controls/cursor (3s); fullscreen-aware cursor hiding.
- **Dependencies:** `GtkMediaStream`/`GtkMediaFile`, `GtkMediaControls`, `GtkPicture`, `GtkRevealer`, `GtkGraphicsOffload`, motion/gesture callbacks.
- **Integration role:** High-level embeddable media playback widget for previews/inline playback.
- **Risks:** Lifecycle transitions (`realize/map/unmap/unrealize/hide`) and stream handoff are state-heavy; incorrect timer/source cleanup can leak UI state; loop property only applied on stream set (not retroactively obvious).
- **Study notes:** `set_file()` creates a new `GtkMediaFile` stream and delegates to `set_media_stream()`; overlay icon reflects no media/error/ended/ready-to-play states.

## `sources/desktop/gtk/gtk/gtkvideo.h`
- **Purpose:** Public API for `GtkVideo`.
- **Important symbols/config:** Constructors for stream/file/filename/resource; stream/file setters/getters; autoplay/loop toggles; graphics offload accessors (`since 4.14`).
- **Dependencies:** `GtkMediaStream`, `GFile`, `GtkGraphicsOffloadEnabled`.
- **Integration role:** App-facing API for simple video playback in GTK.
- **Risks:** API consumers may assume full media-player features that widget intentionally does not provide.
- **Study notes:** Resource/filename APIs are convenience wrappers over file-based path.

## `sources/desktop/gtk/gtk/gtkviewport.c`
- **Purpose:** Implements `GtkViewport`, a scrollable container for non-scrollable children.
- **Important symbols/config:** Child pointer, horizontal/vertical `GtkAdjustment`, `GtkScrollablePolicy`, `scroll-to-focus` property (default TRUE), `gtk_viewport_scroll_to()` API.
- **Dependencies:** `GtkScrollable` interface, adjustment animation/private helpers, focus tracking via `GtkRoot::notify::focus-widget`, geometry via `gtk_widget_compute_bounds`.
- **Integration role:** Adapts arbitrary widgets into scroll contexts; used under scrolled windows and keyboard-focus workflows.
- **Risks:** RTL adjustment conversion and size-allocation math are easy sources of off-by-one/visual drift; focus-change signal wiring must match root lifecycle to avoid stale handlers.
- **Study notes:** Child allocation is negative-offset by adjustment value; `scroll_to_focus` can auto-scroll focused descendants into view.

## `sources/desktop/gtk/gtk/gtkviewport.h`
- **Purpose:** Public API for `GtkViewport`.
- **Important symbols/config:** Type macros, constructor with optional adjustments, `scroll_to_focus` getters/setters, child setters/getters, `scroll_to` (`since 4.12`).
- **Dependencies:** `GtkWidget`, `GtkScrollInfo`.
- **Integration role:** External contract for viewport configuration and programmatic scrolling.
- **Risks:** Uses legacy-style type macros/manual typedef pattern (not `G_DECLARE_FINAL_TYPE`), so consistency with C impl is important.
- **Study notes:** Includes autoptr cleanup definition.

## `sources/desktop/gtk/gtk/gtkwidget.h`
- **Purpose:** Core public widget base class API and class vfunc table.
- **Important symbols/config:** `GtkWidget`/`GtkWidgetClass` declarations, focus/layout/lifecycle/snapshot vfuncs, huge function surface for geometry, input, actions, templates, CSS, accessibility, traversal.
- **Dependencies:** GDK/GSK/Pango/Graphene/GTK enums and many peer GTK headers.
- **Integration role:** Primary abstraction every GTK widget/container derives from; foundational to all higher-level files in this group.
- **Risks:** Extremely high API surface; small signature/annotation mistakes have broad ABI consequences; contains deprecated APIs that require careful migration handling.
- **Study notes:** Key for understanding how custom widgets like `GtkTreeExpander`, `GtkVideo`, and `GtkViewport` plug into lifecycle and focus systems.

## `sources/desktop/gtk/gtk/gtkwidgetfocus.c`
- **Purpose:** Internal focus navigation/sorting engine for directional and tab focus moves among children.
- **Important symbols/config:** `gtk_widget_focus_sort`, `gtk_widget_focus_move`; geometric comparators (`tab_sort_func`, `axis_compare`); direction-specific sorters (`focus_sort_left_right`, `focus_sort_up_down`, `focus_sort_tab`).
- **Dependencies:** Internal widget private APIs (`_gtk_widget_*`), layout manager/orientation checks (`GtkBoxLayout`, `GtkOrientable`), bounds computation.
- **Integration role:** Shared keyboard focus behavior used across widget hierarchies for predictable navigation.
- **Risks:** Geometric heuristics (overlap filters, center-point comparisons) can produce edge-case focus jumps; repeated bounds computations may be costly in very dense UI trees.
- **Study notes:** Special-cases box layout to align tab direction with container orientation.

## `sources/desktop/gtk/gtk/gtkwidgetpaintable.c`
- **Purpose:** Implements `GtkWidgetPaintable`, a `GdkPaintable` that mirrors/snapshots widget visuals and size.
- **Important symbols/config:** Observed `widget`; `current_image` vs `pending_image`; idle coalescing (`pending_update_cb`) for image updates; recursion guard via `snapshot_count`.
- **Dependencies:** `GdkPaintable` interface, widget private render node access, `gtk_render_node_paintable_new`, snapshot APIs.
- **Integration role:** Lets widget content be reused as paintable (e.g., in `GtkPicture`) while reacting to widget invalidations.
- **Risks:** Relies on widget private internals and paintable list bookkeeping in `widget->priv`; incorrect update/snapshot sequencing can cause stale frames or recursion artifacts.
- **Study notes:** Does not ref observed widget (avoids cycles), so lifecycle coupling is intentionally loose and managed via widget-side paintable list.

## `sources/desktop/gtk/gtk/gtkwidgetpaintable.h`
- **Purpose:** Public API for `GtkWidgetPaintable`.
- **Important symbols/config:** Final type declaration; constructor; get/set observed widget.
- **Dependencies:** `gtktypes.h` and `GdkPaintable`-compatible types.
- **Integration role:** Public entrypoint for widget-to-paintable adaptation.
- **Risks:** Caller must understand that observed widget ownership is not transferred/ref-cycled.
- **Study notes:** Minimal surface by design; behavior complexity is in C implementation.

## `sources/desktop/gtk/gtk/gtkwidgetpaintableprivate.h`
- **Purpose:** Private internal extensions for `GtkWidgetPaintable`.
- **Important symbols/config:** Internal update and snapshot-depth APIs: `gtk_widget_paintable_update_image`, `push_snapshot_count`, `pop_snapshot_count`.
- **Dependencies:** Internal GTK sources that trigger paintable refreshes.
- **Integration role:** Connects widget render lifecycle to deferred paintable image refresh.
- **Risks:** Private API misuse can unbalance snapshot count or flood updates.
- **Study notes:** Indicates explicit recursion/refresh management strategy used by GTK internals.

