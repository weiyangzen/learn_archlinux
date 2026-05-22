# Research: sources/base-system/bluez/src/shared/gatt-server.h

## Purpose
Public API for constructing and controlling a BlueZ local GATT server instance bound to `gatt_db` and `bt_att`.

## Important symbols/config
- Constructor: `bt_gatt_server_new(db, att, mtu, min_enc_size)`.
- Runtime controls: `bt_gatt_server_set_permissions`, `bt_gatt_server_set_authorize`, `bt_gatt_server_set_debug`.
- Transport/query helpers: `bt_gatt_server_get_mtu`, `bt_gatt_server_get_att`.
- Outbound updates: `bt_gatt_server_send_notification`, `bt_gatt_server_send_indication`.

## Dependencies
- Uses `gatt_db` and `bt_att` opaque types from shared stack.

## Integration role
Narrow API boundary for modules that host GATT services and need ATT request processing plus server-initiated updates.

## Risks / usage pitfalls
- Caller must keep DB contents and permissions coherent with security policy; API does not auto-derive policy.
- Indication callback lifecycle relies on destroy callbacks; misuse can leak context.

## Study notes
- Most complexity is in `.c`; header intentionally keeps surface compact and callback-driven.
