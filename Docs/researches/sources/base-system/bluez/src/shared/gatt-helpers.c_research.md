# Research: sources/base-system/bluez/src/shared/gatt-helpers.c

## Purpose
Implements client-side GATT procedure helpers on top of ATT: MTU exchange, primary/secondary/included service discovery, characteristic/descriptor discovery, and generic Read By Type scans with result collation/iteration helpers.

## Important symbols/config
- Result container: `bt_gatt_result` linked list with `opcode`, `data_len`, and PDU payload copies.
- Operation state: `bt_gatt_request` (handle range, UUID, callback, refcount, pending ATT id).
- Iterators: `bt_gatt_iter_next_*` decode raw response sets into typed records.
- Error processing: `process_error()` extracts ATT error code from Error Response PDU.

## Key behavior
- Multi-PDU discovery loops update `start_handle` from last returned handle and reissue ATT requests until range complete.
- Includes special handling for included services with 128-bit UUIDs via follow-up `READ_REQ` per item when needed.
- Guards against infinite loops by validating monotonic handle progression (`last_handle < previous start` => failure).
- `discovery_op_complete` treats ATT `ATTRIBUTE_NOT_FOUND` as success if partial results were already collected.

## Dependencies
- `bt_att_send/cancel`, ATT opcodes, UUID conversion helpers, and shared allocation/util primitives.

## Integration role
Provides a reusable procedural layer for GATT clients (`gatt-client` users), minimizing repeated ATT-level loop/parse logic and exposing normalized iterator-based consumption.

## Risks / edge cases
- Behavior depends on remote device response conformance (data-length checks are strict).
- Partial successes and ATT error-code semantics require callers to inspect both `success` and result presence.
- Read-by-type helper returns `bool` (not request object), making cancellation/lifetime different from discovery APIs.

## Study notes
- Trace one full path: `bt_gatt_discover_primary_services` -> callback loop -> `result_append` -> iterator decode.
- Iterator functions encode assumptions about response opcode/data widths; these are key for debugging parser mismatches.
