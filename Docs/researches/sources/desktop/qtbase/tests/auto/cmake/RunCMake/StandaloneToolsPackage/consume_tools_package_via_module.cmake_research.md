# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/consume_tools_package_via_module.cmake

Source group: `group-014916-4768c77f7230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/CMakeLists.txt`
- **Purpose:** Entry CMake project for a RunCMake test case; delegates real behavior to a case-specific `*.cmake`.
- **Important symbols/config:** `project(${RunCMake_TEST} ... VERSION "${QT_REPO_MODULE_VERSION}")`, `include(${RunCMake_TEST}.cmake)`.
- **Dependencies:** Requires `RunCMake_TEST` and `QT_REPO_MODULE_VERSION` to be pre-set by the harness.
- **Integration role:** Thin dispatcher that lets one directory host multiple scenario scripts selected by test driver state.
- **Risks:** Mis-set `RunCMake_TEST` causes include failure or wrong scenario execution.
- **Study notes:** This pattern is common in Qt RunCMake tests: static top-level, dynamic per-case script.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/Qt6GarageToolsConfigExtras.cmake.in`
- **Purpose:** Template extra config fragment for the generated GarageTools package.
- **Important symbols/config:** Sets `QT_GARAGE_TOOLS_CONFIG_EXTRAS_LOADED` to `TRUE`.
- **Dependencies:** Consumed during `find_package(Qt6 COMPONENTS GarageTools)` config load path.
- **Integration role:** Sentinel proving package “config extras” injection works.
- **Risks:** If not installed/referenced by package generation, downstream tests fail with explicit fatal checks.
- **Study notes:** Pure marker file; behavior validated in consumer scripts.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/Qt6GarageToolsExtraInclude.cmake`
- **Purpose:** Extra include file expected to be loaded by the GarageTools package.
- **Important symbols/config:** Sets `QT_GARAGE_TOOLS_EXTRA_INCLUDE_LOADED` to `TRUE`.
- **Dependencies:** Must be exported/installed and referenced via package include hooks.
- **Integration role:** Sentinel for `EXTRA_CMAKE_FILES` + `EXTRA_CMAKE_INCLUDES` plumbing.
- **Risks:** Path/name mismatch between installed file and include list breaks loading silently until consumer asserts.
- **Study notes:** Complements `ConfigExtras` marker to test two extension mechanisms.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/RunCMakeTest.cmake`
- **Purpose:** Orchestrates configure/build/install and consume phases for standalone tools package scenarios.
- **Important symbols/config:** `run_cmake_and_build()`, cases `build_and_install_tools_package`, `consume_tools_package`, `consume_tools_package_via_module`, `QT_WILL_INSTALL`, `QT_ADDITIONAL_*_PREFIX_PATH`.
- **Dependencies:** `QtRunCMake` helper module, `CMAKE_COMMAND`, harness vars (`RunCMake_BINARY_DIR`, `Qt6_DIR`, `QT_REPO_MODULE_VERSION`).
- **Integration role:** End-to-end pipeline: produce package, then validate direct and transitive discovery.
- **Risks:** Behavior diverges for prefix/non-prefix builds; merge of stderr (`RunCMake_TEST_OUTPUT_MERGE`) may hide useful diagnostics; reuse of binary dir (`RunCMake_TEST_NO_CLEAN`) can leak state across steps.
- **Study notes:** Critical logic is conditional install path handling to support CI/build-mode variance.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/build_and_install_tools_package.cmake`
- **Purpose:** Defines producer project that builds a tool, exports a standalone tools package, and wires transitive dependency via module.
- **Important symbols/config:** `qt_internal_add_tool`, `qt_internal_add_tools_package`, `qt_internal_record_tools_package_extra_third_party_dependency(... WrapScrewdriver)`, `qt_internal_add_module(Workshop ...)`, `qt_record_extra_qt_main_tools_package_dependency(Workshop GarageTools "6")`.
- **Dependencies:** `find_package(Qt6 REQUIRED COMPONENTS Core BuildInternals)`, Qt internal CMake API, Apple SDK/Xcode check toggle.
- **Integration role:** Source of artifacts/metadata consumed by later tests; validates package target export and dependency recording.
- **Risks:** Relies on internal Qt macros (not stable public API); typo in comment (“erorrs”) is harmless but indicates light polish; module flags disable many outputs, so assumptions depend on internal defaults.
- **Study notes:** Key test intent is that GarageTools can be found directly and also when finding `Workshop`.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/consume_tools_package.cmake`
- **Purpose:** Verifies direct `GarageTools` package discovery and expected side effects.
- **Important symbols/config:** `find_package(Qt6 REQUIRED COMPONENTS GarageTools)`, checks for `QT_GARAGE_TOOLS_CONFIG_EXTRAS_LOADED`, `QT_GARAGE_TOOLS_EXTRA_INCLUDE_LOADED`, `QT_SCREW_DRIVER_LOADED`, `Qt6GarageTools_TARGETS`, membership of `Qt6::pliers`.
- **Dependencies:** Correct package export/install plus availability of `FindWrapScrewdriver.cmake` behavior.
- **Integration role:** Assertive consumer contract test for package contents and dependency hooks.
- **Risks:** Strict string/variable expectations can fail on naming/versioning changes even if functional behavior remains acceptable.
- **Study notes:** This is a “fail-fast” validation script; each assertion maps to one producer-side feature.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/consume_tools_package_via_module.cmake`
- **Purpose:** Verifies GarageTools gets pulled transitively when only `Workshop` module is requested.
- **Important symbols/config:** `find_package(Qt6 REQUIRED COMPONENTS Workshop)` followed by same sentinel/target checks as direct consumer.
- **Dependencies:** Producer-side `qt_record_extra_qt_main_tools_package_dependency` wiring.
- **Integration role:** Tests module-to-tools-package dependency propagation path.
- **Risks:** If `Workshop` packaging semantics change, this test may fail without GarageTools regression; duplicates assertions from direct case (maintenance duplication).
- **Study notes:** Confirms transitive discoverability parity with direct `GarageTools` lookup.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/StandaloneToolsPackage/pliers.cpp`
- **Purpose:** Minimal executable tool source used as exported target in GarageTools package.
- **Important symbols/config:** `int main(...) { return 0; }`.
- **Dependencies:** C++ toolchain only.
- **Integration role:** Concrete target (`Qt6::pliers`) required for target-list assertions in consumer tests.
- **Risks:** Functional no-op by design; only validates packaging/link target presence, not runtime behavior.
- **Study notes:** Intentional stub keeps focus on CMake packaging mechanics, not tool implementation.

