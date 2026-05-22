# Research: `sources/base-system/bluez/tools/parser/rfcomm.h`

## Purpose
Defines RFCOMM constants, control/message codes, bit-manipulation macros, and packed struct layouts for RFCOMM frames plus MCC command payloads, with endian-specific bitfield variants.

## Important Symbols / Config
- Core constants: `RFCOMM_PSM`, control field values (`SABM`, `UA`, `DM`, `DISC`, `UIH`, `UI`).
- MCC types: `PN`, `MSC`, `RPN`, `RLS`, `NSC`, etc.
- Header/length helpers: `SHORT_HDR`, `LONG_HDR`, `SHORT_PAYLOAD_SIZE`, `SET_PF/CLR_PF/GET_PF`.
- Packed frame structs:
  - `address_field`, `short_length`, `long_length`
  - `short_frame_head`, `long_frame_head`
  - MCC and command structs (`mcc_*`, `msc_msg`, `rpn_msg`, `pn_msg`, etc.)
- Endianness branches (`__LITTLE_ENDIAN` vs `__BIG_ENDIAN`) for bitfield ordering.

## Dependencies
- `<endian.h>` and compiler support for packed bitfields.
- Consumed by `rfcomm.c` and parser core.

## Integration Role
- Data contract for RFCOMM decoder reinterpret-casting and field extraction.
- Provides constants reused in parser state logic (`RFCOMM_PSM`) and protocol negotiation decoding.

## Risks / Edge Cases
- Bitfield layout is compiler/ABI sensitive despite endian guards; portability can still be fragile.
- Heavy reliance on packed structs and direct casts can break on strict-alignment architectures.
- Header comments acknowledge ambiguous choices (e.g., some macros marked FIXME).

## Study Notes
- This header is specification-heavy and acts as a protocol schema layer for parser code.
- Includes both low-level frame headers and higher-level MCC command payload definitions in one place.
