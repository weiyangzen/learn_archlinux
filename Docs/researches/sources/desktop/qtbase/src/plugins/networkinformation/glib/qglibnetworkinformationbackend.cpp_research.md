# Research: sources/desktop/qtbase/src/plugins/networkinformation/glib/qglibnetworkinformationbackend.cpp

Source group: `group-014543-7625f947015a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/networkinformation/glib/CMakeLists.txt`

- **Purpose:** Declares and builds the GLib-based Qt Network Information plugin.
- **Important symbols/configuration:**
  - `qt_internal_add_plugin(QGlibNetworkInformationPlugin)`
  - `OUTPUT_NAME qglib` (plugin artifact name)
  - `CLASS_NAME QGlibNetworkInformationBackendFactory` (factory entry point class)
  - `PLUGIN_TYPE networkinformation` (registered backend category)
  - `DEFAULT_IF LINUX` (default backend candidate on Linux builds)
  - `SOURCES qglibnetworkinformationbackend.cpp`
  - `DEFINES`: strict mode cap (`QT_ENABLE_STRICT_MODE_UP_TO=...6,11,0`), `QT_NO_CAST_FROM_ASCII`, `QT_NO_SIGNALS_SLOTS_KEYWORDS`
- **Dependencies:**
  - `Qt::NetworkPrivate` (private Qt network backend APIs)
  - `GLIB2::GOBJECT`, `GLIB2::GIO` (GLib/GIO network monitor + signal system)
- **Integration role:** Build-system bridge that registers this backend as a loadable Qt networkinformation plugin with Linux-default selection semantics.
- **Risks:**
  - Reliance on `Qt::NetworkPrivate` ties plugin to private/internal API stability.
  - Linux-only default may hide behavior differences on non-Linux targets unless explicitly selected.
- **Study notes:** Track how `PLUGIN_TYPE networkinformation` is discovered at runtime by Qt plugin loading and backend selection policy.

---

## FILE: `sources/desktop/qtbase/src/plugins/networkinformation/glib/qglibnetworkinformationbackend.cpp`

- **Purpose:** Implements a GLib/GIO-backed `QNetworkInformationBackend` and factory for reachability, captive portal, and metered status.
- **Important symbols/configuration:**
  - Logging category: `lcNetInfoGlib` (`"qt.network.info.glib"`).
  - Mapping helper: `reachabilityFromGNetworkConnectivity(...)`:
    - `LOCAL -> Disconnected`
    - `LIMITED` / `PORTAL -> Site`
    - `FULL -> Online`
    - fallback `Unknown`
  - Backend ID: `backendName() -> "glib"`.
  - `QGlibNetworkInformationBackend::featuresSupportedStatic()` returns `Reachability | CaptivePortal | Metered`.
  - Factory class: `QGlibNetworkInformationBackendFactory` with `Q_PLUGIN_METADATA(IID QNetworkInformationBackendFactory_iid)`.
  - Constructor wires GLib notify signals:
    - `notify::connectivity`
    - `notify::network-available` (explicit compatibility workaround until GLib 2.86 netlink support)
    - `notify::network-metered`
  - `isValid()` rejects fallback base monitor via type-name check against `"GNetworkMonitorBase"`.
- **Dependencies:**
  - Qt private network backend interface (`qnetworkinformation_p.h`).
  - GLib/GIO monitor APIs (`g_network_monitor_*`) and GObject signal APIs.
- **Integration role:** Runtime plugin backend instance created by factory when required features are supported; feeds GLib connectivity state into Qt’s cross-platform `QNetworkInformation` abstraction.
- **Risks:**
  - Validity check is string-based (`G_OBJECT_TYPE_NAME(...) != "GNetworkMonitorBase"`), which is somewhat brittle to upstream type naming/behavior changes.
  - Uses GLib monitor default object without explicit ref/unref management in this file; correctness depends on GLib ownership contract.
  - Signal-driven updates assume callback/threading behavior compatible with Qt backend state updates.
  - Enum evolution risk: unknown future `GNetworkConnectivity` values collapse to `Unknown`.
- **Study notes:**
  - Verify how Qt’s network info manager selects among multiple backends and handles plugin invalidation.
  - Check GLib version-specific behavior around `network-available` and whether the compatibility hook can be removed in newer baselines.


