# Research: sources/desktop/qtbase/src/network/android/jar/src/org/qtproject/qt/android/network/QtNetwork.java

Source group: `group-014454-e7fde3947b3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/network/android/jar/src/org/qtproject/qt/android/network/QtNetwork.java`

### Purpose
Android-side helper for Qt Network integration that:
- listens for system proxy-change broadcasts, and
- exposes cached/current proxy and connectivity service access to other Qt Android network code.

### Important symbols and configuration
- `QtNetwork` (package-private utility class)
  - static-only API; constructor is private.
- `ProxyReceiver extends BroadcastReceiver`
  - `onReceive(...)` invalidates cached proxy by setting `m_proxyInfo = null`.
- Static state:
  - `m_proxyReceiver`: singleton receiver instance.
  - `m_lock`: monitor for receiver registration lifecycle.
  - `m_proxyInfo`: cached `ProxyInfo`.
- Constants/APIs used:
  - `Proxy.PROXY_CHANGE_ACTION` intent action.
  - `Context.CONNECTIVITY_SERVICE`.
  - `ConnectivityManager.getDefaultProxy()`.

### Dependencies
- Android framework classes: `BroadcastReceiver`, `Context`, `Intent`, `IntentFilter`, `ConnectivityManager`, `Proxy`, `ProxyInfo`.
- No direct Qt C++ symbols here, but this Java class is clearly part of Qt’s Android network bridge layer (`org.qtproject.qt.android.network`).

### Integration role
- Likely called during Qt Android app/network initialization to `registerReceiver(context)`.
- Other bridge code can call `getProxyInfo(context)` to retrieve proxy settings efficiently via lazy cache.
- On proxy changes, broadcast invalidates cache so next `getProxyInfo(...)` refreshes from `ConnectivityManager`.

### Risks / edge cases
- **Unregister bug/leak risk**: `unregisterReceiver(...)` does not set `m_proxyReceiver = null`; subsequent `registerReceiver(...)` will skip re-registration even after unregister, leaving stale lifecycle state.
- **Thread-safety gap**: `m_proxyInfo` reads/writes are not synchronized/volatile; broadcast callback and callers may race (stale visibility possible).
- **Nullability risk**: `getConnectivityManager(context)` or `getDefaultProxy()` may be null depending on runtime/context; no defensive checks.
- **Lifecycle coupling**: requires correct external pairing of register/unregister with a valid `Context` (likely app/activity context).

### Study notes
- This class implements a minimal cache-invalidation pattern: cache proxy until system announces change.
- The locking strategy protects receiver creation/removal only, not proxy cache visibility.
- For deeper understanding, inspect callers of `registerReceiver`, `unregisterReceiver`, and `getProxyInfo` in adjacent Qt Android network bridge classes.

