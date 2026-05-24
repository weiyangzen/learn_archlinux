# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/CMakeLists.txt

Source group: `group-016890-4677019eb87a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/CMakeLists.txt`

### Purpose
Defines which CoreLib kernel benchmark subprojects are built in this QtBase test area, and gates platform/module-specific benchmark directories.

### Important symbols/configuration
- `add_subdirectory(...)` entries register benchmark suites:
  - Always included: `events`, `qmetatype`, `qvariant`, `qcoreapplication`, `qtimer_vs_qmetaobject`, `qproperty`, `qmetaenum`
- Conditional inclusion:
  - `if(TARGET Qt::Widgets)`: includes `qmetaobject`, `qobject`
  - `if(WIN32)`: includes `qwineventnotifier`
- Build behavior depends on CMake target availability (`Qt::Widgets`) and platform define (`WIN32`).

### Dependencies
- CMake project structure where each listed subdirectory contains its own benchmark target definitions.
- Optional dependency on Qt Widgets module via `TARGET Qt::Widgets`.
- Windows-specific benchmark dependency for `qwineventnotifier`.

### Integration role
- Acts as an index/aggregation node for benchmark coverage under `corelib/kernel`.
- Ensures benchmark matrix adapts to configured Qt modules and OS, avoiding invalid builds when Widgets or Windows APIs are unavailable.

### Risks
- Silent benchmark coverage drift if subdirectories are added/removed here without corresponding review.
- Conditional gating may hide regressions in `qmetaobject`/`qobject` when Widgets is not built.
- Windows-only path (`qwineventnotifier`) may receive less cross-platform CI scrutiny.

### Study notes
- To understand actual benchmark scope, inspect each subdirectory’s `CMakeLists.txt` and benchmark sources.
- Check CI/build presets to see when `Qt::Widgets` is enabled; this directly affects benchmark breadth.
- This file contains no compiler flags/options itself; it is purely structural orchestration.

