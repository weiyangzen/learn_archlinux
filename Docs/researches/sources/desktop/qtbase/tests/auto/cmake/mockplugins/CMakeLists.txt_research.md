# Research: sources/desktop/qtbase/tests/auto/cmake/mockplugins/CMakeLists.txt

Source group: `group-014919-f9968c4ab987`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/mockplugins/.cmake.conf`

- **Purpose**: Defines the module/repo version used by this test-side CMake project.
- **Important symbols/configuration**:
  - `QT_REPO_MODULE_VERSION "6.12.0"`: single source of truth for project/package version wiring.
- **Dependencies**: No external dependency declarations here; consumed by `include(.cmake.conf)` in the parent `CMakeLists.txt`.
- **Integration role**: Feeds `project(... VERSION ...)` and `find_package(Qt6 ${PROJECT_VERSION} ...)` version constraints in the top-level test project.
- **Risks**:
  - Version drift if this value stops matching the Qt build under test.
  - Strict `find_package` version matching can fail configuration when local Qt artifacts differ.
- **Study notes**:
  - Track where `QT_REPO_MODULE_VERSION` is reused across sibling test repos to understand consistency policy.
  - Check whether CI pins this value or regenerates it during release branching.

## `sources/desktop/qtbase/tests/auto/cmake/mockplugins/CMakeLists.txt`

- **Purpose**: Top-level build entry for a Qt test repo that builds multiple mock plugin libraries and plugin targets for CMake/Qt build-system tests.
- **Important symbols/configuration**:
  - `cmake_minimum_required(VERSION 3.16)`: baseline CMake feature floor.
  - `include(.cmake.conf)` + `project(... VERSION "${QT_REPO_MODULE_VERSION}")`: version propagation from config file.
  - Required package load: `find_package(Qt6 ... REQUIRED COMPONENTS BuildInternals CorePrivate)`.
  - Optional package load: `find_package(Qt6 ... OPTIONAL_COMPONENTS Gui Widgets Xml)` (quiet, non-fatal).
  - Qt internal orchestration hooks:
    - `qt_internal_project_setup()`
    - `qt_build_repo_begin()`
    - `qt_build_repo_post_process()`
    - `qt_build_repo_end()`
  - Subprojects:
    - Libraries/modules: `mockplugins1`, `mockplugins2`, `mockplugins3`
    - Plugin targets: `mock1plugin` ... `mock6plugin`
- **Dependencies**:
  - Qt6 CMake config packages, especially internal/private build components (`BuildInternals`, `CorePrivate`).
  - Presence of each listed subdirectory with valid CMake files.
  - C and C++ toolchains (`LANGUAGES CXX C`).
- **Integration role**:
  - Acts as an internal test fixture repo inside `qtbase/tests/auto/cmake`.
  - Validates Qt’s internal CMake repo workflow and plugin discovery/build behavior across multiple plugin variants.
- **Risks**:
  - Reliance on **private/internal** Qt components increases fragility across refactors.
  - Optional components can create environment-dependent behavior (tests may silently vary with installed Qt modules).
  - Any missing/renamed subdirectory immediately breaks configure-time.
- **Study notes**:
  - Inspect each `mock*` subdirectory to map plugin metadata patterns and expected test assertions.
  - Identify which tests consume these targets to understand why both required and optional Qt components are split.
  - Compare with other Qt test repos using `qt_build_repo_*` macros to infer standard internal test scaffolding.

