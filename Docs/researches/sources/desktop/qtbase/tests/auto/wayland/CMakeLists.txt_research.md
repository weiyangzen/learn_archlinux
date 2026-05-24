# Research: sources/desktop/qtbase/tests/auto/wayland/CMakeLists.txt

Source group: `group-016674-6fa355cd4913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/wayland/CMakeLists.txt`

### Purpose
Top-level CMake driver for QtBase Wayland auto-tests. It assembles which Wayland test subdirectories are built, with platform/feature gating.

### Important symbols and configuration
- `add_subdirectory(shared)`: always included shared test utilities/common code.
- `if (NOT WEBOS) ... endif()`: excludes a large set of tests on webOS due to known QtWayland behavior differences and crash risk (notably multi-window creation in one client).
- Always-included test group outside the webOS gate: `add_subdirectory(multithreaded)`.
- `if(QT_FEATURE_im) add_subdirectory(inputcontext) endif()`: feature-gated input method test inclusion.

### Dependencies
- Build-system dependency on CMake and per-subdir `CMakeLists.txt`.
- Configuration variables/macros expected from Qt build setup:
  - `WEBOS`
  - `QT_FEATURE_im`
- Functional dependency on Qt Wayland test modules under listed subdirectories (`client`, `xdgshell`, etc.).

### Integration role
Acts as the aggregation/selection layer for the Wayland auto-test suite in QtBase:
- Centralizes platform-specific exclusions.
- Ensures feature-conditional tests are only built when supported.
- Defines test surface area by including/excluding submodules at configure time.

### Risks
- `WEBOS` guard is broad: may hide regressions by skipping many tests on that platform.
- Commented rationale references segmentation fault behavior; if platform support changes, this file can become stale and continue over-skipping.
- Missing or mis-set `QT_FEATURE_im` can silently omit `inputcontext` coverage.
- New test directories require manual registration here; omission means tests never run.

### Study notes
- Cross-check this aggregator against actual directory contents to detect unregistered tests.
- Trace where `WEBOS` and `QT_FEATURE_im` are defined in the Qt build configuration to understand when gating triggers.
- Review `shared` and `multithreaded` subtrees first; they are guaranteed participants across broader configurations.

