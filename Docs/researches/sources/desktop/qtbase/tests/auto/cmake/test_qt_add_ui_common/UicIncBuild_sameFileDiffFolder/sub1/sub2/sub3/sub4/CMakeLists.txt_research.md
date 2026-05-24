# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_common/UicIncBuild_sameFileDiffFolder/sub1/sub2/sub3/sub4/CMakeLists.txt

Source group: `group-014996-49724fdc6394`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_common/UicIncBuild_sameFileDiffFolder/sub1/sub2/sub3/sub4/CMakeLists.txt`

**Purpose**
- Defines a Qt/CMake test project (`UicIncrementalBuild_sameFileDifferentFolder`) to exercise `qt6_add_ui` behavior when `.ui` files with the same basename (`widget1.ui`) exist in different folders and are added with different include prefixes.
- Likely targets incremental/uic include-generation correctness under path collisions.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake feature set.
- `project(... LANGUAGES CXX)`: C++-only test project.
- `find_package(Qt6 REQUIRED COMPONENTS Core Widgets Gui)`: hard dependency on Qt6 modules used by app + UI pipeline.
- `set(CMAKE_AUTOMOC ON)`: enables automatic MOC scanning for Qt headers/classes.
- `qt_add_executable(example ...)`: includes:
  - UI files from two roots:
    - `../../../../src/ui_files/mainwindow.ui`
    - `../../../../src/ui_files/widget1.ui`
    - `../../../../widget1.ui`
  - C++ sources/headers for `mainwindow`, `widget1`, `widget2`, and `main.cpp`.
- `target_link_libraries(example PRIVATE Qt6::Widgets Qt6::Core Qt6::Gui)`: runtime/build linkage.
- Two separate `qt6_add_ui(example ...)` calls:
  - First: `INCLUDE_PREFIX "../../../../src/ui_files"` for two UI sources in `src/ui_files`.
  - Second: `INCLUDE_PREFIX "../../../../"` for top-level `widget1.ui`.
  - Both pass `OPTIONS "$<$<CONFIG:Debug>:-a>"` (Debug-only uic option via generator expression).

**Dependencies**
- Qt6 CMake API: `qt_add_executable`, `qt6_add_ui`.
- Qt toolschain with `uic`/`moc` integration.
- Relative directory layout must match exactly; this file depends on being nested four levels below shared sources.

**Integration role**
- Part of `qtbase` auto CMake tests (`test_qt_add_ui_common`), specifically a scenario validating UI code generation and include path separation when same-named `.ui` files exist in different directories.
- Serves as a regression/coverage test for potential generated-header name/include-prefix conflicts.

**Risks / fragile points**
- Heavy use of deep relative paths (`../../../../...`) is brittle to directory moves.
- Same filename (`widget1.ui`) across different roots may still risk ambiguous generated artifacts if include-prefix handling regresses.
- Debug-only `-a` option means behavior differs by configuration; non-Debug coverage may miss option-related issues.
- Dual ownership of UI files via both `qt_add_executable` source list and `qt6_add_ui` could be sensitive if Qt CMake behavior changes.

**Study notes**
- Key thing to verify in related tests/logs: generated `ui_*.h` include paths/names for both `widget1.ui` sources remain distinct and rebuilds are incremental, not cross-invalidating incorrectly.
- Compare build outputs between Debug and non-Debug to see impact of conditional `uic` option.


