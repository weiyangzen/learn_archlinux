# Research: sources/desktop/qtbase/tests/benchmarks/gui/CMakeLists.txt

Source group: `group-016952-1dda6440167b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/gui/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for GUI benchmark tests in `qtbase`. It does not define targets directly; it delegates to benchmark submodules.

### Important symbols / configuration
- `add_subdirectory(animation)`
- `add_subdirectory(image)`
- `add_subdirectory(kernel)`
- `add_subdirectory(math3d)`
- `add_subdirectory(painting)`
- `add_subdirectory(text)`

These are the only active build directives in this file.

### Dependencies
- Requires each listed subdirectory to exist and contain a valid `CMakeLists.txt`.
- Implicitly depends on Qt’s benchmark/test infrastructure configured in parent CMake scope.

### Integration role
Acts as the aggregation point for GUI benchmark suites under `tests/benchmarks/gui`, ensuring all listed benchmark domains are included in the overall test build when this directory is enabled.

### Risks
- Build break if any listed subdirectory is renamed/removed without updating this file.
- Silent coverage gaps if new GUI benchmark areas are added but not registered here.
- Ordering is explicit; while usually harmless, order-dependent CMake side effects could matter if subdirectories share global state.

### Study notes
- This file is structural, not behavioral; real benchmark logic is in each subdirectory.
- Next research step: inspect each child `CMakeLists.txt` for actual target definitions, benchmark executables, and feature gating.

