# Research: sources/desktop/kwin/src/helpers/wayland_wrapper/kwin_wrapper.cpp

Source group: `group-011257-ac1f06f62f80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/helpers/wayland_wrapper/CMakeLists.txt`

- **Purpose**: Builds and installs a small helper executable `kwin_wayland_wrapper` that supervises `kwin_wayland`.
- **Important symbols/config**:
  - `add_executable(kwin_wayland_wrapper)`
  - Sources: `kwin_wrapper.cpp`, `wl-socket.c`
  - Logging category via `ecm_qt_declare_logging_category` (`KWIN_WRAPPER`, default severity `Warning`)
  - Conditional link on `KWIN_BUILD_X11` to `KWinXwaylandCommon`
  - C standard pinned to `C11` for `wl-socket.c`
- **Dependencies**: Qt Core/DBus and KDE Frameworks DBus/Core addons.
- **Integration role**: Defines the wrapper as a standalone binary in KWin’s helper layer; optional X11/Xwayland support is compile-time gated.
- **Risks/notes**:
  - Build behavior differs materially with `KWIN_BUILD_X11`; runtime feature set depends on that flag.
  - Logging category setup implies wrapper diagnostics are intended to be filtered/controlled centrally.

## `sources/desktop/kwin/src/helpers/wayland_wrapper/kwin_wrapper.cpp`

- **Purpose**: Process supervisor for `kwin_wayland` that pre-creates Wayland (and optionally Xwayland) sockets, launches KWin with inherited FDs, and restarts on crashes.
- **Important symbols/config**:
  - Class `KWinWrapper` with lifecycle methods: `run()`, `terminate()`, `restart()`
  - Restart/crash policy:
    - Exit code `0` => wrapper quits
    - Exit code `133` => crash counter reset
    - Other non-zero exits increment `m_crashCount`; quits after `>10`
    - Exports `KWIN_RESTART_COUNT`
  - Watchdog restart timeout derived from `WATCHDOG_USEC` (halved), fallback `30000ms`
  - Signal handling: `SIGTERM` quits; `SIGHUP` triggers `restart()`
  - Xwayland path (`KWIN_BUILD_X11` + `--xwayland`): creates `XwaylandSocket`, passes `--xwayland-fd`, `--xwayland-display`, optional generated Xauthority
  - Launch env sync via `KUpdateLaunchEnvironmentJob`; registers DBus service `org.kde.KWinWrapper` on job completion.
- **Dependencies**:
  - Qt: `QCoreApplication`, `QProcess`, DBus, env helpers
  - KDE libs: `KSignalHandler`, `KUpdateLaunchEnvironmentJob`
  - Local C socket helper: `wl-socket.h`
  - Optional X11 helpers: `xauthority.h`, `xwaylandsocket.h`
- **Integration role**: Bridge between system/service manager and `kwin_wayland`, providing stable display socket continuity and controlled restarts.
- **Risks/notes**:
  - `envSyncJob` is created and connected but no explicit `start()` is visible; correctness depends on class behavior (auto-start vs manual start).
  - `QTemporaryFile::open()` is called multiple times; behavior is usually safe but worth verifying for repeated use semantics.
  - Restart loop is bounded but still allows repeated short crash cycles up to threshold.

## `sources/desktop/kwin/src/helpers/wayland_wrapper/wl-socket.c`

- **Purpose**: C utility for creating, locking, binding, and cleaning up a Wayland UNIX socket (`wayland-N`) under `XDG_RUNTIME_DIR`.
- **Important symbols/config**:
  - `struct wl_socket` tracks socket FD, lock FD, `sockaddr_un`, lock path, display name.
  - `wl_socket_create()`:
    - Requires `XDG_RUNTIME_DIR`
    - Tries `wayland-0`..up to a bounded max (`MAX_DISPLAYNO = 32`)
    - Creates `.lock` file and `flock(LOCK_EX|LOCK_NB)`
    - Creates/binds/listens on PF_LOCAL stream socket
  - `wl_socket_lock()` handles stale socket path cleanup and lock ownership.
  - `wl_socket_destroy()` unlinks socket/lock paths and closes fds.
- **Dependencies**: POSIX/Linux APIs (`socket`, `bind`, `listen`, `flock`, `lstat`, `unlink`, `open`, `close`), `sys/un.h`, `SUN_LEN`, filesystem perms.
- **Integration role**: Provides stable low-level socket allocation semantics for the C++ wrapper, including compositor lock behavior.
- **Risks/notes**:
  - Locking/stale-file handling is race-sensitive by nature; this code mitigates via lockfile ownership.
  - Uses `printf` for errors (not Qt logging); diagnostics path differs from wrapper logs.
  - Loop boundary in `do...while (displayno++ < MAX_DISPLAYNO)` is slightly non-obvious; review exact attempt count if changing limits.

## `sources/desktop/kwin/src/helpers/wayland_wrapper/wl-socket.h`

- **Purpose**: C-compatible public interface for wrapper socket lifecycle.
- **Important symbols/config**:
  - API: `wl_socket_create`, `wl_socket_get_fd`, `wl_socket_get_display_name`, `wl_socket_destroy`
  - `extern "C"` guards for C++ linkage compatibility.
- **Dependencies**: Consumed by both C and C++ units (`wl-socket.c`, `kwin_wrapper.cpp`).
- **Integration role**: Thin ABI boundary allowing Qt/C++ wrapper logic to use C socket setup/lock implementation.
- **Risks/notes**:
  - Signature mismatch: header declares `char *wl_socket_get_display_name(...)`, while implementation returns `const char *`; this can weaken const-correctness and may trigger warnings depending on compiler settings.
  - Comments are concise but one wording issue (“bound and accepted”) likely means “bound and listening”.

