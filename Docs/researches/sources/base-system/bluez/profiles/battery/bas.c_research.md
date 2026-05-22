# Research: `sources/base-system/bluez/profiles/battery/bas.c`

## Purpose
Implements a low-level Battery Service (BAS) GATT helper (`struct bt_bas`) for classic BlueZ `GAttrib`/ATT flow. It discovers the battery characteristic and CCC descriptor, reads initial value, enables notifications, and logs updates.

## Important symbols and configuration
- `struct bt_bas`:
  - Core state: `attrib`, `primary`, `handle`, `ccc_handle`, registration id `id`, pending ops queue `gatt_op`, refcount.
- `struct gatt_request`:
  - Tracks async ATT/GATT request id + `bt_bas` lifetime + callback user data.
- Request helpers:
  - `create_request`, `set_and_store_gatt_req`, `destroy_gatt_req`.
  - Wrappers: `write_char`, `read_char`, `discover_char`, `discover_desc`.
- Notification/read parsing constants:
  - `ATT_NOTIFICATION_HEADER_SIZE` = 3
  - `ATT_READ_RESPONSE_HEADER_SIZE` = 1
- Discovery/enable pipeline:
  - `bas_discovered_cb` -> `discover_descriptor_cb` -> `ccc_read_cb` -> `write_ccc` -> `ccc_written_cb` -> `g_attrib_register(... ATT_OP_HANDLE_NOTIFY ...)`.
- Lifecycle API:
  - `bt_bas_new`, `bt_bas_ref`, `bt_bas_unref`, `bt_bas_attach`, `bt_bas_detach`.

## Dependencies
- BlueZ ATT/GATT legacy APIs: `attrib/gattrib.h`, `attrib/att.h`, `attrib/gatt.h`.
- BlueZ shared utils/queue: `src/shared/util.h`, `src/shared/queue.h`.
- Logging and UUID helpers: `src/log.h`, `bluetooth/uuid.h`.
- Requires a valid discovered primary service (`struct gatt_primary`) passed into `bt_bas_new`.

## Integration role
- Serves as a reusable battery-client primitive used by higher-level profile code that still uses `GAttrib` transport.
- Encapsulates asynchronous GATT operation tracking and cancellation via queue + `g_attrib_cancel` in detach.
- Provides attach/detach boundary for connection lifecycle without exposing internal request bookkeeping.

## Risks and edge cases
- `notification_cb` and `read_value_cb` index PDU directly and do not validate `len`; malformed short PDUs could read out of bounds.
- `discover_descriptor_cb` assumes descriptor list is non-empty and first element is CCC; no explicit null/shape validation.
- Error log text in `ccc_written_cb` says "Scan Refresh" though context is battery CCC (likely copy/paste noise).
- Operation wrappers do not guard against request id `0` failure from `gatt_*` functions before queue insertion.

## Study notes
- Memory/lifetime strategy is explicit: every async op gets a `gatt_request` owning a `bt_bas_ref`; completion/cancel path converges through `destroy_gatt_req`.
- `bt_bas_attach` is idempotent for already discovered characteristic (`handle > 0`) and only starts discovery once.
- `bt_bas_detach` unregisters notification callback, cancels in-flight ops, and drops `attrib`; this is the key disconnect cleanup path.
