# Research: sources/base-system/bluez/src/shared/gatt-server.c

## Purpose
Implements ATT server behavior over a `gatt_db`: parses incoming ATT requests, checks permissions/security, performs DB reads/writes (including async callbacks), and emits responses/errors/notifications/indications.

## Important symbols/config
- Core object: `bt_gatt_server` with registered ATT handler IDs and prep-write queue.
- Constants: `DEFAULT_MAX_PREP_QUEUE_LEN` (30), `NFY_MULT_TIMEOUT` (10ms aggregation window).
- Async op structs: `async_read_op`, `async_write_op`, `read_mult_data`, `prep_write_data`, `exec_data`.
- Authorization hook: `bt_gatt_server_set_authorize` (per-request handle/opcode gate).

## Key behavior
- Registers handlers for MTU, read variants, write variants, find-info/type, prepare/execute write, signed write cmd.
- Permission evaluation (`check_permissions`) enforces ATT read/write bits plus security level and minimum encryption key size.
- Supports read-by-type/group-type and find-info response encoding with MTU truncation rules.
- Prepare/Execute write pipeline stores fragments, optionally validates reliable write support via characteristic extended props, and commits sequentially.
- Notification path supports single or aggregated Handle Value Notification Multiple buffering.

## Dependencies
- Tight coupling with `gatt-db` APIs, ATT channel send/register APIs, queue/timeout utilities, UUID helpers.

## Integration role
Primary bridge from transport ATT traffic to database semantics in BlueZ local GATT server implementations.

## Risks / edge cases
- Aggregated notifications can flush due to timeout/size boundary; timing-sensitive behavior may affect client expectations.
- Prepare/Execute write correctness depends on queued fragment ordering and attribute callback behavior.
- Error paths are complex; wrong opcode/handle on error response can break interoperability.
- Permission checks are runtime-toggleable (`bt_gatt_server_set_permissions`), creating potential accidental bypass in test-like setups.

## Study notes
- Follow one request end-to-end (e.g. Write Req or Read Multiple) to understand error handling and async completion lifetimes.
- Handler registration IDs are all unregistered in destructor; missing one would leak protocol hooks.
