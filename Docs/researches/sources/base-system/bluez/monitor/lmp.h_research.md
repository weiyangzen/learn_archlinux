# Research: `sources/base-system/bluez/monitor/lmp.h`

## Purpose
Declares monitor interfaces for LMP packet decoding and decoder coverage introspection.

## Important symbols/config
- `void lmp_packet(const void *data, uint8_t size, bool padded);`
- `void lmp_todo(void);`

## Dependencies
- Relies on fixed-width integer types and `bool` availability from include context.

## Integration role
Included by monitor entry and packet-processing modules that need BR/EDR LMP decode support or TODO listing.

## Risks
- Similar to `ll.h`, `bool` type dependency is implicit.

## Study notes
- `lmp_todo` output is a practical indicator of current decode completeness.

