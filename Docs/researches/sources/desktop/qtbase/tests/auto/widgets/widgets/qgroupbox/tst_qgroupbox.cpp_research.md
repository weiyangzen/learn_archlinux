# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qgroupbox/tst_qgroupbox.cpp

Source group: `group-016808-d7f6fa9e49c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qgroupbox/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qgroupbox` in this test directory.
- **Important config**: Single ignore rule: `tst_qgroupbox`.
- **Dependencies**: None at code level; tied to local build artifact naming.
- **Integration role**: Keeps repo clean when building/running Qt auto tests locally.
- **Risks**: If executable name changes, stale binaries may no longer be ignored.
- **Study notes**: Confirms expected target name used by build/test setup.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qgroupbox/CMakeLists.txt`
- **Purpose**: Declares and wires the `tst_qgroupbox` auto test target.
- **Important symbols/configuration**:
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qgroupbox ...)`.
  - Source: `tst_qgroupbox.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Public + private Qt modules indicate tests touch internal/platform behavior beyond pure public API.
- **Integration role**: Registers this test in Qt’s test infrastructure and enables standalone execution mode.
- **Risks**: Reliance on private libs can break with internal refactors even when public behavior is unchanged.
- **Study notes**: Private dependencies foreshadow coverage of event routing/style/platform-key behavior.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qgroupbox/tst_qgroupbox.cpp`
- **Purpose**: Comprehensive behavioral regression test suite for `QGroupBox` (title/checkability/check state, signal semantics, child enablement, focus, mouse/key interaction, and historical bug regressions).
- **Important symbols/configuration**:
  - Main test class: `tst_QGroupBox` (`QTEST_MAIN` entry).
  - Data-driven tests: `setTitle_data`, `setCheckable_data`, `setChecked_data`, `clicked_data`.
  - Signal/state tests: `toggled`, `clicked`, `toggledVsClicked`, timestamp slots (`clickTimestampSlot`, `toggleTimestampSlot`).
  - Enablement propagation tests: `enabledPropagation`, `enabledChildPropagation`, `childrenAreDisabled`.
  - UI behavior tests: `sizeHint`, `propagateFocus`, `buttonPressKeys`.
  - Bug-specific tests:
    - `task_QTBUG_19170_ignoreMouseReleaseEvent`
    - `task_QTBUG_15519_propagateMouseEvents`
  - Helpers:
    - `CustomGroupBox` exposes `initStyleOption()` via `styleOption()`.
    - `MouseEventTestWidget` captures propagated mouse events.
    - `sendMouseMoveEvent()` synthesizes move without cursor motion.
- **Dependencies**:
  - Qt Test stack: `QTest`, `QSignalSpy`.
  - Widgets/style APIs: `QGroupBox`, `QStyle`, `QStyleOptionGroupBox`, layouts/controls.
  - Private platform APIs: `QGuiApplicationPrivate`, `QPlatformTheme`, `QApplication` private include.
- **Integration role**: Guards `QGroupBox` contract and historical fixes across style hit-testing, event propagation, and platform key hints; acts as regression safety net for widgets subsystem changes.
- **Risks**:
  - Platform variance: explicit Wayland skip in `propagateFocus` signals known instability.
  - Style/theme dependence: subcontrol rect hit-testing may vary with style engines.
  - Private API coupling: tests may need churn with internal Qt changes.
  - Timing/order assumptions: `toggled` before `clicked` ordering is asserted.
- **Study notes**:
  - Distinguishes user-triggered vs programmatic state changes (`clicked` should not fire on `setChecked()`).
  - Verifies disabled children are not force-disabled (`WA_ForceDisabled` remains false), clarifying nuanced enablement semantics.
  - `ButtonPressKeys` coverage ties widget activation to platform theme policy, not hardcoded key list.

