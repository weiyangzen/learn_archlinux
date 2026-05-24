# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/QtPrlHelpers/qt_extract_library_name.cmake

Source group: `group-014906-bbcd82790dc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/QtPrlHelpers/CMakeLists.txt`

**Purpose**
- Entry CMake project for a RunCMake test case focused on PRL helper scripts.
- Sets up minimal test context, then delegates to a test-specific script via `include(${RunCMake_TEST}.cmake)`.

**Important symbols/configuration**
- `cmake_minimum_required(VERSION 3.16)`
- `project(${RunCMake_TEST} LANGUAGES CXX)` ties project name to RunCMake-selected test.
- `find_package(Qt6 COMPONENTS BuildInternals)` pulls Qt build-internal CMake package.
- `QT_PRL_HELPERS_QTBASE_CMAKE_DIR` derived from `Qt6_DIR` and used as base path to helper scripts.

**Dependencies**
- Requires `Qt6BuildInternals` package availability from `Qt6_DIR`.
- Relies on external variable `RunCMake_TEST` and corresponding `*.cmake` file.
- Depends on helper scripts not auto-loaded by BuildInternals (`QtGenerateLibHelpers.cmake`, `QtFinishPrlFile.cmake`).

**Integration role**
- Acts as harness bootstrap for individual helper tests in this directory.
- Explicitly ensures path state needed by downstream scripts.

**Risks**
- Silent coupling to `Qt6_DIR` layout; if package structure changes, includes may break.
- Assumes `RunCMake_TEST` is valid and mapped to an existing script.

**Study notes**
- Key nuance: comment documents intentional non-autoload behavior, explaining why explicit includes are tested.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/QtPrlHelpers/RunCMakeTest.cmake`

**Purpose**
- Test driver that invokes two RunCMake subtests for PRL helpers.

**Important symbols/configuration**
- `include(QtRunCMake)` imports RunCMake test functions.
- `find_package_opts` sets `-DQt6_DIR=${Qt6_DIR}` to propagate package location.
- Executes:
  - `run_cmake_with_options(qt_extract_library_name ...)`
  - `run_cmake_with_options(qt_finish_prl_file ...)`

**Dependencies**
- `QtRunCMake` framework module.
- `Qt6_DIR` variable must be set.
- Expects matching `qt_extract_library_name.cmake` and `qt_finish_prl_file.cmake`.

**Integration role**
- Central orchestrator for this test group; ensures both helper behaviors run under consistent package-path input.

**Risks**
- If `Qt6_DIR` is unset/invalid, both tests fail similarly (shared failure mode).
- No per-test option variance; cannot isolate path-dependent behavior differences here.

**Study notes**
- Very thin orchestration layer; logic and assertions live in test scripts.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/QtPrlHelpers/qt_extract_library_name.cmake`

**Purpose**
- Unit-style validation of `qt_extract_library_name()` behavior for varied library token formats.

**Important symbols/configuration**
- Includes helper implementation: `QtGenerateLibHelpers.cmake`.
- Defines parsing inputs:
  - `LIBRARY_PREFIXES = "lib"`
  - `LIBRARY_SUFFIXES = ".so" ".a" ".dylib" ".lib" ".dll"`
- `check_extract(input, expected)` wrapper asserts exact output; fails with `FATAL_ERROR`.

**Dependencies**
- Function `qt_extract_library_name` from included helper file.
- Prefix/suffix variables mimic values expected by related PRL helper workflows.

**Integration role**
- Verifies normalization logic used later in PRL finishing (converting bare filenames to link-name form).
- Covers Unix/macOS/Windows suffix variants and non-library tokens.

**Risks**
- Coverage is targeted but limited:
  - Only one prefix (`lib`).
  - No edge cases like uppercase suffixes, versioned Windows names, unusual path separators.
- Behavior for `-lfoo`, imported targets, empty string intentionally expected as `NOTFOUND`; this guards false positives.

**Study notes**
- Important tested cases:
  - Versioned SONAME-like `libavformat.so.60.16.100` -> `avformat`
  - CMake target `Threads::Threads` remains non-library (`NOTFOUND`).

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/QtPrlHelpers/qt_finish_prl_file.cmake`

**Purpose**
- End-to-end script test for `QtFinishPrlFile.cmake`, validating PRL token cleanup and transformation semantics.

**Important symbols/configuration**
- Files:
  - `_in_file`: synthetic input PRL
  - `_out_file`: produced PRL
  - `_meta_file`: metadata input (empty here)
- Synthetic key input:
  - `QMAKE_PRL_LIBS_FOR_CMAKE = -L/abs/path;libfoo.so;-L`
- Runs helper via `execute_process(... -P QtFinishPrlFile.cmake)` with explicit definitions:
  - `LIBRARY_PREFIXES`, `LIBRARY_SUFFIXES`, `LINK_LIBRARY_FLAG=-l`
  - Empty Qt/search-path variables and `IMPLICIT_LINK_DIRECTORIES`
- Assertions:
  - Command succeeds (`_rc == 0`)
  - Output includes `-L/abs/path` then `-lfoo`
  - Output does **not** keep bare `libfoo.so`
  - Output `QMAKE_PRL_LIBS_FOR_CMAKE` has no stray bare `-L`

**Dependencies**
- CMake script mode execution of Qt helper (`QtFinishPrlFile.cmake`).
- Contract of input/output PRL keys (`QMAKE_PRL_LIBS`, `QMAKE_PRL_LIBS_FOR_CMAKE`).

**Integration role**
- Regression guard for PRL post-processing pipeline: ensures valid linker flags are generated from intermediate walk_libs output.
- Specifically validates cleanup of malformed/incomplete link-dir token.

**Risks**
- Assertions are regex-based and may miss ordering/format corner cases outside tested pattern.
- Uses synthetic static sample; real-world PRL complexity (multiple libs, spaces, platform quirks) not covered here.
- Hardcoded version/path values are test scaffolding, not semantic inputs.

**Study notes**
- Core behavioral expectation: transform bare library filename to linker-flag form and sanitize invalid trailing `-L`.

