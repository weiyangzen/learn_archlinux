# Research: sources/desktop/qtbase/tests/auto/wayland/output/tst_output.cpp

Source group: `group-016683-997c02d5157c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/wayland/output/CMakeLists.txt`

- **Purpose**: Defines the `tst_output` Wayland auto-test target for QtBase.
- **Important symbols/configuration**:
  - `qt_internal_add_test(tst_output ...)` registers the test binary.
  - `SOURCES tst_output.cpp` binds the single test source file.
  - `LIBRARIES SharedClientTest` links common Wayland client/compositor test utilities.
- **Dependencies**:
  - Qt internal CMake test macro system.
  - `SharedClientTest` helper library (provides mock compositor/client infra used in the test source).
- **Integration role**:
  - Hooks this test into Qt’s automated test suite for Wayland output/screen behavior.
- **Risks / maintenance notes**:
  - Tight coupling to internal test helper library naming; refactors in shared test infra can silently break this target.
  - Minimal target definition means behavior/scoping is almost entirely controlled by shared macros and linked helpers.
- **Study notes**:
  - Good entry point for locating where Wayland output behavior tests are wired into build/test orchestration before reading implementation details.

---

### `sources/desktop/qtbase/tests/auto/wayland/output/tst_output.cpp`

- **Purpose**: Verifies Qt Wayland client screen/output handling under dynamic compositor events (add/remove outputs, geometry changes, HiDPI scaling, window screen assignment).
- **Important symbols/configuration**:
  - Class: `tst_output : QObject, DefaultCompositor`.
  - Lifecycle:
    - `initTestCase()` sets `m_config.autoConfigure = true`, `m_config.autoEnter = false`.
    - `cleanup()` asserts compositor/client cleanup invariants:
      - exactly one default `Output` remains,
      - exactly one `QGuiApplication` screen remains,
      - compositor state is clean (`isClean()`).
  - Test cases:
    - `primaryScreen()` validates default screen metadata (`manufacturer`, `model`, DPI, DPR, geometry basics).
    - `secondaryHiDpiScreen()` adds scaled output (`scale=2`) and checks logical/physical DPI and geometry semantics.
    - `addScreenWithGeometryChange()` reproduces geometry move/update flow (QTBUG-62044).
    - `windowScreens()` checks `QRasterWindow::setScreen`, enter/leave events, and fallback behavior.
    - `removePrimaryScreen()` removes primary while window/input activity continues; regression against crash.
    - `screenOrder()` verifies stable ordering when adding/removing outputs (QTBUG-72828).
    - `removeAllScreens()` tests temporary no-screen state and recovery with existing/new windows.
  - Macros/helpers:
    - `QCOMPOSITOR_TRY_COMPARE`, `QCOMPOSITOR_TRY_VERIFY`, `QTRY_COMPARE`, `QTRY_VERIFY` for async eventual consistency.
    - `exec([&]{...})` to run compositor-side mutations.
    - `QCOMPOSITOR_TEST_MAIN(tst_output)` bootstraps test main.
- **Dependencies**:
  - Mock compositor test framework: `mockcompositor.h`, `MockCompositor` namespace, `DefaultCompositor`, `Output`, pointer/xdg helpers.
  - Qt GUI stack: `QGuiApplication`, `QScreen`, `QRasterWindow`.
  - Wayland/XDG test protocol abstractions (`xdgSurface`, `xdgToplevel`, `sendEnter/Leave`, ping/pong).
- **Integration role**:
  - Acts as regression and behavioral contract coverage for Qt’s Wayland platform plugin around screen topology, DPI interpretation, and window-screen reassignment under live output churn.
- **Risks / fragile areas**:
  - Asynchronous timing sensitivity: heavy reliance on `TRY_*` macros; failures can be flaky under slow CI or event-loop timing shifts.
  - Behavior is partly bug-history-driven (QTBUG references), so platform behavior changes may require expectation updates.
  - Test assumes deterministic screen ordering by insertion path in some scenarios.
  - Comments indicate known DPI semantic mismatch (“dots means device pixels”); future DPI model changes could invalidate assertions.
- **Study notes**:
  - Read this together with mock compositor output model (`OutputData`, `sendGeometry`, `sendDone`) to understand event causality.
  - Useful map of real-world edge cases: no screens at runtime, primary removal, multi-output enter/leave arbitration.
  - Cleanup invariants are strict and reveal intended steady-state guarantees for other Wayland screen tests.

