# Research: sources/desktop/qtbase/tests/auto/gui/util/CMakeLists.txt

Source group: `group-016309-26f646b16fb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/CMakeLists.txt`

### Purpose
Defines which GUI utility auto-test subdirectories are included in the QtBase build for this test area, with conditional inclusion based on feature flags.

### Important symbols / configuration
- `QT_FEATURE_desktopservices` gates `qdesktopservices` tests.
- `QT_FEATURE_undogroup` gates `qundogroup` tests.
- `QT_FEATURE_undocommand` gates `qundostack` tests.
- Always included:
  - `qdoublevalidator`
  - `qintvalidator`
  - `qregularexpressionvalidator`
  - `qtexturefilereader`

### Dependencies
- CMake (`if(...)`, `add_subdirectory(...)`).
- Qt feature-detection variables (`QT_FEATURE_*`) set by the parent Qt configure/build system.
- Child test directories must each provide valid CMake test targets.

### Integration role
Acts as a dispatcher/aggregator for `tests/auto/gui/util` by wiring feature-appropriate test modules into the repository-wide test graph. It determines test presence at configure time rather than runtime.

### Risks
- Feature-gated tests can silently disappear from CI coverage if features are disabled.
- Renaming/removing a subdirectory without updating this file will break configuration.
- Mis-set `QT_FEATURE_*` flags can produce misleading pass rates (missing expected test suites).

### Study notes
- To understand actual test scope, inspect each listed subdirectory’s own `CMakeLists.txt` and test sources.
- Verify feature matrix in CI configs to confirm when `qdesktopservices`, `qundogroup`, and `qundostack` are expected to run.

