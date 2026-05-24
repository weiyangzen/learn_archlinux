# Research: sources/desktop/qtbase/tests/auto/corelib/animation/CMakeLists.txt

Source group: `group-015060-6c1cbbef4a01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/CMakeLists.txt`

### Purpose
Defines the test-suite composition for Qt CoreLib animation auto-tests by including per-component subdirectories.

### Important symbols / configuration
- `add_subdirectory(...)` entries register test targets for:
  - `qabstractanimation`
  - `qanimationgroup`
  - `qparallelanimationgroup`
  - `qpauseanimation`
  - `qsequentialanimationgroup`
  - `qvariantanimation`
- Conditional block:
  - `if(TARGET Qt::Widgets) ... add_subdirectory(qpropertyanimation) ... endif()`
  - This gates `qpropertyanimation` tests on availability of the `Qt::Widgets` target.

### Dependencies
- Build-system dependency on CMake target discovery (`TARGET Qt::Widgets`).
- Structural dependency on each listed subdirectory existing and containing valid CMake test definitions.

### Integration role
- Acts as an aggregator node in the Qt test tree for animation-related CoreLib tests.
- Keeps widget-independent animation tests always included, while excluding widget-dependent tests in non-Widgets builds.

### Risks
- Missing or renamed subdirectories will break configure/generate.
- If `Qt::Widgets` is unexpectedly absent, `qpropertyanimation` coverage is silently skipped.
- Potential coverage fragmentation across build variants (Widgets vs non-Widgets).

### Study notes
- This file is orchestration-only; test logic lives in child directories.
- The `Qt::Widgets` guard is a key signal for platform/config-dependent test scope.

