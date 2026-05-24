# Research: sources/desktop/mutter/src/x11/meta-x11-selection-output-stream-private.h

Source group: `group-011723-bd4b87f5c5a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/x11/meta-x11-event-source.c`
- Purpose: Implements a custom `GSource` that integrates X11 event delivery into GLib main loop polling.
- Important symbols/configuration: `MetaX11EventSource` (`GPollFD`, `Display*`), `meta_x11_event_source_prepare/check/dispatch`, `meta_x11_event_source_funcs`, poll on `ConnectionNumber(xdisplay)`.
- Dependencies: GLib main loop APIs and Xlib (`XFlush`, `XEventsQueued`, `XPending`, `XNextEvent`).
- Integration role: Feeds raw `XEvent` values into a callback typed as `MetaX11EventFunc`; used as central ingress path for X11 event processing.
- Risks: Dispatch loop processes all pending events in one go, so heavy event bursts can starve other sources; callback return value controls source lifetime, so misuse can silently stop event handling.
- Study notes: `prepare()` flushes before queue check, which ensures outgoing requests are pushed before deciding sleep behavior.

### `sources/desktop/mutter/src/x11/meta-x11-event-source.h`
- Purpose: Public interface for the X11 event `GSource`.
- Important symbols/configuration: `MetaX11EventFunc` callback type and `meta_x11_event_source_new(Display*)`.
- Dependencies: `<glib.h>`, `<X11/Xlib.h>`.
- Integration role: Provides the contract used by display/event-loop setup code to attach X11 polling to GLib.
- Risks: Minimal surface; correctness mostly depends on caller passing valid `Display*` and callback semantics.

### `sources/desktop/mutter/src/x11/meta-x11-frame.c`
- Purpose: Server-side decoration (frame) lifecycle and frame-related X11 event/property handling for managed X11 windows.
- Important symbols/configuration: `meta_window_ensure_frame`, `meta_window_x11_set_frame_xwindow`, `meta_window_destroy_frame`, border cache (`meta_frame_query_borders/calc_borders/clear_cached_borders`), `EVENT_MASK`, frame sync counter, opaque region handling.
- Dependencies: Xlib/XShape, compositor APIs, stack tracker, window coordinate conversion helpers, property reload (`window-props`), sync-counter subsystem.
- Integration role: Bridges core `MetaWindow` state with real X11 reparented frame windows; coordinates map/unmap/reparent side effects, focus restoration, stack bookkeeping, and frame client process launch.
- Risks: Reparent/map sequencing is fragile; error-trap paths must unregister frame mappings to avoid duplicated logical windows in stack state. Border cache invalidation mistakes can cause incorrect geometry/shape.
- Study notes: Property updates for `_NET_WM_SYNC_REQUEST_COUNTER` and `_NET_WM_OPAQUE_REGION` can originate from frame window, not just client window.

### `sources/desktop/mutter/src/x11/meta-x11-frame.h`
- Purpose: Frame data structure and API for frame lifecycle, geometry, event handling, and sync integration.
- Important symbols/configuration: `MetaFrame` fields (`rect`, `cached_borders`, `opaque_region`, `sync_counter`, `xwindow`, cache bit), and APIs like `meta_frame_sync_to_window`, `meta_frame_handle_xevent`, `meta_frame_launch_client`.
- Dependencies: `core/window-private.h`, `meta-sync-counter`.
- Integration role: Defines shared contract consumed by window-X11 and property systems.
- Risks: Call-order constraints are documented (e.g., border calc usage); misuse can desynchronize client/frame geometry.

### `sources/desktop/mutter/src/x11/meta-x11-group-private.h`
- Purpose: Private structure/API for X11 window grouping by group leader.
- Important symbols/configuration: `MetaGroup` fields (`refcount`, `windows`, `group_leader`, cached `startup_id`, `wm_client_machine`), lookup/update/property-notify APIs.
- Dependencies: Xlib and `meta/meta-x11-group.h`.
- Integration role: Internal state holder used by group management and window membership logic.
- Risks: Manual refcounting plus weak references in hash table require strict ownership discipline.

