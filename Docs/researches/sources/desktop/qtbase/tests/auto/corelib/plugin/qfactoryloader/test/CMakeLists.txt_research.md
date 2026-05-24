# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/test/CMakeLists.txt

Source group: `group-015338-b1152c5640d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/test/CMakeLists.txt`

**Purpose**
- Defines the `tst_qfactoryloader` Qt auto-test target and wires in plugin test artifacts so plugin loading behavior can be validated across build modes/platforms.

**Important symbols / configuration**
- `qt_internal_add_test(tst_qfactoryloader ...)`
  - Creates the test binary.
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"` places output one level up (aligns with neighboring plugin/test layout).
  - `SOURCES` includes shared plugin interface headers and `../tst_qfactoryloader.cpp`.
  - Links `Qt::CorePrivate` plus `tst_qfactoryloader_staticplugin`.
- `qt_internal_extend_target(... CONDITION NOT QT_FEATURE_library ...)`
  - In non-library-feature builds, additionally links `tst_qfactoryloader_plugin1` and `tst_qfactoryloader_plugin2`.
- `add_dependencies(tst_qfactoryloader tst_qfactoryloader_plugin1 tst_qfactoryloader_plugin2)`
  - Enforces build order so plugin targets exist before test execution/packaging.
- `if(ANDROID) ... QT_ANDROID_EXTRA_PLUGINS`
  - Registers plugin *directory* (`.../bin`) for Android deployment, matching Qt’s Android plugin packaging expectations.

**Dependencies**
- Internal Qt CMake API: `qt_internal_add_test`, `qt_internal_extend_target`.
- Qt private module linkage: `Qt::CorePrivate`.
- Local plugin targets: `tst_qfactoryloader_staticplugin`, `tst_qfactoryloader_plugin1`, `tst_qfactoryloader_plugin2`.
- Platform conditional: Android deployment property support.

**Integration role**
- Sits in the `qfactoryloader` test stack as the test target orchestrator, ensuring both dynamic/static plugin variants are available and discoverable in CI/local runs.

**Risks / fragility**
- Path-sensitive output/deployment (`../`, `../bin`) can break if directory structure changes.
- Conditional linking on `QT_FEATURE_library` means behavior differs by configuration; missing feature assumptions may hide plugin coverage in some builds.
- Uses private Qt API linkage (`CorePrivate`), increasing churn risk when internals change.
- Android property expects directories; incorrect future edits to file paths would silently break plugin deployment.

**Study notes**
- Cross-check companion CMake files defining `tst_qfactoryloader_plugin1/2/staticplugin` to understand exact plugin type/loading mode coverage.
- Verify how `tst_qfactoryloader.cpp` locates plugins relative to `OUTPUT_DIRECTORY`; this file strongly implies runtime path coupling.
- For platform analysis, compare non-Android vs Android test packaging behavior to confirm parity in plugin discovery semantics.

