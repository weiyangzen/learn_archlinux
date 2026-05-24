# Research: sources/desktop/qtbase/tests/auto/cmake/test_testlib_no_link_gui/CMakeLists.txt

Source group: `group-015018-287e71586686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_testlib_no_link_gui/CMakeLists.txt`

**Purpose**
- Defines a CMake regression test project (`no_link_gui`) that validates Qt Test behavior when GUI-related macros are present but GUI libraries are not linked.
- Intentionally creates two executables to contrast failure vs success paths: `core_test` (expected fail) and `gui_test` (expected pass).

**Important symbols / configuration**
- `project(no_link_gui)`, `cmake_minimum_required(VERSION 3.16)`.
- Optional include: `FindPackageHints.cmake` (if present) to influence package discovery.
- `find_package(Qt6Gui REQUIRED ...)` and `find_package(Qt6Test REQUIRED ...)`.
- `qt_generate_moc(main.cpp -> main.moc)` explicitly runs MOC for the test source.
- Links:
  - `core_test` links `${Qt6Core_LIBRARIES}` + `${Qt6Test_LIBRARIES}`.
  - `gui_test` links `${Qt6Gui_LIBRARIES}` + `${Qt6Test_LIBRARIES}`.
- Commentary documents expected behavior: `QT_GUI_LIB` impacts `QTEST_MAIN`, causing missing GUI symbols for the non-GUI link case.

**Dependencies**
- CMake 3.16+.
- Qt6 CMake package exports for `Gui` and `Test`; uses include dirs/definitions variables from these packages.
- `main.cpp` test source and generated `main.moc`.

**Integration role**
- Part of QtBase auto CMake tests; acts as a negative/positive pair to ensure Qt Test + GUI macro/link semantics are correctly enforced in build system behavior.
- Supports CI confidence around package usage and link-interface correctness for Qt Test entry points.

**Risks / edge cases**
- `core_test` failure is intentional; manual runners may misinterpret as regression.
- `${Qt6Core_LIBRARIES}` is referenced without explicit `find_package(Qt6Core)` in this file; relies on upstream/transitive package state and may be brittle across CMake/Qt packaging changes.
- Uses legacy-style include/definition variables (`include_directories`, `add_compile_definitions`) rather than modern target-scoped usage, increasing global side effects in larger projects.

**Study notes**
- This test is primarily about compile definitions (`QT_GUI_LIB`) changing generated test-main expectations, not just direct API use.
- Useful example of intentionally failing test targets in CMake-based test suites to validate diagnostic behavior.


