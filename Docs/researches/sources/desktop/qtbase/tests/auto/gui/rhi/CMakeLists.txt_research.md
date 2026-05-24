# Research: sources/desktop/qtbase/tests/auto/gui/rhi/CMakeLists.txt

Source group: `group-016263-afaf4b2f92d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/rhi/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for the `gui/rhi` auto-test area in QtBase. It does not define targets itself; it delegates build/test setup to child directories.

### Important Symbols / Configuration
- `add_subdirectory(qshader)`
- `add_subdirectory(qrhi)`

These two lines are the only effective configuration and control which subtest suites are included in this test scope.

### Dependencies
- CMake build system semantics (`add_subdirectory` requires each child dir to contain a valid `CMakeLists.txt`).
- Structural dependency on sibling folders:
  - `.../rhi/qshader`
  - `.../rhi/qrhi`

### Integration Role
Acts as a composition node in Qt’s test tree:
- When this directory is traversed by the parent QtBase test build, it pulls in both RHI-related subcomponents.
- Ensures `qshader` and `qrhi` test targets participate in the same higher-level test configuration/execution pipeline.

### Risks
- If either subdirectory is missing/renamed or has a broken `CMakeLists.txt`, configuration fails at this level.
- No conditional guards here, so platform/toolchain gating must be handled upstream or inside child `CMakeLists.txt` files.
- Minimal file means low local complexity but high reliance on child correctness.

### Study Notes
- To understand actual test coverage and target definitions, inspect:
  1. `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/CMakeLists.txt`
  2. `sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/CMakeLists.txt`
- This file is primarily an index/aggregator, useful for mapping test suite topology rather than behavior.

