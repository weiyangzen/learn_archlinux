# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/subprojects/subproj1/subproj1_helper.cpp

Source group: `group-014914-203cfa1dc3a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/subprojects/subproj1/CMakeLists.txt`

**Purpose**
- Defines a test subproject (`subproj1`) used by Qt’s CMake SBOM test suite.
- Exercises SBOM generation for a local static library plus “system library” dependencies (real and synthetic).

**Important symbols / configuration**
- `SBOM_VERSION` = `"1.0.1"` and `SBOM_PROJECT_NAME` = `${PROJECT_NAME}` are explicitly set for result generation (`common_result_gen.cmake` note).
- `_qt_internal_sbom_begin_project(...)` sets SBOM metadata:
  - project name, install dir (`${SBOM_INSTALL_DIR}`), supplier name/url, version.
- `subproj1_helper`:
  - `STATIC` library from `subproj1_helper.cpp`.
  - Installed to `bin`/`lib` dirs.
  - Registered in SBOM via `_qt_internal_add_sbom(... TYPE "LIBRARY" ...)` with runtime/archive/library paths.
- Dependency handling tested in two ways:
  - `find_package(Threads)` then conditional SBOM entry for `Threads::Threads` as `TYPE SYSTEM_LIBRARY`.
  - Synthetic imported interface target `FancySystemLib`, also added as `TYPE SYSTEM_LIBRARY`.
- `_qt_internal_sbom_end_project()` finalizes SBOM scope.
- `include(CommonResultGen)` likely triggers/normalizes expected-output generation for the test harness.

**Dependencies**
- Qt internal SBOM CMake APIs: `_qt_internal_sbom_begin_project`, `_qt_internal_add_sbom`, `_qt_internal_sbom_end_project`.
- CMake package `Threads`.
- External variable expectation: `SBOM_INSTALL_DIR` supplied by parent test setup.
- `CommonResultGen` module.

**Integration role**
- Part of `qtbase/tests/auto/cmake/RunCMake/Sbom` coverage.
- Validates subproject-level SBOM behavior, especially:
  - correct component metadata,
  - installation path mapping,
  - classification of system libraries from both discovered and imported targets,
  - cross-scope dependency handling (comment notes `Threads` may resolve from root scope via Qt6 Core linkage context).

**Risks / edge cases**
- Internal Qt CMake APIs are non-public; interface changes could break test expectations.
- `find_package(Threads)` is platform/toolchain-sensitive; conditional target existence means output may vary unless harness normalizes.
- `FancySystemLib` is intentionally unresolved synthetic target; good for metadata tests but not for real link validation.
- Reliance on external `SBOM_INSTALL_DIR` and `CommonResultGen` makes this file context-dependent.

**Study notes**
- This file is more about SBOM metadata graph construction than build complexity.
- Key test intent: represent both concrete build artifacts and non-built/system dependencies in SBOM output.

---

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/subprojects/subproj1/subproj1_helper.cpp`

**Purpose**
- Minimal source unit to make `subproj1_helper` a real compilable library target in SBOM tests.

**Important symbols / configuration**
- Defines one function: `int func() { return 0; };`
- No includes, no Qt usage, no exported API annotations.

**Dependencies**
- None at source level beyond the compiler/runtime.

**Integration role**
- Serves as a trivial artifact anchor so `add_library(subproj1_helper STATIC)` produces a concrete target for install + SBOM registration.

**Risks / edge cases**
- Very low risk; only potential is warnings/style checks due to trailing semicolon after function definition in strict lint contexts (usually harmless in C++).

**Study notes**
- Intentional minimalism: keeps SBOM test focused on CMake metadata and dependency modeling rather than C++ behavior.

