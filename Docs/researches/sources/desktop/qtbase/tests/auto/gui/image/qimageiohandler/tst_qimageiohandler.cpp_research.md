# Research: sources/desktop/qtbase/tests/auto/gui/image/qimageiohandler/tst_qimageiohandler.cpp

Source group: `group-016148-74aeb01d89b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimageiohandler/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qimageiohandler`.
- **Important config**: Single ignore entry `tst_qimageiohandler`.
- **Dependencies**: Tied to local build artifacts naming from CMake/Qt test target.
- **Integration role**: Keeps repo clean during local/CI builds of this auto test.
- **Risks**: If binary name changes, ignore rule may become stale and artifacts may appear in git status.
- **Study notes**: Verify whether platform/toolchain adds suffixes (for example `.exe`) and whether higher-level ignore rules already cover these outputs.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimageiohandler/CMakeLists.txt`
- **Purpose**: Defines the `tst_qimageiohandler` test build, data packaging, and plugin sub-build.
- **Important symbols/configuration**:
  - Standalone-test bootstrap block using `Qt6BuildInternals` when not inside full Qt build.
  - `file(GLOB_RECURSE ... images/*)` collects runtime test assets.
  - `add_subdirectory(plugin)` builds custom image plugin used by tests.
  - `qt_internal_add_test(tst_qimageiohandler ...)` links `Qt::Gui` and `TestImagePlugin`, and registers `TESTDATA`.
  - Explicit `add_dependencies(tst_qimageiohandler TestImagePlugin)`.
- **Dependencies**: Qt test infrastructure, Qt Gui module, plugin target `TestImagePlugin`, image fixtures under `images/`.
- **Integration role**: Ensures plugin + test binary + image fixtures are built/staged together so format-detection behavior can be validated end-to-end.
- **Risks**:
  - `GLOB_RECURSE` can hide missing explicit file tracking in CMake.
  - Coupling to plugin target name (`TestImagePlugin`) can break if subdir target changes.
- **Study notes**: Review `plugin/` CMake for plugin type/loading behavior; test expectations depend on runtime plugin precedence.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimageiohandler/pluginlog.h`
- **Purpose**: Provides a lightweight cross-component log channel between test code and plugin code via `QCoreApplication` property.
- **Important symbols/configuration**:
  - `PluginLog` static API: `get/set/clear/append/size/item`.
  - Property key constant: `"_q_testimageplugin"` (`testProp`).
- **Dependencies**: Requires `qApp` to exist; uses QVariant property conversion to `QStringList`.
- **Integration role**: Lets tests assert which plugin decision paths executed (`formatname-matched`, `contents-matched`, etc.) without direct plugin internals access.
- **Risks**:
  - Global mutable state can leak across tests if `clear()` is missed.
  - Property-key collisions are unlikely but possible in shared test process.
- **Study notes**: Confirm plugin implementation writes expected log tokens consistently and only on relevant code paths.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimageiohandler/tst_qimageiohandler.cpp`
- **Purpose**: Functional test suite for `QImageIOHandler`/`QImageReader` plugin selection, suffix/content detection, and forced-format failure paths.
- **Important symbols/configuration**:
  - `tst_QImageIOHandler` test object with data-driven slots:
    - `pluginRead`, `pluginNoAutoDetection`, `pluginDecideFromContent`, `pluginDetectedFormat`, `pluginWrongFormat`.
  - `initMain()` calls `QHashSeed::setDeterministicGlobalSeed()` for determinism.
  - `Q_IMPORT_PLUGIN(TestImagePlugin)` forces plugin availability in static contexts.
  - Constructor captures `supportedImageFormats()` and `QLibraryInfo::isSharedBuild()` into `m_testPluginFoundLast` to branch expectations.
  - `MyImageIOHandler` used for basic getter/setter sanity check of `setDevice/device`.
- **Dependencies**: Qt Test, Qt Gui image stack (`QImageReader`, `QImageIOHandler`, `QImage`), `pluginlog.h`, test image files from `images/`, custom plugin behavior.
- **Integration role**: Validates interaction between built-in handlers and custom plugin across detection modes:
  - Default behavior with suffix/content fallback.
  - `setAutoDetectImageFormat(false)` behavior.
  - `setDecideFormatFromContent(true)` behavior.
  - `QImageReader::imageFormat(...)` detection reporting.
  - Forced wrong format should fail cleanly.
- **Risks**:
  - Environment-sensitive expectations (`jpeg`, `gif` availability, shared vs static build plugin ordering) can cause matrix-specific outcomes.
  - Relies on specific pixel colors in fixtures; fixture corruption/format conversion would break assertions.
  - Plugin log assertions are order-sensitive.
- **Study notes**:
  - Read `plugin/` source to map each expected token to exact `canRead`/format checks.
  - Confirm what each image file actually contains versus suffix to understand mismatch test rows (`wrong-suffix`, `unknown-suffix`, etc.).


