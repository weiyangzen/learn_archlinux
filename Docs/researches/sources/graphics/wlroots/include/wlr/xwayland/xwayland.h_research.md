# Research: sources/graphics/wlroots/include/wlr/xwayland/xwayland.h

Source group: `group-022297-3172fbf43d18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/wlr/xwayland/server.h`

**Purpose**
Defines the unstable wlroots API for launching/monitoring the Xwayland process (`wlr_xwayland_server`), including lifecycle signals and restart-related state.

**Important symbols / configuration**
- `WLR_USE_UNSTABLE` gate: compile-time opt-in required.
- `struct wlr_xwayland_server_options`:
  - `lazy`, `enable_wm`, `no_touch_pointer_emulation`, `force_xrandr_emulation`
  - `terminate_delay` (seconds; `0` means immediate terminate)
- `struct wlr_xwayland_server` key state:
  - Process/IPC: `pid`, `wm_fd`, `wl_fd`, `x_fd`, `pipe_source`
  - Runtime state: `ready`, `server_start`, `display`, `display_name`
  - Lifecycle events: `start`, `ready`, `destroy`
  - Private listeners for client/display destruction
- API:
  - `wlr_xwayland_server_create(...)`
  - `wlr_xwayland_server_destroy(...)`
  - Ready event payload: `wlr_xwayland_server_ready_event { server, wm_fd }`

**Dependencies**
- Wayland server core (`wl_display`, `wl_client`, `wl_event_source`, `wl_signal`)
- POSIX process/time/types (`pid_t`, `time_t`)

**Integration role**
Acts as low-level process manager for Xwayland; upper layers (XWM and compositor integration) consume its lifecycle and FD/display metadata.

**Risks**
- Unstable API surface may break between wlroots versions.
- Mixed “reset on restart” vs “conserved” state in one struct can cause stale-state bugs if callers assume persistence incorrectly.
- FD lifecycle and event-source cleanup are sensitive to ordering on restart/destroy.

**Study notes**
- Track exactly which fields are reset after restart (“above display” comment).
- Confirm `terminate_delay` behavior in implementation (graceful vs forced path).
- Map `ready` signal timing relative to `DISPLAY` usability.

---

## `sources/graphics/wlroots/include/wlr/xwayland/shell.h`

**Purpose**
Declares `xwayland_shell_v1`, a Wayland protocol surface-association channel intended only for Xwayland clients.

**Important symbols / configuration**
- `struct wlr_xwayland_shell_v1`:
  - Global object `global`
  - Events: `destroy`, `new_surface` (`wlr_xwayland_surface_v1`)
  - Private state: authorized `client`, tracked `surfaces`, destroy listeners
- `struct wlr_xwayland_surface_v1`:
  - Public: `surface`, `serial`
  - Private: protocol `resource`, linkage, backref to shell, `added`
- API:
  - `wlr_xwayland_shell_v1_create(display, version)`
  - `wlr_xwayland_shell_v1_destroy(shell)`
  - `wlr_xwayland_shell_v1_set_client(shell, client)` (authorization/binding control)
  - `wlr_xwayland_shell_v1_surface_from_serial(shell, serial)`

**Dependencies**
- Wayland server core (`wl_global`, `wl_client`, `wl_resource`, `wl_list`, `wl_signal`)
- `wlr_surface` (forward-referenced via struct usage)

**Integration role**
Bridges Xwayland serials to Wayland `wlr_surface` objects, enabling X11/Wayland surface pairing used by the broader Xwayland integration.

**Risks**
- Security/exposure risk if global filter isn’t applied: non-Xwayland clients could bind.
- Serial lookup may return `NULL`; callers must handle races/unpaired states.
- Lifetime coupling between client/global/surface links can create dangling references if listener teardown is wrong.

**Study notes**
- Verify compositor global filter setup with `wl_display_set_global_filter()`.
- Inspect how `new_surface` ordering relates to XWM surface creation.
- Confirm behavior when `set_client` changes after surfaces already exist.

---

## `sources/graphics/wlroots/include/wlr/xwayland/xwayland.h`

**Purpose**
Main wlroots Xwayland integration API: composes server management, `xwayland_shell_v1`, and XWM-facing surface/window control.

**Important symbols / configuration**
- `struct wlr_xwayland` core:
  - Components: `server`, `xwm`, `shell_v1`, `seat`, `compositor`
  - Ownership: `own_server`
  - `display_name` for compositor `DISPLAY` export
  - Events: `destroy`, `ready`, `new_surface`, `remove_startup_info`
  - Optional `user_event_handler` override for raw XCB events
- `struct wlr_xwayland_surface` rich X11 window model:
  - Identity/linkage: `window_id`, `surface_id`, `serial`, stack links
  - Geometry/state: `x/y/width/height`, OR flag, opacity, NET_WM/ICCCM flags
  - Metadata: title/class/instance/role/startup_id/pid
  - Relations: parent/children
  - Properties: window types, protocols, hints, strut partial, alpha
  - Event set for requests/state updates/association/focus/ping/map
- Enums:
  - Decorations flags
  - ICCCM input model (`NONE/PASSIVE/LOCAL/GLOBAL`)
  - NET_WM window types
- Major APIs:
  - Create/destroy (`wlr_xwayland_create`, `_create_with_server`, `_destroy`)
  - Cursor, seat, workarea setters
  - Surface control: activate/restack/configure/close and NET_WM state setters
  - Conversion/inspection helpers (`try_from_wlr_surface`, window type checks, input model)
  - Focus and liveness (`offer_focus`, `ping`)
  - Icon fetch and XCB connection retrieval

**Dependencies**
- Wayland server core and wlroots types (`wlr_surface`, `wlr_buffer`, `wlr_seat`, `wlr_compositor`, addons)
- XCB stack (`xcb`, `ewmh`, `icccm`) and X11 EWMH/ICCCM semantics
- Relies on `server.h` and `shell.h` concepts described in comments

**Integration role**
High-level compositor-facing contract for X11 app support on Wayland: process startup, surface pairing, policy decisions (focus/stack/state), and protocol interoperability (EWMH/ICCCM).

**Risks**
- Very large unstable API surface; upgrade churn likely.
- Event-driven lifetime complexity (`associate/dissociate`, server destroy, seat destroy) risks UAF if listeners mismanaged.
- Focus behavior is subtle (ICCCM models + OR windows); incorrect policy can break app input.
- X11 property synchronization (state/hints/struts/icons) can drift if compositor ignores relevant signals.

**Study notes**
- Build an event timeline: `server start -> ready -> new_surface -> associate/map -> dissociate/destroy`.
- Audit focus path differences between `activate()` and `offer_focus()`.
- Confirm when `wlr_xwayland_get_xwm_connection()` is valid and how reconnection after server restart is handled.
- Track which surface events must trigger compositor policy updates (workspace, tiling, panels, urgency).

