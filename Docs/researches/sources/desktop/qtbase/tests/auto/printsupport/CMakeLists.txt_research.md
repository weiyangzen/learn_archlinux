# Research: sources/desktop/qtbase/tests/auto/printsupport/CMakeLists.txt

Source group: `group-016451-5979dc1d2876`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/printsupport/CMakeLists.txt`

### Purpose
Top-level gate and router for Qt PrintSupport auto-tests in this directory. It only enables test subtrees when required print features are available.

### Important symbols / configuration
- `QT_FEATURE_printer`
- `QT_FEATURE_printdialog`
- Guard:
  - `if(NOT QT_FEATURE_printer OR NOT QT_FEATURE_printdialog) return()`
- Subdirectories added when guard passes:
  - `add_subdirectory(dialogs)`
  - `add_subdirectory(kernel)`

### Dependencies
- CMake build system.
- Qt feature-detection variables populated earlier in Qt’s configure/build pipeline.
- Child test CMake projects under `dialogs/` and `kernel/`.

### Integration role
Acts as a feature gate for the `printsupport` test suite segment in `qtbase/tests/auto`, preventing unsupported test targets from entering the build graph.

### Risks / caveats
- Tests are silently skipped when either feature is disabled; CI coverage can drop without obvious failure.
- Combined `OR` guard requires both features; environments with partial print support won’t run even potentially valid subset tests.
- Behavior depends on correctness of upstream feature probing.

### Study notes
- Trace where `QT_FEATURE_printer` / `QT_FEATURE_printdialog` are defined to understand platform-specific skip behavior.
- Review `dialogs` and `kernel` child CMake files for actual test targets and whether they also apply finer-grained guards.


