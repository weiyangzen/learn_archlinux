## `nm-manager.c` (chunk `0-262144`) — Research Notes

### Purpose
This chunk is the core orchestration layer of NetworkManager’s daemon-side manager object (`NMManager`). It coordinates:
- device discovery/removal and realization,
- active-connection lifecycle,
- activation dependency resolution (controllers/ports/parents),
- autoconnect policy state (retries/blocking),
- rfkill/radio state propagation,
- connectivity/state aggregation and D-Bus-visible manager state.

It is a central integration hub between `NMDevice`, `NMSettings`, `NMPolicy`, `NMPlatform`, auth/audit, and D-Bus APIs.

### Important Symbols and Configuration
- Core structs:
  - `NMManagerPrivate`: global manager runtime state (devices, active connections, auth chains, rfkill, config, connectivity, checkpoint, etc.).
  - `DevConData`: per `(device, settings-connection)` tracking for autoconnect retries/blocked reasons.
  - `AsyncOpData`: tracks in-flight async authorization/activation operations.
  - `DeviceRouteMetricData`: per-ifindex default route metric reservation.
- Constants:
  - `AUTOCONNECT_RESET_RETRIES_TIMER_SEC = 300`
  - `DEVICE_STATE_PRUNE_RATELIMIT_MAX = 100`
- Key behaviors/config hooks:
  - Version capabilities exported via `_version_info_get()`.
  - Connectivity check enable/URI notifications via config change callback.
  - Route metric reservation cache pre-populated from persisted device state, with stale-entry pruning.
  - Autoconnect retries initialized from connection setting or global default.
  - Port autoconnect policy from `connection.autoconnect-ports` (and legacy `autoconnect-slaves` fallback).
  - Assumption behavior gated by device config `keep-configuration`.
  - rfkill persisted user intent via config state property keys (Wi-Fi/WWAN).

### Dependencies
- Heavy use of internal NM subsystems:
  - `NMPlatform`/`nmp-object` (kernel link inventory/events)
  - `NMSettings` + `NMSettingsConnection`
  - `NMDevice` and device factories
  - `NMPolicy`, `NMDnsManager`, `NMConnectivity`
  - `NMRfkillManager`, `NMAuthManager`, audit and D-Bus managers
- GLib/GObject patterns:
  - signals, idle callbacks, hash tables, refcounting, GError propagation
  - deferred cleanup to preserve notify ordering (`_active_connection_cleanup` idle handler)

### Integration Role
- Device pipeline:
  - platform link event -> factory/select device -> realize -> add to manager -> state/rfkill/connectivity updates.
- Activation pipeline:
  - request validation/auth -> `NMActiveConnection` creation -> dependency/controller resolution -> optional parent realization -> queue device activation or VPN activation.
- State exposure:
  - computes manager state from active connections + connectivity.
  - emits D-Bus properties/signals for devices, active connections, connectivity, radio flags, startup complete.
- Startup convergence:
  - waits for devices pending actions + DNS update + settings startup blockers before declaring startup complete.

### Risks / Complexity Hotspots
- Async/race complexity:
  - platform add/remove handled via idle callbacks; link snapshots can drift from live platform state.
  - async authorization list and active-connection list need strict consistency.
- Lifecycle coupling:
  - many signal registrations/disconnects; leaks or stale callbacks are easy failure modes.
- Autoconnect statefulness:
  - per-device+profile retry and blocked-reason model can become subtle under multiconnect and parent/port chains.
- Metric reservation algorithm:
  - conflict bumping + stale cleanup is nontrivial; correctness depends on timely stale-entry pruning.
- Assumption path:
  - takeover of pre-existing/initramfs configs is powerful but error-prone if generated/external profile flags drift.
- Controller/port dependency:
  - circular dependency prevention exists (root UUID propagation) but dependency ordering remains intricate.

### Study Notes (for next pass)
- This chunk ends mid-`impl_manager_activate_connection`; complete user-facing D-Bus activation flow is in the next chunk.
- Follow-up focus:
  - full `ActivateConnection`/`AddAndActivate*` handling,
  - teardown/finalize paths (ensuring signal/hash/list cleanup symmetry),
  - checkpoint/policy interactions beyond the visible half,
  - exact error mapping and audit logging coverage for D-Bus methods.
