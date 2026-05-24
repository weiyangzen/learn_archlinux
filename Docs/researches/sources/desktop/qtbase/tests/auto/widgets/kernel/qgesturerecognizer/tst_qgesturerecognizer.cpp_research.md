# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qgesturerecognizer/tst_qgesturerecognizer.cpp

Source group: `group-016761-b541ac4cc405`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qgesturerecognizer/CMakeLists.txt`

- **Purpose:** Defines the `tst_qgesturerecognizer` autotest target in Qt Widgets kernel tests.
- **Important symbols/configuration:**  
  - `qt_internal_add_test(tst_qgesturerecognizer ...)` registers the test executable.  
  - Conditional standalone setup: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` enables local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Source list is only `tst_qgesturerecognizer.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
- **Dependencies:** Qt internal build macros and private Qt modules (`CorePrivate`, `GuiPrivate`) indicate this test validates internal gesture behavior, not only public API contracts.
- **Integration role:** Hooks this test into Qt’s standard test infrastructure; can run both inside full Qt build and as standalone test project.
- **Risks:** Reliance on private modules/macros increases fragility across internal refactors; standalone conditional logic can break if Qt build internals packaging changes.
- **Study notes:** The private library linkage is a signal to inspect recognizer internals and platform paths in the `.cpp` rather than expecting pure black-box GUI testing.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qgesturerecognizer/tst_qgesturerecognizer.cpp`

- **Purpose:** End-to-end gesture recognizer regression test for `Pan`, `Pinch`, `Swipe`, and tap replay behavior on QWidget-based input delivery.
- **Important symbols/configuration:**  
  - Test class: `tst_QGestureRecognizer` with slots `panGesture`, `pinchGesture`, `swipeGesture`, `touchReplay` (+ `_data` providers).  
  - Runtime config: `qputenv("QT_PAN_TOUCHPOINTS", "2")` forces deterministic 2-point pan threshold behavior.  
  - Device setup: `m_touchDevice(QTest::createTouchDevice())`.  
  - Screen-derived swipe spacing: `m_fingerDistance` from primary screen DPI.  
  - Helper routines: `pressSequence`, `linearSequence`, `releaseSequence` encapsulate multi-touch event generation.
  - Harness widget: `TestWidget` grabs requested gestures, tracks completion flags, and records swipe angle/directions/state from `QGestureEvent`.
  - Known expectation gaps are documented with `QEXPECT_FAIL` for specific swipe axis direction edge cases.
- **Dependencies:**  
  - `QtTest` for data-driven test framework and synthetic touch input.  
  - `QtWidgets` (`QWidget`, gesture events), `QtGui` (`QScreen`, `QPointingDevice`).  
  - `QWindowSystemInterface` path under `Q_OS_OHOS` for native gesture injection (pinch uses `QNativeGestureEvent`-style flow there).
- **Integration role:** Validates gesture recognizer behavior at widget event boundary, including platform-specific event source differences (standard touch vs OHOS native gesture stream) and regressions tied to historical bugs (`QTBUG-15768`, `QTBUG-46195` comments).
- **Risks:**  
  - Potential flakiness from window exposure/activation timing (`qWaitForWindowExposed`, `qWaitForWindowActive`, `QTRY_VERIFY`).  
  - Geometry and DPI dependence (`primaryScreen`, physical DPI) can vary across CI environments.  
  - Test correctness partially constrained by acknowledged failures (`QEXPECT_FAIL`), so some directional semantics remain unresolved by design.  
  - OHOS branch diverges significantly in event source path, increasing maintenance burden and risk of behavior drift from non-OHOS platforms.
- **Study notes:**  
  - Swipe test explicitly requires 3 fingers after initial 2-point start, then checks cancellation/finish transitions and post-release non-retrigger behavior.  
  - `touchReplay()` verifies that unhandled touch can still be replayed/converted into gesture recognition for child widget (`Qt::TapGesture`) via window-level touch injection.  
  - `gestureReceived()` only marks true on `Qt::GestureFinished`, so “updated-only” states are intentionally distinguished from successful completion.

