# Research: `sources/base-system/bluez/profiles/scanparam/scpp.c`

## Purpose
Implements a reusable Scan Parameters Client Profile (SCPP) helper object for legacy/attribute-based BlueZ code paths. It manages discovery, CCC setup, refresh notifications, and writing scan interval/window values.

## Important Symbols And Config
- `struct bt_scpp` fields:
  - lifetime: `ref_count`
  - transport/context: `GAttrib *attrib`, `struct gatt_primary *primary`
  - config: `interval`, `window`
  - discovered handles: `iwhandle`, `refresh_handle`
  - runtime ops: `refresh_cb_id`, `struct queue *gatt_op` (pending op ids)
- Constants:
  - characteristic UUIDs `0x2A4F` and `0x2A31`.
  - defaults `SCAN_INTERVAL=0x0060`, `SCAN_WINDOW=0x0030`.
  - refresh trigger `SERVER_REQUIRES_REFRESH=0x00`.
- Lifecycle/public API:
  - creation/refcount: `bt_scpp_new`, `bt_scpp_ref`, `bt_scpp_unref`
  - binding: `bt_scpp_attach`, `bt_scpp_detach`
  - config setters: `bt_scpp_set_interval`, `bt_scpp_set_window`
- GATT flow helpers:
  - discovery wrappers `discover_char`, `discover_desc`
  - async write wrapper `write_char`
  - callbacks: `iwin_discovered_cb`, `refresh_discovered_cb`, `discover_descriptor_cb`, `ccc_written_cb`, `refresh_value_cb`.

## Dependencies
- GLib and old BlueZ ATT/GATT client APIs: `glib.h`, `attrib/gattrib.h`, `attrib/gatt.h`, `attrib/att.h`.
- BlueZ utilities and queue: `src/shared/util.h`, `src/shared/queue.h`.
- Logging and Bluetooth UUID helpers.

## Integration Role
- Acts as a client-side utility around a known primary service range (`gatt_primary`).
- On attach:
  - discovers (or reuses cached) interval-window characteristic handle and writes current params.
  - discovers (or reuses cached) refresh characteristic, finds CCC descriptor, enables notifications, registers notify callback.
- On refresh notify with trigger `0x00`, reissues scan-parameter write.
- Tracks asynchronous ATT request IDs so detach can cancel outstanding operations.

## Risks / Edge Cases
- `refresh_value_cb` reads `pdu[3]` with no explicit PDU length validation.
- `iwin_discovered_cb` assumes `chars` contains at least one entry (`chars->data`) when status is success.
- `discover_descriptor_cb` assumes first descriptor is CCC; valid for expected service layout but fragile if peer is malformed.
- Interval/window setters have TODO range validation; invalid values can be staged.

## Study Notes
- This file represents older BlueZ abstraction style (`GAttrib`) compared with daemon plugin in `scan.c`.
- Good example of BlueZ async callback chaining for characteristic -> descriptor -> CCC write -> notify registration.
- `gatt_op` queue is strictly for cancellation bookkeeping; queue entries are async request IDs.
