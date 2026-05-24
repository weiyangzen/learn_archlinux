# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_8/CMakeLists.txt

Source group: `group-014989-b546e2ec1d88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_8/CMakeLists.txt`

### Purpose
This CMake script drives an automated regression test matrix for `qt_add_ui` behavior across CMake generators/configurations. It specifically validates a complex `MAINWINDOW_UI_PATH` containing many `../` segments and checks incremental rebuild behavior after touching `mainwindow.ui`.

### Important symbols and configuration
- `include(../test_qt_add_ui_common/RunCMake.cmake)` and `functions.cmake`  
  Pull in shared test infrastructure/helpers.
- `get_generators(generators)`  
  Enumerates generators to test.
- `is_multi_config(${generator} multi_config_out)`  
  Determines whether to test per-config (`Debug`/`Release`) or single-config.
- Special-case guard:
  - If generator matches `Xcode` and processor is `x86_64`, only `Debug` is tested (comment indicates CI instability otherwise).
- `config_path` / `config_arg`  
  Normalizes config-dependent path and argument handling.
- Path/hash preparation:
  - `generate_hash_folder("example" "${test_ui_file}" hash_folder)`
  - Build dir `UicBuildLeak_subFolderGen_complex${config_path}-build`
  - `ADDITIONAL_ARGS` includes `-DMAINWINDOW_UI_PATH=sub1/sub2/sub3/../../...`
- Assertions are encoded via:
  - `FILE_TO_CHECK`: expected generated header under `.qt/<hash>/<config>/ui_mainwindow.h`
  - `FOLDER_TO_CHECK`: expected normalized nested `_/_/.../sub1/sub2/sub3` directory
- Core runner:
  - `incremental_build_test(...)` with `FILE_TO_TOUCH` set to `mainwindow.ui`.

### Dependencies
- CMake `>=3.16`.
- Helper CMake modules in `../test_qt_add_ui_common/`.
- A source fixture at `../test_qt_add_ui_common/uic_test/mainwindow.ui`.
- Custom helper functions/macros: `get_generators`, `is_multi_config`, `generate_hash_folder`, `incremental_build_test`.

### Integration role
This file is one scenario in Qt’s CMake auto-test suite, focused on:
- generated UI header path handling under extreme relative include inputs,
- incremental rebuild correctness (no “double build” issue),
- prevention/detection of build-folder leakage patterns in `.qt` output layout.

### Risks / fragility
- Generator/platform conditionals can hide failures (Xcode/x86_64 only runs Debug).
- Path-based assertions are brittle to internal output layout changes.
- Heavy reliance on helper macro behavior; failures may originate in shared harness, not local test logic.
- Very long relative paths may behave differently across filesystems/tools.

### Study notes
- Follow `incremental_build_test` implementation first to understand what “double build issue” detection means concretely.
- Inspect `generate_hash_folder` to confirm determinism and expected `.qt/<hash>` mapping.
- Compare with sibling `test_qt_add_ui_*` cases to see if this is the “stress/edge path normalization” variant.
- If debugging failures, log computed values (`hash_folder`, `test_file_to_check`, `test_folder_to_check`) per generator/config.

