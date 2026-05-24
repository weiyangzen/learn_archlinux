# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_3/CMakeLists.txt

Source group: `group-014984-55008df0bedd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_qt_add_ui_3/CMakeLists.txt`

**Purpose**
- Drives Qt CMake regression tests around `qt_add_ui`/AUTOUIC behavior across CMake generators and config modes.
- Validates two negative/edge scenarios:
  - AUTOUIC conflict warning path (`uic_warning_test`): configure should pass, build should fail with expected warning text.
  - Ninja-only include-prefix change path (`uic_double_build_test`): initial configure/build should pass, then reconfigure with changed UI include prefix and next build should fail with missing generated header.

**Important symbols/configuration**
- `get_generators(generators)`: supplies generator list under test.
- `is_multi_config(${generator} multi_config_out)`: chooses config set:
  - Multi-config: `Debug`, `Release`
  - Single-config: sentinel `"single_config"` with empty `CONFIG` argument.
- Helpers used repeatedly:
  - `run_cmake_configure(...)`
  - `run_cmake_build(...)`
  - `expect_string_contains(...)`
- Key test arguments:
  - `-DCMAKE_AUTOUIC=ON` for warning/failure scenario.
  - `-DMAINWINDOW_UI_PATH=...` and `-DDO_NOT_GENERATE_FILE=ON` for Ninja double-build scenario.
- Expected failure text checks:
  - `"has \"AUTOUIC\" enabled"`
  - `"No such file or directory|file not found"` (regex-like alternation).

**Dependencies**
- Includes shared harness scripts:
  - `../test_qt_add_ui_common/RunCMake.cmake`
  - `../test_qt_add_ui_common/functions.cmake`
- Depends on shared source fixture:
  - `../test_qt_add_ui_common/uic_test`
- Relies on generator semantics (especially Ninja behavior) and compiler error text availability.

**Integration role**
- Part of QtBase CMake auto-test suite; acts as an executable test driver rather than product build logic.
- Encodes expected pass/fail outcomes and message assertions to catch regressions in UI code generation and incremental rebuild behavior.

**Risks / fragility**
- Log-string assertions are brittle across toolchains/locales (`No such file or directory`, `file not found`).
- Generator-name matching uses `if("${generator}" MATCHES "Ninja")`; variants are covered only if naming still matches.
- Negative tests intentionally invert success criteria (build failure == pass), which is easy to misread during maintenance.
- Comment text has minor inconsistencies/typos; intent is clear from control flow but comments may mislead.

**Study notes**
- Read shared helper implementations first (`RunCMake.cmake`, `functions.cmake`) to understand return codes/output capture.
- Treat this file as behavior specification for known regressions: expected failure modes are the core signal.
- When extending tests, preserve separation of configure-pass vs build-fail expectations and keep generator-specific logic explicit.

