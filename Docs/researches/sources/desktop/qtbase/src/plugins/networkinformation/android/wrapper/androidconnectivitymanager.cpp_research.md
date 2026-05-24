# Research: sources/desktop/qtbase/src/plugins/networkinformation/android/wrapper/androidconnectivitymanager.cpp

Source group: `group-014540-e79c41a3fd9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/networkinformation/android/wrapper/androidconnectivitymanager.cpp`

**Purpose**
- Implements the Android-side Qt wrapper that bridges Java network callbacks into Qt signals.
- Manages lifecycle: JNI native registration + Java receiver registration/unregistration.

**Important symbols / configuration**
- `Q_GLOBAL_STATIC(AndroidConnectivityManagerInstance, androidConnManagerInstance)`: singleton holder with `std::unique_ptr<AndroidConnectivityManager>`.
- `networkInformationClass`: JNI class path  
  `org/qtproject/qt/android/networkinformation/QtAndroidNetworkInformation`.
- JNI callback functions:
  - `networkConnectivityChanged(..., jint enumValue)` -> emits `connectivityChanged`.
  - `genericInfoChanged(..., jboolean captivePortal, jboolean metered)` -> emits `captivePortalChanged`, `meteredChanged`.
  - `transportMediumChanged(..., jint enumValue)` -> emits `transportMediumChanged`.
- JNI wiring macros:
  - `Q_DECLARE_JNI_NATIVE_METHOD(...)`
  - `Q_JNI_NATIVE_METHOD(...)`
  - `Q_DECLARE_JNI_CLASS(ConnectivityManager, "android/net/ConnectivityManager")` (declared but unused in this file).
- `registerNatives()` caches registration result via `static const bool registered = ...`.

**Dependencies**
- Qt Core/JNI stack: `QJniEnvironment`, `QJniObject`, `QAndroidApplication::context()`.
- Java peer class must expose static methods:
  - `registerReceiver(Context)`
  - `unregisterReceiver(Context)`
  and invoke the registered native methods with matching signatures.
- Depends on enum value alignment with Java side (see header comments).

**Integration role**
- Acts as the native event ingress for the Android `networkinformation` plugin.
- Converts Java-reported connectivity/transport/metered/captive-portal changes into Qt signal emissions consumed by higher plugin layers.

**Risks**
- **Enum drift risk**: C++ `static_cast` from `jint` assumes Java enum ordering stays synchronized.
- **Registration validity model**: `isValid()` just reuses `registerNatives()` cached bool; if Java class/method behavior changes after startup, no dynamic recovery.
- **Threading assumption**: callbacks emit signals directly from JNI callback context; delivery/thread affinity depends on sender object thread and Qt connection type.
- **Lifecycle edge cases**: constructor early-return on failed native registration; `getInstance()` then returns `nullptr` via `isValid()` check, but callers must handle null robustly.

**Study notes**
- Compare with `QtAndroidNetworkInformation.java` for exact enum order and native signatures.
- Trace where `AndroidConnectivityManager::getInstance()` is consumed to understand null-handling and signal connection strategy.
- Confirm callback thread context on Android and whether queued connections are used upstream.

---

### FILE: `sources/desktop/qtbase/src/plugins/networkinformation/android/wrapper/androidconnectivitymanager.h`

**Purpose**
- Declares `AndroidConnectivityManager` QObject interface for Android network status events.

**Important symbols / configuration**
- `enum class AndroidConnectivity { Connected, Unknown, Disconnected };`
- `enum class AndroidTransport { Unknown, Bluetooth, Cellular, Ethernet, LoWPAN, Usb, WiFi, WiFiAware };`
- Both enums exposed via `Q_ENUM` (Qt meta-object visibility).
- Public API:
  - `static AndroidConnectivityManager *getInstance();`
  - `~AndroidConnectivityManager();`
  - `bool isValid() const;` (inline declaration, implemented in `.cpp`).
- Signals:
  - `connectivityChanged(AndroidConnectivity)`
  - `captivePortalChanged(bool)`
  - `transportMediumChanged(AndroidTransport)`
  - `meteredChanged(bool)`
- Construction restricted:
  - private ctor
  - `friend struct AndroidConnectivityManagerInstance`
  - `Q_DISABLE_COPY_MOVE(AndroidConnectivityManager)`.

**Dependencies**
- `QObject` and Qt JNI (`qjniobject.h`) types/macros.
- Tight contract with Java file `QtAndroidNetworkInformation.java` (explicit sync comments for enum definitions).

**Integration role**
- Defines the plugin-facing native abstraction for Android connectivity state notifications.
- Serves as singleton signal source consumed by other networkinformation plugin components.

**Risks**
- **Cross-language contract fragility**: comments enforce manual enum sync; no compile-time cross-language guarantee.
- **Singleton access pattern**: global instance lifetime can complicate shutdown ordering if consumers retain pointers beyond plugin lifecycle.

**Study notes**
- Validate all enum values are actually produced on targeted Android API levels.
- Check whether consumers treat `Unknown` states explicitly (important for startup/transient conditions).


