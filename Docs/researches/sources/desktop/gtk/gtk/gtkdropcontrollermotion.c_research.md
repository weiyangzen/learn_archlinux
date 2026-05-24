# Research: sources/desktop/gtk/gtk/gtkdropcontrollermotion.c

Source group: `group-010521-9fd3870d86e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkdirectorylist.c`
- **Purpose:** Implements `GtkDirectoryList`, a `GListModel` over async `GFile` directory enumeration, with optional live monitoring for filesystem changes.
- **Important symbols/config:** `FILES_PER_QUERY` batching; properties (`attributes`, `file`, `io-priority`, `loading`, `error`, `monitored`, `item-type`, `n-items`); `QueuedEvent` + `GQueue` for ordered monitor-event handling; `GSequence *items` storing `GFileInfo`.
- **Dependencies:** GIO async APIs (`g_file_enumerate_children_async`, `g_file_enumerator_next_files_async`, `GFileMonitor`), GLib containers/signals, `GListModel` interface.
- **Integration role:** Data source for list widgets (`GtkListView` etc.), exposing `GFileInfo` with `"standard::file"` attribute attached so consumers can retrieve actual `GFile`.
- **Risks:** Async callbacks note “invalid if cancelled”; event queue correctness relies on ordering + info fetch completion; monitoring and loading share `cancellable`, so cancellation interactions can be subtle; item ordering is intentionally undefined.
- **Study notes:** Key flow is `set_file/set_attributes` -> `start_loading` -> enumerator callbacks; monitoring path uses `directory_changed` -> queued events -> `handle_events` for serialized mutations and `items-changed` emission.

