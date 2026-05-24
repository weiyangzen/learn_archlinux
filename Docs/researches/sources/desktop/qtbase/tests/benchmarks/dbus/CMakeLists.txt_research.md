# Research: sources/desktop/qtbase/tests/benchmarks/dbus/CMakeLists.txt

Source group: `group-016947-b4d727b6e9d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/dbus/CMakeLists.txt`

### Purpose
Defines which DBus benchmark subprojects are included in the QtBase benchmark test build.

### Important symbols / configuration
- `add_subdirectory(qdbustype)`: always includes the `qdbustype` benchmark.
- `if(QT_FEATURE_process) ... endif()`: gates optional benchmark inclusion on Qt feature availability.
- `add_subdirectory(qdbusperformance)`: included only when `QT_FEATURE_process` is enabled.

### Dependencies
- CMake build system.
- Qt feature configuration variable: `QT_FEATURE_process` (must be set by Qt’s feature system/toolchain config).
- Child benchmark directories:
  - `qdbustype`
  - `qdbusperformance` (conditional)

### Integration role
Acts as a thin aggregator for DBus benchmark modules under `qtbase/tests/benchmarks/dbus`, ensuring feature-dependent benchmarks are only built in compatible environments.

### Risks
- Feature-flag mismatch: if `QT_FEATURE_process` is unexpectedly off, `qdbusperformance` silently drops from build/test coverage.
- Directory coupling: missing/renamed child directories will break configure time.

### Study notes
- To understand benchmark coverage differences across platforms/configs, inspect where `QT_FEATURE_process` is defined/resolved in Qt’s feature configuration.
- Follow-up files to study next: child `CMakeLists.txt` in `qdbustype` and `qdbusperformance` for actual benchmark targets and link deps.

