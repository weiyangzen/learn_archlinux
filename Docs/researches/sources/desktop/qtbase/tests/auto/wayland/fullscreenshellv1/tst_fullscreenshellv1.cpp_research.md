# Research: sources/desktop/qtbase/tests/auto/wayland/fullscreenshellv1/tst_fullscreenshellv1.cpp

Source group: `group-016679-fe9d6461f567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/fullscreenshellv1/CMakeLists.txt`

- **Purpose**: Declares an auto-test target `tst_client_fullscreenshellv1` for Wayland fullscreen-shell-v1 client behavior.
- **Important symbols/config**:
  - `qt_internal_add_test(...)`: Qt internal CMake macro wiring this as a test executable.
  - `SOURCES`: `tst_fullscreenshellv1.cpp`.
  - `LIBRARIES`: `SharedClientTest` (shared Wayland client/compositor test support).
- **Dependencies**:
  - Qt’s internal test build system macros.
  - `SharedClientTest` helper library from Qt Wayland test infrastructure.
- **Integration role**: Build-system entry point connecting this specific test source into the broader `qtbase` auto-test suite.
- **Risks**:
  - Tight coupling to internal macro/library names; refactors in test infra can silently break build wiring.
  - No explicit compile defs/options here; relies on inherited project defaults.
- **Study notes**:
  - Start from `SharedClientTest` to understand what compositor/test harness behavior is being reused.
  - Compare with sibling Wayland test `CMakeLists.txt` files for common patterns.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/fullscreenshellv1/tst_fullscreenshellv1.cpp`

- **Purpose**: End-to-end-ish client test verifying a Wayland `QRasterWindow` creates and removes a fullscreen-shell-v1 surface correctly against a mock compositor.
- **Important symbols/config**:
  - Test class: `tst_WaylandClientFullScreenShellV1 : QObject, DefaultCompositor`.
  - Test case: `createDestroyWindow()`.
  - Assertions/macros:
    - `QCOMPOSITOR_TRY_VERIFY(fullScreenShellV1()->surfaces().size() == 1)`
    - `QCOMPOSITOR_VERIFY(surface(0))`
    - `QCOMPOSITOR_TRY_VERIFY(!surface(0))`
  - Runtime env setup in `main()`:
    - `XDG_RUNTIME_DIR` -> `QTemporaryDir`
    - `QT_QPA_PLATFORM=wayland`
    - `QT_WAYLAND_SHELL_INTEGRATION=fullscreen-shell-v1`
    - `QT_WAYLAND_DISABLE_WINDOWDECORATION=1`
- **Dependencies**:
  - `mockcompositor.h` / `MockCompositor` test harness.
  - Qt GUI (`QGuiApplication`, `QRasterWindow`), Qt Test (`QTest::qExec`), core temp/env APIs.
- **Integration role**:
  - Validates Qt Wayland client shell integration path for fullscreen-shell-v1 specifically.
  - Guards lifecycle correctness (surface appears on show, disappears on destroy) in CI.
- **Risks**:
  - Timing sensitivity/asynchrony: relies on `TRY_VERIFY` polling semantics; still can be flaky under heavy load.
  - Environment-dependent behavior if Wayland plugin/shell integration loading changes.
  - Narrow coverage: only single-window create/destroy path; no multi-surface, resize/state transition, or error-path checks.
- **Study notes**:
  - Trace `DefaultCompositor`, `fullScreenShellV1()`, and `surface(int)` implementations for exact object-lifetime rules.
  - Confirm how `window.destroy()` differs from implicit destructor path in this harness.
  - Check related Wayland shell tests to map broader coverage and identify missing scenarios.