## `sources/desktop/gtk/gtk/gtkdirectorylist.h`
- **Purpose:** Public API declaration for `GtkDirectoryList`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GtkDirectoryList, ...)`; constructor `gtk_directory_list_new`; setters/getters for file, attributes, io priority, loading/error state, monitoring.
- **Dependencies:** `gio/gio.h`, `gdk/gdk.h` (availability macros).
- **Integration role:** Stable API boundary exposing asynchronous directory model behavior to applications.
- **Risks:** API is nullable-heavy (`file`, `attributes`, `error`), so callers must handle empty/unloaded/error states explicitly.
- **Study notes:** Maps directly to `.c` properties and lifecycle; good entry for understanding supported knobs without internals.

## `sources/desktop/gtk/gtk/gtkdragicon.c`
- **Purpose:** Implements `GtkDragIcon`, a widget/root/native used as drag visual during DnD.
- **Important symbols/config:** `GtkDragIcon` stores `surface`, `renderer`, `child`; `gtk_drag_icon_get_for_drag` uses `qdata` to keep one icon per `GdkDrag`; `PROP_CHILD`; helper constructors (`set_from_paintable`, `create_widget_for_value`).
- **Dependencies:** GTK widget/native/root internals, GDK drag surface APIs, GSK renderer, helper widgets (`GtkPicture`, `GtkImage`, `GtkLabel`, color swatch, text util, render-node paintable).
- **Integration role:** Bridge between `GtkDragSource` and visual feedback, including default icon generation based on content value types.
- **Risks:** Realize/unrealize lifecycle must keep `surface`/renderer/signal hookups consistent; no input targeting (`can_target = FALSE`); default-widget creation may fail for unsupported value types.
- **Study notes:** `create_widget_for_value` is a key extension point to understand GTK’s built-in default drag icon heuristics.

## `sources/desktop/gtk/gtk/gtkdragicon.h`
- **Purpose:** Public API for drag icon retrieval/customization.
- **Important symbols/config:** `gtk_drag_icon_get_for_drag`, `gtk_drag_icon_set_child/get_child`, `gtk_drag_icon_set_from_paintable`, `gtk_drag_icon_create_widget_for_value`.
- **Dependencies:** `GdkDrag`, `GdkPaintable`, `GtkWidget`.
- **Integration role:** Lets drag initiators customize icon content and hotspot behavior.
- **Risks:** Child ownership/parenting rules apply; callers should avoid reparenting widgets unexpectedly.
- **Study notes:** Thin declaration layer; behavior details live in `.c`.

## `sources/desktop/gtk/gtk/gtkdragsource.c`
- **Purpose:** Implements `GtkDragSource` event controller that initiates DnD operations.
- **Important symbols/config:** `MIN_TIME_TO_DND` debounce; properties `content`, `actions`; signals `prepare`, `drag-begin`, `drag-end`, `drag-cancel`; internal drag state (`start_x/y`, `timeout_id`, `drag`, optional custom icon paintable/hotspot).
- **Dependencies:** Gesture/event-controller stack (`GtkGestureSingle`), GDK drag APIs (`gdk_drag_begin`, `GdkContentProvider`), `GtkDragIcon` for icon setup.
- **Integration role:** Primary source-side DnD controller attached to widgets; coordinates threshold/time checks, content preparation, drag lifecycle callbacks.
- **Risks:** MOVE action requires consumer cleanup on `drag-end`; timeout + threshold logic can affect UX if misconfigured; content/provider must be valid at drag begin.
- **Study notes:** Central path is gesture begin/update -> `gtk_drag_source_drag_begin`; default icon fallback chain is custom paintable -> value-derived widget -> generic file icon.

## `sources/desktop/gtk/gtk/gtkdragsource.h`
- **Purpose:** Public API for `GtkDragSource`.
- **Important symbols/config:** Constructor; content/actions setters/getters; icon setter; drag cancel/get current drag; integer-threshold helper.
- **Dependencies:** GTK widgets + GDK DnD types.
- **Integration role:** Application-facing interface for source-side DnD configuration and control.
- **Risks:** Header still uses classic type macros (not `G_DECLARE_FINAL_TYPE`), so style differs from newer headers but functionally fine.
- **Study notes:** Public threshold helper is int-based; double variant is private.

## `sources/desktop/gtk/gtk/gtkdragsourceprivate.h`
- **Purpose:** Internal declaration for `gtk_drag_check_threshold_double`.
- **Important symbols/config:** One private helper signature with `double` coordinates.
- **Dependencies:** `gtkdragsource.h`.
- **Integration role:** Used internally by drag gesture update path for subpixel/event precision.
- **Risks:** Private ABI; external users should not depend on it.
- **Study notes:** Mirrors public int-threshold logic.

## `sources/desktop/gtk/gtk/gtkdrawingarea.c`
- **Purpose:** Implements `GtkDrawingArea`, a simple custom-drawing widget driven by a Cairo draw callback.
- **Important symbols/config:** Private fields `content_width/height`, `draw_func`, user-data + destroy notifier; properties `content-width`, `content-height`; `resize` signal; snapshot path uses `gtk_snapshot_append_cairo`.
- **Dependencies:** GTK widget measurement/allocation/snapshot pipeline, Cairo, GObject property/signal system.
- **Integration role:** Minimal rendering surface for app-defined drawing inside GTK scene graph.
- **Risks:** Draw callback must not mutate widget state during snapshot stage; zero content size can make widget effectively disappear; user-data lifetime depends on proper destroy notify.
- **Study notes:** Size negotiation is purely requested content dimensions; actual draw size comes from allocated widget size.

## `sources/desktop/gtk/gtk/gtkdrawingarea.h`
- **Purpose:** Public API for `GtkDrawingArea`.
- **Important symbols/config:** Legacy type macros/struct declarations; `GtkDrawingAreaDrawFunc`; content width/height setters/getters; draw func setter.
- **Dependencies:** `GtkWidget`, Cairo types in callback.
- **Integration role:** App entry point for Cairo-based custom drawing without subclassing.
- **Risks:** Callback contract forbids side-effectful GTK mutations while drawing.
- **Study notes:** Header docs clearly encode lifecycle expectations (`queue_draw`, focus/event-controller notes).

## `sources/desktop/gtk/gtk/gtkdrop.c`
- **Purpose:** Internal helper state machine (`GtkDrop`) attached to `GdkDrop` via qdata to enforce drag-status response discipline per event.
- **Important symbols/config:** Flags `waiting` and `active`; API `gtk_drop_begin_event`, `gtk_drop_end_event`, `gtk_drop_status`.
- **Dependencies:** `GdkDrop`, `GdkEventType`, qdata/quark storage.
- **Integration role:** Shared utility used by drop controllers to ensure each enter/motion gets one `gdk_drop_status` decision (or default rejection).
- **Risks:** Assertion-heavy debug checks require correct begin/end pairing; misuse can trip assertions in development builds.
- **Study notes:** Small but central for correctness of synchronous drop-status protocol.

## `sources/desktop/gtk/gtk/gtkdropcontrollermotion.c`
- **Purpose:** Implements `GtkDropControllerMotion`, a DnD-motion-only controller (no data acceptance).
- **Important symbols/config:** Signals `enter`, `leave`, `motion`; read-only properties `contains-pointer`, `drop`, `is-pointer`; crossing-based focus updates.
- **Dependencies:** `GtkEventController`, crossing metadata (`GtkCrossingData`), GDK drag motion events.
- **Integration role:** Lightweight UI reaction layer (hover/highlight/switch tabs) during DnD without full drop handling.
- **Risks:** Property/signal ordering is deliberate (leave before updates, enter after updates); consumers relying on timing should follow documented order.
- **Study notes:** Uses `GTK_CROSSING_DROP` path only; regular pointer motion controller remains separate.

## `sources/desktop/gtk/gtk/gtkdropcontrollermotion.h`
- **Purpose:** Public API for motion-only DnD controller.
- **Important symbols/config:** Constructor and getters for pointer containment and current `GdkDrop`.
- **Dependencies:** `GdkDrop`, `GtkEventController`.
- **Integration role:** App-facing way to monitor DnD pointer traversal.
- **Risks:** No accept/drop API here by design; must combine with `GtkDropTarget`/`GtkDropTargetAsync` when accepting data.
- **Study notes:** Classic macro-based type declarations.

## `sources/desktop/gtk/gtk/gtkdropdown.c`
- **Purpose:** Implements `GtkDropDown` combo-box style selection widget with popup list, optional search, and customizable factories.
- **Important symbols/config:** Core state (`model`, `selection`, `filter_model`, `popup_selection`, factories, expression, search flags/mode); properties for model/factories/selection/search/expression/arrow; `activate` action signal; template-bound UI (`gtkdropdown.ui`).
- **Dependencies:** List widget stack (`GtkListView`, `GtkSelectionModel`, `GtkFilterListModel`, `GtkStringFilter`), `GtkPopover`, `GtkExpression`, template/builder internals.
- **Integration role:** High-level selection control bridging model-driven list infrastructure with button+popover UX and accessibility combo-box semantics.
- **Risks:** Multiple synchronized selections (`selection` vs `popup_selection`) and filter reset logic are subtle; expression must evaluate to string for search/default factory; default factory flags (`uses_default_*`) are easy to misread.
- **Study notes:** Key flows are model replacement, selection sync, and default factory bind/unbind logic (checkmark visibility + expression/string extraction).

## `sources/desktop/gtk/gtk/gtkdropdown.h`
- **Purpose:** Public API for `GtkDropDown`.
- **Important symbols/config:** Constructor variants, model/selection APIs, factory/list/header factory APIs, expression/search controls, arrow visibility, search match mode.
- **Dependencies:** `GtkExpression`, `GtkStringFilterMatchMode`, `GListModel`.
- **Integration role:** Stable interface for configuring data mapping and popup behavior.
- **Risks:** Feature availability is version-gated (`4.6`, `4.12`); callers need compatibility guards when targeting older GTK 4 minors.
- **Study notes:** Cleanly reflects modern extensibility points (header factory and search mode are newer additions).

## `sources/desktop/gtk/gtk/gtkdropprivate.h`
- **Purpose:** Private header for drop-status coordination helpers.
- **Important symbols/config:** `gtk_drop_begin_event`, `gtk_drop_end_event`, `gtk_drop_status`.
- **Dependencies:** `gdk/gdk.h`.
- **Integration role:** Shared internal contract used by drop target controllers.
- **Risks:** Not public API; external reliance would be fragile.
- **Study notes:** Pairs directly with `gtkdrop.c` tiny state machine.

## `sources/desktop/gtk/gtk/gtkdroptarget.c`
- **Purpose:** Implements synchronous `GtkDropTarget` controller that reads dropped data into `GValue` and emits high-level accept/enter/motion/leave/drop signals.
- **Important symbols/config:** Properties `actions`, `formats`, `preload`, `value`, `current-drop` (`drop` deprecated alias); state flags `entered`, `dropping`; `gtk_drop_target_load[_local]` async/local value acquisition; `gtk_drop_target_reject`.
- **Dependencies:** `GtkEventController` crossing/event handling, GDK drop/content-format APIs, internal `gtk_drop_status` helper.
- **Integration role:** Default target-side DnD API for typed data transfers; manages widget `DROP_ACTIVE` state and final `gdk_drop_finish`.
- **Risks:** Sync-style abstraction over potentially async reads can surprise users; preload may trigger expensive transfers while hovering; action returned by handlers must be unique (warnings otherwise).
- **Study notes:** Lifecycle: crossing-in -> `accept` -> `enter/motion` status updates -> `drop-start` -> load value -> emit `drop` -> finish action -> cleanup.

## `sources/desktop/gtk/gtk/gtkdroptarget.h`
- **Purpose:** Public API for `GtkDropTarget`.
- **Important symbols/config:** Constructor by `GType` + actions, gtype list setters/getters, formats/actions/preload accessors, current-drop/value getters, reject API.
- **Dependencies:** `GdkContentFormats`, `GdkDrop`, `GValue`.
- **Integration role:** Application-facing synchronous drop target configuration.
- **Risks:** Deprecated `get_drop` remains for compatibility; prefer `get_current_drop`.
- **Study notes:** Supports single-type quick path (`new`) and multi-type explicit path (`set_gtypes`).

## `sources/desktop/gtk/gtk/gtkdroptargetasync.c`
- **Purpose:** Implements `GtkDropTargetAsync`, a lower-level async drop controller with explicit `GdkDrop` handling.
- **Important symbols/config:** Properties `actions`, `formats`; signals `accept`, `drag-enter`, `drag-motion`, `drag-leave`, `drop`; internal `rejected` flag and `gtk_drop_target_async_reject_drop`.
- **Dependencies:** `GtkEventController`, GDK drop internals/events, internal `gtk_drop_status` helper.
- **Integration role:** Advanced DnD target path for apps needing custom async transfer handling and explicit `gdk_drop_finish` timing.
- **Risks:** Handler must call `gdk_drop_finish` after data transfer; rejection/state management is manual and easier to misuse than `GtkDropTarget`; active state can desync if app forgets finish/reject semantics.
- **Study notes:** Compared to `GtkDropTarget`, this class does not load into `GValue`; it exposes raw `GdkDrop` throughout.

## `sources/desktop/gtk/gtk/gtkdroptargetasync.h`
- **Purpose:** Public API for async drop target controller.
- **Important symbols/config:** Constructor with `GdkContentFormats` and actions; formats/actions setters/getters; `reject_drop`.
- **Dependencies:** `GtkWidget` and GDK DnD types.
- **Integration role:** Public advanced alternative to synchronous `GtkDropTarget`.
- **Risks:** API is intentionally lower-level; caller owns more lifecycle and data-transfer correctness.
- **Study notes:** Best paired with GDK async read APIs in drop handlers.

