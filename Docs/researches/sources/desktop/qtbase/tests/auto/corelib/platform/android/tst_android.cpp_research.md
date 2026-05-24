# Research: sources/desktop/qtbase/tests/auto/corelib/platform/android/tst_android.cpp

Source group: `group-015315-bd7eb0002414`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/qtbase/tests/auto/corelib/platform/android/CMakeLists.txt`

**Purpose**
- Defines and configures the `tst_android` auto test target for QtBase Android platform/corelib behavior.

**Important symbols/configuration**
- Standalone bootstrap guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets minimum CMake version, project, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_android ...)` with source `tst_android.cpp`.
  - Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- Android packaging hook:
  - On `ANDROID`, appends `QT_ANDROID_PACKAGE_SOURCE_DIR` to `.../testdata` so APK assets are included for runtime asset tests.
- Optional Widgets extension:
  - `qt_internal_extend_target(... CONDITION TARGET Qt::Widgets ...)` links `Qt::Widgets` only when available.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`, `qt_internal_extend_target`).
- Qt private modules (`CorePrivate`, `GuiPrivate`), indicating internal API coverage.
- Android build path for asset packaging.

**Integration role**
- Build-system entry point binding test code to Qt’s CI/build graph.
- Ensures same test source can run in Qt-internal builds and standalone test mode.

**Risks**
- Private module linkage may break with internal API changes.
- Missing/incorrect `testdata` packaging would invalidate `assets:/` tests.
- Behavior differs if `Qt::Widgets` unavailable (widget-specific tests not built).

**Study notes**
- Verify where `testdata` lives and what files it contains when tracing asset failures.
- Confirm whether test job enables widgets; it directly changes compiled test coverage.

---

## File: `sources/desktop/qtbase/tests/auto/corelib/platform/android/tst_android.cpp`

**Purpose**
- End-to-end Android platform regression/behavior test for Qt runtime interfaces:
  - APK assets virtual filesystem.
  - `QNativeInterface::QAndroidApplication` APIs (SDK/context/main-thread execution).
  - Widget/window safe-area, fullscreen geometry, and orientation handling (when widgets enabled).

**Important symbols/configuration**
- JNI type declarations via `Q_DECLARE_JNI_CLASS(...)` for Android framework classes (`WindowInsets`, `DisplayCutout`, `WindowMetrics`, etc.).
- Test class `tst_Android` slots:
  - Always-on: `assetsRead`, `assetsNotWritable`, `assetsIterating`, `testAndroidSdkVersion`, `testAndroidActivity`, `testRunOnAndroidMainThread`.
  - `#if QT_CONFIG(widgets)`: safe-area/state matrix, fullscreen dimension checks, orientation changes.
- Uses Qt test async helpers heavily:
  - `QTRY_COMPARE`, `QTRY_COMPARE_NE`, `QSignalSpy`, `qWaitForWindowExposed`.
- API-level branching with Android constants (`__ANDROID_API_R__`, `__ANDROID_API_V__`, `__ANDROID_API_P__`) for behavior differences.
- `QTEST_MAIN(tst_Android)` provides executable entry.

**Dependencies**
- Qt modules: Test, Gui, Core, (optional) Widgets, plus private QPA headers (`qplatformscreen.h`, `qplatformnativeinterface.h`) and `qglobal_p.h`.
- JNI bridge types and Android runtime methods (`getRootWindowInsets`, `getRealSize`, `setRequestedOrientation`, etc.).
- Asset files in APK (`assets:/test.txt`, `top_level_dir/...`) supplied by CMake package source dir.

**Integration role**
- Validates Qt-on-Android adaptation layer against real Android window/inset/orientation semantics.
- Guards regressions referenced in comments/bugs (e.g., QTBUG-107604, QTBUG-94459, QTBUG-124890).
- Exercises both non-UI platform APIs and widget/geometry behavior likely relied on by app frameworks.

**Risks**
- Device/OS variability: inset/cutout/edge-to-edge behavior differs by API level and OEM; tests mitigate with conditional logic but still timing-sensitive.
- Async/threading tests rely on deadlines/cancellation; could be flaky under slow CI.
- Orientation tests depend on callback ordering and event timing, requiring retries (`QTRY_*`).
- Uses private headers/interfaces; internal refactors can break compile/runtime expectations.
- Android 9 explicitly skipped for orientation callback bug, leaving known coverage gap there.

**Study notes**
- Asset iteration test intentionally excludes empty dirs since APK packaging omits them.
- Main-thread API test is broad: async, sync, nested calls, timeout cancellation, explicit future cancellation.
- Safe-area logic infers edge-to-edge using stable inset on Android 15 path; important for interpreting expected non-zero margins.
- Fullscreen/available geometry expectations differ pre/post Android 15 target-SDK behavior; test encodes that split.

