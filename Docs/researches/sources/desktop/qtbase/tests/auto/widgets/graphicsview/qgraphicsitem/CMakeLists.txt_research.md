# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/CMakeLists.txt

Source group: `group-016720-e49b4c4169bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qgraphicsitem` in this test directory.
- **Important symbols/config**: Single ignore entry `tst_qgraphicsitem`; no patterns or wildcards.
- **Dependencies**: Implicitly tied to local build output naming from Qt test target generation.
- **Integration role**: Keeps repository clean during local/in-tree builds of the `qgraphicsitem` autotest.
- **Risks**: If binary naming changes (platform suffixes, multi-config generators), additional artifacts may remain unignored.
- **Study notes**: Confirms expected canonical test binary name for this test suite.

### File: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/BLACKLIST`

- **Purpose**: Marks known failing/unsupported test scope for CI/test runners.
- **Important symbols/config**:  
  - Comment references `QTBUG-74760` (traceability to bug tracker).  
  - Section `[sorting]` with `osx` excludes the `sorting` test on macOS.
- **Dependencies**: Depends on Qt’s blacklist handling in test infrastructure and stable test function naming (`sorting`).
- **Integration role**: Stabilizes cross-platform test results by suppressing a known macOS issue.
- **Risks**: Blacklist can become stale and hide regressions if not revisited after bug fix.
- **Study notes**: Look up QTBUG-74760 status when evaluating current macOS behavior or deciding blacklist cleanup.

### File: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/CMakeLists.txt`

- **Purpose**: Defines and configures the `tst_qgraphicsitem` autotest build target.
- **Important symbols/config**:  
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets minimum CMake 3.16, project metadata, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.  
  - Test target: `qt_internal_add_test(tst_qgraphicsitem ...)` with source `tst_qgraphicsitem.cpp`.  
  - Compile define: `QT_NO_CAST_TO_ASCII` enforces stricter string conversion usage.  
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::TestPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.  
  - Platform extension: `qt_internal_extend_target(... CONDITION WIN32 ... user32)`.
- **Dependencies**: Requires Qt internal CMake APIs and both public/private Qt modules; Windows-specific dependency on system `user32`.
- **Integration role**: Hooks this test into Qt’s internal test build system, including standalone and in-tree modes.
- **Risks**:  
  - Private Qt modules increase coupling to internal API changes.  
  - Windows linkage assumptions may fail in constrained toolchains.  
  - Standalone/in-tree branching can mask config-specific issues.
- **Study notes**: Private module usage indicates deep behavior coverage (likely internals of graphics/view/widgets); check `tst_qgraphicsitem.cpp` for actual test scope and why `user32` is needed on Win32.

