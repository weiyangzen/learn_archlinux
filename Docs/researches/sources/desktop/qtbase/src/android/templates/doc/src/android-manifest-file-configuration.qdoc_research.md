# Research: sources/desktop/qtbase/src/android/templates/doc/src/android-manifest-file-configuration.qdoc

Source group: `group-014121-ea0fdae42256`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/android/templates/doc/src/android-manifest-file-configuration.qdoc`

- **Purpose:** QDoc page documenting how Qt for Android (`\Q4A`) populates and expects `AndroidManifest.xml`, including default values, Qt-specific `<meta-data>`, permission/feature insertion, and version-specific migration guidance.
- **Important symbols/configuration:**
  - Placeholder insertion markers consumed by deploy tooling: `%%INSERT_VERSION_CODE%%`, `%%INSERT_PERMISSIONS`, `%%INSERT_FEATURES`.
  - Build-system variables mapped into manifest: `ANDROID_VERSION_CODE/NAME` (qmake), `QT_ANDROID_VERSION_CODE/NAME` (CMake), `ANDROID_APPLICATION_ARGUMENTS`, `QT_ANDROID_APPLICATION_ARGUMENTS`, `QT_ANDROID_APP_NAME`, `QT_ANDROID_APP_ICON`.
  - Required Qt meta-data: `android.app.lib_name` (mandatory).
  - Notable Qt meta-data toggles: `android.app.background_running`, splash drawable keys, `android.app.trace_location`, `android.app.system_libs_prefix`, `android.app.extract_android_style`.
  - Permission override mechanism since **Qt 6.8.1**: `qt_add_android_permission` or manual manifest entries (manual takes highest precedence).
  - Historical cleanup note: pre-6.2 Ministro-era metadata should be removed.
- **Dependencies:** References Android manifest schema concepts (`<manifest>`, `<application>`, `<activity>`, `<intent-filter>`, `<meta-data>`), Qt Android deployment pipeline (`androiddeployqt`), CMake/qmake configuration inputs, and runtime APIs like `QGuiApplication::applicationStateChanged()` and `QAndroidApplication::hideSplashScreen()`.
- **Integration role:** Serves as canonical documentation for template manifest behavior in `qtbase/src/android/templates`, aligning project config, deployment-time manifest mutation, and runtime expectations for Qt Android apps and services.
- **Risks called out by doc:**
  - Removing insertion comment lines for permissions/features prevents Qt from injecting module-required capabilities.
  - Setting `android.app.background_running=true` can crash apps that draw after suspend state transitions.
  - `android.app.lib_name` removal breaks native library loading.
  - `android.app.trace_location` requires storage permission.
  - `manifest package` field is documented as deprecated (moved to `build.gradle`) and slated for removal.
  - `extract_android_style=full` is obsolete due to restricted non-SDK APIs from Android 9 / API 28.
- **Study notes:**
  - This file is documentation, not executable logic; implementation behavior lives in deployment/build tools and Android templates it describes.
  - Good companion sources for deeper tracing: `androiddeployqt` implementation, Android manifest template files, and docs for `qt_add_android_permission` and Qt Android services.

