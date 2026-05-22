# Research: `sources/base-system/bluez/src/gatt-database.c`

## Purpose
Implements BlueZ local GATT database management for an adapter, including:
- Core GAP/GATT/DIS service population.
- ATT server listen sockets (LE, BR/EDR, EATT).
- CCC state tracking per remote device.
- Service-changed and robust-caching behavior.
- External GATT app/profile registration through `org.bluez.GattManager1`.

## Important Symbols and Flow
- Core state: `btd_gatt_database` (db handle, listen sockets, records, device states, apps/profiles, CCC callbacks).
- External model: `gatt_app`, `external_service`, `external_chrc`, `external_desc`, `external_profile`.
- Device cache state: `device_state` + `ccc_state` + pending service-changed notify.
- Core service initialization: `register_core_services()` -> `populate_gap_service()`, `populate_gatt_service()`, `populate_devinfo_service()`.
- CCC read/write path: `gatt_ccc_read_cb`, `gatt_ccc_write_cb`, callback extension through `ccc_add_cb`.
- External app pipeline:
  - Register: `manager_register_app()`
  - Discover proxies: `proxy_added_cb` / `client_ready_cb`
  - Parse and insert: `database_add_app` -> `database_add_service/chrc/desc`
- ATT<->D-Bus forwarding: `send_read`, `send_write`, reply mappers, ATT error conversion (`dbus_error_to_att_ecode`).
- Notify and acquire channels:
  - Property-driven notify forwarding (`property_changed_cb`)
  - `AcquireWrite` / `AcquireNotify` bridging and socket IO handlers.
- Robust caching gate: `server_authorize()` returns `BT_ATT_ERROR_DB_OUT_OF_SYNC` when required.

## Dependencies
- BlueZ internals: adapter/device/profile/service/settings/textfile and shared ATT/GATT/queue/io utilities.
- D-Bus proxy/client API (`gdbus`).
- SDP API for BR/EDR service records.
- Global options (`btd_opts`) for channels, MTU, privacy, etc.

## Integration Role
Acts as the server-side control plane for adapter GATT exposure and external application injection. It is central to both local service definition and remote client-facing ATT behavior.

## Risks and Edge Cases
- Large asynchronous surface: pending read/write queues can orphan operations when proxies disappear.
- External app validation is strict but still vulnerable to semantic mismatch (bad flags/handles/ordering can fail registration).
- CCC/device-state persistence is partial (`TODO` notes around broader persistent CCC storage).
- Notify/acquire fd handling can degrade to fallback behavior if D-Bus replies are malformed or delayed.
- Multiple transports/channels (LE/BR/EDR/EATT) increase state complexity and race potential.

## Study Notes
- For architecture study, focus first on `btd_gatt_database_new()` and manager method table, then inspect external app parsing/insertion.
- Robust caching support spans client-features, db-hash reads, service-changed indications, and `server_authorize()`.
- Error translation in `dbus_error_to_att_ecode()` is key to interoperability with external GATT apps.
