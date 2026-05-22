# Research: `sources/base-system/bluez/src/shared/att.c`

## Purpose
Core shared ATT bearer engine for BlueZ. It manages ATT channels (fixed and EATT), queues outgoing operations, enforces request/indication sequencing, performs timeout handling, dispatches incoming PDUs to registered handlers, and handles security escalation, signature verification, and disconnect cleanup.

## Important Symbols / Configuration
- Core objects:
  - `struct bt_att`: global bearer state, queues, callbacks, crypto/signing info.
  - `struct bt_att_chan`: per-channel socket/io, MTU, pending req/ind/db-sync op state.
  - `struct att_send_op`: queued or pending operation with callback/destroy/timeout metadata.
- Queue model:
  - global `req_queue`, `ind_queue`, `write_queue`
  - per-channel `chan->queue`
  - prioritization in `pick_next_send_op` (channel queue -> write -> req -> ind).
- I/O loops: `can_write_data` (send + pending/timeout bookkeeping), `can_read_data` (decode + dispatch).
- Response pipeline: `handle_rsp`, `handle_conf`, `handle_error_rsp`.
- Security flow: `change_security` auto-upgrades on auth/encryption errors.
- DB out-of-sync special path: pending op moved to `pending_db_sync`, resumed via `bt_att_resend`.

## Dependencies
- Shared infra: `io`, `queue`, `timeout`, `util`, `crypto`.
- Bluetooth socket and L2CAP APIs.
- Protocol constants/types from `att.h`/`att-types.h`.

## Integration Role
- Fundamental transport layer used by `gatt-client.c`, `gatt-server.c`, device code, peripheral stack, attrib legacy wrapper, tools, and many unit tests.
- Provides callback-based ATT request/reply abstraction with optional signed write support.

## Risks / Observations
- `bt_att_register_exchange` error path frees `att` instead of the newly allocated registration node (`mtu`), likely a serious bug.
- `bt_att_chan_send` returns `op->id` but never assigns it for channel-specific ops, so returned IDs may be zero/unusable.
- `bt_att_set_mtu` / `bt_att_set_security` return boolean but contain `return -ENOTCONN;` branches, which can evaluate as true in C.
- `bt_att_set_retry` stores `op->retry = !retry` (inverted semantics relative to function name).

## Study Notes
- On protocol timeout it forcefully shuts down channel per ATT rules.
- MTU request handling is constrained: MTU exchange is fixed-channel only; MTU requests are rejected for BR/EDR and EATT receive path.
- Notification registration supports wildcard `BT_ATT_ALL_REQUESTS` for command/request tracing.
