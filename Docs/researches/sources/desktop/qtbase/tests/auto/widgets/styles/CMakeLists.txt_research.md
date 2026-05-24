# Research: sources/desktop/qtbase/tests/auto/widgets/styles/CMakeLists.txt

Source group: `group-016778-809bc40938a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/styles/CMakeLists.txt`

### Purpose
Build-routing CMake file for Qt Widgets style-related auto tests. It conditionally includes test subdirectories based on platform and feature flags.

### Important symbols / configuration
- `if(APPLE) add_subdirectory(qmacstyle)`  
  Enables macOS-specific style tests only on Apple platforms.
- `if(QT_FEATURE_private_tests) add_subdirectory(qstyle)`  
  Gates tests that depend on Qt private test APIs/internals.
- `add_subdirectory(qstyleoption)`  
  Always includes `qstyleoption` tests (baseline coverage).
- `if(QT_FEATURE_private_tests AND NOT ANDROID AND NOT QNX AND NOT UIKIT) add_subdirectory(qstylesheetstyle)`  
  Restricts stylesheet-style private tests to supported non-mobile/non-QNX targets.

### Dependencies
- CMake condition variables provided by Qt’s build system:
  - Platform vars: `APPLE`, `ANDROID`, `QNX`, `UIKIT`
  - Feature var: `QT_FEATURE_private_tests`
- Downstream dependency on each listed subdirectory containing valid test targets/CMake scripts.

### Integration role
Acts as a test-suite dispatcher inside `qtbase/tests/auto/widgets/styles`, selecting which style test modules enter the build graph for a given toolchain/platform/feature set.

### Risks / caveats
- Coverage skew across platforms due to conditional excludes (especially `qstylesheetstyle`).
- `QT_FEATURE_private_tests` off means reduced validation of internal style behavior.
- Build/test regressions can hide on excluded targets until platform-specific CI runs.

### Study notes
- To understand effective coverage, inspect each subdirectory’s `CMakeLists.txt` and target sources.
- Cross-check where `QT_FEATURE_private_tests` is enabled in top-level Qt configuration.
- For failures/missing tests in CI, first verify which condition branches are active for that job.

