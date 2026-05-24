# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qdrag/CMakeLists.txt

Source group: `group-016191-f3051f242f6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qdrag/.gitignore`

- **Purpose**: Ignores the built test binary `tst_qdrag` in this test directory.
- **Important symbols/configuration**: Single ignore entry: `tst_qdrag`.
- **Dependencies**: None (Git metadata only).
- **Integration role**: Keeps local/build artifacts from polluting source control during Qt test builds.
- **Risks**: Minimal; if binary name changes, ignore rule may become stale.
- **Study notes**: Confirms expected test target name used by the build config.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qdrag/CMakeLists.txt`

- **Purpose**: Defines how the `tst_qdrag` auto test is configured and built.
- **Important symbols/configuration**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test registration:
    - `qt_internal_add_test(tst_qdrag ...)`
    - `SOURCES tst_qdrag.cpp`
    - `LIBRARIES Qt::Gui`
- **Dependencies**:
  - CMake (min 3.16 in standalone path).
  - Qt build internals (`Qt6BuildInternals`) for standalone tests.
  - `Qt::Gui` module for `QDrag`/GUI APIs.
- **Integration role**: Hooks this test into Qt’s internal test framework and ensures proper module linkage.
- **Risks**:
  - Build-path branching (standalone vs in-tree) can hide config issues if only one mode is exercised.
  - Dependency on internal Qt CMake macros (`qt_internal_add_test`) ties behavior to Qt’s build system conventions.
- **Study notes**: This file is the canonical source for target naming (`tst_qdrag`) and linkage scope (`Qt::Gui` only).

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qdrag/tst_qdrag.cpp`

- **Purpose**: Unit test validating basic `QDrag` property behavior and default `exec()` outcomes without an active drop target flow.
- **Important symbols/configuration**:
  - Test class: `tst_QDrag : public QObject`
  - Test slot: `void getSetCheck();`
  - Qt test entrypoint: `QTEST_MAIN(tst_QDrag)`
  - Core API under test:
    - `QDrag::setMimeData(QMimeData *)`
    - `QDrag::mimeData()`
    - `QDrag::exec()` and `QDrag::exec(Qt::DropActions)`
- **Dependencies**:
  - Qt Test framework (`QTest`, `QCOMPARE`).
  - `QMimeData`, `QDrag`, Qt core/gui headers.
  - MOC include: `#include "tst_qdrag.moc"`.
- **Integration role**: Serves as a regression/basic-contract test in QtBase GUI kernel tests for ownership and return-value behavior of drag initiation APIs.
- **Risks**:
  - Narrow coverage: only getter/setter and default `exec` return path (`Qt::IgnoreAction`), no real drag/drop interaction or platform event-loop scenarios.
  - Uses `QDrag obj1(0)` and null-reset path; modern ownership/lifetime edge cases beyond this are not exercised.
- **Study notes**:
  - Explicitly documents ownership transfer: test intentionally avoids deleting `QMimeData` after `setMimeData`.
  - Re-setting same pointer and setting null are both validated.
  - `exec()` expected result here is `Qt::IgnoreAction`, indicating no accepted drop action in this test environment.

