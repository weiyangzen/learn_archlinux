# Research: sources/desktop/qtbase/tests/auto/cmake/test_add_resource_prefix/resource_file.txt

Source group: `group-014940-e1a4fdea667c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resource_prefix/&'.txt`
- **Purpose**: Fixture file with a shell/XML-sensitive name used to validate resource-path and alias escaping behavior.
- **Important symbols/config**: Filename itself (`&'.txt`) is the key test input.
- **Dependencies**: Included via `qt_add_resources(...) FILES [[&'.txt]]` in CMake.
- **Integration role**: Confirms Qt CMake resource generation can ingest unusual file paths without breaking `.qrc` XML generation.
- **Risks**: Special-character filenames can behave differently across filesystems/tooling and may be fragile if escaping regressions occur.
- **Study notes**: Keep this fixture minimal; its value is the exact filename, not content.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resource_prefix/CMakeLists.txt`
- **Purpose**: Defines an auto-test target that verifies `qt_add_resources` prefix defaults, explicit prefix handling, and XML-escaping correctness.
- **Important symbols/configuration**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core Test)`
  - `set(CMAKE_AUTOMOC ON)`
  - `qt_add_resources(... "resources_without_prefix" FILES resource_file.txt)` tests default prefix `/`.
  - `qt_add_resources(... PREFIX "/resources" ...)` tests explicit prefix.
  - `set_source_files_properties([[&'.txt]] PROPERTIES QT_RESOURCE_ALIAS [[&"'<>.alias]])`
  - `qt_add_resources(... PREFIX [[/&"'<>]] ALIAS [[&"'<>.alias]] FILES [[&'.txt]])` tests XML metachar escaping in prefix/alias/path.
- **Dependencies**: CMake 3.16+, Qt6 Core/Test modules, Qt CMake API (`qt_add_resources`).
- **Integration role**: Part of QtBase CMake test suite; validates generated resource registration paths consumed by runtime checks in `main.cpp`.
- **Risks**: Escaping logic regressions in CMake-to-qrc generation; quoting mistakes would silently alter expected resource URLs.
- **Study notes**: `[[...]]` bracket quoting is intentional to avoid CMake/string escaping interference during metacharacter tests.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resource_prefix/main.cpp`
- **Purpose**: Runtime assertions that resource files are reachable at expected `:/` URLs after build-time resource generation.
- **Important symbols/configuration**:
  - `TestAddResourcePrefix` test class with three slots.
  - `QFile::exists(":/resource_file.txt")` validates default prefix behavior.
  - `QFile::exists(":/resources/resource_file.txt")` validates explicit prefix behavior.
  - `QFile::exists(":/&\"'<>/&\"'<>.alias")` validates XML-escaped tricky prefix+alias resolution.
  - `QTEST_MAIN(...)` + `#include "main.moc"` for Qt Test harness.
- **Dependencies**: `QtTest/qtest.h`, `QtCore/qfile.h`, Qt Test framework and resource system.
- **Integration role**: Verifies end-to-end correctness of CMake resource definitions from `CMakeLists.txt`.
- **Risks**: False negatives if resource compilation/registration fails upstream; path-string escaping must exactly match generated resource entries.
- **Study notes**: Assertions are existence-only; they test path mapping, not content fidelity.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resource_prefix/resource_file.txt`
- **Purpose**: Baseline resource payload used by default and explicit-prefix cases.
- **Important symbols/config**: Text content is irrelevant to logic; presence in resource tree is what is tested.
- **Dependencies**: Added via `qt_add_resources` in CMake.
- **Integration role**: Shared fixture for two resource URL checks in `main.cpp`.
- **Risks**: Low; accidental rename/removal would break multiple assertions.
- **Study notes**: Keep stable filename `resource_file.txt` because expected URLs in tests are hardcoded.

