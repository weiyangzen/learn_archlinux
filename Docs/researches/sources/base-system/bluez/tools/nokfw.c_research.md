# Research: `sources/base-system/bluez/tools/nokfw.c`

## Purpose
Offline Nokia Bluetooth firmware analyzer that parses packetized binary blobs and prints decoded command summaries.

## Important Symbols / Config
- Packet model:
  - `struct neg_cmd` for negotiation packets.
  - `struct alive_pkt` for alive packets.
- `print_cmd(opcode, buf, plen)`: opcode-to-human-readable decoder for selected vendor commands.
- `analyze_memory(buf, len)`: walks length-prefixed records (`pkt_len`, `pkt_type`) and dispatches decode.
- CLI: accepts one or more firmware files; supports `--version`, `--help`.

## Dependencies
- POSIX file APIs (`open`, `fstat`, `mmap`, `munmap`).
- Standard C runtime only.

## Integration Role
- Developer diagnostic tool for reverse engineering / validating Nokia firmware command streams used by Bluetooth stack bring-up.

## Risks / Caveats
- Parser trusts internal packet lengths; malformed input can cause early abort or misleading output.
- Command decode table is incomplete and vendor-specific.
- No bounds checks inside per-opcode field interpretation beyond top-level packet slicing.

## Study Notes
- Add new opcode decoding in `print_cmd` when expanding hardware coverage.
- Keep packet format assumptions aligned with actual firmware transport framing.
