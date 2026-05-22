# Research: sources/base-system/bluez/attrib/gatttool.h

## Purpose
Declares small shared utility entry points used by `gatttool.c` and interactive mode implementation.

## Important symbols/config
- `interactive(...)`: interactive REPL entry point.
- `gatt_connect(...)`: BTIO connection helper for LE/BR-EDR ATT transports.
- `gatt_attr_data_from_string(...)`: hex-string to byte-array conversion utility.

## Dependencies
- GLib `GIOChannel`, BTIO callback type `BtIOConnect`, and standard fixed-width integer types.

## Integration role
Acts as minimal cross-file interface glue between CLI front-end and connection/utility implementations in `interactive.c` and `utils.c`.

## Risks
- Very thin header; risks largely come from implementation behavior in referenced `.c` files.

## Study notes
Most practical details live in `utils.c` and `interactive.c`; this file only exposes shared signatures.
