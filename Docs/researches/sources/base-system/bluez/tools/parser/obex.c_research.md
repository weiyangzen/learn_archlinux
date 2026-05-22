# Research: `sources/base-system/bluez/tools/parser/obex.c`

## Purpose
Parses OBEX packets over RFCOMM, including command/response correlation, status interpretation, packet fragmentation handling, and header decoding by OBEX header type class.

## Important Symbols / Config
- `opcode2str(uint8_t)`: maps OBEX command/response codes (HTTP-like response namespace included).
- `hi2str(uint8_t)`: maps OBEX header identifiers.
- `parse_headers(...)`: decodes header bodies by class (`Unicode`, `Byte sequence`, `1-byte`, `4-byte`).
- `obex_dump(...)`: top-level parser with `add_frame()` reassembly and per-DLCI status/opcode tracking via `get_opcode/set_opcode` and `get_status/set_status`.
- `parser.flags & DUMP_VERBOSE`: enables extra status explanation line.

## Dependencies
- Internal parser APIs: `parser.h` (`p_get_u*`, raw dump helpers, indentation, frame reassembly state).
- Shared per-connection state from parser core (`handle`, `dlci`, opcode/status table).

## Integration Role
- Invoked by RFCOMM parser when protocol mapping resolves RFCOMM channel to OBEX UUID.
- Uses stream reassembly to cope with packet boundaries that do not align with OBEX message boundaries.

## Risks / Edge Cases
- Length checks are present but defensive behavior is partial (returns early, leaves buffered state to future packets).
- Header length subtraction (`p_get_u16(...) - 3`) assumes valid length prefix; malformed short lengths can underflow semantically.
- Relies on previous opcode/status memory per DLCI; if state was evicted or mixed, response labeling can be misleading.

## Study Notes
- Command vs response classification is inferred from opcode bit ranges and preserved prior opcode context.
- Continuation status (`0x10`) is surfaced explicitly for multi-step transfer traces.
