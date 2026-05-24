# Research: sources/input/librime/cmake/cmake_uninstall.cmake.in

Source group: `group-022691-bbcf10f7b637`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/librime/cmake/AddRCInfo.cmake`
- **Purpose:** Generates Windows resource/version metadata (`rime.rc`) and appends it to `rime_core_module_src`.
- **Important symbols/config:** `git_executable`, `git_branch`, `git_commit`, `build_release`, `tag_suffix`, `original_filename`, `CMAKE_RC_FLAGS`, `CMAKE_RC_COMPILER`, `rime_version_comma_separated`.
- **Dependencies:** `git` CLI (optional), CMake `execute_process`, compiler ID checks (`MSVC`, `GNU`, `Clang`), `rime_version` variable must already exist.
- **Integration role:** Build-time branding: master branch gets nightly suffix with commit and arch/toolchain markers; non-master gets `.0` release-like suffix; configures `rime.rc` into binary dir.
- **Risks:** Branch policy is hardcoded to `master`; detached HEAD/renamed default branches may misclassify builds. `else(build_release)` legacy style is valid but dated. RC flags may vary across toolchains.
- **Study notes:** This file is central for Windows artifact identity and version strings, especially for CI/release pipelines.

### `sources/input/librime/cmake/FindGflags.cmake`
- **Purpose:** Custom finder for `gflags` include path and library.
- **Important symbols/config:** `Gflags_STATIC`, `Gflags_INCLUDE_PATH`, `Gflags_LIBRARY`, `Gflags_FOUND`, suffix override via `CMAKE_FIND_LIBRARY_SUFFIXES`.
- **Dependencies:** CMake `find_path`, `find_library`; platform suffix handling (`.lib`/`.a`).
- **Integration role:** Enables `find_package(Gflags)` style discovery in projects using this module.
- **Risks:** Uses global `CMAKE_FIND_LIBRARY_SUFFIXES` mutation (restored later, but fragile if interrupted).
- **Study notes:** Pattern is reused across multiple third-party finders in this directory.

### `sources/input/librime/cmake/FindGlog.cmake`
- **Purpose:** Custom finder for `glog`.
- **Important symbols/config:** `Glog_STATIC`, `Glog_INCLUDE_PATH`, `Glog_LIBRARY`, `Glog_FOUND`; library names include `glog`, `glogd`, `libglog`.
- **Dependencies:** Same CMake discovery primitives and suffix logic as `FindGflags`.
- **Integration role:** Resolves logging dependency at configure time.
- **Risks:** Debug/release lib-name ambiguity can still resolve unintended variant depending on search paths.
- **Study notes:** Near-clone of `FindGflags`; candidate for shared macro abstraction.

### `sources/input/librime/cmake/FindIconv.cmake`
- **Purpose:** Finds `iconv` headers/libs and exports `ICONV_*` variables.
- **Important symbols/config:** `ICONV_INCLUDE_DIR`, `ICONV_LIBRARY`, `ICONV_FOUND`, `ICONV_LIBRARIES`, `ICONV_INCLUDE_DIRS`.
- **Dependencies:** `find_path`, `find_library`, cache-marking with `MARK_AS_ADVANCED`.
- **Integration role:** Supplies iconv linkage information for encoding conversion features.
- **Risks:** Typo `MESSAGE(FETAL_ERROR ...)` should be `FATAL_ERROR`; required-mode failure may not trigger correctly. Quiet/required branch logic is awkward.
- **Study notes:** Older CMake style (`IF/ELSE/ENDIF(...)`) suggests legacy compatibility focus.

### `sources/input/librime/cmake/FindLevelDb.cmake`
- **Purpose:** Custom finder for LevelDB.
- **Important symbols/config:** `LevelDb_STATIC`, `LevelDb_INCLUDE_PATH`, `LevelDb_LIBRARY`, `LevelDb_FOUND`.
- **Dependencies:** CMake path/library discovery and suffix overrides.
- **Integration role:** Provides storage backend dependency resolution.
- **Risks:** Same global suffix mutation pattern; limited library name variants.
- **Study notes:** Consistent with other `Find*.cmake` files, simplifying maintenance but duplicating code.

### `sources/input/librime/cmake/FindMarisa.cmake`
- **Purpose:** Custom finder for MARISA trie library.
- **Important symbols/config:** `Marisa_STATIC`, `Marisa_INCLUDE_PATH`, `Marisa_LIBRARY`, `Marisa_FOUND`.
- **Dependencies:** Standard CMake finder commands.
- **Integration role:** Enables dictionary/trie-related dependency wiring.
- **Risks:** Potential mismatch if distro package uses unusual soname/path not covered by `NAMES`.
- **Study notes:** Same template structure as Gflags/Glog/LevelDb/Opencc.

### `sources/input/librime/cmake/FindOpencc.cmake`
- **Purpose:** Custom finder for OpenCC.
- **Important symbols/config:** `Opencc_STATIC`, `Opencc_INCLUDE_PATH`, `Opencc_LIBRARY`, `Opencc_FOUND`.
- **Dependencies:** Header `opencc/opencc.h`, library `opencc`.
- **Integration role:** Connects Chinese conversion dependency into build config.
- **Risks:** Minimal fallback names; static/shared selection depends on suffix manipulation only.
- **Study notes:** Straightforward finder; little validation beyond existence.

### `sources/input/librime/cmake/FindYamlCpp.cmake`
- **Purpose:** Finds `yaml-cpp` and enforces new API availability.
- **Important symbols/config:** `YamlCpp_INCLUDE_PATH`, `YamlCpp_NEW_API` (`yaml-cpp/node/node.h`), `YamlCpp_LIBRARY`, `YamlCpp_FOUND`, `YamlCpp_STATIC`.
- **Dependencies:** CMake find commands; multiple library name variants including debug/static-era names.
- **Integration role:** Guards against incompatible yaml-cpp API versions at configure time.
- **Risks:** Hard fail on missing new API can block older environments; library name list may still miss newer packaging conventions.
- **Study notes:** This is the only finder here doing explicit API-level validation.

### `sources/input/librime/cmake/RimeConfig.cmake`
- **Purpose:** Package config module to locate installed `librime` for downstream consumers.
- **Important symbols/config:** `Rime_INCLUDE_DIR`, `Rime_LIBRARIES`, `Rime_FOUND`; uses `PC_Rime_INCLUDEDIR/LIBDIR` from pkg-config.
- **Dependencies:** `find_package(PkgConfig)`, `PKG_CHECK_MODULES`, `FindPackageHandleStandardArgs`.
- **Integration role:** Supports `find_package(Rime)` in external projects.
- **Risks:** Requires functional pkg-config metadata for best hints; fallback still depends on standard search paths.
- **Study notes:** Distinct from other files: this one exports this project, rather than importing third-party libs.

### `sources/input/librime/cmake/c_flag_overrides.cmake`
- **Purpose:** Overrides initial C compiler flags on Windows.
- **Important symbols/config:** `CMAKE_C_FLAGS_*_INIT` for MSVC runtime/static CRT profile; non-MSVC Windows release sets `-D_MT -O3 -DNDEBUG`.
- **Dependencies:** `WIN32`, `MSVC` conditionals.
- **Integration role:** Forces consistent runtime/optimization defaults early in configure.
- **Risks:** Hardcoded `/MT` and `/MTd` can conflict with consumer expectations (`/MD` ecosystems).
- **Study notes:** Focused only on `C`; C++ handled separately.

### `sources/input/librime/cmake/cmake_uninstall.cmake.in`
- **Purpose:** Template uninstall script removing files listed in `install_manifest.txt`.
- **Important symbols/config:** `@CMAKE_CURRENT_BINARY_DIR@`, `@CMAKE_COMMAND@`, `$ENV{DESTDIR}`, loop over manifest entries.
- **Dependencies:** Generated by CMake `configure_file`; needs successful prior install manifest creation.
- **Integration role:** Provides a manual uninstall target mechanism in CMake-based installs.
- **Risks:** Deletes paths directly from manifest; if manifest is stale or DESTDIR altered, behavior may be surprising. No directory cleanup logic.
- **Study notes:** Common community pattern for projects lacking native uninstall support.

### `sources/input/librime/cmake/cxx_flag_overrides.cmake`
- **Purpose:** Overrides initial C++ compiler flags on Windows (and mingw-like variants).
- **Important symbols/config:** `CMAKE_CXX_FLAGS_*_INIT`; adds `-Wno-error=deprecated-declarations` in non-MSVC/non-MINGW Windows branch.
- **Dependencies:** `WIN32`, `MSVC`, `MINGW`.
- **Integration role:** Aligns C++ build mode defaults with project compatibility goals.
- **Risks:** The non-MSVC Windows `else()` branch may catch uncommon toolchains unexpectedly; warning suppression can hide real migration issues.
- **Study notes:** Mirrors `c_flag_overrides.cmake` but adds deprecation-warning policy nuance.

