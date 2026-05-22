# Research: sources/base-system/bluez/monitor/avctp.h

## Purpose
Header for the AVCTP monitor parser entrypoint.

## Important Symbols and Structures
- `void avctp_packet(const struct l2cap_frame *frame);`

## Dependencies
- Depends on caller context for `struct l2cap_frame` definition and payload initialization.

## Integration Role
- Defines the interface used by higher-level monitor packet decoding when an AVCTP payload is identified.

## Risks and Edge Cases
- No explicit contract notes on frame cursor expectations; misuse by caller could shift parsing offsets.

## Study Notes
- Minimal interface, all protocol complexity remains encapsulated in `avctp.c`.