### `sources/desktop/mutter/src/x11/meta-x11-group.c`
- Purpose: Creates, tracks, updates, and destroys window groups keyed by leader X window.
- Important symbols/configuration: `meta_group_new/unref`, `meta_x11_display_lookup_group`, `meta_group_update_layers`, `meta_group_property_notify`; initial property load includes `WM_CLIENT_MACHINE`, `_NET_WM_PID`, `_NET_STARTUP_ID`.
- Dependencies: Xlib/XCB interop (`XGetXCBConnection`, `xcb_*`), display hash tables, group property reload helpers, stack layer APIs.
- Integration role: Maintains per-group metadata and drives layer recalculation across grouped windows.
- Risks: Event mask modification on foreign leader windows can fail or race; group hash-table cleanup must stay consistent with refcount transitions.
- Study notes: Uses XCB for attribute/event-mask operations but GLib/Xlib for object lifecycle and higher-level logic.

### `sources/desktop/mutter/src/x11/meta-x11-selection-input-stream-private.h`
- Purpose: Declares async `GInputStream` abstraction for reading X11 selection data.
- Important symbols/configuration: `meta_x11_selection_input_stream_new_async/new_finish`, event pump hook `..._xevent`.
- Dependencies: GIO and `MetaX11Display` internals.
- Integration role: Consumer side of selection transfer pipeline (clipboard/primary/dnd imports).
- Risks: Async API correctness depends on proper routing of X events to the stream instance.

### `sources/desktop/mutter/src/x11/meta-x11-selection-input-stream.c`
- Purpose: Implements selection retrieval stream including INCR protocol handling and async/sync read paths.
- Important symbols/configuration: private queue of `GBytes` chunks, `pending_task` read/new task handling, `get_selection_property`, `meta_x11_selection_input_stream_xevent`, completion via zero-length EOF marker.
- Dependencies: Xlib selection/property APIs, GLib `GTask`, `GAsyncQueue`, X11 error traps.
- Integration role: Converts X `SelectionNotify` + `PropertyNotify` traffic into stream semantics consumed by selection-source code.
- Risks: Single `pending_task`/buffer model means overlapping async reads are not supported; lifetime handling is subtle (self-ref in list, weak pointer to display, completion/dispose interplay).
- Study notes: INCR mode deletes property after each chunk and waits for new `PropertyNotify(PropertyNewValue)` as flow control.

### `sources/desktop/mutter/src/x11/meta-x11-selection-output-stream-private.h`
- Purpose: Declares `GOutputStream` for serving selection data to X11 requestors.
- Important symbols/configuration: constructor `meta_x11_selection_output_stream_new(...)`, X event hook `..._xevent`.
- Dependencies: GIO and `MetaX11Display` internals.
- Integration role: Producer side of X11 selection transfers.
- Risks: Caller must provide correct atom/type/format contract matching requested target.

### `sources/desktop/mutter/src/x11/meta-x11-selection-output-stream.c`
- Purpose: Implements outbound selection transfer, including chunking and X11 INCR negotiation for large payloads.
- Important symbols/configuration: buffer `GByteArray`, mutex/cond synchronization, `meta_x11_selection_output_stream_perform_flush`, `delete_pending`, `pipe_error`, `get_max_request_size`, `notify_selection` send.
- Dependencies: Xlib property/event APIs, GLib threading primitives, GIO async/sync output stream methods.
- Integration role: Writes selection payload into requestor property and drives transfer progress based on `PropertyDelete` acknowledgments.
- Risks: Concurrency complexity (main-context invokes + mutex/cond) can deadlock/starve if flush conditions are mishandled; broken-pipe signaling relies on X error traps and shared flags.
- Study notes: INCR bootstrap writes an `"INCR"` property first, then subsequent chunks are sent only after requestor deletes property.

### `sources/desktop/mutter/src/x11/meta-x11-selection-private.h`
- Purpose: Private selection subsystem entry points for init/shutdown and event handling.
- Important symbols/configuration: `meta_x11_selection_handle_event`, `meta_x11_selection_init`, `meta_x11_selection_shutdown`.
- Dependencies: `MetaSelection` and `MetaX11Display` internals.
- Integration role: Thin interface between generic display event loop and X11 selection backend.
- Risks: Small API, but central for lifecycle ordering.

### `sources/desktop/mutter/src/x11/meta-x11-selection.c`
- Purpose: X11 backend for selection ownership and request servicing (PRIMARY/CLIPBOARD/DnD), bridging Mutter `MetaSelection` with X11 protocol.
- Important symbols/configuration: atom/type mapping helpers, `meta_x11_selection_handle_selection_request`, `meta_x11_selection_handle_xfixes_selection_notify`, owner-change bridge `notify_selection_owner`, init/shutdown owner tracking window.
- Dependencies: Xlib + XFixes, selection source implementations (`meta-selection-source-x11`, memory source), selection output stream.
- Integration role: Handles both directions: serving data when Mutter owns selection and importing ownership/data when external X11 clients own it.
- Risks: Owner churn races handled via cancellables/timeouts (notably clipboard destroy/recreate); incorrect notify/owner synchronization can overwrite or lose clipboard contents.
- Study notes: Adds compatibility for `UTF8_STRING`/`STRING` alongside MIME targets to satisfy older X11 clients.

