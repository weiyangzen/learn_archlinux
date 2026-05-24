# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_4/CMakeLists.txt

Source group: `group-014985-dd6f19fc75d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_4/CMakeLists.txt`

### Purpose
Defines a CMake-driven test matrix for `qt_add_ui` incremental build behavior, validating that touching a `.ui` file triggers only required rebuild outputs and avoids unintended double-builds across generators/configurations.

### Important symbols / configuration
- `get_generators(generators)`: obtains generator list from shared test helpers.
- `is_multi_config(${generator} multi_config_out)`: classifies generator style.
- Config selection logic:
  - `Xcode` + `x86_64` => only `Debug` (explicit CI workaround).
  - Multi-config => `Debug`, `Release`.
  - Single-config => sentinel `"single_config"` with empty `config_arg`.
- Paths and hashing:
  - `ui_file` points to `.../UicIncrementalBuild/src/widget1.ui`.
  - `generate_hash_folder("example" "${ui_file}" hash_folder)` computes Qt autogen hash directory.
  - `test_file_to_check` targets generated header: `.qt/<hash>/<config>/src/ui_widget1.h`.
- Core test invocation:
  - `incremental_build_test(...)` with `FILE_TO_TOUCH`, `FILE_TO_CHECK`, `FOLDER_TO_CHECK`, `CHECK_UNWANTED_BUILDS`.

### Dependencies
- Includes shared scripts:
  - `../test_qt_add_ui_common/RunCMake.cmake`
  - `../test_qt_add_ui_common/functions.cmake`
- Uses fixture source tree:
  - `../test_qt_add_ui_common/UicIncrementalBuild`
- Relies on Qt/CMake autogen output layout under `.qt/<hash>/...`.

### Integration role
This test is one variant in Qt’s CMake autotest suite for UI code generation, focused on incremental `uic` behavior after file modification. It exercises generator/config combinations and validates generated artifact location/content assumptions used by helper assertions.

### Risks / fragility
- Hardcoded CI workaround (`Xcode` + `x86_64`) may miss regressions in other Xcode/arch combinations (e.g., Apple Silicon).
- Path assertions depend on stable `.qt` autogen directory schema; upstream layout changes can break test without functional regression.
- Single-config mode passes empty `config_arg`, so helper logic must correctly handle config-less paths.

### Study notes
- To understand pass/fail mechanics, inspect helper implementations of:
  - `incremental_build_test`
  - `generate_hash_folder`
  - `is_multi_config`
- Compare with neighboring `test_qt_add_ui_*` cases to see what behavioral edge this `_4` variant uniquely validates (touch/rebuild minimization).

