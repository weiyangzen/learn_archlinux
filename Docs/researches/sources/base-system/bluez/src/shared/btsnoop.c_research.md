# Research: sources/base-system/bluez/src/shared/btsnoop.c

## Purpose
Implements BTSnoop log file read/write utilities for HCI and monitor streams, including optional Apple PacketLogger parsing and rotating output files.

## Important Symbols and Config
- `struct btsnoop`: runtime state (`fd`, format, rotation counters, PKLG flags, abort state).
- File format structs: `btsnoop_hdr`, `btsnoop_pkt`, `pklg_pkt`.
- APIs: `btsnoop_open`, `btsnoop_create`, `btsnoop_write[_hci|_phy]`, `btsnoop_read_hci`.
- Rotation: `btsnoop_rotate` keyed by `max_size`/`max_count`.
- Time conversion uses BTSnoop epoch offset (`0x00E03AB44A676000`, Jan 1 2000 reference logic).

## Dependencies
- C library/syscalls: `open/read/write/lseek/close`, endian helpers, file path operations.
- Shared BlueZ contract from `src/shared/btsnoop.h` constants and opcode values.

## Integration Role
Low-level capture/ingest component for tools or daemons that persist Bluetooth traffic and replay/import packet traces across supported formats (`HCI`, `MONITOR`, `SIMULATOR`, plus PKLG compatibility).

## Risks
- Partial read/write handling is minimal; many paths only check `< 0`, not short writes.
- `btsnoop_read_phy` is stubbed (`false`), so PHY replay path is incomplete.
- `aborted` hard-fails future reads after malformed packet or read size mismatch.
- Single-index behavior in HCI format rejects packets from other controllers.

## Study Notes
- PKLG endian variants are auto-detected by header signature pattern.
- Opcode-to-flags and flags-to-opcode translation is central to HCI/monitor conversion correctness.
- Rotation naming pattern is `<path>.<counter>` with optional eviction of oldest files.
