# Research: sources/graphics/wlroots/xwayland/selection/selection.c

Source group: `group-022326-994f9eb7d244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/xwayland/selection/dnd.c`
- **Purpose:** Bridges Wayland drag-and-drop state/events to X11 XDND protocol and processes XDND replies back into wlroots drag source state.
- **Important symbols/configuration:** `xwm_dnd_send_enter/position/drop/leave`, `xwm_handle_selection_client_message`, `xwm_set_drag_focus`, `xwm_seat_handle_start_drag`, `xwm_seat_unlink_drag_handlers`, `XDND_VERSION`, atoms like `DND_ENTER`, `DND_STATUS`, `DND_FINISHED`.
- **Key behavior:** Converts between `wl_data_device_manager_dnd_action` and XDND action atoms; sends client messages to current `drag_focus`; updates `drag->source->accepted` and current action from `XdndStatus`; finalizes source on `XdndFinished`.
- **Dependencies:** wlroots drag/seat APIs (`wlr_drag`, `wlr_data_source_dnd_action`, `wlr_data_source_dnd_finish`), Wayland listeners/signals, XCB client-message path, XWM atom table and flush helpers.
- **Integration role:** This is the DND state machine glue between seat drag events (`focus`, `motion`, `drop`, `destroy`) and Xwayland windows (`drag_focus`/`drop_focus`) with destroy-listener safety.
- **Risks/edge cases:** Action mapping picks a single atom with priority (`COPY` > `MOVE` > `ASK`) even if multiple actions are advertised; `DND_FINISHED` handling is timing-sensitive (`xwm->drag` must already be `NULL`); `xwm_dnd_send_finished` is commented out, so flow is asymmetric and depends on peer behavior.
- **Study notes:** Trace lifecycle in order: `start_drag` -> `focus`/`motion` -> `drop` -> `drag destroy` -> possible late `XdndFinished`; watch `drag_focus_destroy`/`drop_focus_destroy` link management for stale-pointer avoidance.

## `sources/graphics/wlroots/xwayland/selection/incoming.c`
- **Purpose:** Handles X11-owned selections being imported into Wayland (clipboard/primary), including normal and `INCR` incremental transfer modes.
- **Important symbols/configuration:** `xwm_selection_transfer_create_incoming`, `xwm_selection_transfer_get_data`, `xwm_get_incr_chunk`, `source_get_targets`, `xwm_selection_get_targets`, `xwm_handle_selection_notify`, `xwm_handle_xfixes_selection_notify`.
- **Key behavior:** Creates temporary X11 requestor windows per transfer; requests conversion via `xcb_convert_selection`; reads `WL_SELECTION` property and writes payload to Wayland pipe FD; in `INCR` mode deletes property to request next chunk; builds Wayland data sources from X11 `TARGETS`.
- **Dependencies:** XCB selection/property APIs, XFixes owner notifications, wlroots data source + primary selection source APIs, Wayland event loop writable callbacks.
- **Integration role:** Represents “X11 -> Wayland” half of selection bridge: discovers MIME targets, exposes synthetic wlroots sources, and streams requested MIME data into Wayland clients.
- **Risks/edge cases:** `dnd_selection` target-sync path is still `TODO`; clipboard access is denied when no Xwayland-focused surface; transfer robustness depends on strict `INCR` property-delete handshake and FD lifetime handling.
- **Study notes:** Validate two phases separately: owner-change sync (`XFIXES_SELECTION_NOTIFY`) and per-request data path (`SELECTION_NOTIFY` + property updates). Log lines already give good checkpoints.

## `sources/graphics/wlroots/xwayland/selection/outgoing.c`
- **Purpose:** Serves X11 selection requests from Wayland-owned sources (clipboard/primary/DND), including incremental chunked delivery.
- **Important symbols/configuration:** `xwm_handle_selection_request`, `xwm_selection_send_data`, `xwm_data_source_read`, `xwm_send_incr_chunk`, `xwm_selection_send_targets`, `xwm_selection_send_timestamp`, `INCR_CHUNK_SIZE`.
- **Key behavior:** Validates request/owner/timestamp/focus policy; maps target atom to MIME; creates pipe between Wayland source and X11 transfer; buffers bytes, decides non-`INCR` vs `INCR`; uses property writes plus `SelectionNotify`; advances `INCR` on property delete events.
- **Dependencies:** wlroots seat selection sources (`selection_source`, `primary_selection_source`, `drag_source`), XCB selection/property APIs, Wayland event loop readable callbacks.
- **Integration role:** Represents “Wayland -> X11” half of bridge, including protocol-compliant handling of `TARGETS`, `TIMESTAMP`, `DELETE`, and raw data targets.
- **Risks/edge cases:** Explicit race note for `CLIPBOARD_MANAGER` notify-before-data completion; strict focus gate denies reads when no focused Xwayland surface (except active DND); stale-transfer purge by same requestor avoids hangs but can abort concurrent requests.
- **Study notes:** Follow state flags `incr`, `property_set`, `flush_property_on_delete`, and `wl_client_fd` to understand completion semantics and zero-length final `INCR` chunk signaling.

## `sources/graphics/wlroots/xwayland/selection/selection.c`
- **Purpose:** Shared selection utilities and top-level event/seat wiring for clipboard, primary, and DND selections.
- **Important symbols/configuration:** `xwm_selection_transfer_*` helpers, `xwm_mime_type_to_atom`, `xwm_mime_type_from_atom`, `xwm_get_selection`, `xwm_handle_selection_event`, `xwm_selection_init/finish`, `xwm_set_seat`.
- **Key behavior:** Central dispatch for `SELECTION_NOTIFY`, `PROPERTY_NOTIFY`, `SELECTION_REQUEST`, and XFixes events; initializes per-selection proxy windows and event masks; sets `DND_AWARE` + `XDND_VERSION` for DND window; synchronizes X11 ownership with seat selection/primary/drag lifecycle.
- **Dependencies:** XCB/XFixes, wlroots seat + drag events, outgoing/incoming transfer handlers in sibling files.
- **Integration role:** Orchestrator module that binds selection subsystems to XWM lifetime and seat assignment, with cleanup paths for transfers/windows.
- **Risks/edge cases:** Event handling is disabled when no seat is attached (intentional, but can defer sync work); ownership release uses stored timestamps and current owner checks, so ordering bugs can surface if timestamps drift.
- **Study notes:** Read this file first for control flow, then `incoming.c`/`outgoing.c` for data paths, and finally `dnd.c` for drag-specific behavior.

