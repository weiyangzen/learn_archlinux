# Research: sources/desktop/qtbase/tests/auto/testlib/CMakeLists.txt

Source group: `group-016480-204babe320c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/testlib/CMakeLists.txt`

### Purpose
Defines which `qtbase/tests/auto/testlib` sub-test targets are included in the build, with platform/feature gating for specific suites.

### Important symbols / configuration
- `add_subdirectory(initmain|outformat|qsignalspy|tostring)`: always include these test modules.
- `if(QT_FEATURE_process AND NOT ANDROID AND NOT OHOS) add_subdirectory(selftests) endif()`
  - `selftests` only builds when process support exists and target is neither Android nor OHOS.
  - Comment `# QTBUG-88507` indicates this guard is tied to a known bug/workaround.
- `if(TARGET Qt::Widgets) add_subdirectory(qabstractitemmodeltester) endif()`
  - Builds only when `Qt::Widgets` target is available (widgets-enabled Qt build).

### Dependencies
- CMake feature variable: `QT_FEATURE_process`.
- Platform identifiers: `ANDROID`, `OHOS`.
- Target existence check: `Qt::Widgets`.
- Relies on each listed subdirectory containing its own `CMakeLists.txt` and test definitions.

### Integration role
Acts as an aggregator/dispatcher for TestLib-related auto tests in QtBase, ensuring only compatible test suites are compiled for the current build configuration.

### Risks
- Misconfigured feature/platform variables could silently skip test coverage (`selftests` or widgets-related tests).
- Conditional exclusions may hide regressions on restricted platforms if no equivalent coverage exists elsewhere.
- If `Qt::Widgets` is unintentionally absent, `qabstractitemmodeltester` won’t run.

### Study notes
- Cross-check this file against CI presets to see which branches (`selftests`, widgets test) are active in each pipeline.
- Investigate `QTBUG-88507` context to understand whether the guard is temporary or expected long-term.
- Review subdirectory-level CMake files for per-test target names and extra dependencies.

