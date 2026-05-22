# Research: `sources/base-system/bluez/src/gatt-database.h`

## Purpose
Declares public entry points for BlueZ's adapter-scoped local GATT database manager.

## Important Symbols
- Opaque type: `struct btd_gatt_database`.
- Lifecycle: `btd_gatt_database_new`, `btd_gatt_database_destroy`.
- Accessors: `btd_gatt_database_get`, `..._get_db`, `..._get_adapter`.
- Connection hooks: `btd_gatt_database_server_connected`, `..._att_disconnected`.
- State restore helper: `btd_gatt_database_restore_svc_chng_ccc`.

## Dependencies
References `struct btd_adapter`, `struct btd_device`, `struct bt_gatt_server`, `struct gatt_db` from neighboring subsystems.

## Integration Role
This is the contract consumed by adapter/device orchestration and server setup logic; implementation details remain internal to `gatt-database.c`.

## Risks
Callers must coordinate with ATT server lifecycles correctly; misuse can leave stale per-device state.

## Study Notes
Header is intentionally narrow; most behavior guarantees are implicit via source implementation.
