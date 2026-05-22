# Research: sources/base-system/bluez/src/shared/gatt-db.c

## Purpose
Implements BlueZ's in-memory GATT database model (services, characteristics, descriptors, includes), attribute access dispatch, service lifecycle notifications, and database hash generation for GATT caching/change detection.

## Important symbols/config
- Core structs: `gatt_db`, `gatt_db_service`, `gatt_db_attribute`, `pending_read`, `pending_write`, `gatt_db_ccc`.
- Constants: `ATTRIBUTE_TIMEOUT` (5s), `HASH_UPDATE_TIMEOUT` (100ms), declaration size limits (`MAX_CHAR_DECL_VALUE_LEN`, `MAX_INCLUDED_VALUE_LEN`).
- Service declaration UUID singletons: primary/secondary/characteristic/include/ext-desc/CCC.
- Hash pipeline: `gen_hash_m()` + `db_hash_update()` using `bt_crypto_gatt_hash()`.

## Key behavior
- Supports explicit/auto handle placement, overlap checks, and insertion ordering.
- Attribute reads/writes can be synchronous (stored value) or deferred to callbacks with timeout-backed pending queues.
- Global authorization hook (`gatt_db_set_authorize`) is enforced before callback-based reads/writes.
- CCC support has default and custom-write modes (`gatt_db_service_add_ccc*`), with notification dispatch via `gatt_db_attribute_notify`.
- Service add/remove activation generates observer callbacks and triggers deferred DB hash recomputation.

## Dependencies
- BlueZ shared libs: `queue`, `timeout`, `att`, `crypto`, `util`.
- Bluetooth UUID helpers from `bluetooth/uuid.h` and ATT constants.

## Integration role
Backbone for server-side GATT state used by `gatt-server.c`, service helpers (e.g. `gmap.c`), and any module needing structured attribute lookup, permission metadata, and ATT read/write callback handoff.

## Risks / edge cases
- Async callback paths rely on correct `*_result()` completion; missed completion leads to timeout/error and possible behavioral surprises.
- CCC custom write path layers another pending write object; callback ordering assumptions are subtle.
- Fixed-length overrides and dynamic realloc writes can diverge from spec expectations if callers misuse permissions/length setup.
- Service activity gate affects enumeration (`foreach_in_range` ignores inactive services).

## Study notes
- Start with service/attribute insertion functions, then read `gatt_db_attribute_read/write` to understand dispatch contract.
- Follow `notify_service_changed` + hash scheduler to see when cache hash updates happen.
- Characteristic relationships are inferred by adjacency (declaration then value), important when traversing descriptors/CCC.
