# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qradiobutton/tst_qradiobutton.cpp

Source group: `group-016824-7279d75fefc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qradiobutton/.gitignore`

- **Purpose**: Ignores the local test binary `tst_qradiobutton`.
- **Important symbols/configuration**: Single ignore entry: `tst_qradiobutton`.
- **Dependencies**: None.
- **Integration role**: Keeps build artifacts from this test directory out of version control.
- **Risks**: If binary naming changes, ignore rule may miss new artifact names.
- **Study notes**: Confirms this directory is expected to produce one primary test executable.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qradiobutton/CMakeLists.txt`

- **Purpose**: Defines build setup for the `tst_qradiobutton` Qt auto-test.
- **Important symbols/configuration**:
  - Conditional standalone setup when not inside full Qt build:
    - `QT_BUILD_STANDALONE_TESTS`
    - `QT_BUILDING_QT`
    - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - Test target via `qt_internal_add_test(tst_qradiobutton ...)`.
  - Source: `tst_qradiobutton.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: CMake (>=3.16 in standalone mode), Qt6 build internals, GUI/Widgets modules.
- **Integration role**: Registers this test with Qt’s internal test infrastructure for both in-tree and standalone test execution.
- **Risks**: Tight coupling to Qt internal CMake APIs (`qt_internal_add_test`), so external/non-Qt build environments may not be compatible.
- **Study notes**: Useful example of dual-mode Qt test configuration (monorepo vs standalone).

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qradiobutton/tst_qradiobutton.cpp`

- **Purpose**: Verifies specific `QRadioButton` behavior: shortcut-triggered checking without focus steal, plus `sizeHint`/`minimumSizeHint` consistency.
- **Important symbols/configuration**:
  - Test class: `tst_QRadioButton : QObject` with `Q_OBJECT`.
  - Test slots:
    - `task190739_focus()` guarded by `#if QT_CONFIG(shortcut)`.
    - `minimumSizeHint()`.
  - `QTEST_MAIN(tst_QRadioButton)` entry point.
  - Wayland guard:
    - Skips on platform names starting with `"wayland"` using `QSKIP`.
- **Dependencies**:
  - Qt Test (`QTest` APIs including `qWaitForWindowActive`, `keyClick`, `QTRY_VERIFY`).
  - Widgets: `QRadioButton`, `QPushButton`, `QLineEdit`, `QVBoxLayout`, `QWidget`.
  - GUI app platform query via `QGuiApplication`.
- **Integration role**: Regression coverage in Qt Widgets auto-tests, likely tied to historical bug/task `190739`.
- **Risks**:
  - Platform variability: explicit Wayland skip indicates unresolved behavior difference.
  - Timing/focus sensitivity: key simulation + async verify can be flaky under CI load.
  - Shortcut-feature dependency: test coverage reduced when `QT_CONFIG(shortcut)` is disabled.
- **Study notes**:
  - Test asserts shortcut checks the radio button but focus remains on the line edit.
  - `minimumSizeHint` test ensures sizing contract equality for this control in this scenario.


