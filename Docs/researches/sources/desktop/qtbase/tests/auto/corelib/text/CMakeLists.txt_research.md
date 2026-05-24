# Research: sources/desktop/qtbase/tests/auto/corelib/text/CMakeLists.txt

Source group: `group-015964-35364efa2b11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/text/CMakeLists.txt`

### Purpose
Top-level CMake aggregator for Qt CoreLib text-related auto-tests. It declares which test subdirectories are built as part of this test suite.

### Important Symbols / Configuration
- `add_subdirectory(...)`: Enables each specific test target directory (e.g., `qstring`, `qbytearray`, `qregularexpression`).
- `if(NOT QT_BUILD_WASM_BATCHED_TESTS)`: Excludes locale-related tests in WASM batched test mode.
- Nested `if(QT_FEATURE_developer_build)`: Adds `qlocaledata` tests only in developer builds.

### Dependencies
- Build-system dependency on CMake and each listed child directory existing with its own `CMakeLists.txt`.
- Configuration dependency on Qt build flags:
  - `QT_BUILD_WASM_BATCHED_TESTS`
  - `QT_FEATURE_developer_build`

### Integration Role
- Acts as the inclusion hub for `corelib/text` auto-tests within `qtbase`.
- Controls platform/build-variant test coverage by gating specific test groups (`qlocale`, `qlocaledata`).

### Risks
- Conditional exclusions can hide regressions in locale functionality for WASM batched pipelines.
- Developer-only test (`qlocaledata`) may miss issues in non-developer CI paths.
- Any missing/renamed subdirectory breaks configuration at CMake generation time.

### Study Notes
- Useful entry point for mapping text test surface area quickly.
- To understand effective test coverage, inspect the resolved values of `QT_BUILD_WASM_BATCHED_TESTS` and `QT_FEATURE_developer_build` in the active CI/build preset.
- Next drill-down targets: `qlocale`, `qstring`, `qbytearray`, `qregularexpression` subdirectories for actual test logic and platform guards.

