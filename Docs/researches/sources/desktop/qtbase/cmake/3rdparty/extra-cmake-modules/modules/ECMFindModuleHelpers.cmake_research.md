# Research: sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/modules/ECMFindModuleHelpers.cmake

Source group: `group-013351-0780d1e34290`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/modules/ECMEnableSanitizers.cmake`

**Purpose**
- Centralizes sanitizer enablement for ECM/KDE-style CMake projects via `ECM_ENABLE_SANITIZERS`.
- Validates compiler/version support and injects compile/link flags.

**Important symbols and configuration**
- `ECM_ENABLE_SANITIZERS`: semicolon list (`address`, `memory`, `thread`, `leak`, `undefined`, `fuzzer-no-link`, `fuzzer`).
- `check_compiler_version(...)`: hard-fails when compiler is too old for requested sanitizer.
- `enable_sanitizer_flags(sanitize_option)`: maps sanitizer name to `XSAN_COMPILE_FLAGS` and optional `XSAN_LINKER_FLAGS`.
- `SKIP_SANITIZER` target property (GNU path): used in generator expression to suppress sanitizer link flags per target.

**Dependencies**
- CMake compiler ID/version vars (`CMAKE_CXX_COMPILER_ID`, `CMAKE_CXX_COMPILER_VERSION`, etc.).
- Global flag vars (`CMAKE_C_FLAGS`, `CMAKE_CXX_FLAGS`, linker flag vars).
- `link_libraries()` plus generator expressions for GNU linking behavior.

**Integration role**
- Included from project CMake or transitively via `KDECompilerSettings`.
- Applies sanitizer instrumentation globally at configure time, affecting most downstream targets unless explicitly skipped (GNU link path only).

**Risks / edge cases**
- Documented mutual exclusion (`address`/`memory`/`thread`) is not explicitly enforced in code.
- Global mutation of `CMAKE_*_FLAGS` and linker flags can bleed into all targets and subprojects.
- Clang path strips `-Wl,--no-undefined` globally from shared/module linker flags.
- `leak` requires `address` per docs, but hard validation of that relationship is not visible here.
- Mixed C/C++ behavior: C flags are only appended when C compiler is Clang.

**Study notes**
- Good example of pre-target-era/global-flag sanitizer plumbing.
- GNU-specific `SKIP_SANITIZER` generator-expression link gating is a key integration mechanism.
- Version thresholds encode historical support assumptions; useful to verify against modern toolchains when updating.

---

### `sources/desktop/qtbase/cmake/3rdparty/extra-cmake-modules/modules/ECMFindModuleHelpers.cmake`

**Purpose**
- Provides reusable helper macros for custom `Find*.cmake` modules:
  - version guard,
  - component parsing/validation,
  - per-component library discovery + imported target creation.

**Important symbols and configuration**
- `ecm_find_package_version_check(module_name)`: enforces/ warns on minimum CMake level.
- `ecm_find_package_parse_components(...)`:
  - Inputs: `RESULT_VAR`, `KNOWN_COMPONENTS`, optional `DEFAULT_COMPONENTS`, `SKIP_DEPENDENCY_HANDLING`.
  - Reads `<name>_FIND_COMPONENTS`, expands dependencies from `<name>_<component>_component_deps`, rejects unknown components.
- `ecm_find_package_handle_library_components(...)`:
  - Inputs: `COMPONENTS`, optional `SKIP_PKG_CONFIG`, `SKIP_DEPENDENCY_HANDLING`.
  - Uses `<name>_<component>_lib/header/header_subdir/pkg_config` metadata.
  - Produces `<name>_LIBRARIES`, `<name>_INCLUDE_DIRS`, `<name>_DEFINITIONS`, `<name>_TARGETS`, and imported targets `<name>::<component>`.

**Dependencies**
- `cmake_parse_arguments`.
- `include(FindPackageHandleStandardArgs)` / `find_package_handle_standard_args`.
- Optional `PkgConfig` (`pkg_check_modules`).
- `find_path`, `find_library`, `add_library(... IMPORTED)`, `set_target_properties`.

**Integration role**
- Acts as shared infrastructure for ECM find modules so each module only declares component metadata and deps, while helpers implement common discovery/reporting/target wiring behavior.

**Risks / edge cases**
- In `ecm_find_package_handle_library_components`, condition uses `if(NOT SKIP_DEPENDENCY_HANDLING)` instead of parsed option var (`ECM_FPWC_SKIP_DEPENDENCY_HANDLING`), so skip behavior may not work as intended.
- Component dependency expansion in parse macro is intended to be transitive, but implementation pattern is sensitive to CMake list-iteration semantics.
- Aggregate output vars are intentionally not cleared across calls; repeated `find_package()` calls can accumulate state unexpectedly if caller assumes fresh values.

**Study notes**
- This file encodes the ECM component model: declare metadata variables, then call helper macros to standardize discovery.
- Imported target creation (`<name>::<component>`) is the main modern integration point for consumers.
- Version handling prefers pkg-config version when available, then propagates first component version to `<name>_VERSION`.

