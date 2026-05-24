# Research: sources/desktop/qtbase/src/plugins/networkinformation/android/jar/src/org/qtproject/qt/android/networkinformation/QtAndroidNetworkInformation.java

Source group: `group-014539-4970c6898752`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/networkinformation/android/jar/src/org/qtproject/qt/android/networkinformation/QtAndroidNetworkInformation.java`

**Purpose**
- Android-side bridge for Qt’s network information plugin.
- Subscribes to Android `ConnectivityManager` network callbacks and forwards normalized connectivity state, transport type, and generic flags (captive portal/metered) to native Qt code via JNI.

**Important symbols / configuration**
- Native JNI hooks:
  - `networkConnectivityChanged(int connectivity)`
  - `genericInfoChanged(boolean captivePortal, boolean metered)`
  - `transportMediumChanged(int transportMedium)`
- Enum contracts (must stay ABI-aligned with C++ side):
  - `AndroidConnectivity` (`Connected`, `Unknown`, `Disconnected`)  
    Comment says sync with `androidconnectivitymanager.h`.
  - `Transport` (`Unknown`, `Bluetooth`, `Cellular`, `Ethernet`, `LoWPAN`, `Usb`, `WiFi`, `WiFiAware`)  
    Also marked to sync with `androidconnectivitymanager.h`.
- Static singleton-like callback state:
  - `m_callback` guarded by `m_lock`.
  - `state()` returns last observed connectivity or `Unknown`.
- `registerReceiver(Context)` builds a `NetworkRequest`:
  - Always requests `NET_CAPABILITY_INTERNET`.
  - On API 30+ (`R`): `clearCapabilities()` first.
  - On API 28+ (`P`): additionally requests `NOT_SUSPENDED` and `FOREGROUND`.

**Dependencies**
- Android APIs: `ConnectivityManager`, `NetworkCallback`, `NetworkRequest`, `NetworkCapabilities`, `Network`, `Build`.
- JNI/native Qt layer expecting enum ordinals and callback timing semantics.
- Requires connectivity access; `@SuppressLint("MissingPermission")` indicates permission handling is external.

**Integration role**
- Acts as Java adapter between Android network capability events and Qt plugin logic.
- Converts rich `NetworkCapabilities` into Qt-facing coarse enums + flags.
- Avoids duplicate native notifications by caching `previousState`/`previousTransport`.

**Risks / edge cases**
- **Ordinal coupling risk**: enum reorder/addition on either Java/C++ side can silently break meaning.
- **Transport coverage lag**: `TRANSPORT_USB` is commented pending SDK 31 usage; Qt may report `Unknown` on USB transport.
- **Capability interpretation**:
  - If transport is `Unknown`, code forces connectivity to `Unknown` even when internet capability is present.
  - `onLost()` only updates connectivity, not transport/generic flags; stale transport may persist until next capability event.
- **Permission/runtime behavior**: lint suppression suggests missing-permission failures are possible if caller setup is wrong.
- **Lifecycle/threading**: static callback + manual register/unregister requires disciplined lifecycle management to avoid leaks or duplicate registration across contexts.

**Study notes**
- Verify corresponding C++ enum definitions in `androidconnectivitymanager.h` and JNI method signatures for exact mapping.
- Check where `registerReceiver/unregisterReceiver` are invoked to confirm app/process lifecycle safety.
- Confirm intended semantics of `Unknown` when internet capability exists but transport is not recognized.
- Review whether `registerDefaultNetworkCallback` tradeoff (commented rationale) is still valid on newer Android versions.

