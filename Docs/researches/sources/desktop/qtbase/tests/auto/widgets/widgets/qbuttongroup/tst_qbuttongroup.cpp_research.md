# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qbuttongroup/tst_qbuttongroup.cpp

Source group: `group-016794-7c4905e68351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qbuttongroup/.gitignore`

- **Purpose**: Ignores the built test binary `tst_qbuttongroup` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qbuttongroup`.
- **Dependencies**: Depends on build artifact naming convention used by Qt test build.
- **Integration role**: Keeps local build outputs out of version control for this specific auto-test target.
- **Risks**: If binary naming changes (platform/toolchain suffixes), new artifacts may stop being ignored.
- **Study notes**: Minimal file; confirms expected test executable name for this folder.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qbuttongroup/CMakeLists.txt`

- **Purpose**: Defines and configures the `tst_qbuttongroup` Qt auto-test target.
- **Important symbols/configuration**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, project name, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qbuttongroup ...)`
    - Source: `tst_qbuttongroup.cpp`
    - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Qt internal test infrastructure and Widgets stack, including private API linkage.
- **Integration role**: Registers this test into Qt’s test build graph, supporting both in-tree and standalone test builds.
- **Risks**: Reliance on `Qt::WidgetsPrivate` can break with private API refactors; standalone/in-tree condition must stay aligned with Qt build system expectations.
- **Study notes**: Good reference for how Qt auto tests are packaged with `qt_internal_add_test`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qbuttongroup/tst_qbuttongroup.cpp`

- **Purpose**: Regression and behavior test suite for `QButtonGroup` keyboard navigation, exclusivity, signal emission, ID assignment, and edge-case removal during signal handling.
- **Important symbols/configuration**:
  - Helper classes:
    - `SpecialRadioButton`: posts `Key_Down` on `focusInEvent` to stress keyboard-triggered signal paths.
    - `TestPushButton`: overrides `hitButton()` to ensure click hit-testing uses full rect.
  - Test class `tst_QButtonGroup` slots:
    - `arrowKeyNavigation`, `keyNavigationPushButtons`
    - `exclusive`, `exclusiveWithActions`
    - `testSignals`, `checkedButton`
    - `task106609`, `autoIncrementId`
    - `task209485_removeFromGroupInEventHandler[_data]`
  - Uses `QSignalSpy`, `QTestEventLoop`, `QTRY_*` patterns for async/event-loop-sensitive checks.
  - Gated by `qt_tab_all_widgets()` for keyboard-control-dependent tests.
- **Dependencies**:
  - Public Qt modules: `QTest`, `QtWidgets` classes (`QButtonGroup`, buttons, layouts, dialog, line edit, tool button, action).
  - Private include: `<QtWidgets/private/qapplication_p.h>` and extern `qt_tab_all_widgets()`.
  - Meta-type registration for `QAbstractButton*` in signal spies.
- **Integration role**:
  - Validates interaction semantics across mixed button types and action-backed tool buttons.
  - Protects against historical regressions:
    - Missing paired signal emission when keyboard interaction occurs (`task106609`).
    - Crash risk when removing a button from group inside click handler (`task209485...`).
  - Verifies implicit ID auto-assignment (`-2`, `-3`) and explicit ID handling.
- **Risks**:
  - GUI focus/timing sensitivity can cause platform-specific flakiness (`qWaitForWindowActive/Focused/Exposed`, keyboard-control environment).
  - Private API usage (`qt_tab_all_widgets`) may be brittle across internal Qt changes.
  - Hardcoded assumptions on auto-generated negative IDs may fail if allocation policy changes.
- **Study notes**:
  - Useful map of expected `QButtonGroup` semantics:
    - Exclusive groups maintain one checked button.
    - `checkedButton()` behavior differs in exclusive vs non-exclusive mode.
    - Button/action checked states must stay synchronized for `QToolButton::setDefaultAction`.
  - Event-loop-driven tests (`animateClick`, posted key events) are central for reproducing subtle signal-order bugs.

