# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/tst_qfactoryloader.cpp

Source group: `group-015334-fb83d354da08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/CMakeLists.txt`

- **Purpose**
  - Defines the test build entrypoint for `tst_qfactoryloader` and wires its plugin fixture subprojects.

- **Important symbols/configuration**
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets:
      - `cmake_minimum_required(VERSION 3.16)`
      - `project(tst_qfactoryloader LANGUAGES CXX)`
      - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Fixture composition via:
    - `add_subdirectory(plugin1)`
    - `add_subdirectory(plugin2)`
    - `add_subdirectory(staticplugin)`
    - `add_subdirectory(test)`

- **Dependencies**
  - Depends on Qt test build internals package (`Qt6BuildInternals`, `STANDALONE_TEST`) when not already inside Qt’s own build.
  - Relies on sibling subdirectories providing actual plugin/test targets.

- **Integration role**
  - Acts as the top-level orchestrator for this test suite: plugin producers (`plugin1`, `plugin2`, `staticplugin`) plus consumer test target (`test`).

- **Risks**
  - Build behavior changes significantly based on `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`; mis-set flags can cause missing setup or duplicate setup.
  - Assumes subdirectory layout is stable.

- **Study notes**
  - To understand executable targets and linkage, inspect each subdirectory CMake file, especially `test` (where `tst_qfactoryloader.cpp` is likely compiled).


### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/tst_qfactoryloader.cpp`

- **Purpose**
  - Validates `QFactoryLoader` behavior for dynamic and static plugins: discovery, metadata parsing, key lookup, instantiation, extra search paths, and duplicate-path handling.

- **Important symbols/configuration**
  - Includes private APIs:
    - `<private/qfactoryloader_p.h>`, `<private/qlibrary_p.h>` (tests internals, not just public surface).
  - Test class:
    - `tst_QFactoryLoader` with slots:
      - `initTestCase`
      - `usingTwoFactoriesFromSameDir`
      - `extraSearchPath`
      - `multiplePaths`
      - `staticPlugin_data`
      - `staticPlugin`
  - Constants/macros:
    - `binFolderC = "bin"`
    - `Q_IMPORT_PLUGIN(Plugin1/Plugin2)` for no-library config
    - `Q_IMPORT_PLUGIN(StaticPlugin1/StaticPlugin2)` always for static test
    - `IsDebug` derived from `QT_NO_DEBUG`
  - Key assertions around `QtPluginMetaDataKeys`:
    - `QtVersion`, `IID`, `ClassName`, `MetaData`, `IsDebug`
  - Uses `QFactoryLoader::metaData()`, `metaDataKeys()`, `indexOf()`, `instance()`, `library()`, `setExtraSearchPath()`.

- **Dependencies**
  - Qt Test (`QTest`), Core (`QCoreApplication`, `QDir`, `QFileInfo`, `QTemporaryDir`, `QFile`, `QCbor*`, `QVersionNumber`).
  - Plugin interfaces from local fixtures:
    - `"plugin1/plugininterface1.h"`
    - `"plugin2/plugininterface2.h"`

- **Integration role**
  - Exercises end-to-end plugin loading against fixture plugins built by sibling directories.
  - Confirms compatibility across build modes (shared/static) and platforms (Android/non-Android, Unix non-macOS).

- **Risks**
  - Heavy platform/config gating (`QT_CONFIG(library)`, `Q_OS_ANDROID`, Unix/macOS checks) may leave coverage gaps in many CI variants.
  - Uses private Qt headers; internal API changes can break test without user-visible regression.
  - Metadata assertions are strict and fixture-coupled (`ClassName`, `Keys`, exact IID), so fixture edits can cause brittle failures.
  - `multiplePaths` depends on symlink creation; environment/filesystem constraints can make it flaky.

- **Study notes**
  - The test intentionally distinguishes:
    - plugin with JSON metadata file (`plugin1`) vs plugin without explicit metadata file (`plugin2`).
    - dynamic discovery path behavior vs static plugin registration behavior.
  - Follow-up reading should target fixture plugin implementations/metadata (`plugin1`, `plugin2`, `staticplugin`) to map expected metadata values to source declarations.

