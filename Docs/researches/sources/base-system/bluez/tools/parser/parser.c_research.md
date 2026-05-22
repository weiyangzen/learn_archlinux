# Research: `sources/base-system/bluez/tools/parser/parser.c`

## Purpose
Provides parser runtime core: initialization, lightweight connection/protocol lookup tables, frame reassembly storage, and generic raw/ascii/hex/ext dump primitives.

## Important Symbols / Config
- Global `struct parser_t parser`: runtime flags, filters, defaults, and output descriptors.
- `init_parser(...)`: normalizes flags (forces dump type for raw mode) and stores run configuration.
- Protocol mapping table (`PROTO_TABLE_SIZE=20`): `set_proto(...)`, `get_proto(...)`.
- Frame accumulation table (`FRAME_TABLE_SIZE=20`): `add_frame(...)`, `del_frame(...)`.
- Per-frame metadata helpers: `get_opcode/set_opcode`, `get_status/set_status`.
- Output functions: `ascii_dump`, `hex_dump`, `ext_dump`, `raw_ndump`, `raw_dump`.

## Dependencies
- Internal: `parser.h`, `rfcomm.h` (for `RFCOMM_PSM`).
- libc: allocation (`malloc/free`), formatting, memory ops.

## Integration Role
- Shared utility backend used by every protocol decoder in this parser module set.
- Maintains cross-packet/cross-protocol state required by RFCOMM subprotocols (OBEX/PPP/SAP) and SDP-driven protocol resolution.

## Risks / Edge Cases
- Fixed small table sizes (20 entries each) can silently drop mappings/state under busy multiplexed captures.
- No locking; assumes single-threaded decode path.
- Reassembly growth is unbounded per tracked entry until consumer drains/overwrites.
- `set_proto` ignores low PSMs `<0x1000` unless RFCOMM channel is involved; this is intentional policy but can hide nonstandard captures.

## Study Notes
- `get_proto` supports both exact `(handle,psm,channel)` and default entries with `handle==0`.
- Dump-format switch is centralized via `parser.flags & DUMP_TYPE_MASK`.
