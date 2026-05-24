# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_10/CMakeLists.txt

Source group: `group-014981-59cb4cf85063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_10/CMakeLists.txt`

### Purpose
- Defines a Qt CMake auto-test that validates `qt_add_ui` incremental-build behavior across CMake generators/configurations.
- Focus scenario: after first build, touching `mainwindow.ui` should regenerate `ui_mainwindow.h` in a stable non-config-specific path (under `.qt/<hash>/`), avoiding double-build/regression issues.

### Important symbols and configuration
- `get_generators(generators)`: obtains generator list to test.
- `is_multi_config(${generator} multi_config_out)`: detects single vs multi-config generators.
- Generator/config selection logic:
  - Special case: `Xcode` on `x86_64` runs only `Debug` (explicit CI workaround).
  - Multi-config generators: test `Debug` + `Release`.
  - Single-config generators: synthetic marker `"single_config"` with empty config arg/path.
- Paths and test setup:
  - `test_build_dir`: per-config build dir (`qt_add_ui_simple_no_config${config_path}-build`).
  - `test_ui_file` / `test_file_to_touch`: `mainwindow.ui`.
  - `generate_hash_folder("example" "${test_ui_file}" hash_folder)`: computes hashed subdir expected under `.qt/`.
- Core test invocation:
  - `incremental_build_test(...)` with:
    - `ADDITIONAL_ARGS "-DUI_NO_CONFIG_OPTIONS=ON"`
    - `FILE_TO_TOUCH` = `.ui` file
    - `FILE_TO_CHECK` = `${test_build_dir}/.qt/${hash_folder}/ui_mainwindow.h`

### Dependencies
- Includes shared helpers:
  - `../test_qt_add_ui_common/RunCMake.cmake`
  - `../test_qt_add_ui_common/functions.cmake`
- Relies on helper functions/macros not defined here:
  - `get_generators`, `is_multi_config`, `generate_hash_folder`, `incremental_build_test`.
- Depends on shared test fixture source at `../test_qt_add_ui_common/uic_test`.

### Integration role
- Part of QtBase CMake test suite (`tests/auto/cmake`), likely one case in a sequence (`test_qt_add_ui_10`).
- Verifies behavior of Qt’s CMake UI generation pipeline in cross-generator CI, especially incremental rebuild correctness and output-path normalization.

### Risks / fragility
- Platform-specific branch (`Xcode` + `x86_64`) may hide failures on other Xcode/arch combinations.
- Hardcoded expected path (`.qt/${hash_folder}/ui_mainwindow.h`) tightly couples test to current internal output-layout conventions.
- Multi-config semantics can vary by generator; empty config arg for single-config relies on helper behavior being robust.
- Hash-folder derivation must remain deterministic and aligned with production logic; drift would cause false negatives.

### Study notes
- To fully understand assertions, inspect implementations of `incremental_build_test` and `generate_hash_folder` in common helper files.
- Compare with sibling `test_qt_add_ui_*` cases to map coverage matrix (config handling, path layout, rebuild triggers).
- The inline CI comment is a useful historical signal: investigate linked CI failure history if diagnosing flaky behavior.

