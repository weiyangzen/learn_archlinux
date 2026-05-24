# Research: sources/desktop/qtbase/tests/auto/wayland/client/run-with-all-shells.sh

Source group: `group-016675-5317598d0daf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/wayland/client/CMakeLists.txt`

- **Purpose:** Defines the `tst_client` Wayland client auto-test target for Qt’s CMake build.
- **Important symbols/configuration:**
  - `qt_internal_add_test(tst_client ...)` creates the test executable.
  - `SOURCES`: `tst_client.cpp`.
  - `LIBRARIES`: links `SharedClientTest` (provides shared Wayland/mock compositor test infra).
  - Commented “ignored key” notes legacy qmake `check.commands` was not translated into active CMake behavior.
- **Dependencies:** Qt internal test macros + `SharedClientTest` target availability.
- **Integration role:** Build-system entrypoint that wires this directory into Qt’s test suite.
- **Risks:** If `SharedClientTest` changes or disappears, this test fails to link; missing migrated `check.commands` behavior can hide shell-matrix coverage unless handled elsewhere.
- **Study notes:** Track where `SharedClientTest` is defined and how CI triggers multi-shell runs under CMake.

## `sources/desktop/qtbase/tests/auto/wayland/client/run-with-all-shells.sh`

- **Purpose:** Wrapper to execute a test command under multiple Wayland shell integrations.
- **Important symbols/configuration:**
  - `set -ex`: fail fast and echo commands.
  - Runs `$@` three times:
    1. current/default env,
    2. `QT_WAYLAND_SHELL_INTEGRATION=wl-shell`,
    3. `QT_WAYLAND_SHELL_INTEGRATION=ivi-shell`.
- **Dependencies:** Bash, callable test command passed as arguments, Wayland plugin honoring `QT_WAYLAND_SHELL_INTEGRATION`.
- **Integration role:** Legacy test-runner helper for protocol/shell compatibility coverage.
- **Risks:** No quoting guard around `$@` (argument splitting risk); duplicate `wl-shell` run if default already `wl-shell`; `set -e` aborts remaining variants on first failure.
- **Study notes:** Check whether modern CMake/CTest still invokes this script or if coverage moved into CI matrix.

## `sources/desktop/qtbase/tests/auto/wayland/client/tst_client.cpp`

- **Purpose:** End-to-end Qt Wayland client behavior tests using a mock compositor, validating window lifecycle, focus/input dispatch, backing-store rendering, DnD flow, popup/transient behavior, and long-title robustness.
- **Important symbols/configuration:**
  - `TestCompositor : WlShellCompositor`: enables auto-configure and adds `DataDeviceManager` at `dataDeviceVersion = 1`.
  - `TestWindow`: raster `QWindow` with event counters and manual `QBackingStore` painting (magenta fill in `exposeEvent`).
  - `DndWindow`: starts `QDrag` on first mouse press with MIME payload + custom pixmap.
  - `DNDTest`: helper slots (`finishMouseDrag`, `touchDrag`) that emit compositor-side DnD protocol events.
  - Test slots in `tst_WaylandClient`: `createDestroyWindow`, `events`, `backingStore`, `touchDrag`, `mouseDrag`, `dontCrashOnMultipleCommits`, `hiddenTransientParent`, `hiddenPopupParent`, long-title tests; GL test is compiled conditionally and skipped at runtime.
  - `main()` hard-sets runtime environment:
    - `XDG_RUNTIME_DIR` to `QTemporaryDir`,
    - `QT_QPA_PLATFORM=wayland`,
    - default `QT_WAYLAND_SHELL_INTEGRATION=wl-shell` if unset.
- **Dependencies:**
  - Qt modules: `QtTest`, `QtGui`/windowing/input APIs, optional OpenGL.
  - Private APIs: `qwaylandintegration_p.h`, `qguiapplication_p.h`.
  - Mock compositor framework from `mockcompositor.h` and related Wayland protocol helpers/macros (`QCOMPOSITOR_TRY_VERIFY`, `exec`, `send*` methods).
- **Integration role:** High-signal regression suite for Wayland client plugin behavior and protocol handling across keyboard/pointer/touch/DnD/window-state paths.
- **Risks:**
  - Uses private Qt headers and mock protocol timing; brittle against internal API/protocol sequencing changes.
  - Asynchronous event ordering can cause flakes (`QTRY_*`, explicit frame sequencing, bug references QTBUG-66563/66537).
  - GL coverage is effectively disabled (`QSKIP`), leaving rendering-path gaps.
  - Environment forcing in `main()` may mask platform-matrix differences.
- **Study notes:**
  - Pay attention to keycode conversion comment (`xkb` path: sent keycode uses `-8`, expected native scancode `+8` effect).
  - `hiddenPopupParent` explicitly requires mouse serial/seat before popup creation under `wl_shell`.
  - Backing-store assertions validate compositor image content at frame-margin-adjusted coordinates.
  - DnD tests rely on compositor-emitted `dragStarted` signal chaining into helper slots; protocol flow comprehension is key for debugging failures.

