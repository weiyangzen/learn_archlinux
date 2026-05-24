# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbar/tst_qtoolbar.cpp

Source group: `group-016842-4532a9dd0460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbar/.gitignore`
- **Purpose**: Ignore the built test executable `tst_qtoolbar` in this test directory.
- **Important symbols/config**: Single entry `tst_qtoolbar`.
- **Dependencies**: None.
- **Integration role**: Keeps local/build artifacts out of VCS for this auto-test.
- **Risks**: If binary naming changes, ignore rule may become stale.
- **Study notes**: Confirms expected test target name used by build files.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbar/CMakeLists.txt`
- **Purpose**: Define and register the `tst_qtoolbar` Qt auto-test target.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - `qt_internal_add_test(tst_qtoolbar ...)`
- **Dependencies**:
  - Public: `Qt::Gui`, `Qt::Widgets`
  - Private: `Qt::GuiPrivate`, `Qt::WidgetsPrivate`
  - Source: `tst_qtoolbar.cpp`
- **Integration role**: Hooks this test into Qt’s internal test framework for both in-tree and standalone contexts.
- **Risks**: Private module linkage means sensitivity to Qt internals and potential breakage across refactors.
- **Study notes**: Target name aligns with `.gitignore` and `QTEST_MAIN` output binary.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbar/tst_qtoolbar.cpp`
- **Purpose**: Comprehensive behavioral/regression test suite for `QToolBar` API and UI behavior.
- **Important symbols/config**:
  - Test class: `tst_QToolBar` with many slots covering property semantics, action/widget insertion, geometry, visibility, ownership, shortcuts, style-sheet icon sizing, and regression cases.
  - Helper/global: `QAction *triggered` + `slot(QAction*)` to verify emitted action identity.
  - Helper class: `ShowHideEventCounter` event filter for non-spontaneous `Show/Hide` count checks (CPU/event churn regression).
  - Platform guards/skips: Wayland skips in `accel`, `task197996_visibility`, `extraCpuConsumption`; macOS mnemonic toggle via `qt_set_sequence_auto_mnemonic`.
  - Uses private API: `QToolBarExtension` (`qtoolbarextension_p.h`) and `QApplicationPrivate` include.
- **Dependencies**:
  - Qt Test stack: `QTest`, `QSignalSpy`, `QTRY_*`.
  - Widgets stack: `QToolBar`, `QMainWindow`, `QToolButton`, `QWidgetAction`, `QMenu`, `QLineEdit`, `QLabel`, `QStyle`.
  - Private internals for overflow-extension behavior checks.
- **Integration role**:
  - Validates signal emission/no-op semantics (`movableChanged`, `allowedAreasChanged`, `orientationChanged`, `iconSizeChanged`, `toolButtonStyleChanged`, `visibilityChanged`).
  - Guards historical bugs (`QTBUG-54676`, `task191727`, `task197996`) and style-sheet precedence rules.
  - Exercises both pure API state transitions and interactive UI paths (mouse clicks, keyboard mnemonics, overflow menu).
- **Risks**:
  - UI timing/flakiness risk due to exposure/active-window waits and event-loop dependence.
  - Private-header dependency can break when internal widget implementation changes.
  - Known Wayland instability is explicitly skipped, so coverage gap remains there.
  - Global mutable `triggered` is simple but non-thread-safe (acceptable here since tests are single-threaded).
- **Study notes**:
  - Distinguishes explicit toolbar settings from inherited `QMainWindow` defaults (icon size and tool button style precedence).
  - Good reference for expected `QToolBar` action ownership/lifetime when moved between toolbars.
  - `iconSizeStyleSheet()` captures precedence rule: explicit `setIconSize()` overrides stylesheet `icon-size` updates for that toolbar.

