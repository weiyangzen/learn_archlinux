# Research: sources/base-system/bluez/emulator/serial.h

## Purpose
Header for serial-transport emulator endpoint creation and teardown.

## Important Symbols / Config
- `enum serial_type`: BREDRLE, BREDR, LE, AMP.
- API: `serial_open`, `serial_close`.

## Dependencies
- `stdint.h` for enum-associated values and IDs in implementation.

## Integration Role
Consumed by `main.c` to enable `-S` serial emulation mode.

## Risks
- Interface is minimal; no runtime introspection for generated PTY path.

## Study Notes
- PTY path is currently emitted via stdout from implementation.
