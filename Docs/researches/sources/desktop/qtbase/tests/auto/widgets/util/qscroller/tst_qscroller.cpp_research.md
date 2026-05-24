# Research: sources/desktop/qtbase/tests/auto/widgets/util/qscroller/tst_qscroller.cpp

Source group: `group-016786-96c1dcb234cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/util/qscroller/BLACKLIST`

- **Purpose:** Platform-specific expected-failure/skip list for `tst_qscroller` cases that are known broken or unstable.
- **Important entries:**
  - `[scrollTo]`: `macos`, later `android`
  - `[scroll]`: `macos` (`QTBUG-87409`)
  - `[overshoot_segments]`: `macos`, `windows` (`QTBUG-134105`)
- **Configuration role:** Acts as test gating metadata for CI/lab platforms without changing test code.
- **Integration role:** Keeps repository-wide test signal usable while upstream bugs remain unresolved.
- **Risks:** Duplicate `[scrollTo]` sections rely on blacklist parser behavior; if semantics change, one platform entry could be missed.
- **Study notes:** Track referenced QTBUGs before removing entries; these entries indicate historically flaky geometry/gesture physics paths on macOS/Windows/Android.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/util/qscroller/CMakeLists.txt`

- **Purpose:** Defines and wires the `tst_qscroller` auto test target.
- **Important symbols/configuration:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - `qt_internal_add_test(tst_qscroller ...)`
- **Dependencies:**
  - Public: `Qt::Gui`, `Qt::Widgets`
  - Private: `Qt::GuiPrivate`, `Qt::WidgetsPrivate`
- **Integration role:** Ensures this test can run both in full Qt builds and standalone test mode.
- **Risks:** Private module linkage couples test to internal APIs and can break on internal refactors.
- **Study notes:** Private deps are intentional because test validates internal scroller behavior (not only public API surface).

### FILE: `sources/desktop/qtbase/tests/auto/widgets/util/qscroller/tst_qscroller.cpp`

- **Purpose:** End-to-end and regression coverage for `QScroller` gesture-driven scrolling, overshoot behavior, multi-window lifecycle, and timestamp correctness.
- **Core test scaffolding:**
  - `tst_QScrollerWidget`: custom widget handling `QEvent::ScrollPrepare` and `QEvent::Scroll`, capturing flags/positions/overshoot.
  - `tst_QScroller`: test object with slots for scenarios and helpers to synthesize touch sequences.
  - `m_touchScreen`: synthetic touch device from `QTest::createTouchDevice()`.
- **Important symbols/scenarios:**
  - `kineticScroll(...)`: asserts intermediate scroller states (`Inactive -> Pressed -> Dragging -> Scrolling`) and first-scroll behavior.
  - `kineticScrollNoTest(...)`: drives motion without strict mid-flight assertions (used for edge/fallback cases).
  - `staticScrollers()`: one-scroller-per-object behavior and null safety.
  - `scrollerProperties()`: verifies set/get for many `QScrollerProperties::ScrollMetric` values, easing curve, overshoot policy, frame rate.
  - `scrollTo()`, `scroll()`: direct API scroll and touch gesture scroll flow.
  - `overshoot_data()` + `overshoot()`: data-driven overshoot policy/distance checks.
  - `overshoot_segments()`: inspects `QScrollerPrivate::xSegments` invariants (internal behavior).
  - `multipleWindows()`: regression safety when one scrolling window is destroyed (`QTBUG-71232` context).
  - `mouseEventTimestamp()`: validates monotonic preserved timestamps through gesture filtering/replay (`QTBUG-102010` context).
- **Dependencies:**
  - Public QtTest/Widgets/Gui/Core APIs for event synthesis and async assertions (`QTRY_*`, `qWaitForWindowExposed`, mouse/touch simulation).
  - Private headers: `qscroller_p.h`, `qevent_p.h`, `qeventpoint_p.h`, `qapplication_p.h`, plus `qpa/qwindowsysteminterface.h`.
- **Integration role:** High-value regression net around platform-sensitive input/event timing logic where behavior differs by backend/window system.
- **Risks:**
  - Timing sensitivity from `qWait(200)` and frame-based waits can cause flakiness under load/slow CI.
  - Requires exposed/active windows; headless or compositor-odd environments may skip/fail.
  - Private API assertions (`QScrollerPrivate`) are brittle against internal refactoring.
- **Study notes:** Use this file as reference for Qt gesture test patterns: synthetic `QEventPoint` mutation, state-driven `QScroller` assertions, and data-driven overshoot policy validation.

