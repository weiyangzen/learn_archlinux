# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent/tst_qmouseevent.cpp

Source group: `group-016214-15917d226131`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent/.gitignore`

- Purpose: Ignores the built test binary `tst_qmouseevent` in this test directory.
- Important symbols/config: Single ignore entry `tst_qmouseevent`.
- Dependencies: Depends on local build outputs naming convention (Qt test target name matches binary).
- Integration role: Keeps repository clean during local/CI test builds for this specific auto-test.
- Risks: If build system output name changes, ignore rule may become stale and artifacts could show up in git status.
- Study notes: Confirms this directory is intended to build one executable test target with the same basename.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent/CMakeLists.txt`

- Purpose: Declares and wires the `tst_qmouseevent` Qt auto-test target.
- Important symbols/config:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps minimal project context.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qmouseevent ...)` with source `tst_qmouseevent.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate` (private API required by test internals).
- Dependencies: Qt test infrastructure/macros, public GUI module, and private GUI internals.
- Integration role: Registers this test in Qt’s test suite and enables both in-tree and standalone execution modes.
- Risks: Reliance on `Qt::GuiPrivate` makes test sensitive to internal API churn across Qt revisions.
- Study notes: The private linkage is a signal the test validates behavior not reachable through public API alone.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent/tst_qmouseevent.cpp`

- Purpose: Validates `QMouseEvent` semantics, delivery, point/grabber state, velocity updates, cloning behavior, and per-instance state isolation.
- Important symbols/config:
  - `MouseEventWidget : QWindow` overrides `mousePressEvent`, `mouseMoveEvent`, `mouseReleaseEvent` to capture observed event fields.
  - Logging category: `Q_LOGGING_CATEGORY(lcTests, "qt.gui.tests")`.
  - Test class `tst_QMouseEvent` with slots:
    - `mouseEventBasic`: begin/end event semantics and position fields.
    - `checkMousePressEvent(_data)`: button/modifier propagation on press.
    - `checkMouseReleaseEvent(_data)`: button/modifier propagation on release.
    - `grabbers(_data)`: exclusive/passive grabber persistence and cleanup after release.
    - `velocity`: timestamp progression and positive velocity through moves.
    - `clone`: clone detachment from later acceptance mutations.
    - `detachSynthesized`: confirms separate event instances keep independent position/global state.
  - Uses private internals: `QPointingDevicePrivate::get(...)->activePoints`, `pointById(0)`.
- Dependencies:
  - Qt Test (`QTest`, `QTEST_MAIN`, data-driven rows, `QTRY_COMPARE`).
  - Qt GUI event stack (`QMouseEvent`, `QEventPoint`, `QWindow`).
  - Private header `QtGui/private/qpointingdevice_p.h`.
- Integration role: Regression coverage for low-level pointer/mouse event behavior used by higher GUI input handling paths.
- Risks:
  - Internal-state coupling (`activePoints`, point id assumptions) can break on Qt internals refactors without functional regressions.
  - Timing-sensitive assertions (`timestamp` monotonicity, velocity > 0) may be flaky on unusual platforms/backends.
  - Minor maintainability issue: repeated misspelling `Recieved` in state flags.
- Study notes:
  - Grabbing behavior is intentionally tested via `QWindow` as grabber for simplicity, even if atypical in production.
  - Test distinguishes event lifecycle (`isBeginEvent`/`isEndEvent`) from button state masks.
  - `clone` test focuses on acceptance-state copy semantics, not deep behavioral equivalence across all fields.

