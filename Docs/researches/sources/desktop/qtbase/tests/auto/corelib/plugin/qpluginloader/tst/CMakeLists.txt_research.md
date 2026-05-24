# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qpluginloader/tst/CMakeLists.txt

Source group: `group-015356-df519c43d3a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qpluginloader/tst/CMakeLists.txt`

### Purpose
Defines the `tst_qpluginloader` autotest target and wires required plugin binaries/test data so plugin-loading behavior can be validated across platforms.

### Important symbols / configuration
- `test_data` list: appends `../elftest` and `../machtest` as test assets.
- `qt_internal_add_test(tst_qpluginloader ...)`:
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"` places test output near sibling build artifacts.
  - `SOURCES`: `../fakeplugin.cpp`, `../theplugin/plugininterface.h`, `../tst_qpluginloader.cpp`.
  - `LIBRARIES`: links `Qt::CorePrivate` and `staticplugin`.
  - `TESTDATA ${test_data}` registers data files for test runtime.
- `add_dependencies(...)` ensures plugin/test helper targets are built before running the test.
- Platform guards:
  - UNIX non-Apple: depends on `theoldplugin`.
  - Non-Android, non-Apple, non-Cygwin, non-OHOS: depends on `almostplugin`.
- Android block:
  - `add_compile_definitions(ANDROID_ARCH="${CMAKE_ANDROID_ARCH_ABI}")`.
  - Builds `QT_ANDROID_EXTRA_LIBS` list of ABI-suffixed `.so` plugin paths for packaging/runtime loading.

### Dependencies
- Direct link-time deps: `Qt::CorePrivate`, `staticplugin`.
- Build-order deps: `tst_qpluginloaderlib`, `staticplugin`, `theplugin`, optionally `theoldplugin`, `almostplugin`.
- Android runtime packaging depends on generated shared objects under `../bin/lib<plugin>_<abi>.so`.

### Integration role
This file is the glue between plugin fixture targets and the `qpluginloader` test executable. It ensures plugin variants and data are available in the right build/runtime locations, especially for platform-specific plugin loading semantics and Android deployment constraints.

### Risks / fragility
- Hardcoded Android library path pattern (`../bin/lib..._<abi>.so`) can break if output layout or naming changes.
- Conditional dependency matrix may cause silent coverage gaps on excluded platforms.
- Use of `Qt::CorePrivate` ties test to private Qt internals, increasing churn risk when internals change.
- Relative `TESTDATA` paths rely on directory structure stability.

### Study notes
- Trace where targets `theplugin`, `theoldplugin`, `almostplugin`, `tst_qpluginloaderlib`, `staticplugin` are defined to understand scenario coverage.
- Verify how `OUTPUT_DIRECTORY` aligns with test runner expectations for plugin discovery.
- For Android, confirm `QT_ANDROID_EXTRA_LIBS` is consumed by deployment tooling in this Qt version.

