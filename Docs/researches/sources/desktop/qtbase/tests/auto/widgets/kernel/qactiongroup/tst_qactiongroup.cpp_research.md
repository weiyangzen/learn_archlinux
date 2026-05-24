# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qactiongroup/tst_qactiongroup.cpp

Source group: `group-016753-fc312cd5efd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qactiongroup/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qactiongroup` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qactiongroup`.
- **Dependencies:** None (Git behavior only).
- **Integration role:** Keeps repository clean during local/in-tree test builds.
- **Risks:** If binary naming changes (platform suffixes, config variants), stale artifacts may stop being ignored.
- **Study notes:** Typical per-test `.gitignore` pattern in Qt test folders.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qactiongroup/CMakeLists.txt`
- **Purpose:** Declares and wires the `tst_qactiongroup` auto test target.
- **Important symbols/config:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `cmake_minimum_required(3.16)` and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qactiongroup ...)`.
  - Source: `tst_qactiongroup.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies:** Qt build internals + Widgets/Gui modules.
- **Integration role:** Makes this test runnable both inside Qt’s superbuild and standalone test mode.
- **Risks:** Build breakage if Qt internal test macros or standalone-test packaging conventions change.
- **Study notes:** This is standard QtBase test CMake scaffolding.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qactiongroup/tst_qactiongroup.cpp`
- **Purpose:** Regression-style widget test for `QActionGroup` behavior with separator actions and menu reattachment.
- **Important symbols/config:**
  - Test class: `tst_QActionGroup` (`QObject`, `Q_OBJECT`).
  - Slots:
    - `cleanup()` checks `QApplication::topLevelWidgets().isEmpty()` to catch leaked top-level widgets.
    - `separators()` is the core scenario.
  - Harness macro: `QTEST_MAIN(tst_QActionGroup)`.
- **Dependencies:** `QTest`, `QMainWindow`, `QMenu`, `QAction`, `QActionGroup`, Qt Widgets event/runtime.
- **Integration role:** Verifies that removing actions from a `QMenu` does not remove them from the `QActionGroup`, including separator handling.
- **Behavior asserted in `separators()`:**
  - Initial group actions added to menu => size `2` (`test one` + separator).
  - Remove all menu actions => size `0`.
  - Add new grouped action (`test two`) and re-add full group => size `3`.
- **Risks:**
  - Subtle ownership/containment assumptions: removing from `QMenu` must not mutate `QActionGroup`.
  - Potential regression surface around separator actions being treated differently from normal actions.
- **Study notes:** The test intentionally uses action parentage (`new QAction(&actGroup)`) plus explicit `addAction(separator)` to exercise group membership and menu sync paths.

