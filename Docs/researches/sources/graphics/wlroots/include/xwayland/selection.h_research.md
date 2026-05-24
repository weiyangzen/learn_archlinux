# Research: sources/graphics/wlroots/include/xwayland/selection.h

Source group: `group-022299-a8bb1947cdc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/xwayland/selection.h`

**Purpose**
- Declares Xwayland selection/clipboard/primary/DnD data-transfer interfaces between X11 (`xcb`) and Wayland (`wlroots`) sides.
- Defines transfer state for both directions (Wayland -> X11 and X11 -> Wayland), including INCR (incremental) protocol support.

**Important symbols/configuration**
- `INCR_CHUNK_SIZE (64 * 1024)`: chunk size used for incremental X11 property transfer.
- `XDND_VERSION 5`: advertised Xdnd protocol version.
- `struct wlr_xwm_selection_transfer`: core per-transfer state:
  - Directional fields:
    - Sending to X11: `request` (`xcb_selection_request_event_t`).
    - Receiving from X11: `property_start`, `property_reply`, `incoming_window`.
  - Flow-control/state flags: `incr`, `flush_property_on_delete`, `property_set`.
  - Buffers and I/O: `wl_array source_data`, `wl_client_fd`, `event_source`.
- `struct wlr_xwm_selection`: per-selection-channel state (`atom`, `owner`, `timestamp`, transfer lists).
- API surface includes:
  - Transfer lifecycle helpers (`_init`, `_destroy`, fd/event/property cleanup).
  - MIME/atom conversion (`xwm_mime_type_to_atom`, `xwm_mime_type_from_atom`).
  - Event handlers for X11 selection and XFixes notifications.
  - Drag-start hook and selection init/finish hooks.

**Dependencies**
- X11/XCB: `xcb/xfixes.h`, selection/property event structs.
- Wayland core util/list/array/event loop: `wayland-util.h`, `wl_list`, `wl_array`, `wl_event_source`.
- wlroots types: `wlr_xwm`, `wlr_data_source`, `wlr_primary_selection_source`, `wlr_drag`.

**Integration role**
- Acts as the contract used by XWM implementation (`xwm.*`) to bridge seat selections and drag/drop across protocol boundaries.
- Connects seat-level signals to X11 ownership/requests and manages asynchronous transfer queues (`incoming`/`outgoing`).

**Risks**
- Lifetime hazards: stale `property_reply`, lingering `event_source`, or unclosed `wl_client_fd`.
- INCR edge cases: partial chunks, delete/flush synchronization, large payload handling.
- MIME/atom mismatch can break interoperability with X11 apps.
- Race conditions around owner/timestamp updates and destroy-notify events.

**Study notes**
- Trace all call sites of transfer cleanup helpers to verify no double-free/close paths.
- Validate direction-specific fields in `wlr_xwm_selection_transfer` to ensure they’re mutually consistent.
- Follow `xwm_handle_xfixes_selection_notify` and `xwm_handle_selection_notify` to understand ownership-change and data-read sequencing.

---

## `sources/graphics/wlroots/include/xwayland/xwm.h`

**Purpose**
- Declares the main XWM (X Window Manager) state and API used by wlroots’ Xwayland integration.
- Centralizes atom registry, X connection/screen resources, Xwayland surface tracking, focus, seat hooks, and selection integration.

**Important symbols/configuration**
- `XCB_EVENT_RESPONSE_TYPE_MASK`: local definition to avoid extra xcb-util dependency.
- `enum atom_name`: comprehensive atom index table (`atoms[ATOM_LAST]`) covering:
  - ICCCM/EWMH window management (`WM_*`, `_NET_*`),
  - selection/clipboard (`CLIPBOARD`, `PRIMARY`, `WL_SELECTION`, `INCR`, etc.),
  - Xdnd (`DND_*`).
- `struct wlr_xwm` key fields:
  - X resources: `xcb_conn`, `screen`, `window`, `colormap`, cursor/render format.
  - Selection bridges: `clipboard_selection`, `primary_selection`, `dnd_selection`.
  - Surface tracking lists: creation order, stacking order, unpaired surfaces.
  - Seat/drag/focus state and many `wl_listener` hooks for compositor + seat events.
- API highlights:
  - Lifecycle: `xwm_create` (takes ownership of `wm_fd`), `xwm_destroy`.
  - Event/selection dispatch: `xwm_handle_selection_event`, client message handler.
  - Atom utilities, send-event helper with explicit size, deferred flush scheduling.

**Dependencies**
- Wayland server core and wlroots Xwayland interfaces (`wlr/xwayland.h`, `wlr/config.h`).
- XCB core/render and optional xcb-errors (`HAVE_XCB_ERRORS`).
- Internal coupling to `xwayland/selection.h`.

**Integration role**
- Orchestrator object tying compositor seat/surface lifecycle to X11 WM protocol behavior.
- Provides the shared state consumed by selection, drag-and-drop, focus management, and EWMH/ICCCM property/event handling.

**Risks**
- Atom index coupling: enum order must stay aligned with initialization code.
- Multi-list consistency for surfaces (creation vs stacking vs unpaired) can drift under complex map/unmap paths.
- Listener lifecycle correctness is critical; missed unlinking can cause use-after-free.
- Ownership of `wm_fd` is explicit; misuse at call sites can cause double-close assumptions.

**Study notes**
- Audit atom initialization and usage paths for `ATOM_LAST` coverage.
- Verify `xwm_set_seat`/`xwm_seat_unlink_drag_handlers` symmetry to prevent stale drag listeners.
- Follow where `xwm_schedule_flush` is called to understand batching/latency tradeoffs in XCB output flushing.

