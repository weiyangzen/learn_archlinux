# Research: sources/base-system/bluez/attrib/gatttool.c

## Purpose
Implements the non-interactive `gatttool` CLI: argument parsing, connection bootstrap, operation dispatch (discover/read/write/descriptor/listen), and result printing.

## Important symbols/config
- Global option state: adapter/device, addr type, security level, handle range, UUID, MTU/PSM, command flags.
- Dispatch model:
  - `operation` function pointer selected from CLI flags.
  - `connect_cb` creates `GAttrib` and starts selected operation.
- Implemented operations:
  - service/characteristic/descriptor discovery
  - read by handle or UUID
  - write command / write request
  - passive listen for notifications/indications
- Parsing groups:
  - main transport options
  - GATT command options
  - start/end/uuid parameters
  - handle/value read-write parameters

## Dependencies
- GLib option parser/main loop, BTIO transport, ATT/GATT helper layers (`att.c`, `gattrib.c`, `gatt.c`), Bluetooth utility libs.

## Integration role
Primary command-line entry point for scripted and one-shot GATT diagnostics over LE or ATT-over-BR/EDR.

## Risks
- `characteristics_write` passes `value` as destroy callback data to `gatt_write_cmd` and also frees it immediately, which can lead to double-free/use-after-free behavior.
- `connect_cb` does not early-return after connection error reporting, so later dereferences/BTIO queries may execute in an error state.
- Multiple global flags/options make command behavior sensitive to parsing combinations.

## Study notes
Useful for understanding user-facing behavior and output formatting; protocol heavy lifting is delegated to `gatt.c` and `att.c`.
