# Research: sources/base-system/bluez/tools/parser/hidp.c

## Purpose
`hidp.c` decodes HIDP transaction header nibbles into operation classes and parameters, then emits remaining bytes.

## Important symbols and config
- Decoders: `type2str`, `result2str`, `operation2str`, `report2str`, `protocol2str`.
- Entry point: `hidp_dump` interprets first byte by high nibble and low-bit subtype, prints `HIDP: <type>: <param>`.

## Dependencies
- `parser.h` parser helpers.
- Routed from `l2cap.c` for PSM `0x11` and `0x13`.

## Integration role
A compact HID control/data parser used in Bluetooth HID trace inspection.

## Risks
- Header-only semantic decode; payload structure remains raw.
- Unknown nibble combinations are mapped to reserved/default strings.

## Study notes
- High nibble determines transaction class; low bits are interpreted contextually by class.
- Good example of nibble-driven protocol decoding style in this parser suite.
