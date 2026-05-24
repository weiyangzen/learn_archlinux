# Research: sources/desktop/qtbase/tests/auto/corelib/platform/androidactivityalias/tst_androidactivityalias.cpp

Source group: `group-015323-4c1d4c546816`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/androidactivityalias/CMakeLists.txt`

**Purpose**
Defines the `tst_androidactivityalias` auto test target and makes it runnable both inside Qt’s build and as a standalone test project.

**Important symbols / configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` block bootstraps standalone mode:
  - `cmake_minimum_required(VERSION 3.16)`
  - `project(tst_androidactivityalias LANGUAGES CXX)`
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`
- `qt_internal_add_test(tst_androidactivityalias ...)` registers the test with source `tst_androidactivityalias.cpp`.
- Linked libs:
  - `Qt::CorePrivate`
  - `Qt::Core`
  - `Qt::Gui`
- Android-only packaging hook:
  - `QT_ANDROID_PACKAGE_SOURCE_DIR` set to `.../android` for this target.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- Qt build internals package for standalone test mode.
- Android packaging directory expected at `tests/.../androidactivityalias/android`.

**Integration role**
Connects the C++ test to Qt’s test infrastructure and ensures Android-specific package resources (likely manifest/activity-alias definitions) are used when building on Android.

**Risks**
- Uses private/internal build APIs and private module linkage (`CorePrivate`), so it is not stable for external reuse.
- Test behavior on Android depends on correctness of external package source dir contents not shown here.

**Study notes**
- Inspect the sibling `android/` directory to confirm which `activity-alias` entries and metadata are being validated by the runtime test.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/androidactivityalias/tst_androidactivityalias.cpp`

**Purpose**
Implements a data-driven Android integration test that launches activity aliases via JNI/Intent and verifies callback result payload and component resolution.

**Important symbols / configuration**
- Test class: `tst_AndroidActivityAlias` with slots:
  - `launchAliasActivity_data()`
  - `launchAliasActivity()`
- Data table columns:
  - `aliasClass` (`QString`)
  - `requestCode` (`int`)
- Rows:
  - `Alias` / `12345`
  - `AliasWithMetaData` / `12346`
  - `AliasWithInvalidMetaData` / `12347`
- JNI type declaration:
  - `Q_DECLARE_JNI_CLASS(ComponentName, "android/content/ComponentName")`
- Runtime constants:
  - extra key `"finish_immediately"`
  - return extra key `"alias_component"`
  - `RESULT_OK = -1` (Android Activity OK)
- Control flow:
  - Builds package name from `QAndroidApplication::context().getPackageName()`.
  - Builds explicit component `<package>.<aliasClass>`.
  - Launches via `QtAndroidPrivate::startActivity(...)`.
  - Waits in `QEventLoop` with 5s timeout, then asserts:
    - callback fired
    - result code is OK
    - returned alias component equals expected full class.

**Dependencies**
- Qt test/runtime: `QTest`, `QEventLoop`, `QTimer`.
- Android/JNI bridge: `QJniObject`, `QtJniTypes`, `QNativeInterface::QAndroidApplication`, `Intent`, `ComponentName`.
- Private API: `QtCore/private/qandroidextras_p.h`, `QtAndroidPrivate::startActivity`.

**Integration role**
Validates Qt Android activity-alias launch plumbing end-to-end, including intent component targeting and result intent data propagation back to Qt callback code.

**Risks**
- Platform-specific; only meaningful on Android.
- Flakiness potential from fixed 5000 ms timeout on slower/emulated devices.
- Uses private Android Qt APIs (`qandroidextras_p.h` / `QtAndroidPrivate`), which may change.
- All rows currently assert identical success shape; differences in metadata handling are only indirectly covered unless alias activity implementation emits distinct behavior.

**Study notes**
- Full semantics depend on Android-side alias activities and result extras in packaging resources not included here.
- Good follow-up is to map each alias class in Android manifest/resources to expected behavior for metadata/invalid-metadata cases.

