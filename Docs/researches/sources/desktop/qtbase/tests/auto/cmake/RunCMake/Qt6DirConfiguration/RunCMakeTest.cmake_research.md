# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/Qt6DirConfiguration/RunCMakeTest.cmake

Source group: `group-014904-d8c827ed0259`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Qt6DirConfiguration/CMakeLists.txt`

- **Purpose**: Minimal test project entrypoint for a RunCMake case; delegates almost all logic to a test-specific script.
- **Important symbols/configuration**:
  - `cmake_minimum_required(VERSION 3.16)`: baseline CMake version for this test.
  - `project(${RunCMake_TEST} LANGUAGES CXX)`: project name is injected by RunCMake harness.
  - `include(${RunCMake_TEST}.cmake)`: dynamically includes the scenario file (here, `project.cmake`).
- **Dependencies**:
  - Requires `RunCMake_TEST` to be predefined by the harness.
  - Depends on presence of the corresponding `*.cmake` file in the test directory.
- **Integration role**: Acts as the stable bootstrap layer used by RunCMake to execute different scenario scripts under consistent project setup.
- **Risks**:
  - Fragile if `RunCMake_TEST` is unset/mismatched.
  - Dynamic include can hide failures until configure time.
- **Study notes**:
  - This file is intentionally tiny; behavior lives in included scenario and harness scripts.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Qt6DirConfiguration/RunCMakeTest.cmake`

- **Purpose**: Test driver that configures and runs a CMake scenario with explicit `Qt6_DIR` and optional feature flags.
- **Important symbols/configuration**:
  - `include(QtRunCMake)`: imports Qt’s RunCMake testing helpers.
  - `set(cmake_opts "-DQt6_DIR=${Qt6_DIR}")`: forces package lookup against a specific Qt install/config dir.
  - Conditional appends: `HAS_GUI`, `HAS_DBUS`, `HAS_WIDGETS`, `HAS_OPENGL` become `-D...=TRUE`.
  - `run_cmake_with_options(project ${cmake_opts})`: executes `project.cmake` scenario with assembled options.
- **Dependencies**:
  - `QtRunCMake` module and its helper function.
  - External variables (`Qt6_DIR`, and optional `HAS_*`) supplied by the broader test environment.
- **Integration role**: Bridges test environment metadata (Qt build features and install path) into scenario execution parameters.
- **Risks**:
  - If `Qt6_DIR` is wrong, package resolution failures may look like feature regressions.
  - Feature flags must match actual Qt build capabilities to avoid false negatives.
- **Study notes**:
  - This is the key place where test matrix variation is encoded (module presence/absence).

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Qt6DirConfiguration/project.cmake`

- **Purpose**: Scenario under test; verifies `find_package(Qt6 ...)` works via `Qt6_DIR`, including bundled third-party dependency paths (notably Core / bundled zlib case).
- **Important symbols/configuration**:
  - Mandatory: `find_package(Qt6 COMPONENTS Core)`.
  - Optional component probes gated by `HAS_GUI`, `HAS_DBUS`, `HAS_WIDGETS`, `HAS_OPENGL`.
- **Dependencies**:
  - Qt6 CMake package config files reachable from `Qt6_DIR`.
  - Optional Qt modules must be installed when corresponding `HAS_*` is true.
- **Integration role**: Validates consumer-side discoverability of Qt components in varying build-feature configurations.
- **Risks**:
  - Mismatch between `HAS_*` flags and actual module availability causes expected configure failures.
  - Uses non-`REQUIRED` calls; test intent relies on harness interpretation of success/failure behavior.
- **Study notes**:
  - Core is always checked; optional module checks widen coverage across module-specific package config and bundled-lib resolution paths.

