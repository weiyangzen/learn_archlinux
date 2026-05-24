# Research: sources/desktop/qtbase/src/plugins/networkinformation/android/qandroidnetworkinformationbackend.cpp

Source group: `group-014536-f23c22dc794e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/networkinformation/android/CMakeLists.txt`

- **Purpose**
  - Builds and installs the Android-specific Qt Network Information backend artifacts: a Java JAR plus a native Qt plugin.

- **Important symbols / configuration**
  - `java_sources`: includes `QtAndroidNetworkInformation.java`.
  - `qt_internal_add_jar(Qt${QtBase_VERSION_MAJOR}AndroidNetworkInformationBackend, ...)`:
    - Produces versioned JAR in `${QT_BUILD_DIR}/jar`.
    - Uses Gradle project under `jar/`.
  - `install_jar(... COMPONENT Devel)`: installs JAR to `${INSTALL_DATADIR}/jar`.
  - `qt_internal_add_plugin(QAndroidNetworkInformationPlugin, ...)`:
    - Output plugin name: `qandroidnetworkinformation`.
    - Factory class: `QAndroidNetworkInformationBackendFactory`.
    - Plugin type: `networkinformation`.
    - `DEFAULT_IF ANDROID` gates default activation to Android builds.
    - Sources include backend C++ + wrapper connectivity manager.
    - Links `Qt::NetworkPrivate` (private API dependency).
    - Strict/compat defines: `QT_ENABLE_STRICT_MODE_UP_TO=QT_VERSION_CHECK(6,11,0)`, `QT_NO_CAST_FROM_ASCII`.
  - `QT_ANDROID_BUNDLED_JAR_DEPENDENCIES`: bundles `jar/Qt${QtBase_VERSION_MAJOR}AndroidNetworkInformationBackend.jar` with the plugin.
  - `qt_internal_add_android_permission(... ACCESS_NETWORK_STATE)`: declares required Android permission.

- **Dependencies**
  - Qt internal CMake APIs for jar/plugin/permission handling.
  - Gradle Android Java build in `jar/`.
  - Qt Network private module.

- **Integration role**
  - Bridge layer between Android Java network-state access and Qt’s cross-platform `QNetworkInformation` plugin architecture.
  - Ensures Android permission + JAR packaging are wired into plugin deployment.

- **Risks**
  - Reliance on `Qt::NetworkPrivate` may be sensitive to internal API changes.
  - JAR path/version coupling (`Qt${QtBase_VERSION_MAJOR}...`) can break if naming conventions change.
  - Missing/incorrect Android permission would silently degrade runtime functionality.

- **Study notes**
  - Follow how `QT_ANDROID_BUNDLED_JAR_DEPENDENCIES` is consumed in Android packaging toolchain.
  - Inspect `jar/` Gradle config for Java-side API level and compatibility assumptions.

---

## FILE: `sources/desktop/qtbase/src/plugins/networkinformation/android/qandroidnetworkinformationbackend.cpp`

- **Purpose**
  - Implements the Android backend plugin for `QNetworkInformation`, mapping Android connectivity signals to Qt reachability, captive-portal, transport-medium, and metered state updates.

- **Important symbols / behavior**
  - Logging category: `lcNetInfoAndroid` (`"qt.network.info.android"`).
  - `backendName()` pulls canonical plugin name from `QNetworkInformationBackend::PluginNames[...]` Android index.
  - `QAndroidNetworkInformationBackend`:
    - Inherits `QNetworkInformationBackend`.
    - `featuresSupportedStatic()` exposes `Reachability | CaptivePortal | TransportMedium`.
    - Constructor acquires `AndroidConnectivityManager::getInstance()`.
    - If manager unavailable: backend remains invalid (`m_valid=false`).
    - Connects manager signals:
      - `connectivityChanged` -> `updateConnectivity`
      - `captivePortalChanged` -> `setBehindCaptivePortal`
      - `transportMediumChanged` -> `updateTransportMedium`
      - `meteredChanged` -> `setMetered`
  - `QAndroidNetworkInformationBackendFactory`:
    - Qt plugin metadata (`Q_PLUGIN_METADATA`, `Q_INTERFACES`).
    - Rejects unsupported required features.
    - Deletes backend if invalid after construction.
  - Mapping logic:
    - Android connectivity `Connected/Disconnected/Unknown` -> Qt `Online/Disconnected/Unknown`.
    - Android transport maps Cellular/WiFi/Bluetooth/Ethernet directly; Usb/LoWPAN/WiFiAware/Unknown -> Qt `Unknown`.

- **Dependencies**
  - `QtNetwork/private/qnetworkinformation_p.h` (private Qt API).
  - Local wrapper `androidconnectivitymanager.h` for Android signal source.
  - Qt object model/macros (`Q_OBJECT`, MOC include).

- **Integration role**
  - Runtime plugin implementation consumed by Qt’s network information factory mechanism.
  - Acts as adapter from Android platform-specific events to Qt’s platform-neutral network status API.

- **Risks**
  - Uses private Qt headers; upstream internal refactors can break ABI/source compatibility.
  - Initial reachability set to `Unknown`; if no immediate signal emission occurs, consumers may observe stale unknown state.
  - Several Android transports intentionally collapsed to `Unknown`, reducing fidelity.
  - Validity depends on singleton manager availability; failure path is silent except optional logging.

- **Study notes**
  - Review `wrapper/androidconnectivitymanager.*` for lifecycle/threading and signal emission timing.
  - Check whether backend should actively query initial state instead of waiting for signal-driven updates.
  - Assess if newer Android transport types should be mapped to richer Qt enums as they evolve.

