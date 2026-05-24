# Research: sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/CMakeLists.txt

Source group: `group-016886-4cf6bf0c09ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/itemmodels/CMakeLists.txt`

### Purpose
Defines benchmark test subdirectories for Qt CoreLib item model performance tests in this area, with one conditional benchmark suite and one always-enabled suite.

### Important symbols / configuration
- `if(QT_FEATURE_proxymodel) ... endif()`
  - Gates inclusion of proxy-model benchmark sources.
- `add_subdirectory(qsortfilterproxymodel)`
  - Included only when `QT_FEATURE_proxymodel` is enabled.
- `add_subdirectory(qrangemodel)`
  - Always included.

### Dependencies
- Depends on CMake and Qt’s feature configuration variable `QT_FEATURE_proxymodel`.
- Assumes child directories `qsortfilterproxymodel/` and `qrangemodel/` exist with valid build scripts.

### Integration role
Acts as a thin aggregator in the benchmark tree:
- Connects feature flags to which benchmark targets are built.
- Ensures `qrangemodel` benchmarks are part of the build regardless of proxy-model feature state.

### Risks
- Feature-dependent coverage gap: when `QT_FEATURE_proxymodel` is off, related benchmark targets are silently excluded.
- Build fragility if referenced subdirectories are renamed/removed without updating this file.

### Study notes
- To understand actual benchmark behavior and metrics, inspect:
  1. `qsortfilterproxymodel/CMakeLists.txt` + benchmark sources
  2. `qrangemodel/CMakeLists.txt` + benchmark sources
- Confirm where `QT_FEATURE_proxymodel` is defined in Qt feature configuration to track platform/build-variant differences.

