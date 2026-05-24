# Research: sources/desktop/qtbase/src/testinternal/3rdparty/cmake/patches/0003-CMake-Allow-echoing-RunCMake-test-command-output-via.patch

Source group: `group-014697-f4b71173069a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/testinternal/3rdparty/cmake/patches/0001-Make-RunCMake-compatible-with-downstream.patch`
- **Purpose**: Minimal downstream-carry patch that annotates vendored `RunCMake.cmake` with provenance (`Original file location was Tests/RunCMake/RunCMake.cmake`).
- **Important symbols/config**: No behavioral symbols changed; only header comments.
- **Dependencies**: None at runtime; depends on patch application workflow preserving local modifications of third-party CMake test helper.
- **Integration role**: Establishes traceability for future rebases/cherry-picks against upstream CMake file location.
- **Risks**: Very low functional risk; possible mild merge noise if upstream header comments change.
- **Study notes**: Treat this as “metadata patch” for maintainability, not feature/backport logic.

### `sources/desktop/qtbase/src/testinternal/3rdparty/cmake/patches/0002-Make-RunCMake-compatible-with-CMake-3.18.patch`
- **Purpose**: Backward-compatibility fix for CMake `<3.18` by removing dependency on `cmake_language(EVAL CODE ...)` and related raw-args path.
- **Important symbols/config**:
  - Removes `RunCMake_TEST_RAW_ARGS` handling.
  - Replaces dynamically built `_code` + `cmake_language(EVAL ...)` with direct `execute_process(...)`.
  - Removes helper `run_cmake_with_raw_args(...)`.
  - Adds comment noting revert of upstream commit `67f97f...`.
- **Dependencies**: CMake scripting behavior around `execute_process`, env var `PWD` emulation, and existing `RunCMake_TEST_*` vars.
- **Integration role**: Keeps Qt’s internal RunCMake-based tests runnable on older toolchains while preserving most existing test harness behavior.
- **Risks**:
  - Loss of raw-arg passthrough could break tests that relied on shell-like argument injection.
  - Behavior divergence from newer upstream CMake test harness may grow over time.
- **Study notes**: This patch is the key compatibility pivot; check any local tests expecting `run_cmake_with_raw_args` or semicolon-sensitive arg passing.

### `sources/desktop/qtbase/src/testinternal/3rdparty/cmake/patches/0003-CMake-Allow-echoing-RunCMake-test-command-output-via.patch`
- **Purpose**: Adds opt-in live echoing of command output/error during RunCMake tests (useful for long-running/manual-progress scenarios).
- **Important symbols/config**:
  - New toggles: `RunCMake_TEST_ECHO_OUTPUT_VARIABLE`, `RunCMake_TEST_ECHO_ERROR_VARIABLE`.
  - Gated by `CMAKE_VERSION VERSION_GREATER_EQUAL "3.18"`.
  - Injects `ECHO_OUTPUT_VARIABLE` / `ECHO_ERROR_VARIABLE` into `execute_process`.
- **Dependencies**: Requires CMake 3.18+ for echo flags; no-op fallback on older versions.
- **Integration role**: Improves observability without forcing behavior changes for existing tests.
- **Risks**:
  - Potentially noisier logs when enabled.
  - Version-conditional path adds another compatibility branch to maintain.
- **Study notes**: Works well with patch `0002`: old-version compatibility remains intact while newer CMake gains streaming output support.

### `sources/desktop/qtbase/src/testinternal/3rdparty/cmake/patches/0005-CMake-Allow-specifying-custom-script-to-run-for-RunC.patch`
- **Purpose**: Allows overriding the default `RunCMakeTest.cmake` script path per test invocation.
- **Important symbols/config**:
  - New variable: `QT_RUN_CMAKE_SCRIPT_PATH`.
  - Default fallback: `"${CMAKE_CURRENT_SOURCE_DIR}/${Test_Dir}/RunCMakeTest.cmake"` when unset.
  - `-P` argument changed to use `${QT_RUN_CMAKE_SCRIPT_PATH}`.
- **Dependencies**: `add_RunCMake_test` macro scope, CTest command construction, caller-provided variables.
- **Integration role**: Enables custom pre-test logic/script indirection while preserving default behavior.
- **Risks**:
  - Because this is a **macro** (not function), variable leakage between invocations can cause cross-test contamination (addressed by next patch).
- **Study notes**: This introduces flexibility but also scope-lifetime pitfalls typical of CMake macros.

### `sources/desktop/qtbase/src/testinternal/3rdparty/cmake/patches/0006-CMake-Fix-QT_RUN_CMAKE_SCRIPT_PATH-not-being-unset.patch`
- **Purpose**: Fixes variable persistence bug introduced by patch `0005` by unsetting `QT_RUN_CMAKE_SCRIPT_PATH` after each macro call.
- **Important symbols/config**:
  - Adds `unset(QT_RUN_CMAKE_SCRIPT_PATH)` at end of `add_RunCMake_test`.
- **Dependencies**: Relies on macro scoping semantics in CMake; directly tied to `0005` behavior.
- **Integration role**: Restores per-test isolation so each test can resolve its own script path correctly.
- **Risks**:
  - If any external caller intentionally expected persistence across macro calls, this changes that behavior (but persistence was effectively a bug here).
- **Study notes**: Classic macro-state cleanup patch; should be considered mandatory when `0005` is present.

