# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_11/CMakeLists.txt

Source group: `group-014982-1d22714a175d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_11/CMakeLists.txt`

### Purpose
Defines a Qt/CMake regression-style auto test that validates `qt_add_ui` behavior under multiple CMake generators/configurations, especially around incremental rebuilds and generated header path handling for a `.ui` file used in both UI compilation and resource compilation.

### Important Symbols / Configuration
- `include(../test_qt_add_ui_common/RunCMake.cmake)` and `include(.../functions.cmake)`
  - Pull in shared test harness helpers.
- `get_generators(generators)`
  - Enumerates CMake generators to test.
- `is_multi_config(${generator} multi_config_out)`
  - Detects whether generator supports multi-config builds.
- Config selection logic:
  - Special case: `Xcode` on `x86_64` forced to `Debug` only (documented CI issue).
  - Multi-config generators: `Debug`, `Release`.
  - Single-config generators: sentinel `single_config`.
- Path/config normalization per loop:
  - `config_path` (`""` or `"_Debug"/"_Release"`)
  - `config_arg` (`""` or actual config)
- Test-specific variables:
  - `test_ui_file`: target `.ui` source.
  - `generate_hash_folder("example" "${test_ui_file}" hash_folder)`: computes expected hashed subfolder used by Qt-generated artifacts.
  - `test_build_dir`: per-config isolated build directory.
  - `test_file_to_touch`: `.ui` file modified between builds.
  - `test_file_to_check`: expected generated `ui_mainwindow.h` under `.qt/<hash>/<config>/src/ui_files/`.
- `incremental_build_test(...)`
  - Core assertion wrapper:
    - Uses `uic_test` source dir.
    - Passes `-DMAINWINDOW_UI_PATH=../../../../src/ui_files/` to force deep relative include path behavior.
    - Enables `-DTEST_WITH_QRC=ON` so same `.ui` is also used by `qt_add_resources`.
    - Verifies touched-file incremental rebuild and expected folder creation (`_/_/_/_`) to detect leakage/path handling regressions.

### Dependencies
- CMake >= 3.16.
- Shared helper scripts in `../test_qt_add_ui_common/`.
- Test project data under `../test_qt_add_ui_common/uic_test`.
- Qt CMake test infrastructure functions (`incremental_build_test`, hash-path helpers).

### Integration Role
Acts as one scenario in QtBase’s CMake test suite for `qt_add_ui`, targeting:
- incremental build correctness,
- absence of “double build” behavior,
- deterministic generated-file placement in `.qt` internals even with complex relative include prefixes and mixed UI/resource usage.

### Risks / Fragility
- Generator/platform conditional (`Xcode` + `x86_64`) encodes known CI instability; coverage is intentionally reduced there.
- Assertions depend on exact internal `.qt/<hash>/...` layout; upstream changes in Qt’s internal path schema could break test without functional regression.
- Uses relative path assumptions (`../../../../src/ui_files/`), potentially sensitive to future directory layout changes in test fixtures.

### Study Notes
- This file is orchestration only; behavioral meaning is mostly in shared helper functions and the `uic_test` fixture.
- To understand pass/fail mechanics, inspect `incremental_build_test` implementation and how `generate_hash_folder` mirrors Qt’s internal hashing logic.
- The `_/_/_/_` check is a key clue: test explicitly guards against path normalization/build-dir leakage regressions.

