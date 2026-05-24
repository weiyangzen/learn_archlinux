# Research: sources/desktop/qtbase/tests/auto/other/android/deployment_settings/tst_android_deployment_settings.cpp

Source group: `group-016417-996f90285bbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/android/deployment_settings/CMakeLists.txt`

- **Purpose**: Builds a Qt auto-test that validates Android deployment settings generation for both policy modes (`QTP0002 NEW` and `OLD`), then embeds generated JSON files as test resources.
- **Important symbols/configuration**:
  - `tst_generate_android_deployment_setting(target)`: forces non-Qt-internal context (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`, `QT_INTERNAL_IS_STANDALONE_TEST` all `FALSE`) before calling `qt6_android_generate_deployment_settings`.
  - `tst_add_android_permissions(target)`: adds one permission with attributes (`minSdkVersion`, `maxSdkVersion`) and one without.
  - Two executables: `tst_android_deployment_settings_new` and `..._old`, split by `qt6_policy(SET QTP0002 NEW/OLD)`.
  - Target properties stress-test path normalization, generator-expression expansion, SDK fields, app/package naming, dependency lists, extra libs/plugins, package source dir, and legacy packaging.
  - `QT_ANDROID_DEPLOYMENT_SETTINGS_FILE` is intentionally set to custom values to verify overwrite behavior by generator.
- **Dependencies**:
  - Qt CMake APIs: `qt6_add_executable`, `qt6_android_generate_deployment_settings`, `qt6_add_android_permission`, `qt_internal_add_test`, `qt6_add_resources`.
  - Standalone test bootstrap via `Qt6BuildInternals` when outside full Qt build.
- **Integration role**:
  - Produces two deployment JSON artifacts (`new_settings`, `old_settings`), aliases them as `:/new_settings.json` and `:/old_settings.json`, and feeds them into `tst_android_deployment_settings.cpp`.
- **Risks/fragility**:
  - Behavior depends on policy semantics and generator-expression/property expansion details.
  - Path separator normalization and order of list serialization are implicit assumptions validated downstream.
  - Default-added Android permissions from Qt are assumed to exist and in expected sequence.
- **Study notes**:
  - This is a compatibility regression harness: same logical inputs, two policy regimes, then runtime JSON assertions.

## `sources/desktop/qtbase/tests/auto/other/android/deployment_settings/noop.cpp`

- **Purpose**: Minimal executable entry point (`main` returns `0`) used only as a build target anchor for Android deployment-settings generation.
- **Important symbols/configuration**:
  - `int main(int, char *[]) { return 0; }`
- **Dependencies**:
  - None beyond standard C++ runtime.
- **Integration role**:
  - Lets CMake create Android-target executables (`..._new`, `..._old`) so Qt’s deployment-settings generator has concrete targets to inspect.
- **Risks/fragility**:
  - Low; functionally inert by design.
- **Study notes**:
  - Common test pattern: dummy binary to exercise deployment metadata tooling without app logic noise.

## `sources/desktop/qtbase/tests/auto/other/android/deployment_settings/tst_android_deployment_settings.cpp`

- **Purpose**: Runtime QtTest suite that loads generated deployment JSON resources and validates key-value content plus Qt path mappings.
- **Important symbols/configuration**:
  - `initTestCase_data()`: parameterizes runs over `:/old_settings.json` and `:/new_settings.json`.
  - `init()`: loads selected JSON into `jsonDoc`.
  - `DeploymentSettings_data()/DeploymentSettings()`: table-driven assertions for scalar keys, boolean handling, and JSON-array equality via parsed `QJsonDocument` (avoids whitespace/order-formatting issues in string form).
  - `QtPaths_data()/QtPaths()`: validates ABI-scoped Qt path entries (`DEFAULT_ABI`) against `QLibraryInfo`-derived relative paths.
  - `makePath(...)`: strips `PrefixPath` to compare relative deployment entries; maps empty to `"."`.
- **Dependencies**:
  - QtCore/QtTest: `QJson*`, `QFile`, `QDir`, `QLibraryInfo`, `QTest`.
  - Compile-time define `DEFAULT_ABI` injected from CMake (`CMAKE_ANDROID_ARCH_ABI`).
- **Integration role**:
  - Final verification layer for the CMake-generated artifacts; confirms policy-mode outputs satisfy expected normalized deployment schema.
- **Risks/fragility**:
  - Permission array equality currently assumes stable element order; generator/order changes can fail test despite semantically equivalent permissions.
  - Hardcoded expected keys/values make test sensitive to schema renames or default behavior changes in Qt Android tooling.
  - `qFatal` on unexpected JSON type causes hard fail (good for strictness, but less diagnostic granularity).
- **Study notes**:
  - Test intentionally checks both legacy and new property handling converge to normalized JSON output, including slash normalization and auto-injected permissions.

