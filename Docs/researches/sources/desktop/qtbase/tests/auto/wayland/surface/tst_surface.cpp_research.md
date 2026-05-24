# Research: sources/desktop/qtbase/tests/auto/wayland/surface/tst_surface.cpp

Source group: `group-016691-f673f9ec130b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/wayland/surface/CMakeLists.txt`

- **Purpose:** Defines the `tst_surface` Wayland autotest target in QtBase’s test suite.
- **Important configuration:**
  - `qt_internal_add_test(tst_surface ...)` registers the test with Qt’s internal test infra.
  - `SOURCES tst_surface.cpp` sets single translation unit.
  - `LIBRARIES SharedClientTest` links shared Wayland/mock-compositor test utilities.
- **Dependencies:** Qt’s CMake test macros and the `SharedClientTest` helper library.
- **Integration role:** Build-system entry point that makes the surface behavior tests discoverable/executable in CI.
- **Risks/notes:** Minimal logic here; primary risk is hidden coupling to `SharedClientTest` behavior/versioning.

## FILE: `sources/desktop/qtbase/tests/auto/wayland/surface/tst_surface.cpp`

- **Purpose:** End-to-end Wayland client/compositor interaction tests for surface lifecycle, frame-callback pacing, subsurface behavior, and focus/input routing.
- **Core symbols and structure:**
  - `class tst_surface : QObject, DefaultCompositor` drives tests using `MockCompositor`.
  - Constructor sets `m_config.autoFrameCallback = false` by default for explicit frame control.
  - `cleanup()` enforces compositor state cleanliness after each test (`isClean()/dirtyMessage()`).
  - Test cases:
    - `createDestroySurface()` validates `QWindow` maps to compositor surface creation/destruction.
    - `waitForFrameCallbackRaster()` and `waitForFrameCallbackGl()` verify first commit arrives before callback gating, then subsequent commits follow frame callbacks.
    - `negotiateShmFormat()` currently skipped (`QSKIP`), documents unresolved format-selection expectation.
    - `createSubsurface()`, `createSubsurfaceForHiddenParent()`, `changeToSubsurface()` cover subsurface creation/parenting transitions and regression path (QTBUG-79674).
    - `subsurfaceFocus()` regression test (QTBUG-123455) for pointer-driven focus transfer and keyboard target correctness.
- **Key test mechanisms/config:**
  - `QCOMPOSITOR_TRY_VERIFY/QCOMPOSITOR_TRY_COMPARE` async verification helpers.
  - `exec([&]{ ... })` runs actions in compositor context.
  - `QSignalSpy` monitors `Surface::bufferCommitted` / `Surface::commit`.
  - Conditional OpenGL path under `#if QT_CONFIG(opengl)`.
  - Environment-sensitive branch: `QT_WAYLAND_DISABLE_WINDOWDECORATION` affects expected extra GL buffer.
  - Temporary `autoFrameCallback=true` via `qScopeGuard` in subsurface/focus tests.
- **Dependencies:**
  - Qt GUI/windowing classes (`QWindow`, `QRasterWindow`, optional `QOpenGLWindow`).
  - Wayland mock stack from `mockcompositor.h` (`Surface`, `Subsurface`, `keyboard()`, `pointer()`, xdg helpers).
  - Linux input constant `BTN_LEFT` usage through compositor input simulation path.
- **Integration role:** Guards Qt Wayland client semantics against regressions in rendering cadence, role transitions (toplevel/subsurface), and input-focus routing; high CI value for protocol-behavior stability.
- **Risks and fragility:**
  - Timing-sensitive async assertions can be flaky under slow/loaded CI.
  - GL path depends on runtime decoration env var and may have platform-specific commit patterns.
  - `negotiateShmFormat()` is skipped, leaving a known coverage gap in SHM format negotiation.
  - Tests assume compositor internals (`m_waitingFrameCallbacks`, committed serial fields), so internal refactors may break tests even if external behavior is unchanged.
- **Study notes:**
  - Read this alongside `mockcompositor` internals to understand `exec()` threading and object lifetimes.
  - Focus on frame-callback loop logic and why first commit is exempt from callback gating.
  - Subsurface tests implicitly model Qt window parenting-to-wayland-role mapping; useful when debugging toplevel/subsurface regressions.


