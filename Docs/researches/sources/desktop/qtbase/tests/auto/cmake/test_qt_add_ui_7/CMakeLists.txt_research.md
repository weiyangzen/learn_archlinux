# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_7/CMakeLists.txt

Source group: `group-014988-d0bd8fec83b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_7/CMakeLists.txt`

### Purpose
Driver CMake script for a Qt auto-test scenario around `qt_add_ui` incremental behavior. It executes the same test case across supported CMake generators and build configurations, with a special-case CI workaround for Xcode on `x86_64`.

### Important symbols / configuration
- `include(../test_qt_add_ui_common/RunCMake.cmake)` and `include(.../functions.cmake)`  
  Pull in shared test harness helpers.
- `get_generators(generators)`  
  Obtains generator list to iterate.
- `is_multi_config(${generator} multi_config_out)`  
  Detects single-config vs multi-config generators.
- Config selection logic:
  - Xcode + `CMAKE_SYSTEM_PROCESSOR` matching `x86_64` -> only `Debug` (explicit CI stability workaround).
  - Other multi-config generators -> `Debug` and `Release`.
  - Single-config generators -> pseudo-config `"single_config"` with empty `CONFIG`.
- Per-config path/arg handling:
  - `"single_config"` -> `config_path=""`, `config_arg=""`
  - otherwise -> suffix build dir with `_${config}` and pass config name.
- Test case wiring (`UicIncBuild_sameFileDiffFolder`):
  - Constructs source/build paths via `string(CONCAT ...)`.
  - Calls `generate_hash_folder("example" "${ui_file}" hash_folder)` (hash result computed but not consumed later in this file).
  - Runs `incremental_build_test(...)` with:
    - `FILE_TO_TOUCH` set to one `widget1.ui`
    - `CHECK_UNWANTED_BUILDS` enabled (asserts no unnecessary rebuilds).

### Dependencies
- CMake >= 3.16.
- Shared helper modules in `../test_qt_add_ui_common/`:
  - generator discovery
  - multi-config detection
  - incremental build test orchestration
  - hash-folder utility.
- Under-test source fixture:
  - `UicIncBuild_sameFileDiffFolder/...` tree with duplicate `widget1.ui` names in different folders.

### Integration role
Acts as a matrix executor for one regression-style test: verifies that duplicate UI filenames in separate directories do not trigger double-build issues and that touching one UI file only rebuilds what is necessary. It is part of Qt’s CMake auto-test suite and relies on common test infra for repeatable generator/config runs.

### Risks / fragility
- Generator-specific behavior: explicit Xcode/x86_64 branch indicates known instability; coverage reduced there (Debug-only).
- Path-heavy string concatenation can be brittle if fixture layout changes.
- `generate_hash_folder` output (`hash_folder`) appears unused locally; intent likely side-effect or legacy, but unclear from this file alone.
- Conditional config handling depends on helper correctness (`is_multi_config` semantics).

### Study notes
- Review definitions of `incremental_build_test` and `CHECK_UNWANTED_BUILDS` in shared `functions.cmake` to understand exact pass/fail criteria.
- Confirm whether `generate_hash_folder` is expected to affect global state or if this is dead/leftover code.
- Compare with sibling `test_qt_add_ui_*` scripts to see pattern consistency and additional edge cases.

