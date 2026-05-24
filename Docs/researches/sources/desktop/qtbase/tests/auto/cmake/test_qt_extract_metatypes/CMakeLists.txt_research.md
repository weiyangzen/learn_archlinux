# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/CMakeLists.txt

Source group: `group-015002-62f0036df2ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/CMakeLists.txt`

### Purpose
This is an auto-test driver CMake script that validates `qt_extract_metatypes` behavior by configuring/building a nested test project and comparing generated metatype JSON output against expected fixtures under multiple header-content scenarios.

### Important symbols / configuration
- `test_project_source_dir`, `test_project_build_dir`: paths for nested test project source/build.
- `meta_types_file`: expected generated output path:  
  `build_qt_extract_metatypes_test_project/meta_types/qt6metatypetest_metatypes.json`
- `try_build` (macro): runs `cmake --build` and fails test on nonzero result.
- `copy_test_header(header)` (macro): copies a fixture header from `testdata/`, renames it to `MetaType.h`, then touches it to trigger rebuild behavior.
- `check_generated_metatypes_file(reference, expect)` (macro): uses `cmake -E compare_files` to assert generated JSON matches fixture (`expect` is compare exit code, typically `0`).
- `_qt_internal_get_cmake_test_configure_options(option_list)`: Qt internal test helper to propagate/configure generator-specific options.
- `extract_metatypes_uses_dep_files`: feature gate for timestamp-stability assertion based on CMake version + generator capability.

### Dependencies
- Requires `Qt6::Core` via `find_package(Qt6 COMPONENTS Core REQUIRED)`.
- Includes Qt CTest macros through `${_Qt6CTestMacros}`.
- Relies on CMake generator/version semantics (`GENERATOR_IS_MULTI_CONFIG`, Ninja/Xcode/VS checks, CMake >=3.17 and >=4.4 branches).
- Uses fixture files in `test_qt_extract_metatypes_project/testdata/`.

### Integration role
- Sits in QtBase CMake auto-tests; it validates incremental metatype extraction correctness and rebuild behavior.
- Exercises multiple source variants:
  - `Q_OBJECT`
  - `Q_OBJECT + Q_PROPERTY`
  - empty header
  - empty-with-comment header
- Also checks whether timestamp should remain unchanged when depfile-capable automoc/extraction path is expected.

### Risks / fragility
- Generator- and CMake-version-conditional logic is brittle; new generators or changed automoc behavior may invalidate assumptions.
- Hardcoded output basename (`qt6metatypetest`) and expected output path can break if upstream naming rules change.
- Timestamp checks are sensitive to filesystem timestamp granularity and toolchain behavior.
- Uses macros (not functions), so variable scope side effects are possible in future edits.

### Study notes
- Key test strategy: mutate a single header (`MetaType.h`) between builds and assert output equivalence/non-regression using golden JSON files.
- The depfile gate documents historical automoc behavior differences; useful anchor when diagnosing flaky rebuild/timestamp tests across CI environments.


