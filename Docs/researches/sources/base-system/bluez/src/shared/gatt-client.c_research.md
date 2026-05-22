# Research: sources/base-system/bluez/src/shared/gatt-client.c

## Purpose
Implements full-featured BlueZ shared GATT client engine: discovery, caching, MTU exchange, notification registration, read/write operations (including long/reliable writes), service-changed handling, and DB out-of-sync recovery.

## Important Symbols and Config
- Core state: `struct bt_gatt_client` with ATT linkage, discovery flags, callback queues, clone tracking, pending requests, notify tracking, and service-changed queues.
- Discovery pipeline: `discovery_op` workflow across primary/secondary/include/characteristic/descriptor discovery (`discover_*_cb` family).
- Cache robustness: DB Hash read/compare (`read_db_hash`, `db_hash_read_cb`) and server/client feature characteristic handling.
- Notification subsystem: `notify_chrc`, `notify_data`, CCC write serialization (`ccc_write_id`, queued registrations).
- Write machinery: standard writes, long writes with prepare/execute sequencing, reliable prepare-write session (`reliable_write_session_id`).
- DB out-of-sync recovery: `gatt_client_db_sync_cb` + `db_hash_check_cb` decides retry vs full rediscovery.

## Dependencies
- Shared BlueZ stack modules: `att`, `gatt-helpers`, `gatt-db`, `queue`, `util`, Bluetooth UUID helpers.
- Heavily relies on asynchronous ATT request APIs and callback lifecycles.

## Integration Role
Central client-side GATT transport/model synchronization layer reused by multiple higher-level profiles (CCP/CSIP and others) through stable API in `gatt-client.h`.

## Risks
- High complexity and many async paths; cancellation and refcount correctness are critical.
- Several behaviors depend on strict ATT/GATT sequencing (CCC writes, prepare-write sessions); misuse can cause stuck or canceled operations.
- Clone propagation of ready/service-changed callbacks adds hidden coupling to parent client lifetime.

## Study Notes
- Implements robust-caching related behavior by comparing local and remote DB hash before retrying failed requests.
- Supports multi-handle notifications (`BT_ATT_OP_HANDLE_NFY_MULT`) and feature-negotiated read-multiple variant.
- Long write queue explicitly prevents interleaving prepared writes to avoid corruption.
