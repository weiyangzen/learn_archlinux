# Research: sources/desktop/qtbase/tests/auto/corelib/tools/CMakeLists.txt

Source group: `group-016035-336657bd48fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/CMakeLists.txt`

### Purpose
Top-level CMake test manifest for `qtbase` auto tests under `corelib/tools`. It composes the test suite by delegating to many per-component subdirectories.

### Important symbols / configuration
- `add_subdirectory(...)`: primary mechanism; each listed tool/component test has its own CMake subtree.
- `if(NOT INTEGRITY)`: excludes some tests (`collections`, `qoffsetstringarray`) on INTEGRITY OS builds.
- `if(QT_FEATURE_private_tests)`: gates `qfreelist` private test coverage behind feature flag.
- `if(APPLE)`: enables Apple-only `qmacautoreleasepool` test subtree.

### Dependencies
- CMake build system and the directory layout expected by each `add_subdirectory`.
- Build-time variables/features:
  - `INTEGRITY`
  - `QT_FEATURE_private_tests`
  - `APPLE`
- Implicit dependency on each child test module’s own `CMakeLists.txt` and test sources.

### Integration role
Acts as the aggregation point wiring all `corelib/tools` unit tests into Qt’s `tests/auto` build graph. Platform/feature conditions ensure only compatible tests are included for a given target configuration.

### Risks
- Conditional exclusions can create coverage gaps across platforms/configurations.
- Missing/renamed child directories will break configure-time generation.
- Feature-flagged tests (`private_tests`) may silently not run in common CI presets unless explicitly enabled.

### Study notes
- Cross-check CI presets to confirm which gated blocks actually execute.
- For coverage analysis, map this manifest’s subdirectories to produced test targets.
- Review why INTEGRITY excludes only specific modules (historical portability constraints likely live in child test dirs).

