# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_resources_rebuild/CMakeLists.txt

Source group: `group-014978-4b80a00e9732`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_resources_rebuild/CMakeLists.txt`

**Purpose**
- End-to-end CMake test driver that validates incremental rebuild behavior for a sample Qt project using `qt_add_resources`.
- Verifies three states via output target timestamps:
  1. no-change rebuild does nothing,
  2. touching a resource input triggers rebuild,
  3. next no-change rebuild again does nothing.

**Important Symbols / Configuration**
- `test_project_source_dir`, `test_project_build_dir`: derived paths for nested sample source/build trees.
- `get_filename_component(... REALPATH)`: normalizes paths to avoid symlink/relative-path inconsistencies.
- `_qt_internal_get_cmake_test_configure_options(option_list)`: pulls Qt test harness configure flags.
- `configure_project()`: runs `cmake -S/-B` configure for the sample.
- `try_build()`: runs `cmake --build`.
- `get_target_path(out_var)`: reads first line of `build_sample/targets.txt` as built binary path.
- `get_timestamp(file_path, out_var)`: captures `%s` epoch mtime for comparisons.
- `sleep()`: 2-second delay to avoid low timestamp resolution false negatives.
- `touch_file()`: touches `sample/input.ts` to force resource regeneration path.
- Assertions:
  - `assert_timestamp_is_equal(before, after)` for no rebuild.
  - `assert_timestamp_is_greater(before, after)` for expected rebuild.

**Dependencies**
- CMake `>=3.16`.
- Qt6 `Core` package and internal CTest macros via `${_Qt6CTestMacros}`.
- External sample project at `sample/` must emit `targets.txt` in build dir.
- Relies on `cmake -E sleep`, `file(TIMESTAMP)`, and filesystem mtime semantics.

**Integration Role**
- Acts as an auto-test in Qt’s CMake test suite for build-system correctness.
- Exercises configure/build from a parent test script instead of direct in-tree target checks, simulating real user workflow.
- Protects against regressions where resource file changes either fail to rebuild or trigger unnecessary rebuilds.

**Risks / Fragility**
- Assumes `targets.txt` exists and first entry is the target to inspect.
- Timestamp-based assertions are sensitive to filesystem granularity and clock behavior (mitigated with `sleep`, but still environment-dependent).
- Uses Qt internal macro `_qt_internal_get_cmake_test_configure_options`, which is not public API and may change internally.
- Single target assumption may miss multi-target edge cases.

**Study Notes**
- This is a black-box incremental-build test pattern: configure externally, build repeatedly, perturb one input, compare output mtimes.
- The `touch input.ts` step encodes expected dependency chain: resource compiler (`rcc`) -> compile -> link.
- Useful template for diagnosing “always rebuild” vs “never rebuild on resource change” issues in CMake/Qt projects.

