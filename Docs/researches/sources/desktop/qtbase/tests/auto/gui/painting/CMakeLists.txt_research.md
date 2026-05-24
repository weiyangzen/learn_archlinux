# Research: sources/desktop/qtbase/tests/auto/gui/painting/CMakeLists.txt

Source group: `group-016229-f1a9b771d959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/CMakeLists.txt`

### Purpose
Top-level CMake driver for Qt GUI painting auto-tests. It composes the painting test suite by including per-topic test subdirectories (paths, colors, brushes, painter, transforms, polygons, etc.).

### Important symbols / configuration
- `add_subdirectory(...)`: Registers each test target subtree.
- `if (QT_FEATURE_pdf)`: Enables `qpdfwriter` tests only when PDF support is built.
- `if(NOT ANDROID)`: Excludes `qcolorspace` and `qcolortransform` tests on Android (`QTBUG-87669` workaround).
- `if(QT_FEATURE_private_tests)`: Adds `qpathclipper` only for private-test builds.

### Dependencies
- CMake project structure with matching child directories for each listed test area.
- Qt feature flags exposed to CMake:
  - `QT_FEATURE_pdf`
  - `QT_FEATURE_private_tests`
- Platform condition: `ANDROID` variable.

### Integration role
Acts as the aggregation layer between Qt’s test harness and individual painting test modules. Build/test coverage breadth is controlled here via feature/platform gating.

### Risks
- Coverage gaps by configuration:
  - No `qpdfwriter` validation when PDF feature is off.
  - No colorspace/colortransform coverage on Android.
  - No `qpathclipper` in non-private test builds.
- If any referenced subdirectory is missing or misconfigured, configure-time failure occurs.
- Platform/feature-conditional logic can hide regressions that only appear in excluded environments.

### Study notes
- For research tracing, this file is the entry point to enumerate painting test scope quickly.
- `QTBUG-87669` comment signals historical instability; inspect linked test dirs/issues for context if Android color pipeline behavior matters.
- To understand actual runtime test matrix, evaluate this file under multiple feature/platform build configs.

