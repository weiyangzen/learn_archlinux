# Research: sources/base-system/bluez/profiles/input/hog-lib.c

## Purpose
Core HID-over-GATT (HoG) runtime library for BlueZ LE input devices. It discovers HID GATT structure, manages reports/notifications, bridges to UHID, and coordinates related services (DIS/BAS/Scan Parameters).

## Important Symbols And Behavior
- Primary state types:
  - `struct bt_hog`: object lifecycle, GATT/UHID state, report list, pending GATT ops, subservice instances.
  - `struct report`: per-report handles, type/id, CCC handle, cached value, notify subscription id.
  - `struct gatt_request`: tracks outstanding GATT operation IDs for cancellation/order.
- GATT op framework:
  - Wrappers: `read_char`, `write_char`, `discover_desc`, `discover_char`, `discover_primary`, `find_included`.
  - Queue/cancellation logic in `hog->gatt_op`, `remove_gatt_req`, `cancel_gatt_req`.
  - `read_report_map` intentionally runs after all pending ops to ensure report IDs are known before UHID starts issuing set/get report.
- Report discovery and routing:
  - `char_discovered_cb`, `discover_report_cb`, `report_reference_cb`, `discover_external_cb`, `external_report_reference_cb`.
  - Input notifications via CCC enable and `report_value_cb -> bt_uhid_input`.
- UHID bridge:
  - `uhid_create`, `uhid_destroy`, event handlers `start_flags`, `forward_report`, `get_report`, `set_report`.
  - Numbered report handling determined by UHID device flags and propagated into `report->numbered`.
- Protocol details:
  - Reads HID Information (`HOG_INFO_UUID`) and Protocol Mode (`HOG_PROTO_MODE_UUID`), attempts to switch Boot -> Report mode.
  - Control point writes via `bt_hog_set_control_point`.
- Caching and reconnection optimization:
  - Optional report-map cache in `gatt_db` (`db_report_map_*` callbacks).
  - On reconnect, re-registers notify handlers and replays UHID queued requests.
- Multi-instance support:
  - Handles multiple HOG services and included services through `instances` list and recursive attach/detach/send behavior.

## Dependencies
- BlueZ shared internals: UHID, ATT/GATT DB/client helpers, queue/util/log.
- Legacy `GAttrib`/`attrib/gatt.h` APIs plus `gatt_db` abstractions.
- Linked profile helpers: Scan Parameters (`scpp`), Device Information (`dis`), Battery (`bas`).

## Integration Role
Provides the heavy-lifting library used by `hog.c` profile plugin. `hog.c` handles service-level policy and lifecycle while `hog-lib.c` performs protocol-level discovery, I/O, and UHID mediation.

## Risks
- High asynchronous complexity (discover/read/write/notify + queue + recursion over instances) increases race/cancellation risk.
- Mixed old/new GATT abstractions (`GAttrib` and `gatt_db`) can produce subtle state divergence.
- Error propagation to UHID replies relies on correct status mapping; malformed or timed-out ATT paths can degrade input behavior.
- Recursive instance handling and dynamic service discovery increase memory/lifecycle leak risk if future edits miss detach/unref symmetry.

## Study Notes
- Start debugging from `bt_hog_attach` and follow to `char_discovered_cb` to map discovery flow.
- For report failures, inspect `find_report_by_rtype`, numbered-report flags, and whether report references were fully read.
- For reconnect latency, examine cache path (`report_map_attr`) versus full report-map read path.
