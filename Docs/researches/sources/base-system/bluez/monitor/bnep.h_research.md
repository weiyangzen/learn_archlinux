# Research: sources/base-system/bluez/monitor/bnep.h

## Purpose
Declares BNEP decoder entrypoint for monitor integration.

## Important Symbols / Config
- `void bnep_packet(const struct l2cap_frame *frame);`

## Dependencies
- Expects `struct l2cap_frame` from monitor L2CAP parser.

## Integration Role
- Imported by protocol dispatch code to decode BNEP payloads.

## Risks
- Single-function API, no explicit context object; extension requires source edits.

## Study Notes
- All protocol subtype logic is encapsulated in `bnep.c` tables.
