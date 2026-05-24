# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qtabbar/tst_qtabbar.cpp

Source group: `group-016836-86b394401740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qtabbar/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qtabbar` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qtabbar`.
- **Dependencies**: None (Git metadata only).
- **Integration role**: Keeps local/build artifacts from polluting source control during Qt test builds.
- **Risks**: Minimal; if binary name changes, ignore rule may become stale.
- **Study notes**: Check whether multi-config generators produce additional artifact names needing ignore coverage.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qtabbar/CMakeLists.txt`
- **Purpose**: Declares and wires the `tst_qtabbar` auto-test target.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Bootstraps standalone mode via `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Registers test with `qt_internal_add_test(tst_qtabbar ...)`.
  - Links `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**:
  - Public Qt modules: GUI + Widgets.
  - Private API dependency via `Qt::WidgetsPrivate` (required by test internals in `.cpp`).
- **Integration role**: Standard QtBase auto-test entry; participates in CI/widget regression coverage.
- **Risks**: Private module linkage can break across internal refactors; standalone/non-standalone behavior depends on build flags.
- **Study notes**: Compare with adjacent widget tests for consistency in private-module usage policy.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qtabbar/tst_qtabbar.cpp`
- **Purpose**: Comprehensive behavioral regression suite for `QTabBar` covering API semantics, layout/geometry, event handling, scrolling, style interactions, and historical bug fixes.
- **Important symbols/config**:
  - Test harness: `tst_QTabBar` (`Q_OBJECT`, `QTEST_MAIN`).
  - Data-driven tests (`*_data`) for parameterized scenarios.
  - Helper subclasses:
    - `TabBar` exposes protected methods (`initStyleOption`, `moveTab`, `tabSizeHint`).
    - `MyTabBar`, `TitleChangeTabBar`, `Widget10052` for targeted bug regressions.
    - `TabBarScrollingProxyStyle` overrides style hints (`SH_TabBar_AllowWheelScrolling`, `SH_TabBar_ElideMode`).
  - Private access: `#include <QtWidgets/private/qtabbar_p.h>` and `QObjectPrivate::get(...)` for `scrollOffset` validation.
  - Conditional coverage: `#if QT_CONFIG(wheelevent)` for wheel/kinetic/high-resolution wheel behavior.
- **Dependencies**:
  - QtTest stack: `QTest`, `QSignalSpy`, synthetic mouse/wheel/key events, async helpers (`QTRY_*`, `qWaitForWindowExposed`).
  - Widgets subsystem: `QTabBar`, `QTabWidget`, `QStyle`, button children (`ScrollLeftButton`/`ScrollRightButton` object names).
  - Platform/style-sensitive inputs: screen geometry, cursor movement, active style metrics/hints.
- **Integration role**:
  - Guards `QTabBar` contract across selection behavior, tab insertion/removal, hidden tabs, close behavior, auto-hide, hover states, scroll button state, and geometry after dynamic changes.
  - Encodes regressions for specific issues (e.g., `QTBUG-94352`, `taskQTBUG_10052_widgetLayoutWhenMoving`).
- **Risks**:
  - **Flakiness potential** from GUI timing, window exposure/activation, cursor movement, and style/platform variance.
  - **Private API coupling** (`QTabBarPrivate::scrollOffset`) may require frequent maintenance on internal refactors.
  - **Style assumptions** (button object names/placement, hint behavior) can vary across platforms/themes.
  - Minor data anomaly to verify: `hoverTab_data()` labels “normal mode” and “document mode” both set `true`.
- **Study notes**:
  - Map tests to `QTabBar` internals handling selection history, scroll offset recalculation, and hover state transitions.
  - Cross-check wheel-event logic against current input-device abstraction (`QPointingDevice`) and platform backends.
  - If extending tests, prefer reducing direct private-field assertions when equivalent public-observable behavior exists.

