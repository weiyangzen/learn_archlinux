# Research: sources/desktop/qtbase/tests/auto/cmake/test_plugin_shared_static_flavor/CMakeLists.txt

Source group: `group-014974-1bb99f57feb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_plugin_shared_static_flavor/CMakeLists.txt`

**Purpose**
- CMake test fixture validating that `qt6_add_plugin()` creates a plugin target with the expected CMake target type (for example static vs module/shared flavor) under given build options.

**Important symbols / configuration**
- `project(test_plugin_flavor)`: defines isolated test project.
- Optional include: `FindPackageHints.cmake` if present, to inject local package lookup hints for test environments.
- `find_package(Qt6Core REQUIRED HINTS ${Qt6Tests_PREFIX_PATH})`: requires Qt6 Core and uses test prefix hints.
- `qt6_add_plugin(test_plugin ${PLUGIN_OPTIONS})`: core operation under test; behavior depends on externally supplied `PLUGIN_OPTIONS`.
- Generated source:
  - `plugin_source_path` in build dir.
  - `file(GENERATE ... "int foo() {return 0;}")` to guarantee minimal compilable source without checked-in file.
- Validation path:
  - `get_target_property(plugin_target_type test_plugin TYPE)`
  - Requires caller-provided `EXPECTED_PLUGIN_TARGET_TYPE`; missing value is fatal.
  - Compares actual `TYPE` vs expected and emits detailed fatal diagnostics including:
    - `PLUGIN_OPTIONS`
    - `QT6_IS_SHARED_LIBS_BUILD`
    - `EXPECTED_PLUGIN_TARGET_TYPE`

**Dependencies**
- CMake `>= 3.16`.
- Qt6 CMake package (`Qt6Core`) and Qt CMake API providing `qt6_add_plugin`.
- External test harness variables:
  - `Qt6Tests_PREFIX_PATH`
  - `PLUGIN_OPTIONS`
  - `EXPECTED_PLUGIN_TARGET_TYPE`
  - (informational) `QT6_IS_SHARED_LIBS_BUILD`

**Integration role**
- Acts as a low-level regression/behavior test in Qt’s CMake test suite for plugin target flavor resolution across shared/static Qt builds and plugin options.
- Meant to be driven by parent test orchestration that parameterizes expected target type.

**Risks / failure modes**
- False negatives if harness forgets `EXPECTED_PLUGIN_TARGET_TYPE` or sets inconsistent expectations.
- Environment/path issues if `Qt6Core` cannot be found via provided hints.
- Diagnostic coverage is good, but only checks target `TYPE`; it does not validate runtime plugin loading behavior or install semantics.

**Study notes**
- Key assertion is purely CMake metadata (`TYPE`), not binary inspection.
- `file(GENERATE)` keeps test self-contained and avoids source-file coupling.
- When reading neighboring tests, compare how `PLUGIN_OPTIONS` matrices map to expected `TYPE` to understand Qt plugin flavor policy.

