# Research: `sources/base-system/bluez/src/device.h`

## Purpose
`device.h` is the public interface for the BlueZ device subsystem. It exposes constructors, lifecycle operations, property/state mutators, connection and pairing APIs, service-discovery hooks, GATT accessors, and utility iterators used across the daemon.

## Important Symbols and Config
- `DEVICE_INTERFACE` macro: `org.bluez.Device1` canonical interface name.
- Opaque `struct btd_device` declaration to enforce encapsulation.
- Creation/storage APIs:
  - `device_create`, `device_create_from_storage`, `btd_device_get_storage_path`.
- State and property APIs:
  - trust/block/temporary/paired/bonded/connectable/rssi/tx_power/flags/wake/past controls.
- Security/auth keys:
  - `device_set_ltk`, `btd_device_get_ltk`, `device_set_csrk`, `btd_device_add_set`.
- Connection and service APIs:
  - `device_connect_le`, `device_connect_profiles`, `device_discover_services`, `btd_device_connect_services`.
- GATT/record access:
  - `btd_device_get_gatt_db`, `btd_device_set_gatt_db`, `btd_device_get_record`, `btd_device_get_primary`.
- Callback types:
  - `disconnect_watch`, `device_svc_cb_t`, ad/service iteration callback typedefs.
- Comparison helper input type:
  - `struct device_addr_type` for `device_addr_type_cmp`.

## Dependencies
- Includes `src/shared/queue.h` directly.
- Requires many external BlueZ and GLib/DBus types from includers (`struct btd_adapter`, `bdaddr_t`, `GKeyFile`, `DBusMessage`, `GSList`, `GIOChannel`, GATT and SDP types).

## Integration Role
- Defines the contract between `device.c` and the rest of bluetoothd.
- Central integration surface consumed by adapter, bearer, profile, authentication, and storage subsystems.
- Makes asynchronous device operations explicit through callback signatures.

## Risks and Edge Cases
- Very broad API surface; callers can accidentally misuse ordering-sensitive functions (e.g., discovery/connect/pair interactions).
- Cross-module ownership semantics are mostly by convention (ref/unref + callback lifetimes), so incorrect caller assumptions can leak or race.
- Header exposes both high-level and low-level state controls, increasing coupling.

## Study Notes
- Read grouped by concern (identity, connection, security, service discovery, persistence) rather than top-to-bottom.
- Any new API should define ownership and threading/async expectations clearly to avoid hidden lifecycle bugs.
