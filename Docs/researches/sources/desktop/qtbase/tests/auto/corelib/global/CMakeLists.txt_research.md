# Research: sources/desktop/qtbase/tests/auto/corelib/global/CMakeLists.txt

Source group: `group-015068-5022e8991c3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/qtbase/tests/auto/corelib/global/CMakeLists.txt`

**Purpose**
- Defines the test-suite composition for `qtbase/tests/auto/corelib/global` by registering child test directories.
- Acts as a test aggregation entrypoint, not a target-definition file itself.

**Important symbols / configuration**
- `add_subdirectory(...)`: pulls each test module into the build.
- `if(NOT INTEGRITY)`: conditionally excludes some tests (`qcompare`, `qnativeinterface`) in Integrity OS builds.
- `if (QT_FEATURE_settings)`: only includes `qlibraryinfo` tests when Qt `settings` feature is enabled.

**Dependencies**
- Depends on CMake and Qt’s feature variables (`INTEGRITY`, `QT_FEATURE_settings`) being defined in parent configuration scope.
- Implicitly depends on each listed subdirectory containing valid CMake test setup.

**Integration role**
- Integrates a broad set of Corelib global tests (`qglobal`, `qnumeric`, `qfloat16`, `qtendian`, `qlogging`, etc.) into the repo-wide Qt test build.
- Serves as a gatekeeper for platform/feature-specific test inclusion.

**Risks / gaps**
- Conditional exclusions can create platform-specific coverage gaps (notably Integrity builds).
- If feature flags differ across CI jobs, effective test coverage may vary silently.
- Missing/renamed child directories would break configuration at CMake time.

**Study notes**
- Next step is to inspect each listed subdirectory’s `CMakeLists.txt` to map concrete test executables and required Qt modules.
- Pay special attention to `q20`/`q23` (likely standard-version-focused tests) and feature-gated paths for coverage parity analysis.

