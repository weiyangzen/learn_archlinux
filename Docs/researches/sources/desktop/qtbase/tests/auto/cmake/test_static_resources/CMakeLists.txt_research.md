# Research: sources/desktop/qtbase/tests/auto/cmake/test_static_resources/CMakeLists.txt

Source group: `group-015010-8b3cc41d8bf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_static_resources/.cmake.conf`

### Purpose
Defines the module version used by this test project’s CMake `project()` declaration.

### Important symbols / configuration
- `QT_REPO_MODULE_VERSION` is set to `"6.12.0"`.

### Dependencies
- Consumed by `include(.cmake.conf)` in the sibling `CMakeLists.txt`.
- No other symbols or logic in this file.

### Integration role
- Acts as a lightweight version metadata source, keeping version value outside the main build script.

### Risks
- Version drift risk if this value is not kept aligned with surrounding Qt repo/module expectations.
- Because it is a single variable file, accidental edits are high-impact for project version identity.

### Study notes
- This file is intentionally minimal; its only observable behavior is supplying the `VERSION` string to CMake `project()`.


## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_static_resources/CMakeLists.txt`

### Purpose
Top-level CMake entry for a Qt auto-test area focused on static resources behavior across multiple subtests.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16)`.
- Includes local config: `include(.cmake.conf)`.
- Project definition:
  - `project(TestStaticResources ...)`
  - `VERSION "${QT_REPO_MODULE_VERSION}"`
  - `LANGUAGES CXX C`
- Qt package resolution:
  - `find_package(Qt6 COMPONENTS Core BuildInternals Test CONFIG REQUIRED)`
- Internal Qt build/test orchestration:
  - `qt_internal_project_setup()`
  - `qt_build_repo_begin()`
  - `qt_build_repo_post_process()`
  - `qt_build_repo_end()`
- Test activation and composition:
  - `enable_testing()`
  - `add_subdirectory(mock_static_resources1)`
  - `add_subdirectory(test_init_resources_static_plugin)`
  - `add_subdirectory(test_static_resources_propagation)`

### Dependencies
- Requires Qt6 CMake package with components: `Core`, `BuildInternals`, `Test`.
- Depends on Qt internal CMake API/macros (not standard CMake).
- Depends on the three listed subdirectories existing and containing valid CMake targets.

### Integration role
- Aggregator/driver for a small test suite cluster under `tests/auto/cmake`.
- Bridges repo-level Qt internal build flow with CTest-enabled subprojects for static resource scenarios.

### Risks
- Tight coupling to Qt internal build macros (`qt_internal_*`, `qt_build_repo_*`), reducing portability outside Qt’s build environment.
- `BuildInternals` requirement implies this is for in-repo/internal CI usage, not external consumer builds.
- Missing or broken subdirectory CMake files will fail configuration early.

### Study notes
- The structure suggests separation of concerns by scenario:
  - mock resource provider,
  - static plugin init-resource behavior,
  - resource propagation behavior.
- Useful entry point for tracing how Qt test infrastructure wires static-resource-related test targets end-to-end.

