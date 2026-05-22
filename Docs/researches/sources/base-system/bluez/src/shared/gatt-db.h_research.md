# Research: sources/base-system/bluez/src/shared/gatt-db.h

## Purpose
Public API contract for the shared GATT database engine: DB lifecycle, service/attribute construction, lookup/iteration, async attribute I/O completion, notifications, CCC plumbing, and authorization hooks.

## Important symbols/config
- Opaque types: `struct gatt_db`, `struct gatt_db_attribute`.
- Callback families: `gatt_db_read_t`, `gatt_db_write_t`, `gatt_db_notify_t`, `gatt_db_attribute_read_t`, `gatt_db_attribute_write_t`, observer/destroy callbacks.
- Service/build APIs: `gatt_db_add/insert_service`, `*_characteristic`, `*_descriptor`, `*_included`, `*_ccc`.
- Query APIs: `read_by_group_type`, `find_by_type(_value)`, `foreach*`, `get_service/get_attribute`.

## Dependencies
- Bluetooth UUID type `bt_uuid_t` and ATT context type `bt_att`.
- Shared queue type for batched query result collection.

## Integration role
Defines the interface used by GATT server/client-adjacent modules. `gatt-server.c` depends on it for all ATT request fulfillment; service modules (like GMAP) depend on it for DB composition.

## Risks / usage pitfalls
- Many APIs assume caller passes the right anchor attribute (service declaration vs value attr); misuse may silently fail (`NULL`/`false`).
- Async read/write callback model requires pairing with `gatt_db_attribute_*_result` when using deferred handlers.
- CCC APIs require prior `gatt_db_ccc_register` setup.

## Study notes
- Read header in three layers: object lifecycle, schema building, runtime I/O/iteration.
- Pay attention to insert vs add variants (explicit handle control vs auto assignment).
