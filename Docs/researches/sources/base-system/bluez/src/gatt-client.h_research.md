# Research: `sources/base-system/bluez/src/gatt-client.h`

## Purpose
Declares the public lifecycle/API surface for the internal BlueZ GATT client export module.

## Important Symbols
- Opaque type: `struct btd_gatt_client`.
- Lifecycle: `btd_gatt_client_new`, `btd_gatt_client_destroy`.
- Connection state hooks: `..._ready`, `..._connected`, `..._disconnected`.
- Dynamic DB updates: `..._service_added`, `..._service_removed`.
- EATT helper: `btd_gatt_client_eatt_connect`.
- Iterator callback: `btd_gatt_client_service_path_t` and `btd_gatt_client_foreach_service`.

## Dependencies
Requires `struct btd_device` and `struct gatt_db_attribute` definitions from adjacent BlueZ headers.

## Integration Role
Used by device/adapter orchestration code to manage exported remote GATT object trees without exposing implementation internals.

## Risks
API is event-order sensitive: callers must invoke lifecycle hooks in consistent connection/discovery order.

## Study Notes
This header is intentionally minimal; all behavior details are in `gatt-client.c`.
