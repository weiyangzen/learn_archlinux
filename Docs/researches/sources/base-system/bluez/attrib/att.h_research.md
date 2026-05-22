# Research: sources/base-system/bluez/attrib/att.h

## Purpose
Declares ATT protocol constants and PDU encode/decode helpers for virtually all core ATT procedures.

## Important symbols/config
- Opcode constants: `ATT_OP_*` (MTU exchange, read/write variants, notifications/indications, signed write).
- ATT error constants: `ATT_ECODE_*` plus app-level `IO/TIMEOUT/ABORTED`.
- Limits/defaults: `ATT_MAX_VALUE_LEN`, `ATT_DEFAULT_L2CAP_MTU`, `ATT_DEFAULT_LE_MTU`, `ATT_SIGNATURE_LEN`.
- Data carriers:
  - `struct att_data_list { num, len, data }`
  - `struct att_range { start, end }`
- API families:
  - Request/response encode/decode (`enc_*`, `dec_*`)
  - Utility conversion (`att_ecode2str`, list alloc/free)
  - Signed write helpers using `struct bt_crypto` + CSRK/sign counter.

## Dependencies
- BlueZ UUID types (`bt_uuid_t`), GLib list (`GSList`), and shared crypto (`src/shared/crypto.h`).

## Integration role
This is the protocol boundary used by higher-level components (`gatt.c`, tooling) to build outgoing ATT PDUs and parse inbound replies/events.

## Risks
- API assumes callers provide adequately sized output buffers; many functions rely on external MTU discipline.
- Large surface area increases risk of subtle opcode/length mismatches if used incorrectly.

## Study notes
Most higher layers are thin orchestration over these primitives; correctness of lengths/opcodes here is foundational for all attribute operations.
