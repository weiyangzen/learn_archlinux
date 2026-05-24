# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/notificationclient.cpp

Source group: `group-013456-b8f98e3ab4b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/CMakeLists.txt`
- **Purpose**: CMake build/install/deploy definition for the Android-only Qt Widgets example.
- **Important symbols/config**:
  - `if(NOT ANDROID) message(FATAL_ERROR ...)`: hard gate to Android platform.
  - `find_package(Qt6 REQUIRED COMPONENTS Widgets CorePrivate)`: requires public Widgets + private Core API.
  - `qt_add_executable(... MANUAL_FINALIZATION ...)`: includes C++ sources plus Android Java/manifest files.
  - `QT_ANDROID_PACKAGE_SOURCE_DIR`: points packaging to local `android/` tree.
  - `qt_add_resources(...)`: embeds `images/happy.png` and `images/sad.png` into Qt resource system.
  - `qt_generate_deploy_app_script(...)`: generates install-time deploy script.
- **Dependencies**: Qt 6, `Qt6::Widgets`, `Qt6::CorePrivate`, Android packaging metadata.
- **Integration role**: Bridges Qt app code with Android-specific assets and Java glue, then defines deployment behavior.
- **Risks**:
  - Use of `CorePrivate` ties example to private Qt API stability.
  - Android-only guard means non-Android CI/builds must skip this target.
  - Packaging depends on correct `android/` directory layout.
- **Study notes**: Good reference for modern Qt6 Android CMake flow including Java source inclusion and deploy script generation.

### `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/androidnotifier.pro`
- **Purpose**: qmake project equivalent of the same example.
- **Important symbols/config**:
  - `QT += core gui widgets` and `QT += core-private`.
  - `ANDROID_PACKAGE_SOURCE_DIR = $$PWD/android`.
  - `OTHER_FILES` lists Java class and Android manifest.
  - `RESOURCES += main.qrc`.
- **Dependencies**: qmake toolchain, Qt modules including private `core-private`.
- **Integration role**: Legacy/parallel build-system support for the example alongside CMake.
- **Risks**:
  - Dual build definitions (`.pro` + CMake) can drift if maintained unevenly.
  - Same private-API coupling risk as CMake version.
- **Study notes**: Useful for comparing Qt6 CMake migration patterns against historical qmake setup.

### `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/main.cpp`
- **Purpose**: Minimal UI app that lets user send “happy/sad” mood notifications.
- **Important symbols/config**:
  - Creates `QApplication`, root `QWidget`, two `QPushButton`s with icons from `:/images/...`.
  - Connects `clicked` signals to lambdas calling `NotificationClient().setNotification(...)`.
- **Dependencies**: Qt Widgets classes, resource paths from `main.qrc`, `NotificationClient`.
- **Integration role**: Front-end trigger layer; converts button clicks into notification requests.
- **Risks**:
  - `NotificationClient` is created as a temporary in each lambda; works for immediate call, but no persistent state.
  - Second `connect` uses `&happyButton` as context object for `sadButton` callback; functional but surprising coupling.
  - `setIconSize(QSize(button.width(), 120))` before layout/show may yield width `0` initially.
- **Study notes**: Demonstrates concise signal-lambda usage, but also highlights lifetime/context subtleties in Qt connections.

### `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/main.qrc`
- **Purpose**: Qt resource collection for smiley icons.
- **Important symbols/config**:
  - `<qresource prefix="/">` with `images/happy.png`, `images/sad.png`.
- **Dependencies**: Image files at listed relative paths.
- **Integration role**: Enables runtime icon loading via `:/images/...` URIs in UI code.
- **Risks**:
  - Missing/renamed files break icon lookup silently at runtime (empty icons).
- **Study notes**: Basic canonical Qt resource packaging example.

### `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/notificationclient.cpp`
- **Purpose**: Android notification bridge implementation from Qt/C++ to Java.
- **Important symbols/config**:
  - Constructor checks `sdkVersion() >= __ANDROID_API_T__` (Android 13) then requests `android.permission.POST_NOTIFICATIONS`.
  - Uses `QtAndroidPrivate::requestPermission(...)` and warns if unauthorized.
  - `setNotification(...)` updates `m_notification` and emits `notificationChanged`.
  - Slot `updateAndroidNotification()` calls Java static method:
    - Class: `org/qtproject/example/androidnotifier/NotificationClient`
    - Method: `notify`
    - Signature: `(Landroid/content/Context;Ljava/lang/String;)V`
- **Dependencies**: `QJniObject`, `QNativeInterface::QAndroidApplication`, private header `qandroidextras_p.h`, Java side implementation.
- **Integration role**: Core cross-language adapter handling permission flow and JNI invocation.
- **Risks**:
  - Private Qt Android API may change across Qt versions.
  - JNI class/method/signature mismatch causes runtime failure.
  - Permission denial only logs warning; app behavior after denial depends on Java side handling.
- **Study notes**: Clear example of Qt6 JNI static call pattern plus Android 13+ runtime permission requirement.

### `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/notificationclient.h`
- **Purpose**: QObject-based interface for notification state and Android update trigger.
- **Important symbols/config**:
  - `NotificationClient : public QObject` with `Q_OBJECT`.
  - API: `setNotification`, `notification`.
  - Signal: `notificationChanged`.
  - Private slot: `updateAndroidNotification`.
  - Member: `QString m_notification`.
- **Dependencies**: Qt meta-object system, signal/slot mechanism.
- **Integration role**: Encapsulates notification text state and decouples UI callers from JNI details.
- **Risks**:
  - Constructor default uses `QObject *parent = 0` (legacy null style, harmless but dated).
  - Designed around single string state; not a queue/multi-notification abstraction.
- **Study notes**: Good minimal pattern for state-change signal driving side-effect slot within same object.

