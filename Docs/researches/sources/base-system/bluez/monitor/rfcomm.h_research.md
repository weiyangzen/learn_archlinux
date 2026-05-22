# Research: `sources/base-system/bluez/monitor/rfcomm.h`

## Purpose
Defines RFCOMM protocol constants, header/control structures, and field extraction macros used by the RFCOMM decoder.

## Important symbols/config
- Frame constants: `RFCOMM_SABM`, `RFCOMM_DISC`, `RFCOMM_UA`, `RFCOMM_DM`, `RFCOMM_UIH`.
- Extraction macros:
  - `RFCOMM_GET_TYPE`, `RFCOMM_GET_DLCI`, `RFCOMM_GET_CHANNEL`, `RFCOMM_TEST_EA`, etc.
- Packed structures:
  - `rfcomm_hdr`, `rfcomm_cmd`, `rfcomm_mcc`, `rfcomm_msc`, `rfcomm_pn`.
- MCC opcode constants: `RFCOMM_TEST`, `RFCOMM_MSC`, `RFCOMM_RPN`, etc.

## Dependencies
- Requires integer type definitions (`uint8_t`, `uint16_t`).

## Integration role
Shared schema header primarily consumed by `rfcomm.c`, indirectly part of L2CAP upper-layer protocol decode path.

## Risks
- Macro-heavy interface relies on caller discipline for operand types and masking order.

## Study notes
- Packed struct definitions and macros align with on-wire framing; easiest extension point for future RFCOMM subcommand support.

