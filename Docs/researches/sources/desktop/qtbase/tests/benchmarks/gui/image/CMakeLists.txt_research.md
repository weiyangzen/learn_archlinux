# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/CMakeLists.txt

Source group: `group-016955-4980658a6b88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for Qt GUI image benchmark tests. It does not define targets itself; it includes benchmark subprojects under this directory.

### Important symbols / configuration
- `add_subdirectory(blendbench)`
- `add_subdirectory(qimageconversion)`
- `add_subdirectory(qimagereader)`
- `add_subdirectory(qimagescale)`
- `add_subdirectory(qpixmap)`
- `add_subdirectory(qpixmapcache)`

These are the only active build directives in the file.

### Dependencies
- CMake build system.
- Presence of each listed subdirectory with its own `CMakeLists.txt`.
- Qt benchmark/test infrastructure is implied by location (`qtbase/tests/benchmarks/gui/image`) but not declared in this file.

### Integration role
Acts as an aggregation layer in the benchmark tree: when this directory is enabled, all listed image-related benchmark suites are pulled into the overall Qt test/benchmark build.

### Risks
- Configure-time failure if any listed subdirectory is missing or malformed.
- Bench coverage is fixed to this explicit list; newly added benchmarks are excluded until manually added here.
- No local options/guards in this file, so conditional inclusion must be handled in child CMake files or parent-level logic.

### Study notes
- For behavior, timings, and platform conditions, inspect each child benchmark directory.
- This file is useful as an index of image benchmark modules rather than a source of benchmark logic.

