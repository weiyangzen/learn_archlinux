# Research: sources/base-system/networkmanager/src/core/nm-manager.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/core/nm-manager.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/core/nm-manager.c/chunk-a92dda7adc39-00001-of-00002_research.md` |
| 2 | 262144-407900 | `Docs/researches/chunks/sources/base-system/networkmanager/src/core/nm-manager.c/chunk-a92dda7adc39-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a92dda7adc39-00001-of-00002`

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

### Chunk 2: `chunk-a92dda7adc39-00002-of-00002`

## `nm-manager.c` (chunk `a92dda7adc39-00002-of-00002`)

**Purpose**
- Implements the manager-side D-Bus control plane for activation/deactivation, sleep/enable, connectivity checks, checkpoints, writable properties, lifecycle, and exported manager/device metadata.
- This chunk is the “back half” of `NMManager`: async method handlers, policy/power/rfkill integration, and class/property/signal registration.

**Important symbols and configuration**
- `impl_manager_add_and_activate_connection()`: parses `AddAndActivateConnection` / `...2`; supports options:
  - `persist`: `"volatile" | "memory" | "disk"`
  - `bind-activation`: `"dbus-client" | "none"`
- `_add_and_activate_auth_done()` + `activation_add_done()`: authorization completion and settings persistence path for newly created profiles.
- `nm_manager_deactivate_connection()` + `impl_manager_deactivate_connection()`: deactivation path (VPN vs non-VPN behavior differs).
- Sleep/network toggles:
  - `_internal_sleep()`, `do_sleep_wake()`, `impl_manager_sleep()`
  - `_internal_enable()`, `impl_manager_enable()`
  - `sleep_devices_*()` helpers coordinate async takedown and delayed D-Bus replies.
- Auth/permissions:
  - `impl_manager_get_permissions()` + `get_permissions_done_cb()`
  - frequent `NMAuthChain` pattern (`*_auth_done_cb` callbacks).
- Connectivity recheck:
  - `impl_manager_check_connectivity()` + `device_connectivity_done()`
  - aggregates per-device IPv4/IPv6 checks and replies when complete (or early on full connectivity).
- Writable D-Bus property path:
  - `nm_manager_dbus_set_property_handle()` + `_dbus_set_property_auth_cb()`
  - guarded by permission checks and `export_version_id` object-liveness check.
- Checkpoint APIs:
  - `impl_manager_checkpoint_create/destroy/rollback/adjust_rollback_timeout()`
  - centralized in `checkpoint_auth_done_cb()` via `NMCheckpointManager`.
- Persistence/lifecycle:
  - `nm_manager_write_device_state(_all)` stores managed state, UUID, fake MAC metadata, route metrics, DHCP state.
  - `nm_manager_start()`/`nm_manager_stop()` boot/shutdown sequencing.
  - `constructed()`, `nm_manager_init()`, `dispose()`, `finalize()`, `nm_manager_class_init()` wire object graph, D-Bus interface, properties, signals.

**Dependencies**
- GLib/GObject/GIO: `GDBusMethodInvocation`, `GVariant`, `GFileMonitor`, signals, slices, hash tables.
- Core NM subsystems: `NMSettings`, `NMDevice`, `NMActiveConnection`, `NMPolicy`, `NMAuthManager/Chain`, `NMCheckpointManager`, `NMPowerMonitor`, `NMRfkillManager`, `NMDnsManager`, `NMPlatform`, `NMVpnManager`, config/state APIs.
- Audit/logging and permissions constants: `NM_AUDIT_OP_*`, `NM_AUTH_PERMISSION_*`, manager error domains.

**Integration role**
- Acts as orchestrator between D-Bus API surface and lower-level managers (settings/device/policy/platform/power/rfkill).
- Ensures policy + permission + audit are consistently enforced before mutating network state.
- Owns manager singleton setup/export and publishes runtime status through properties/signals.

**Risks / sharp edges**
- Explicit FIXME: shutdown is not fully clean; pending async ops may outlive stop path.
- `nm_settings_add_connection_dbus()` noted as non-cancellable during shutdown window.
- Sleep/enable D-Bus replies are deferred until `sleep_devices` drains; stalled device transitions could delay responses.
- Complex async ownership (`g_steal_pointer`, packed userdata) is error-prone if modified carelessly.
- Writable property path is intentionally narrow; adding more writable properties increases API and auth/audit complexity.

**Study notes**
- Follow pattern: `impl_manager_*` → auth chain → `*_done_cb` → audit + D-Bus reply.
- Cross-read first chunk for helper internals (`_new_active_connection`, `find_device_for_activation`, `_internal_activate_generic`, `connections_changed`, `_notify`).
- Useful mental model: manager state machine is split across networking enabled/disabled, sleeping/awake, rfkill/user toggles, and policy-selected primary/activating connections.
