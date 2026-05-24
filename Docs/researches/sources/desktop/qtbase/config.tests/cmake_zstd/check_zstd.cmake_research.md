# Research: sources/desktop/qtbase/config.tests/cmake_zstd/check_zstd.cmake

Source group: `group-013376-b471f60daf90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/config.tests/cmake_zstd/check_zstd.cmake`

### Purpose
Minimal CMake probe script to verify whether the running CMake supports `file(ARCHIVE_CREATE ... COMPRESSION Zstd)`.

### Important symbols / configuration
- `file(ARCHIVE_CREATE ...)`: Core test operation.
- `OUTPUT cmake_zstd.zstd`: Expected artifact name; `.zstd` indicates Zstandard-compressed output.
- `PATHS "${CMAKE_CURRENT_LIST_FILE}"`: Uses this script file itself as input payload, avoiding external test assets.
- `FORMAT raw`: Requests raw archive format (no tar/zip container), focusing the test on compression capability.
- `COMPRESSION Zstd`: The specific feature under test.

### Dependencies
- CMake version/new-enough implementation that includes `ARCHIVE_CREATE` with Zstd support.
- CMake build having Zstd capability enabled (may depend on how CMake was built/distributed).

### Integration role
Part of QtBase configure-time feature detection (`config.tests`). Likely used to gate logic that assumes CMake can produce Zstd-compressed archives during build/configuration workflows.

### Risks / edge cases
- Fails on older CMake versions or builds lacking Zstd support.
- Raw format + compression behavior can vary by CMake release; test is intentionally narrow and may not reflect broader archive workflows.
- Writes output in the current test working directory; path/permission issues could cause false negatives.

### Study notes
- This is a capability probe, not production packaging logic.
- Self-referential input (`CMAKE_CURRENT_LIST_FILE`) is a common pattern for deterministic, dependency-free config tests.
- If this test fails, downstream feature checks should degrade gracefully rather than assuming Zstd availability.

