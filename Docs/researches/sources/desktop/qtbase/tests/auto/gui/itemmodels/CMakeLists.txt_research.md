# Research: sources/desktop/qtbase/tests/auto/gui/itemmodels/CMakeLists.txt

Source group: `group-016176-7c671ce13d10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/itemmodels/CMakeLists.txt`

### Purpose
Defines which `itemmodels` GUI auto-test subdirectories are included in the Qt build for this test area, with platform/target gating.

### Important symbols / configuration
- `add_subdirectory(qstandarditem)`
  - Always included.
- `if(TARGET Qt::Widgets) ... endif()`
  - `qstandarditemmodel` tests are only added when `Qt::Widgets` target exists.
- `if(TARGET Qt::Widgets AND NOT MINGW) ... endif()`
  - `qfilesystemmodel` tests require Widgets and explicitly exclude MinGW builds.

### Dependencies
- Build-system dependency on CMake target detection (`TARGET Qt::Widgets`).
- Toolchain/platform dependency via `MINGW` variable.
- Implicit dependency that each referenced subdirectory contains a valid CMake test setup.

### Integration role
Acts as a gatekeeper at the `tests/auto/gui/itemmodels` level, ensuring only compatible test suites are registered based on available Qt modules and compiler/platform constraints.

### Risks / caveats
- Conditional exclusion may hide regressions on MinGW (`qfilesystemmodel` not exercised there).
- Behavior depends on accurate definition of `Qt::Widgets` and `MINGW`; misconfigured toolchains could silently skip tests.
- Always-on `qstandarditem` can fail configuration if that subdir’s prerequisites are not universally met.

### Study notes
- To understand coverage impact, inspect CMake files under:
  - `qstandarditem/`
  - `qstandarditemmodel/`
  - `qfilesystemmodel/`
- Check CI/build matrix to confirm which environments satisfy `Qt::Widgets` and which are MinGW, to map expected test inclusion.

