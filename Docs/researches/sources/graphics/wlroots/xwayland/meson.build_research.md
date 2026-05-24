# Research: sources/graphics/wlroots/xwayland/meson.build

Source group: `group-022325-c6f82ae06a91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/xwayland/meson.build`
- **Purpose:** Build-gates wlroots Xwayland support, resolves required/optional X11 deps, and wires Xwayland source files/features into the wlroots build.
- **Important symbols/config:** `xwayland_required`, `xwayland_optional`, Meson option `xwayland`, optional feature option `xcb-errors`, `xwayland_feature_names`, `internal_config.set_quoted('XWAYLAND_PATH', ...)`, `HAVE_XWAYLAND_*` compile-time flags.
- **Dependencies:** `xwayland` (fallback subproject `xserver`), required `xcb*` libs, optional `xcb-errors`.
- **Integration role:** Appends Xwayland C units to `wlr_files`, deps to `wlr_deps`, and sets feature map `features += { 'xwayland': true }`; this is the entry point that decides whether `server.c/xwm.c/...` are compiled.
- **Risks:** Behavior differs by detected Xwayland capabilities (`have_listenfd`, `have_terminate_delay`, etc.); optional deps silently alter diagnostics/behavior.
- **Study notes:** Trace Meson options and generated `config.h` to understand runtime branches guarded by `HAVE_XWAYLAND_*`.

### `sources/graphics/wlroots/xwayland/server.c`
- **Purpose:** Creates and manages the Xwayland server process lifecycle (startup, readiness detection, lazy mode, restart, teardown).
- **Important symbols/config:** `exec_xwayland`, `server_start`, `server_start_lazy`, `xserver_handle_ready`, `wlr_xwayland_server_create/destroy`, env override `WLR_XWAYLAND`, compile guards `HAVE_XWAYLAND_*`.
- **Dependencies:** Wayland server loop/listeners (`wl_event_loop`, `wl_client`), local socket helpers (`set_cloexec`, `open_display_sockets`, `unlink_display_sockets`), POSIX process/socket APIs.
- **Integration role:** Produces `wlr_xwayland_server` events (`start`, `ready`, `destroy`) and passes `wm_fd` to higher-level XWM setup once Xwayland is ready.
- **Risks:** Process/fd lifecycle is complex (double-fork, notify pipe, CLOEXEC toggling, async listeners); restart heuristics (`>5s`) and SIGCHLD races are intentionally handled but fragile if changed.
- **Study notes:** Follow fd ownership transitions (`wl_fd`, `wm_fd`, `x_fd`) and error paths (`server_finish_process/display`) first; this is the core stability-critical state machine.

### `sources/graphics/wlroots/xwayland/shell.c`
- **Purpose:** Implements `xwayland-shell-v1` protocol side to associate Wayland surfaces with Xwayland serials.
- **Important symbols/config:** `wlr_xwayland_shell_v1_create/destroy`, `wlr_xwayland_shell_v1_set_client`, `wlr_xwayland_shell_v1_surface_from_serial`, role object `xwl_surface_role`, request handler `set_serial`.
- **Dependencies:** Wayland globals/resources/signals, `wlr_surface` role system, generated protocol header `xwayland-shell-v1-protocol.h`.
- **Integration role:** Restricts protocol binding to Xwayland client and emits `new_surface` when serial-bound surfaces become valid; consumed by XWM pairing logic.
- **Risks:** Role/serial invariants are strict (single association, inert resources after destroy); misuse can break X11↔Wayland pairing.
- **Study notes:** Compare serial-based pairing here with legacy `WL_SURFACE_ID` pairing in `xwm.c` for migration/compat understanding.

### `sources/graphics/wlroots/xwayland/sockets.c`
- **Purpose:** Allocates X display numbers and creates/unlinks corresponding UNIX sockets and lock files.
- **Important symbols/config:** path templates `lock_fmt`, `socket_fmt`, `socket_fmt2`; APIs `open_display_sockets`, `unlink_display_sockets`, helper `set_cloexec`.
- **Dependencies:** UNIX sockets, filesystem metadata, lockfile probing, Linux abstract socket behavior (`sun_path[0]=0`) vs non-Linux pathname variant.
- **Integration role:** Supplies `server.c` with listening X sockets and stable display naming (`:N`) before Xwayland exec.
- **Risks:** `/tmp/.X11-unix` ownership/sticky-bit checks are security-sensitive; lockfile stale-pid cleanup logic can race with external processes.
- **Study notes:** The display scan is capped (`0..32`); understand implications for dense multi-user/session environments.

### `sources/graphics/wlroots/xwayland/sockets.h`
- **Purpose:** Public internal header exposing socket utility API for Xwayland server startup/cleanup.
- **Important symbols/config:** `set_cloexec`, `unlink_display_sockets`, `open_display_sockets`.
- **Dependencies:** Minimal (`<stdbool.h>`), implemented by `sockets.c`.
- **Integration role:** Contract between process manager (`server.c`) and socket allocator.
- **Risks:** Small API surface, but semantically critical because fd flags and cleanup correctness affect process isolation and restarts.
- **Study notes:** Treat as stable boundary; behavior details live entirely in `sockets.c`.

### `sources/graphics/wlroots/xwayland/xwayland.c`
- **Purpose:** High-level Xwayland orchestration object (`wlr_xwayland`) that binds server, shell-v1, and XWM together for compositor-facing API.
- **Important symbols/config:** `wlr_xwayland_create`, `wlr_xwayland_create_with_server`, `wlr_xwayland_destroy`, `xwayland_mark_ready`, seat/cursor setters.
- **Dependencies:** `wlr_xwayland_server`, `wlr_xwayland_shell_v1`, `xwm_create/destroy`, Wayland signals/listeners, `wlr_buffer` and `wlr_seat`.
- **Integration role:** Converts low-level server lifecycle events into compositor-level events (`new_surface`, `ready`, `destroy`, `remove_startup_info`) and forwards seat/cursor state into XWM when available.
- **Risks:** Ownership branching (`own_server`) and listener teardown ordering are easy to break; destroy path relies on strict signal-list emptiness assertions.
- **Study notes:** This file is the best API-level entry for understanding how embedders should instantiate and tear down Xwayland support.

### `sources/graphics/wlroots/xwayland/xwm.c`
- **Purpose:** Implements the X11 window manager side for Xwayland: event loop, surface lifecycle, ICCCM/EWMH property/state handling, focus/activation, stacking, and X11↔Wayland surface association.
- **Important symbols/config:** `atom_map`/`ATOM_LAST`, `xwm_create/destroy`, `read_x11_events`, `xwm_handle_*` dispatchers, `xwayland_surface_associate/dissociate/destroy`, `wlr_xwayland_surface_*` mutators, `xwm_schedule_flush`.
- **Dependencies:** XCB core + extensions (`composite`, `render`, `xfixes`, `res`, optional `xcb-errors`), wlroots compositor/surface/seat/data-device APIs, shell-v1 serial matching.
- **Integration role:** Core bridge translating X11 protocol semantics into wlroots signals and state, while publishing WM-owned EWMH properties back to X11 clients.
- **Risks:** Very high complexity and mutable state across many linked lists/timers/listeners; ordering bugs can cause focus races, stale pairing, or property/state desync. Noted known limitation: `_NET_CLIENT_LIST` ordering FIXME.
- **Study notes:** Read in slices: (1) creation/destruction lifecycle, (2) pairing paths (`WL_SURFACE_ID` and serial), (3) focus/state machinery, (4) property readers and emitted events. This file is the primary behavior source for compositor-visible Xwayland window semantics.

