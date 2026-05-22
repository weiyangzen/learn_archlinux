# Research: sources/base-system/bluez/tools/parser/bpa.c

## Purpose
`bpa.c` parses a compact vendor packet format used when manufacturer-specific HCI vendor data is interpreted as BPA.

## Important symbols and config
- Convenience macros: `BPA_U8/U16/U32` for endian-safe reads.
- Entry point: `bpa_dump` reads fixed fields (`id`, `num`, `len`, `status`, `time`, `channel`) then raw-dumps remaining bytes.

## Dependencies
- `parser.h` primitives.
- Invoked from `hci.c` vendor path when manufacturer ID equals `12`.

## Integration role
Provides lightweight decode for a specific vendor data format; otherwise vendor payloads would remain opaque.

## Risks
- Assumes fixed header structure and enough remaining bytes.
- No semantic parsing beyond top-level fields.

## Study notes
- Useful mainly as a manufacturer-specific hook pattern rather than protocol-complete parser.
