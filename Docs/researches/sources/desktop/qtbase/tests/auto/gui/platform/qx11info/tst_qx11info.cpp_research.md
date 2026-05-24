# Research: sources/desktop/qtbase/tests/auto/gui/platform/qx11info/tst_qx11info.cpp

Source group: `group-016259-dbecab680d52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/platform/qx11info/CMakeLists.txt`
- **Purpose**: Defines the `tst_qx11info` auto test target for Qt’s X11 platform helper APIs (`QX11Info`).
- **Important symbols/config**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qx11info ...)` registers the test with one source file.
  - Linked libs: `Qt::GuiPrivate` and `XCB::XCB`.
- **Dependencies**:
  - Qt internal test macros/build internals.
  - Private Qt GUI API surface (not public ABI-stable API).
  - System XCB library.
- **Integration role**:
  - Hooks this test into QtBase GUI/platform test suite.
  - Ensures X11-specific behavior is validated where XCB support is available.
- **Risks**:
  - Reliance on `Qt::GuiPrivate` ties test to internal API changes.
  - XCB linkage can fail on environments lacking X11/XCB dev packages.
- **Study notes**:
  - This file is minimal and mostly declarative; the real behavioral coverage is entirely in `tst_qx11info.cpp`.

### `sources/desktop/qtbase/tests/auto/gui/platform/qx11info/tst_qx11info.cpp`
- **Purpose**: Regression/behavior test suite for `QX11Info` under X11, including safety before app init, startup ID handling, platform detection, X11 app/user time tracking, event queue peeker cache behavior, and compositing-manager query crash safety.
- **Important symbols/config**:
  - Test class: `tst_QX11Info` with slots:
    - `staticFunctionsBeforeQGuiApplication`, `startupId`, `isPlatformX11`, `appTime`, `peeker`, `isCompositingManagerRunning`.
  - `checkSkip()` skips on Wayland/offscreen backends.
  - `Q_CONSTRUCTOR_FUNCTION(initialize)` sets `DESKTOP_STARTUP_ID` before test runtime.
  - `PeekerTest : QWindow` stress-tests:
    - `QX11Info::generatePeekerId`, `peekEventQueue`, `removePeekerId`
    - modes `PeekDefault` / `PeekFromCachedIndex`
    - cache/index correctness via ordered `PropertyNotify` events.
  - Entry macro: `QTEST_APPLESS_MAIN(tst_QX11Info)`.
- **Dependencies**:
  - QtTest (`QVERIFY`, `QCOMPARE`, `QSKIP`, wait helpers).
  - Qt GUI (`QGuiApplication`, `QWindow`, expose events).
  - Private header `qtx11extras_p.h` (internal `QX11Info` APIs).
  - Raw XCB types/calls (`xcb_connection_t`, atoms, property changes, event structs).
- **Integration role**:
  - Guards Qt’s X11 integration layer against regressions in startup notification, event timestamping, and event-queue peeker cache semantics.
  - Encodes specific bug regressions (comments reference QTBUG-62354 and QTBUG-91913).
- **Risks**:
  - **Environment sensitivity**: requires true X11 runtime; non-X11 platforms skip, reducing coverage in Wayland-heavy CI.
  - **Flakiness potential**: timing-dependent paths (`qWait(100)`, window exposure, event ordering) may vary under CI load.
  - **Private API coupling**: tests may need updates after internal refactors.
  - **Hardcoded defaults**: pre-app `appDpiX/Y == 75` and other default assumptions could break with backend policy changes.
- **Study notes**:
  - Good example of testing both “no crash/no app instance” behavior and “stateful cache correctness” in one suite.
  - Several checks are intentionally “didn’t crash” rather than strict value assertions, reflecting platform variability.
  - `#if 0` blocks indicate legacy/disabled assertions worth reviewing if behavior contracts are clarified later.

