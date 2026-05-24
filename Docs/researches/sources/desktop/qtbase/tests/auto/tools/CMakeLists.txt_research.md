# Research: sources/desktop/qtbase/tests/auto/tools/CMakeLists.txt

Source group: `group-016563-71b1c0bfd026`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/tools/CMakeLists.txt`

### Purpose
Top-level CMake test aggregator for Qt tool-related auto-tests under `qtbase/tests/auto/tools`.  
It conditionally includes sub-test directories based on platform, feature flags, available targets, and test toggles.

### Important Symbols / Configuration
- `add_subdirectory(mochelpers)`: always included.
- Mobile platform gate (`# QTBUG-88538`):
  - `if(NOT ANDROID AND NOT IOS)` enables:
    - `qmakelib`
    - `qmake` (only when `QT_FEATURE_qmake`)
    - `moc`
    - `rcc`
    - `qt_cmake_create`
- Widgets-dependent gate:
  - `if(TARGET Qt::Widgets AND NOT ANDROID AND NOT IOS)` enables `uic`.
- D-Bus test gate:
  - `if(run_dbus_tests)` enables `qdbuscpp2xml` and `qdbusxml2cpp`.
- Deployment tool tests gate:
  - `if(TARGET Qt::Gui AND QT_FEATURE_process AND NOT CMAKE_CROSSCOMPILING)`
    - `macdeployqt` when `QT_FEATURE_macdeployqt`
    - `windeployqt` when `QT_FEATURE_windeployqt AND BUILD_SHARED_LIBS`
    - Explicit static-build exclusion note for `windeployqt` (`QTBUG-69427`).

### Dependencies
- CMake variables/features: `ANDROID`, `IOS`, `QT_FEATURE_*`, `BUILD_SHARED_LIBS`, `CMAKE_CROSSCOMPILING`, `run_dbus_tests`.
- Imported/defined targets: `Qt::Widgets`, `Qt::Gui`.
- Child test suites in listed subdirectories must each provide their own `CMakeLists.txt`.

### Integration Role
Acts as a capability-aware router deciding which tool test suites participate in the build/test graph for the current host/configuration.  
Prevents invalid test inclusion on unsupported platforms/configurations.

### Risks / Caveats
- Silent test coverage gaps if feature flags/targets are unexpectedly off.
- Platform guards are broad; regressions can hide on excluded environments (notably Android/iOS and cross-compiling).
- `windeployqt` tests intentionally skipped for static builds; expected but easy to misread as missing coverage.
- Reliance on `run_dbus_tests` external toggle may cause inconsistent CI behavior across environments.

### Study Notes
- This file is policy-only (test selection), not test logic.
- Bug tags (`QTBUG-88538`, `QTBUG-69427`) indicate historical platform/config issues that shaped gating.
- To understand actual test behavior, follow each included subdirectory’s `CMakeLists.txt` and test sources.

