# Research: sources/base-system/bluez/tools/parser/att.c

## Purpose
`att.c` decodes Bluetooth ATT (Attribute Protocol) PDUs (mostly GATT-over-ATT) into human-readable traces for BlueZ parser tooling.

## Important symbols and config
- Opcode/error/UUID constants: `ATT_OP_*`, `ATT_ECODE_*`, `GATT_*` UUID macros.
- String mappers: `attop2str`, `atterror2str`, `uuid2str`.
- PDU decoders per opcode: `att_*_dump` helpers (MTU, Find Info, Read/Write variants, notifications).
- Entry point: `att_dump(int level, struct frame *frm)` dispatches by first opcode byte.
- Uses little-endian conversions repeatedly via `btohs(htons(...))` patterns.

## Dependencies
- `parser.h` utilities: `p_get_u8/u16`, `p_indent`, `raw_dump`, `hex/raw printers`.
- Called from `l2cap.c` for CID `0x04` and PSM `0x1f` paths.

## Integration role
Acts as the ATT/GATT layer parser between L2CAP payload extraction and terminal output. It is protocol-focused, stateless, and consumes bytes directly from `frame`.

## Risks
- Several loops assume well-formed lengths; malformed lengths can desynchronize output parsing.
- `att_signed_write_dump` calculates `value_len = frm->len - 12`; short malformed frames can underflow logic intent.
- Unknown UUIDs/opcodes are printed but not semantically decoded.

## Study notes
- `ATT_OP_READ_RESP` is intentionally raw-dumped (no semantic decode).
- `ATT_OP_READ_BY_GROUP_REQ` reuses `att_read_by_type_req_dump` because wire format matches.
- Good file to understand parser conventions (`p_get_*` consumption + indentation discipline).
