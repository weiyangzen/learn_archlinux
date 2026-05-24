# Research: sources/desktop/qtbase/tests/benchmarks/CMakeLists.txt

Source group: `group-016870-ce628566fee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/benchmarks/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/CMakeLists.txt)

- **Purpose**: Top-level benchmark test registration for `qtbase`; conditionally includes benchmark subtrees based on which Qt modules were built.
- **Important symbols/configuration**:
  - `add_subdirectory(corelib)` is unconditional.
  - Conditional gates use `if(TARGET Qt::<Module>)` for: `DBus`, `Gui`, `Network`, `Sql`, `Test`, `Widgets`.
- **Dependencies**: Relies on CMake targets exported by the Qt build (`Qt::DBus`, `Qt::Gui`, etc.) and corresponding subdirectories existing.
- **Integration role**: Prevents benchmark build failures in partial/minimal Qt configurations by only enabling module-specific benchmark suites when their module target exists.
- **Risks/edge cases**:
  - Silent coverage gaps: missing targets mean entire benchmark categories are skipped without explicit warning.
  - Any target-name changes upstream would break inclusion logic.
- **Study notes**:
  - This file is an inclusion router, not benchmark logic.
  - Useful entrypoint to map which benchmark suites are expected in a given Qt feature set.

### [sources/desktop/qtbase/tests/benchmarks/README](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/README)

- **Purpose**: Operational guidance for obtaining stable/low-variance benchmark results on Linux, especially for CPU-bound Qt benchmarks.
- **Important symbols/configuration**:
  - Recommends real-time scheduling and CPU pinning via `schedtool`:  
    `schedtool -F -p 10 -a 1 -e ./taskname`
  - Advises disabling SMT sibling thread (example from `thread_siblings_list`), and optionally other cores.
  - Safety controls: pre-run timing and `ulimit` CPU-time cap (`SIGXCPU` on overrun).
  - Mentions alternatives: `nice -19`, `ionice`, and `-sync` for X11 display-related runs.
- **Dependencies**:
  - Linux sysfs CPU topology and online/offline controls under `/sys/devices/system/cpu/...`
  - Root privileges for scheduler/CPU online changes.
  - External tool `schedtool` (plus `nice`, `ionice` from system utilities).
- **Integration role**: Human-run methodology document complementing automated benchmark binaries; defines environment controls needed for reproducible benchmark comparisons/regression tracking.
- **Risks/edge cases**:
  - System stability/usability risk when running RT FIFO tasks or disabling CPUs.
  - Guidance is Linux-centric and may not generalize to other platforms/modern kernel setups.
  - External URL/tool availability may be outdated.
- **Study notes**:
  - Core idea: reduce scheduler and SMT noise first, then measure.
  - Particularly relevant when interpreting benchmark variance versus real regressions.

