# Research: sources/desktop/qtbase/tests/benchmarks/gui/animation/CMakeLists.txt

Source group: `group-016953-a73fa0b41638`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/animation/CMakeLists.txt`

### Purpose
Defines conditional inclusion of GUI animation benchmark tests in QtBase’s CMake build.

### Important symbols / configuration
- `if(TARGET Qt::Widgets)`: Gate that checks whether the `Qt::Widgets` target is available in the current build graph.
- `add_subdirectory(qanimation)`: Includes and builds the `qanimation` benchmark subproject only when the gate passes.

### Dependencies
- Hard dependency on the `Qt::Widgets` CMake target.
- Implicit dependency on a valid `qanimation/` subdirectory with its own `CMakeLists.txt`.

### Integration role
- Acts as a lightweight build switch at the benchmark-suite level.
- Prevents widget-based animation benchmarks from being configured in non-widgets builds (e.g., minimal/headless configurations).

### Risks / caveats
- If `Qt::Widgets` is unexpectedly absent, benchmarks are silently skipped (possible coverage gap).
- If `qanimation` exists but has its own unmet dependencies, failure is deferred to that subdirectory configuration step.

### Study notes
- This file is intentionally minimal and orchestration-only.
- To understand actual benchmark behavior and metrics, inspect `sources/desktop/qtbase/tests/benchmarks/gui/animation/qanimation/*`.