### `sources/desktop/mutter/src/x11/meta-x11-stack-private.h`
- Purpose: Declares `MetaX11Stack` object that mirrors window stack state to X11 properties.
- Important symbols/configuration: `meta_x11_stack_new(MetaX11Display*)`.
- Dependencies: GObject types and `MetaX11Display`.
- Integration role: Public-private boundary for stack sync module.
- Risks: None in header; behavior risk is in implementation.

### `sources/desktop/mutter/src/x11/meta-x11-stack.c`
- Purpose: Tracks X11 client windows added/removed from core stack and updates `_NET_CLIENT_LIST` / `_NET_CLIENT_LIST_STACKING`.
- Important symbols/configuration: internal arrays/lists (`xwindows`, `added`, `removed`), signal handlers (`window-added`, `window-removed`, `changed`), `x11_stack_sync_to_xserver`.
- Dependencies: core stack/window APIs, Xlib `XChangeProperty`, frame lookup for removing frame windows too.
- Integration role: Keeps EWMH-visible client list in sync with Mutter’s internal stack model.
- Risks: `xwindows` list is updated incrementally while stacking list is regenerated; divergence bugs could expose stale client lists to pagers/taskbars.
- Study notes: Removals are applied before additions to avoid re-add/remove ID collisions in same sync cycle.

### `sources/desktop/mutter/src/x11/mutter-Xatomtype.h`
- Purpose: Defines legacy “array-of-longs compatible” structs for ICCCM/X property serialization (`WM_HINTS`, size hints).
- Important symbols/configuration: `xPropSizeHints`, `xPropWMHints`, element-count macros.
- Dependencies: fixed-width integer typedefs from including translation unit.
- Integration role: Compatibility type definitions for low-level property marshalling expectations.
- Risks: Assumes X property ABI semantics around `long` representation; portability concerns if compiler/ABI differs from assumptions.

### `sources/desktop/mutter/src/x11/window-props.c`
- Purpose: Central property hook system for loading and reacting to X11 window properties into `MetaWindow` state.
- Important symbols/configuration: hook table (`MetaWindowPropHooks`, flags like `LOAD_INIT/INIT_ONLY/FORCE_INIT`), reload functions for many atoms (`_NET_WM_STATE`, `WM_HINTS`, `_GTK_FRAME_EXTENTS`, `_NET_WM_USER_TIME_WINDOW`, etc.), `meta_x11_display_init_window_prop_hooks`.
- Dependencies: Xlib/Xatom, compositor/window/frame/group/sync-counter subsystems, coordinate conversion helpers, property get/set helpers (`xprops`).
- Integration role: Canonical translation layer from raw X properties to compositor policy/state updates, geometry queues, feature recalculation, and signal notifications.
- Risks: Many handlers trigger synchronous round trips and side effects; ordering and `initial` semantics are critical (e.g., ignoring runtime `_NET_WM_STATE` updates, user-time-window registration hacks). Bugs here can cascade into focus, decoration, and placement regressions.
- Study notes: Handles properties on both client and frame windows (`source_xwindow` checks), especially sync counter and opaque region.

### `sources/desktop/mutter/src/x11/window-props.h`
- Purpose: API for one-shot property reload and initial bulk property load; plus hook table init/free on display.
- Important symbols/configuration: `meta_window_reload_property_from_xwindow`, `meta_window_load_initial_properties`, `meta_x11_display_init/free_window_prop_hooks`.
- Dependencies: Xlib/Xutil, core window internals.
- Integration role: External entry points used by window management/event code to invoke property subsystem.
- Risks: Notes explicitly that reload functions require server round trips; excessive use can impact responsiveness.

### `sources/desktop/mutter/src/x11/window-x11-private.h`
- Purpose: Private per-window X11 state definition and helper declarations for `MetaWindowX11`.
- Important symbols/configuration: `MetaWindowX11Private` flags (WM protocols/state), geometry/shape/opaque regions, group/frame handles, sync counter, `MetaBypassCompositorHint`.
- Dependencies: core window internals, sync counter, X11 window layer types.
- Integration role: Shared internal state consumed by frame, group, property, and event-handling code paths.
- Risks: High coupling surface; inconsistent updates across modules can produce stale flags or mismatched X window associations.

