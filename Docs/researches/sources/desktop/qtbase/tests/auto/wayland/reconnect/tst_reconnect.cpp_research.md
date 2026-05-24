# Research: sources/desktop/qtbase/tests/auto/wayland/reconnect/tst_reconnect.cpp

Source group: `group-016685-e29c4cbbae55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/reconnect/CMakeLists.txt`
- **Purpose:** Defines the `tst_wl_reconnect` Wayland auto-test target for reconnect behavior.
- **Important symbols/configuration:** `qt_internal_add_test`, source set (`wl-socket.c`, `tst_reconnect.cpp`), link dependency `SharedClientTest`.
- **Dependencies:** Qt internal test infrastructure and shared Wayland client test support library.
- **Integration role:** Build-system entrypoint that ties C socket helper + Qt test logic into one executable.
- **Risks:** Minimal locally, but relies on internal Qt test macros/libraries not available outside Qt’s test tree.
- **Study notes:** Trace `SharedClientTest` providers to understand `mockcompositor.h` and `QCOMPOSITOR_*` helpers used by the C++ test.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/reconnect/tst_reconnect.cpp`
- **Purpose:** End-to-end test of Qt Wayland client reconnect handling (window recreation, screen lifecycle, keyboard focus reset/recovery).
- **Important symbols/configuration:**  
  - `tst_WaylandReconnect` test class with cases `basicWindow`, `multipleScreens`, `keyFocus`.  
  - `triggerReconnect()` recreates `DefaultCompositor` on the same listening socket FD.  
  - Env setup in `main`: `QT_QPA_PLATFORM=wayland`, `QT_WAYLAND_RECONNECT=1`, `XDG_CURRENT_DESKTOP=qtwaylandtests`.  
  - `TestWindow` captures focus/key/mouse/touch event counters for assertions.
- **Dependencies:** QtGui/QtTest, QtWayland client private APIs, mock compositor framework (`mockcompositor.h`), C socket helper (`wl-socket.h`), Unix `dup`.
- **Integration role:** Validates reconnect semantics across Qt platform abstraction + Wayland protocol simulation, especially state reset (focus/screens) after compositor restart.
- **Risks:**  
  - Timing sensitivity (`QTest::qWait(50)`) can cause flaky behavior on slow/loaded environments.  
  - Uses private Qt headers (`qwaylandintegration_p.h`, `qguiapplication_p.h`), so fragile to internal API changes.  
  - Comment notes reconnect failures may abort test process instead of clean assertion failure.
- **Study notes:**  
  - Compare with other Qt Wayland reconnect tests for additional input/device scenarios.  
  - Inspect `DefaultCompositor` cleanup semantics since `cleanup()` asserts `isClean()` each test.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/reconnect/wl-socket.c`
- **Purpose:** Small C utility to create/manage a reusable Wayland-style Unix domain listening socket with lock-file arbitration.
- **Important symbols/configuration:**  
  - `struct wl_socket` stores socket FD, lock FD, `sockaddr_un`, lock path, display name.  
  - `wl_socket_create()` probes `wayland-0..wayland-32` under `XDG_RUNTIME_DIR`, locks `<socket>.lock`, then `socket`/`bind`/`listen`.  
  - `wl_socket_lock()` handles exclusive lock via `flock`, stale writable socket cleanup, and rollback-safe state resets.  
  - `wl_socket_destroy()` unlinks socket/lock and closes FDs.
- **Dependencies:** POSIX/Unix syscalls (`open`, `flock`, `lstat`, `socket`, `bind`, `listen`, `unlink`, `close`), `XDG_RUNTIME_DIR`.
- **Integration role:** Provides stable listener FD/name so the test can restart mock compositor while client reconnects to same display endpoint.
- **Risks:**  
  - Hardcoded max display scan (`32`) may fail in crowded runtime dirs.  
  - Uses `printf` diagnostics only (no structured test logging).  
  - Stale-socket removal policy is permission-bit based; unusual file modes could behave unexpectedly.
- **Study notes:** Confirm behavior against actual Wayland compositor socket-creation conventions (the code already notes divergence from KWin around `O_CLOEXEC`).

### FILE: `sources/desktop/qtbase/tests/auto/wayland/reconnect/wl-socket.h`
- **Purpose:** C API declaration for socket lifecycle and metadata access used from C++ test code.
- **Important symbols/configuration:** `wl_socket_create`, `wl_socket_get_fd`, `wl_socket_get_display_name`, `wl_socket_destroy`, `extern "C"` guards.
- **Dependencies:** Paired with `wl-socket.c`; consumed by C++ test TU.
- **Integration role:** ABI bridge allowing Qt C++ test harness to use low-level C socket setup.
- **Risks:** Declaration mismatch: header declares `char *wl_socket_get_display_name(...)`, implementation returns `const char *`; this constness inconsistency can trigger warnings or API misuse assumptions.
- **Study notes:** Align signature constness in header/implementation to avoid drift and improve API clarity.

