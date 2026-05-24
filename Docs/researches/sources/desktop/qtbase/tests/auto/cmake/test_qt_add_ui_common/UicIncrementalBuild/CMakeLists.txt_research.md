# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_common/UicIncrementalBuild/CMakeLists.txt

Source group: `group-014997-3b1f162d3a12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_common/UicIncrementalBuild/CMakeLists.txt`

### Purpose
Defines a small Qt Widgets test project (`UicIncrementalBuild`) used to exercise `qt6_add_ui` behavior, especially incremental UI code generation across multiple `.ui` files.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake version for this test.
- `project(UicIncrementalBuild LANGUAGES CXX)`: C++-only test target.
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`: hard dependency on Qt6 core GUI stack.
- `set(CMAKE_AUTOMOC ON)`: enables automatic MOC processing for QObject-based headers.
- `qt_add_executable(example ...)`:
  - Includes `.ui`, `.h`, and `.cpp` sources for `mainwindow`, `widget1`, `widget2`.
- `target_link_libraries(example PRIVATE Qt6::Widgets Qt6::Core Qt6::Gui)`: links required Qt modules.
- `qt6_add_ui(example ...)`:
  - `INCLUDE_PREFIX "src"` affects generated include paths/prefixing.
  - Explicit `SOURCES` list repeats the three `.ui` files.
  - `OPTIONS "$<$<CONFIG:Debug>:-a>"` passes `-a` to uic only in Debug via generator expression.

### Dependencies
- Build-time: CMake, Qt6 CMake API (`qt_add_executable`, `qt6_add_ui`), uic/moc tooling.
- Runtime (for built app): Qt6 Core/Gui/Widgets.

### Integration role
Part of Qt’s CMake autotest suite (`test_qt_add_ui_common`), likely validating that UI generation hooks and dependency tracking are correct when UI files are explicitly attached and configured per-build-type.

### Risks / fragility
- `.ui` files are listed in both `qt_add_executable` and `qt6_add_ui`; if lists diverge, behavior can become inconsistent and obscure incremental-build failures.
- Debug-only uic option introduces config-specific behavior; regressions may appear only in Debug.
- `INCLUDE_PREFIX "src"` can cause include path mismatches if source layout changes.

### Study notes
- For deeper behavior, inspect sibling test sources (`src/*.ui`, `src/*.h/.cpp`) to see how generated UI headers are included.
- Compare with neighboring tests in `test_qt_add_ui_common` to isolate what is unique to this incremental-build scenario.

