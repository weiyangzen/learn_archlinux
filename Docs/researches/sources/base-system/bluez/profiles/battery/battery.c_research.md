# Research: `sources/base-system/bluez/profiles/battery/battery.c`

## Purpose
Implements the BlueZ Battery Profile plugin (`batt-profile`) for LE devices. It discovers Battery Service (`0x180F`), reads battery level, subscribes to notifications, and exposes updates through BlueZ `org.bluez.Battery1` battery registration APIs.

## Important symbols and configuration
- Constants:
  - `BATT_UUID16` = `0x180f` (Battery Service UUID).
  - `BATTERY_INTERFACE` is defined but not used in this file.
- `struct batt` state:
  - Device/profile context: `device`, `db`, `client`, selected service `attr`.
  - Battery integration: `battery` handle, `percentage`, `initial_value`.
  - Notification wiring: `batt_level_io_handle`, `batt_level_cb_id`.
- Data flow functions:
  - `parse_battery_level`: caches before registration, then calls `btd_battery_update` on change.
  - `read_initial_battery_level_cb`: reads initial characteristic value then registers notify callback.
  - `batt_io_ccc_written_cb`: on successful CCC enable, registers BlueZ battery object and publishes initial value.
  - `batt_io_value_cb`: handles notify updates for battery handle.
- Discovery flow:
  - `batt_accept` obtains `gatt_db` and `bt_gatt_client`.
  - `gatt_db_foreach_service(... BATT_UUID16 ...)` -> `foreach_batt_service` -> `handle_batt_service` -> `handle_characteristic`.
  - `handle_battery_level` issues initial read via `bt_gatt_client_read_value`.
- Plugin/profile registration:
  - `batt_profile` hooks: `device_probe`, `device_remove`, `accept`, `disconnect`.
  - Registered via `BLUETOOTH_PLUGIN_DEFINE(...)`.

## Dependencies
- BlueZ core profile framework: `src/profile.h`, `src/service.h`, `src/plugin.h`, `src/device.h`.
- BlueZ battery API bridge: `src/battery.h` (`btd_battery_register/update/unregister`).
- GATT client/db APIs: `src/shared/gatt-client.h`, `src/shared/gatt-db.h`, `src/shared/att.h`.
- Utility/logging: `src/shared/util.h`, `src/log.h`, GLib memory helpers.

## Integration role
- Acts as the high-level bridge from remote GATT Battery Service events to BlueZ daemon battery objects consumed by D-Bus clients.
- Owns profile lifecycle: probe allocates state, accept connects GATT handling, disconnect/reset tears runtime state down, remove frees object.

## Risks and edge cases
- `parse_battery_level` dereferences `value[0]` without internal length check; callers generally guard length, but invariant is implicit.
- `batt_io_ccc_written_cb` calls `parse_battery_level(batt, batt->initial_value)`; assumes initial read succeeded and pointer is set.
- `batt_level_cb_id` is stored but never explicitly unregistered in this file; cleanup depends on client/lifecycle semantics elsewhere.
- Mixed allocator usage (`free` and `g_free`) on `initial_value`; currently safe because underlying allocators are compatible in BlueZ build assumptions, but stylistically inconsistent.
- Multiple BATT services are treated as error and only first is considered.

## Study notes
- State machine is: `probe -> accept/discover -> read -> enable notify -> register battery -> update on change -> disconnect/reset/remove`.
- `batt_reset` is central for disconnect/error rollback and clears db/client/battery pointers plus cached value.
- Characteristic filtering is strict: only `GATT_CHARAC_BATTERY_LEVEL` is handled; others are logged as unsupported.
