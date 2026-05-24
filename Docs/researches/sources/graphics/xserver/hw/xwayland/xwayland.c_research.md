# Research: sources/graphics/xserver/hw/xwayland/xwayland.c

Source group: `group-022491-5e4bf6d767a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xwayland/xwayland.c`

### Purpose
Entry-point DDX glue for Xwayland inside Xorg server: parses Xwayland-specific CLI flags, initializes screen/output formats, registers optional extensions, wires logging, and sets up FD-based client/listener integration with the Wayland compositor/WM lifecycle.

### Important symbols and configuration
- Lifecycle hooks:
  - `InitOutput(...)`: main initialization path for formats, extensions, logging, option validation, screen creation, GLX vendor init, access scope, and socket/client setup.
  - `OsVendorInit()`: forces `CLOCK_MONOTONIC` on first server generation.
  - Stubbed hooks: `ddxGiveUp`, `OsVendorFatalError`, optional `ddxBeforeReset`, `ddxInputThreadInit`.
- Argument handling:
  - `ddxUseMsg()`: usage text for Xwayland-specific options.
  - `ddxProcessArgument(...)`: recognizes flags like `-listenfd`, `-wm`, `-initfd`, `-glamor`, `-shm`, `-geometry`, `-fullscreen`, `-clipboard`, etc.; returns consumed-arg count.
  - `xwl_show_version()`: prints vendor/protocol build version.
- FD and socket state:
  - Globals: `init_fd`, `wm_fd`, `listen_fds[5]`, `listen_fd_count`.
  - `xwl_add_listen_fd(...)`: adds validated FD and enforces max count.
  - `listen_on_fds()`: calls `ListenOnOpenFD` for accumulated FDs.
  - `add_client_fd(...)`: timer callback to add WM client via `AddClientOnOpenFD`.
- Selection/WM coordination:
  - `wm_selection_callback(...)`: waits for `WM_S0` owner (`SelectionSetOwner`) before enabling listener FDs; then unregisters callback.
- Logging and resource tuning:
  - `xwl_log_handler(...)`: routes Wayland client logs into X server log (`ErrorF`).
  - `try_raising_nofile_limit()`: raises soft `RLIMIT_NOFILE` to hard max unless `limitNoFile` already set.
- Optional extensions (compile-time):
  - `XF86VIDMODE` module init.
  - `XWL_HAS_XWAYLAND_EXTENSION`: implements `XWAYLAND` extension `QueryVersion` request path (`ProcXwlQueryVersion`, swapped proc variants, dispatcher, `AddExtension`).

### Dependencies
- Xorg core server APIs: screen setup, extensions, callbacks, timer, client FD management, logging, atoms, selection.
- Wayland logging API: `wl_log_set_handler_client`.
- Xwayland modules:
  - `xwayland-screen.h` (`xwl_screen_validate_options`, `xwl_screen_init`)
  - `xwayland-vidmode.h` (optional vidmode extension init)
- Build/config macros gate behavior: `XWL_HAS_GLAMOR`, `XWL_HAS_LIBDECOR`, `XWL_HAS_EI_PORTAL`, `XWL_HAS_XWAYLAND_EXTENSION`, `XF86VIDMODE`, `RLIMIT_NOFILE`, etc.

### Integration role
Bridges generic X server startup with Xwayland runtime requirements:
- Defines accepted Xwayland command-line surface.
- Defers actual option semantics partly to screen layer (`xwl_screen_validate_options` / `xwl_screen_init`).
- Coordinates externally-provided sockets/FDs (`-listenfd`, `-wm`, `-initfd`) with server startup timing and WM selection ownership.
- Ensures extension availability and protocol version negotiation when enabled.

### Risks and edge cases
- FD parsing uses `atoi` and only shallow digit checks in deprecated `-listen`; malformed or overflowed numeric strings are not robustly validated.
- `listen_fds` capped at 5; excess is fatal.
- WM client attach is async via timer and can `FatalError` on failure.
- Behavior depends heavily on compile-time feature macros; runtime docs/options may diverge across builds.
- Selection-gated listener activation (`WM_S0`) is subtle; ordering bugs could affect connectivity if WM ownership events don’t occur as expected.

### Study notes
- Trace startup flow from `ddxProcessArgument` → `InitOutput` → `xwl_screen_init` for full option-to-behavior mapping.
- Cross-read `xwayland-screen.c` for actual handling of flags marked “only check here” (`-glamor`, geometry/fullscreen/rootless semantics).
- For protocol understanding, inspect `xwaylandproto.h` alongside `ProcXwlQueryVersion` to confirm negotiated major/minor behavior.

