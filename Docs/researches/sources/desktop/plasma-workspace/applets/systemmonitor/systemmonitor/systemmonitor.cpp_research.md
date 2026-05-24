# Research: sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/systemmonitor.cpp

Source group: `group-012473-b61789b3e4cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/CMakeLists.txt`
- **Purpose:** Builds and installs the Plasma System Monitor applet plugin and its QML package.
- **Important symbols/configuration:**  
  - `kcoreaddons_add_plugin(org.kde.plasma.systemmonitor ...)` defines the plugin target and install namespace `plasma/applets`.  
  - `plasma_install_package(package org.kde.plasma.systemmonitor)` installs the packaged applet assets.
- **Dependencies:** Qt GUI/QML/Quick/DBus; Plasma (`Plasma`, `PlasmaQuick`); KF6 (`I18n`, `ConfigCore`, `ConfigGui`, `KIOGui`, `JobWidgets`); KSysGuard (`Sensors`, `SensorFaces`).
- **Integration role:** Connects the applet implementation (`systemmonitor.cpp/.h`) to Plasma’s plugin/runtime discovery and links it to sensor-face infrastructure.
- **Risks:** Tight coupling to many KDE/Plasma libs; ABI or target-name changes in KSysGuard/KF6 can break build or runtime loading.
- **Study notes:** Confirm where `package/` content lives and ensure plugin ID matches metadata used by `plasma_install_package`.

### `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/Messages.sh`
- **Purpose:** Extracts translatable strings into `plasma_applet_org.kde.plasma.systemmonitor.pot`.
- **Important symbols/configuration:** Uses `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; outputs to `$podir/...pot`.
- **Dependencies:** KDE i18n extraction tooling/environment variables (`XGETTEXT`, `podir`).
- **Integration role:** Part of localization pipeline for applet UI/source strings.
- **Risks:** Shell backtick + `find` expression is simple and may miss uncommon source extensions; relies on env setup.
- **Study notes:** Verify extraction includes all user-facing strings and modernize command style if repo standards require.

### `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/systemmonitor.cpp`
- **Purpose:** Implements `SystemMonitor` Plasma applet lifecycle, sensor face controller setup/config reload, and launching full System Monitor app.
- **Important symbols/configuration:**  
  - `SystemMonitor::init()` creates `KSysGuard::SensorFaceController` with config + QML engines.  
  - Reads `CurrentPreset` defaulting to `pluginMetaData().pluginId()`, then rewrites it to `"org.kde.plasma.systemmonitor"`, and loads preset.  
  - `configChanged()` reloads controller config.  
  - `openSystemMonitor()` launches desktop service `org.kde.plasma-systemmonitor` via `KIO::ApplicationLauncherJob`.  
  - `workaroundController(QQuickItem*)` returns a fresh controller (bug workaround).
- **Dependencies:** Plasma applet API, QML engine APIs, KConfig, KIO launcher, KService, KNotification UI delegate, KSysGuard `SensorFaceController`.
- **Integration role:** Main bridge between Plasma applet shell and KSysGuard sensor-face rendering/presets/configuration.
- **Risks:**  
  - Explicit “FIXME HACK” engine acquisition indicates fragile lifecycle coupling.  
  - Manual controller allocation patterns may risk leaks or ownership confusion if caller ownership assumptions differ.  
  - Preset migration logic overwrites config key; edge cases during upgrade/multi-preset scenarios should be validated.
- **Study notes:** Trace ownership of both `QQmlEngine` instances and `SensorFaceController`; inspect bug 424458 context to see when `workaroundController` is required.

### `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/systemmonitor.h`
- **Purpose:** Declares `SystemMonitor` applet class and QML-facing API.
- **Important symbols/configuration:**  
  - Inherits `Plasma::Applet`; `Q_OBJECT`.  
  - `Q_PROPERTY(KSysGuard::SensorFaceController *faceController READ faceController CONSTANT)` exposes controller to QML.  
  - `Q_INVOKABLE` methods: `openSystemMonitor()`, `workaroundController(QQuickItem*)`.  
  - Slot override: `configChanged()`.  
  - Member: raw pointer `m_sensorFaceController`.
- **Dependencies:** Plasma applet headers, Qt object/QML interop, KSysGuard `SensorFaceController`.
- **Integration role:** Defines contract consumed by applet QML/UI layer and Plasma runtime.
- **Risks:** Raw pointer member without smart-pointer wrapper requires careful ownership/lifetime management; workaround API may encourage duplicate controller creation paths.
- **Study notes:** Check corresponding QML usage of `faceController` vs `workaroundController` to understand normal vs workaround flow and potential cleanup responsibilities.

