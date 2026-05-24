# Research: sources/desktop/qtbase/tests/benchmarks/corelib/thread/CMakeLists.txt

Source group: `group-016922-89faf575ae11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/thread/CMakeLists.txt`

### Purpose
Defines which thread-related benchmark subdirectories are included in the Qt Base `corelib/thread` benchmark build.

### Important symbols / configuration
- `if(QT_FEATURE_future) ... endif()`
  - Conditionally includes `qfuture` benchmarks only when the `future` feature is enabled.
- Unconditional benchmark targets via `add_subdirectory(...)`:
  - `qmutex`
  - `qreadwritelock`
  - `qthreadstorage`
  - `qthreadpool`
  - `qwaitcondition`

### Dependencies
- CMake build system.
- Feature flag `QT_FEATURE_future` must be defined by the broader Qt configuration system.
- Each listed subdirectory must contain valid CMake benchmark definitions.

### Integration role
Acts as an aggregator node in the benchmark tree: it wires thread benchmark modules into the overall Qt test/benchmark build, while respecting feature-gated availability (`qfuture`).

### Risks / edge cases
- If `QT_FEATURE_future` is off, `qfuture` benchmark coverage is silently omitted.
- Missing or broken `CMakeLists.txt` in any listed subdirectory will break configuration.
- Feature-flag mismatch across platforms/configurations can cause inconsistent benchmark sets and comparability gaps.

### Study notes
- This file is minimal orchestration logic; performance behavior is defined in child benchmark directories.
- For complete benchmark scope analysis, inspect each subdirectory’s `CMakeLists.txt` and benchmark sources, especially `qfuture` under both feature-enabled and disabled builds.

