# Research: sources/base-system/bluez/monitor/emulator.h

## Purpose
Defines monitor-facing emulator test-event command layout.

## Important Symbols / Config
- `#define EMU_SUBCMD_TEST_EVENT 0x00`.
- `struct emu_cmd_test_event { uint8_t subcmd; uint8_t evt; uint8_t data[]; }`.

## Dependencies
- Relies on packed struct layout semantics for wire-format use.

## Integration Role
- Shared descriptor for crafting/parsing emulator-specific control payloads in test/debug workflows.

## Risks
- Flexible array payload requires strict external length handling.

## Study Notes
- Header-only protocol fragment; no implementation in this manifest subset.
