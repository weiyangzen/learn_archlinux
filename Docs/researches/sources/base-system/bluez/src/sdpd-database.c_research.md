# Research: sources/base-system/bluez/src/sdpd-database.c

## Purpose
Maintains in-memory SDP service database, access control mapping, and socket-indexed collectability metadata.

## Important symbols/config
- Databases: `service_db` (records), `access_db` (record-owner bdaddr), `socket_index` (record-to-socket map).
- APIs: `sdp_record_add/find/remove`, `sdp_get_record_list`, `sdp_check_access`, `sdp_next_handle`.
- Cleanup helpers: `sdp_svcdb_reset`, `sdp_svcdb_collect`, `sdp_svcdb_collect_all`, `sdp_svcdb_set_collectable`.
- Sort/comparison: `record_sort`, `access_sort`, `compare_indices`.

## Dependencies
- BlueZ SDP list/record APIs and address helpers.

## Integration role
Backs all SDP request handlers and server operations with mutable record storage and per-client lifecycle cleanup.

## Risks
- Uses sorted linked lists and linear scans; scale limits are acceptable for classic SDP usage but not high-cardinality workloads.
- Ownership assumptions are strict: callers must free record payloads after removal in specific flows.

## Study notes
- Access logic permits record visibility when owner is `BDADDR_ANY` or requester is `BDADDR_ANY`.
- Handle allocation starts at `0x10000`, avoiding reserved low handle range.
