# Research: sources/desktop/qtbase/src/plugins/networkinformation/connman/qconnmannetworkinformationbackend.cpp

Source group: `group-014542-6710f4146f68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/networkinformation/connman/CMakeLists.txt`
- **Purpose:** Declares the ConnMan-backed `networkinformation` Qt plugin (`QConnManNetworkInformationPlugin`), output binary name `qconnman`.
- **Important configuration:**
  - `PLUGIN_TYPE networkinformation`
  - `CLASS_NAME QConnManNetworkInformationBackendFactory`
  - `DEFAULT_IF FALSE` (not auto-selected by default)
  - Strict/portability defines: `QT_ENABLE_STRICT_MODE_UP_TO=QT_VERSION_CHECK(6,11,0)`, `QT_NO_CAST_FROM_ASCII`
- **Dependencies:** Links `Qt::DBus` and `Qt::NetworkPrivate`; source set is the backend + ConnMan DBus wrapper.
- **Integration role:** Build-system entry point that makes this backend discoverable by Qt’s network information plugin loader.
- **Risks:** Uses private Qt network API (`Qt::NetworkPrivate`), so ABI/source churn risk across Qt versions is expected.
- **Study notes:** `DEFAULT_IF FALSE` suggests runtime availability/probing decides usage; compare with other networkinformation backends for selection precedence.

### `sources/desktop/qtbase/src/plugins/networkinformation/connman/qconnmannetworkinformationbackend.cpp`
- **Purpose:** Implements backend behavior and plugin factory; maps ConnMan strings to `QNetworkInformation` enums and propagates updates.
- **Important symbols:**
  - `reachabilityFromState()`: `"idle" -> Disconnected`, `"ready" -> Local`, `"online" -> Online`, else `Unknown`
  - `transportMediumFromType()`: ethernet/wifi/bluetooth/cellular mapping
  - `QConnManNetworkInformationBackendFactory` with `featuresSupported()` and `create()`
  - Logging category: `qt.network.info.connman`
- **Dependencies:** `QConnManInterfaceBase::connmanAvailable()`, `QConnManInterface` callbacks, Qt plugin macros (`Q_PLUGIN_METADATA`, `Q_INTERFACES`), Qt DBus at runtime.
- **Integration role:** Factory gates creation by required features and ConnMan availability; backend initializes from current DBus state and updates Qt network info state.
- **Risks:**
  - Unknown ConnMan states/types degrade to `Unknown` (safe but potentially lossy).
  - Factory does availability checks twice (harmless redundancy).
- **Study notes:** Behavior is intentionally minimal: only Reachability + TransportMedium are exposed.

### `sources/desktop/qtbase/src/plugins/networkinformation/connman/qconnmannetworkinformationbackend.h`
- **Purpose:** Declares `QNetworkInformationBackend` implementation for ConnMan.
- **Important symbols/config:**
  - `featuresSupportedStatic()` returns `Reachability | TransportMedium`
  - `isValid()` delegated to `QConnManInterface::isValid()`
  - Update entry points: `onStateChanged`, `onTypeChanged`
  - Contains `QConnManInterface iface;` as member (lifetime coupling)
- **Dependencies:** Private header `QtNetwork/private/qnetworkinformation_p.h`; local DBus service wrapper `qconnmanservice.h`.
- **Integration role:** Adapter between ConnMan DBus events and Qt’s backend feature model.
- **Risks:** Private API header warning is explicit; this component is internal and can change/remove without notice.
- **Study notes:** Only two features are intentionally supported; no metered/captive/etc handling here.

### `sources/desktop/qtbase/src/plugins/networkinformation/connman/qconnmanservice.cpp`
- **Purpose:** Implements DBus-side ConnMan interface discovery, initial state fetch, signal subscription, and service-type resolution.
- **Important symbols/configuration:**
  - DBus constants: service `net.connman`, interface `net.connman.Manager`, path `/`
  - Keys/signals: `"PropertyChanged"`, `"State"`, `"Type"`
  - `QConnManInterfaceBase::connmanAvailable()` probes service validity
  - `QConnManInterface::findServiceType()` calls `GetServices` and picks first service whose state matches current manager state
- **Dependencies:** Qt DBus types/replies/meta-type registration (`ConnmanServiceEntry`, `ConnmanServices`), backend callback methods.
- **Integration role:** Runtime bridge from system bus ConnMan manager to backend state transitions.
- **Risks:**
  - `propertyChanged()` dereferences `backend` without null-check; relies on `setBackend()` being called before any signal delivery.
  - Access-denied DBus errors are intentionally quieted (except non-access-denied warnings), which can mask misconfiguration symptoms.
  - Type selection depends on ConnMan service ordering and state matching heuristic.
- **Study notes:** `validDBusConnection` combines RPC success + signal connection status into effective validity; check callers for fallback behavior on false.

### `sources/desktop/qtbase/src/plugins/networkinformation/connman/qconnmanservice.h`
- **Purpose:** Declares lightweight availability probe (`QConnManInterfaceBase`) and full ConnMan DBus adapter (`QConnManInterface`).
- **Important symbols:**
  - `QConnManInterfaceBase::connmanAvailable()`
  - `QConnManInterface::isValid()` = DBus interface valid + internal `validDBusConnection`
  - Slot `propertyChanged(const QString &, const QDBusVariant &)`
  - Backend linkage via raw pointer `QConnManNetworkInformationBackend *backend`
- **Dependencies:** Inherits `QDBusAbstractInterface`; forward-declares backend class for callback coupling.
- **Integration role:** Encapsulates all DBus communication details so backend can remain focused on enum/state translation.
- **Risks:**
  - Raw backend pointer with manual lifetime assumptions.
  - `validDBusConnection` default `true`; correctness depends on constructor path setting it false on failure cases.
- **Study notes:** The “tiny base class” split is a startup/probing optimization to avoid full initialization during capability checks.

