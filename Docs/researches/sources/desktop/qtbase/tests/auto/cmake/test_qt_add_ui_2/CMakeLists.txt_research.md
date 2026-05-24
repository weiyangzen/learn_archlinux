# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_2/CMakeLists.txt

Source group: `group-014983-bc5300e168db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_2/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_2/CMakeLists.txt)

**Purpose**
- Defines a CMake-driven regression/incremental-build test matrix for `qt_add_ui` behavior.
- Verifies that touching `mainwindow.ui` after an initial build does not trigger a problematic double-build, and still produces expected generated UI header output.

**Important symbols / configuration**
- `get_generators(generators)`: pulls generator list to test against.
- `is_multi_config(${generator} multi_config_out)`: classifies generator type.
- Config selection logic:
  - Xcode + `x86_64` forced to `Debug` only (CI-stability workaround).
  - Other multi-config generators test both `Debug` and `Release`.
  - Single-config generators use sentinel `"single_config"` and pass empty config args.
- Paths and inputs:
  - `test_build_dir`: per-config build directory.
  - `test_ui_file`, `test_source_dir`, `test_file_to_touch`: point to shared `uic_test` fixture.
- `generate_hash_folder("example" "${test_ui_file}" hash_folder)`: computes hashed subdir name expected under `.qt/...`.
- `incremental_build_test(...)`: core helper that runs build, touches UI file, rebuilds, and checks generated file:
  - `FILE_TO_CHECK` targets `.qt/${hash_folder}/${config_arg}/ui_mainwindow.h`.

**Dependencies**
- Included helper scripts:
  - `../test_qt_add_ui_common/RunCMake.cmake`
  - `../test_qt_add_ui_common/functions.cmake`
- Relies on helper functions/macros: `get_generators`, `is_multi_config`, `generate_hash_folder`, `incremental_build_test`.
- Depends on fixture sources under `../test_qt_add_ui_common/uic_test`.

**Integration role**
- Part of QtBase CMake auto-tests for UI code generation and incremental rebuild correctness.
- Exercises generator-specific behavior and configuration handling across CI environments.

**Risks / fragility**
- Hardcoded CI workaround (`Xcode` + `x86_64` => Debug only) may hide Release-only regressions on that platform.
- `config_arg` empty for single-config may affect `FILE_TO_CHECK` path shape (`.../${config_arg}/...`), making helper robustness important.
- Expected output location under `.qt/<hash>/...` is implementation-sensitive; layout changes in Qt/CMake internals can cause false negatives.
- Repeated `string(CONCAT ...)` from relative paths is sensitive to fixture relocation.

**Study notes**
- Inspect helper implementations in `functions.cmake` to confirm exact semantics of `incremental_build_test` and single-config path handling.
- Compare with sibling `test_qt_add_ui_*` cases to map coverage differences (e.g., touched files, expected artifacts, generator exclusions).


