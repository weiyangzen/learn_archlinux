# Research: sources/base-system/bluez/doc/btsnoop-protocol.rst

## Purpose
Specifies BTSnoop/Monitor recording and transport formats consumed by btmon, including opcode taxonomy, TTY framing, and extensible header fields.

## Important symbols/config
- Opcode table (`BTSNOOP_OPCODE_*`) covering controller lifecycle, HCI packet directions/types, control channel packets, ISO TX/RX, diagnostics, and logging.
- TTY packet header struct: `data_len`, `opcode`, `flags`, `hdr_len`, `ext_hdr[]`.
- Extended header type IDs:
  - Drop counters for command/event/ACL/SCO paths.
  - Type 8 32-bit timestamp (1/10 ms).

## Dependencies
- `src/shared/btsnoop.h` numeric consistency.
- btmon/btsnoop parser assumptions for little-endian framing.

## Integration role
Low-level format contract allowing reliable capture interchange and parser implementation across tooling.

## Risks
- Unknown extension types require robust skipping logic.
- Incorrect `hdr_len` handling can desynchronize payload parsing.
- Transport-specific assumptions (implicit index on single TTY) can cause ambiguity in multi-device contexts.

## Study notes
- Sorting extension fields by increasing type is required for forward compatibility.
- Good provenance for distinguishing control-plane vs data-plane packet records in trace files.
