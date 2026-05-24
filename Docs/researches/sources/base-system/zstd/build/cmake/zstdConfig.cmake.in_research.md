# Research: sources/base-system/zstd/build/cmake/zstdConfig.cmake.in

Source group: `group-009535-74fd6bf4feb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/build/cmake/.gitignore`
- **Purpose**: Keeps CMake-generated build artifacts out of version control for the `build/cmake` workflow.
- **Important symbols/config**:
  - Ignores working dir: `cmakeBuild`
  - Ignores core artifacts: `CMakeCache.txt`, `CMakeFiles`, `Makefile`, `cmake_install.cmake`, `cmake_uninstall.cmake`
  - Ignores `*.1` (likely generated manpage artifacts)
- **Dependencies**: None (Git ignore rules only).
- **Integration role**: Supports clean source tree for both in-source and out-of-source CMake usage documented in README.
- **Risks**:
  - `*.1` is broad and could hide legitimate tracked `.1` files if added in this directory.
  - Only covers this subtree; artifacts elsewhere are not protected.
- **Study notes**: Align this ignore scope with actual build-dir conventions (`build-cmake`, `builddir`, etc.) used by contributors/CI.

## `sources/base-system/zstd/build/cmake/CMakeLists.txt`
- **Purpose**: Main CMake entrypoint for zstd’s C build system in this subtree; orchestrates versioning, options, flags, deps, targets, and packaging.
- **Important symbols/config**:
  - `cmake_minimum_required(VERSION 3.10 FATAL_ERROR)`
  - `CMAKE_BUILD_WITH_INSTALL_RPATH ON`
  - `CMAKE_MODULE_PATH += build/cmake/CMakeModules`
  - Path vars: `ZSTD_SOURCE_DIR`, `LIBRARY_DIR`
  - Includes key modules: `ZstdVersion`, `ZstdOptions`, `AddZstdCompilationFlags`, `ZstdDependencies`, `ZstdBuild`, `ZstdPackage`
  - Project metadata is sourced from module-defined vars (`ZSTD_FULL_VERSION`, `zstd_HOMEPAGE_URL`, `zstd_DESCRIPTION`)
  - Default build type forced to `Release` when unspecified (single-config generators)
  - Calls `ADD_ZSTD_COMPILATION_FLAGS(ON ZSTD_ENABLE_CXX ON)`
- **Dependencies**:
  - CMake built-ins: `GNUInstallDirs`
  - Local CMake modules in `CMakeModules` and likely sibling `lib/` logic through included modules.
- **Integration role**: Central coordinator; downstream `cmake -S ...` invocations rely on this to materialize targets/install/package behavior.
- **Risks**:
  - Defaulting to `Release` can surprise developers expecting `Debug`.
  - RPATH behavior (`CMAKE_BUILD_WITH_INSTALL_RPATH ON`) may interact with packaging/runtime policies.
  - Heavy behavior delegated to included modules; regressions often originate there rather than this file.
- **Study notes**: Next inspection targets should be module files named above to understand option matrix, target names, and exported package contents.

## `sources/base-system/zstd/build/cmake/README.md`
- **Purpose**: Contributor guidance for CMake style plus practical build/configuration workflows.
- **Important symbols/config**:
  - Preferred root workflow: `cmake -S . -B build-cmake`, then `cmake --build build-cmake`
  - Historical workflow from `build/cmake` still documented.
  - Option discovery: `cmake -LH ..`
  - Example toggles: `ZSTD_BUILD_TESTS`, `ZSTD_LEGACY_SUPPORT`
  - Apple/iOS knobs: `ZSTD_FRAMEWORK`, `CMAKE_SYSTEM_NAME=iOS`, optional `ios-cmake` toolchain
  - FetchContent example sets `ZSTD_BUILD_STATIC ON`, `ZSTD_BUILD_SHARED OFF`, `SOURCE_SUBDIR build/cmake`
- **Dependencies**:
  - External docs/tools: CMake docs, StackOverflow clean discussion, `ios-cmake`, GitHub release tarball example.
- **Integration role**: Operational docs for humans; explains supported invocation patterns and coding style expectations for CMake contributions.
- **Risks**:
  - FetchContent example URL pins `v1.5.5`; may drift from current recommended release.
  - Multiple workflow variants can confuse newcomers about canonical build directory/layout.
- **Study notes**: Treat this as guidance, not source of truth; confirm options and target names in actual CMake module files.

## `sources/base-system/zstd/build/cmake/zstdConfig.cmake.in`
- **Purpose**: Template for installed package config consumed by `find_package(zstd)` in downstream CMake projects.
- **Important symbols/config**:
  - `@PACKAGE_INIT@` injects standard package init logic at configure/install time.
  - Uses `CMakeFindDependencyMacro`.
  - Conditional thread dependency:
    - `if(@ZSTD_MULTITHREAD_SUPPORT@ AND "@UNIX@")`
    - `find_dependency(Threads)`
  - Attempts to include optional variant exports:
    - `zstdTargets_shared.cmake`
    - `zstdTargets_static.cmake`
  - Always includes `zstdTargets.cmake`
  - Validates requested components via `check_required_components("zstd")`
- **Dependencies**:
  - CMake package config machinery.
  - `Threads` package when multithread support is enabled on Unix-like systems.
  - Generated/exported target files at install time.
- **Integration role**: Downstream integration boundary; this is what consumers load to get imported zstd targets and dependency wiring.
- **Risks**:
  - Optional includes can silently skip missing shared/static target exports.
  - Correctness depends on placeholder substitution (`@...@`) during configure; mis-substitution breaks dependency logic.
- **Study notes**: Verify generated installed `zstdConfig.cmake` and accompanying `zstdTargets*.cmake` in an actual install tree to confirm exported target names and variant behavior.

