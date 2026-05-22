# Research: `sources/base-system/bluez/plugins/admin.c`

## Purpose
Implements BlueZ experimental admin policy control at adapter and device level. It exposes D-Bus interfaces for setting an adapter service allowlist and reporting whether each device is affected by that policy.

## Important symbols/config
- `ADMIN_POLICY_SET_INTERFACE` = `org.bluez.AdminPolicySet1`
- `ADMIN_POLICY_STATUS_INTERFACE` = `org.bluez.AdminPolicyStatus1`
- `struct btd_admin_policy`: singleton-like per-plugin state (`adapter`, `adapter_id`, `service_allowlist` queue of `bt_uuid_t*`).
- `struct device_data`: per-device state (`device`, `path`, `affected`).
- `set_service_allowlist()`: D-Bus method handler for `SetServiceAllowList(as UUIDs)`.
- `property_get_service_allowlist()` and `property_get_affected_by_policy()`: exported properties.
- Persistence file: `/<adapter storage dir>/admin_policy_settings` keyfile, `General.ServiceAllowlist`.

## Dependencies
- BlueZ core: adapter/device APIs (`btd_adapter_*`, `btd_device_*`), plugin and logging framework.
- D-Bus/glib helpers: `g_dbus_*`, `DBusMessageIter`, `GKeyFile`.
- Shared queue implementation: `src/shared/queue.h`.
- UUID helpers: `bt_string_to_uuid`, `bt_uuid_to_string`, `bt_uuid_cmp`.

## Integration role
- Registers as adapter driver (`admin_policy_driver`) with `probe/remove` plus `device_resolved/device_removed` hooks.
- On adapter probe:
  - creates policy state,
  - loads persisted allowlist,
  - registers two adapter interfaces (`Set` and `Status`).
- On device resolved:
  - registers status interface on each device path,
  - exposes `AffectedByPolicy` boolean.
- When allowlist changes:
  - updates adapter allowed UUID policy (`btd_adapter_set_allowed_uuids`),
  - persists keyfile,
  - emits adapter property change (`ServiceAllowList`),
  - recomputes and emits per-device `AffectedByPolicy` changes.

## Risks
- Single global `policy_data` means effective single-adapter behavior. A second probe logs warning and resets pointer, so multi-adapter semantics are fragile.
- Cleanup path uses `queue_foreach(...unregister_device_data...)` while unregister callbacks also mutate `devices`; depends on queue iteration safety.
- `admin_policy_remove()` destroys `devices` with `g_free` (not `free_device_data`), relying on unregister callbacks to free nested allocations.

## Study notes
- Parsing is strict: `SetServiceAllowList` requires an array of UUID strings; malformed or non-string entries fail with invalid args.
- Duplicate UUID entries are deduplicated during parsing.
- Keyfile initialization is self-healing: if policy file does not exist, an initial file is written.
- This plugin is marked `.experimental = true` in the driver descriptor.
