# Research: sources/base-system/bluez/tools/btsnoop.c

## Purpose
`btsnoop` is an offline trace utility for BlueZ snoop files. It merges multiple captures and extracts targeted payloads (EIR, LE advertising data, SDP test vectors).

## Important Symbols / Config
- File format structs: `btsnoop_hdr`, `btsnoop_pkt` (big-endian fields).
- `open_btsnoop()` / `create_btsnoop()`: validate/write btsnoop header (`id`, version 1, datalink type).
- `command_merge()`: time-merges up to `MAX_MERGE` input files and rewrites packet flags/opcode mapping.
- `command_extract_eir()`: scans event packets for Extended Inquiry Result (`0x2f`).
- `command_extract_ad()`: extracts LE advertising reports (`LE Meta subevent 0x02`).
- `command_extract_sdp()`: reconstructs SDP L2CAP payload fragments and prints `raw_pdu(...)` templates.
- CLI commands: `--merge`, `--extract --type {eir|ad|sdp}`.

## Dependencies
- `src/shared/btsnoop.h` opcode constants.
- Standard endian conversion and POSIX file I/O.

## Integration Role
- Developer tooling for converting raw captures into reusable test input snippets.
- Helps BlueZ test authors derive scripted SDP scenarios from real captures.

## Risks
- Fixed packet/data buffers (`2048`, `512`) can truncate unusual frames.
- Minimal error recovery: malformed packet sizes generally terminate current operation.
- Merge path assumes input type `1002` and drops unsupported datalink types.

## Study Notes
- Merge rewrites first byte H4 type away and maps direction/opcode into btsnoop flags.
- Extraction routines are protocol-signature based, not full parser stacks.
