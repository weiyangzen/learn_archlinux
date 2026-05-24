# Research: sources/desktop/qtbase/tests/auto/cmake/test_umbrella_config/CMakeLists.txt

Source group: `group-015020-97ed071ca922`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_umbrella_config/CMakeLists.txt`

### Purpose
This CMake test validates **scope isolation** for Qt umbrella package discovery logic. It ensures that results from one subdirectory (`components_found`) do not leak `*_FOUND` variables or imported targets into parent scope before another subdirectory (`components_not_found`) runs.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16)`: pins baseline CMake behavior.
- `project(test_umbrella_config)`: defines this test project.
- `add_subdirectory(components_found)`: runs setup that likely finds Qt components.
- Leak guards in parent scope:
  - `if (Qt6_FOUND) message(SEND_ERROR "... leaked!") endif()`
  - `if (Qt6Core_FOUND) ...`
  - `if (TARGET Qt6::Core) ...`
- `add_subdirectory(components_not_found)`: executes second scenario after leak checks.

### Dependencies
- CMake (>= 3.16).
- Subdirectories:
  - `components_found`
  - `components_not_found`
- Qt CMake package behavior under test (especially variable/target visibility rules).

### Integration role
This file is a top-level orchestrator in Qt’s CMake test suite for umbrella config behavior. It enforces contract: component discovery in one test scope must not pollute sibling/parent scope state.

### Risks / failure modes
- False failures if subdirectory logic intentionally sets cache/global variables or global imported targets.
- Behavior can vary with CMake policy/version nuances around scope and imported target lifetime.
- `message(SEND_ERROR ...)` marks configuration as errored but continues; multiple leaks may surface together, which is useful but may complicate first-failure debugging.

### Study notes
- Key concept to review: CMake directory scope vs cache scope vs global target namespace.
- Investigate how `components_found` discovers Qt (e.g., `find_package(Qt6 ...)`) and whether it uses wrappers/macros affecting scope.
- Compare with `components_not_found` to understand expected negative-path behavior and why ordering matters.

