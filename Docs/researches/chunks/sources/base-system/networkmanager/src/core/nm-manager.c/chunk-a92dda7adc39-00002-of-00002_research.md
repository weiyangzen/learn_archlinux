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
