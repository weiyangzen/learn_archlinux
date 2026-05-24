# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/CMakeLists.txt

Source group: `group-015333-3d8b643fa357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/CMakeLists.txt`

### Purpose
Controls which CoreLib plugin-related auto-test subdirectories are included in the Qt build, based on build mode and feature flags.

### Important Symbols / Configuration
- `QT_BUILD_SHARED_LIBS`
  - Gates tests that require shared-library/plugin runtime behavior.
  - Enables `qfactoryloader`.
  - Combined with `QT_FEATURE_library` to enable `qplugin`.
- `QT_FEATURE_library`
  - Indicates library-loading support is available.
  - Enables `qpluginloader` and (with private tests) `qlibrary`.
- `QT_FEATURE_private_tests`
  - Enables private/internal test coverage for `qlibrary`.
- Unconditional:
  - `add_subdirectory(quuid)` always included.

### Dependencies
- Build system: CMake.
- Relies on Qt feature-detection variables being defined upstream.
- Test targets depend on subdirectories:
  - `qfactoryloader`, `quuid`, `qpluginloader`, `qlibrary`, `qplugin`.

### Integration Role
Acts as a feature-gated dispatcher in the Qt test tree:
- Prevents building tests that are invalid for static builds or disabled features.
- Keeps CI/test matrix aligned with actual platform/build capabilities.

### Risks
- Mis-set feature flags can silently skip expected tests.
- Coverage differences between static/shared builds may hide plugin regressions.
- Nested gating (`QT_FEATURE_private_tests` under `QT_FEATURE_library`) means private test visibility is tightly coupled to library support.

### Study Notes
- To understand actual test coverage, inspect each subdirectory’s `CMakeLists.txt` and compare across build configs.
- Verify where `QT_BUILD_SHARED_LIBS`, `QT_FEATURE_library`, and `QT_FEATURE_private_tests` are initialized (top-level Qt config generation).

