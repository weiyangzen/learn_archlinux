# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_9/CMakeLists.txt

Source group: `group-014990-86d17dbbb522`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_9/CMakeLists.txt`

### Purpose
This CMake test driver validates a `qt_add_ui` edge case where a generated UI header is included via a normalized relative path (`sub2/sub3/../../../src/ui_files/ui_mainwindow.h`). It specifically checks:
1. Incremental build correctness (no unintended double-build behavior).
2. No build-path leakage into generated include output, while still creating expected normalized subfolders under Qt’s hashed `.qt` include staging area.

### Important symbols / configuration
- `get_generators(generators)`: loads a list of CMake generators to test.
- `is_multi_config(${generator} multi_config_out)`: detects generator type and branches config logic.
- `configs`: set to `Debug;Release` for multi-config generators, `single_config` otherwise.
- `config_path` / `config_arg`: derive per-config suffix and argument style.
- `test_ui_file`: target `.ui` file (`mainwindow.ui`) used as touch trigger.
- `generate_hash_folder("example" "${test_ui_file}" hash_folder)`: computes Qt hash folder expected under `.qt/`.
- `test_build_dir`: per-config build directory (`UicBuildLeak_mix...-build`).
- `test_additional_args`: injects `-DMAINWINDOW_UI_PATH=sub2/sub3/../../../src/ui_files/`.
- `test_file_to_check`: expected generated header path under `.qt/${hash_folder}/${config}/src/ui_files/ui_mainwindow.h`.
- `incremental_build_test(...)`: central helper that configures/builds/touches/checks file/folder outcomes.

### Dependencies
- Includes shared harness files:
- `../test_qt_add_ui_common/RunCMake.cmake`
- `../test_qt_add_ui_common/functions.cmake`
- Relies on helper APIs defined there: `get_generators`, `is_multi_config`, `generate_hash_folder`, `incremental_build_test`.
- Depends on source fixture directory:
- `../test_qt_add_ui_common/uic_test`

### Integration role
This file is one variant in the Qt CMake auto-test matrix for `qt_add_ui`. It mixes prior scenarios (path normalization + incremental build behavior) into a single regression test to ensure generated include paths and rebuild logic stay stable across generators/config modes.

### Risks / fragility
- Multi-config note and logic are somewhat inconsistent: comment says Release should be excluded for CI timeout concerns, but `configs` still includes `"Release"`.
- Path assertions are strict and OS/path-normalization sensitive; small changes in generator behavior or Qt internal folder layout can cause false negatives.
- Heavily coupled to helper macro behavior and `.qt/<hash>` internal structure, which may change across Qt/CMake updates.

### Study notes
- This is configure-time orchestration; actual verification is delegated to shared helper macros.
- Key assertion pattern: touch `.ui` input, then verify both file existence and sanitized folder layout.
- Good reference for testing generated-artifact path hygiene when relative include inputs are intentionally “messy.”

