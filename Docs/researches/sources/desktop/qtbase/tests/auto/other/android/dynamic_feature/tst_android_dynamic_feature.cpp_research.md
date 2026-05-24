# Research: sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/tst_android_dynamic_feature.cpp

Source group: `group-016418-2112848864ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/CMakeLists.txt`

**Purpose**  
Defines the Android dynamic-feature auto test target, wires in its feature module subdirectory, and configures Android packaging metadata needed for split install testing.

**Important symbols / configuration**
- `add_subdirectory(feature)`: pulls in the dynamic-feature target(s), including `tst_android_dynamic_feature_resources`.
- `qt_internal_add_test(tst_android_dynamic_feature ...)`: declares the main test executable with:
  - sources: `tst_android_dynamic_feature.cpp`, `storeloader/storeloader.{h,cpp}`
  - include dir: `storeloader`
  - link libs: `Qt6::Test`, `Qt6::Gui`, `Qt6::CorePrivate`
- `QT_ANDROID_PACKAGE_NAME`: set to `org.qtproject.example.android_dynamic_feature` for Android app identity.
- `_qt_android_gradle_java_source_dirs` append: adds Java sources from `storeloader/java` into Gradle build.
- `qt6_add_android_dynamic_features(tst_android_dynamic_feature FEATURE_TARGETS tst_android_dynamic_feature_resources)`: binds dynamic feature target(s) to the app for runtime install/loading.

**Dependencies**
- CMake >= 3.16.
- Qt internal test infra (`Qt6BuildInternals`, `STANDALONE_TEST`) when not building inside full Qt tree.
- Android packaging/Gradle pipeline and Qt’s dynamic feature support macros.

**Integration role**
- Acts as the orchestration point between the C++ test binary, Java loader helpers, and Android dynamic-feature packaging so runtime split install behavior can be validated.

**Risks / caveats**
- Uses private API dependency (`Qt6::CorePrivate`), so more fragile to internal Qt changes.
- Dynamic feature linkage depends on `feature` subdir providing expected feature target name.
- Android/Gradle property `_qt_android_gradle_java_source_dirs` is internal-style and potentially brittle.

**Study notes**
- Follow-up context likely lives in `feature/CMakeLists.txt` and `storeloader` Java/C++ bridge code to understand load path end-to-end.
- This file mostly establishes build-time plumbing; runtime assertions are in the test source.

---

## FILE: `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/tst_android_dynamic_feature.cpp`

**Purpose**  
Implements an Android-specific QtTest that verifies a dynamic feature can be installed/loaded at runtime and that its resource (`:/dynamic_resources/qtlogo.png`) becomes available afterward.

**Important symbols / behavior**
- `QtDynamicFeatureTest::loadResourcesFeature()` is the only test slot.
- Precondition check: `QVERIFY(!QFile::exists(":/dynamic_resources/qtlogo.png"));`
- Runtime trigger: `StoreLoader::loadModule("tst_android_dynamic_feature_resources"_L1)`
- Async observation:
  - `QSignalSpy finishedSpy(..., &StoreLoaderHandler::finished)`
  - `QSignalSpy errorSpy(..., &StoreLoaderHandler::errorOccured)`
  - waits up to 20s for completion.
- Error handling:
  - `APP_NOT_OWNED = -15` => `QSKIP` with Play Store ownership requirement.
  - any other split-install error => `QSKIP` for unavailable/failed SplitInstall API.
- Postcondition check: resource must exist after successful load.

**Dependencies**
- `storeloader.h` abstraction and `StoreLoaderHandler` signals.
- Qt Test framework (`QTest`, `QSignalSpy`), Qt Core (`QFile`, `QVariant`).
- Android SplitInstall/dynamic-feature runtime via storeloader implementation.

**Integration role**
- Serves as behavioral validation that build-time dynamic-feature packaging (from CMake) actually yields runtime-deliverable resources.

**Risks / caveats**
- Test outcome is environment-sensitive (Play Store install state, API availability), causing skips rather than deterministic pass/fail on many setups.
- Fixed 20s timeout may be flaky on slow/emulated devices.
- Assumes error payload layout (`args.at(0)` as int code) is stable.

**Study notes**
- `errorOccured` spelling suggests API contract from `StoreLoaderHandler`; verify exact signal definition in `storeloader`.
- Resource-path assertions make this a precise integration probe for resource registration after module load.

