# Research: sources/base-system/bluez/attrib/gatt.c

## Purpose
Implements asynchronous higher-level GATT procedures on top of ATT PDU helpers and `GAttrib` transport: discovery, reads (including long reads), writes (including long/reliable writes), descriptor operations, and SDP record parsing.

## Important symbols/config
- Stateful operation structs with ref/lifetime handling:
  - `discover_primary`, `included_discovery`, `discover_char`, `discover_desc`
  - long transfer helpers: `read_long_data`, `write_long_data`
- Key discovery pipelines:
  - primary services via `encode_discover_primary` + callbacks (`primary_all_cb`, `primary_by_uuid_cb`)
  - included services via `find_included*` and UUID resolution fallback reads
  - characteristics via iterative `READ_BY_TYPE`
  - descriptors via iterative `FIND_INFO`
- Read/write behavior:
  - `gatt_read_char` auto-switches to blob reads when response fills MTU.
  - `gatt_write_char` chooses direct write request vs prepare/execute long write path.
  - `gatt_reliable_write_char` exposes prepare-write primitive; `gatt_execute_write` finalizes.
- SDP parsing:
  - `gatt_parse_record` extracts service class UUID + ATT range/PSM from SDP protocol lists.

## Dependencies
- `att.h` encode/decode API, `gattrib.h` async request layer, BlueZ UUID/SDP libs, GLib lists/allocs.

## Integration role
Core orchestration layer used by `gatttool` modes and interactive commands to perform meaningful GATT tasks without manual ATT packet assembly.

## Risks
- Long write path stores raw `attrib` pointer in `write_long_data` without taking a `g_attrib_ref`, creating potential lifetime risk if caller drops the object mid-operation.
- Heavy callback chaining/reuse of request IDs is efficient but complex; mistakes can surface as hard-to-debug async ordering issues.
- Multiple loop-protection checks (`last < start`, overflow guards) indicate prior infinite-loop hazards if peer replies are malformed.

## Study notes
This is the highest-value file for understanding operation flow: it translates low-level ATT primitives into user-visible GATT procedures.
