# Research: sources/base-system/bluez/tools/parser/hcrp.c

## Purpose
`hcrp.c` parses Hardcopy Cable Replacement Protocol messages (control channel semantics such as credit and status operations).

## Important symbols and config
- PID and status mappers: `pid2str`, `status2str`.
- Entry point: `hcrp_dump` reads PID/TID/length, direction-aware status, optional credit fields, and raw payload.

## Dependencies
- `parser.h` utilities.
- Reached from `l2cap.c` when SDP protocol resolves to `SDP_UUID_HARDCOPY_CONTROL_CHANNEL`.

## Integration role
Provides human-readable control-plane traces for Bluetooth printing/hardcopy sessions.

## Risks
- Assumes fixed common header fields exist.
- Only selected PIDs get extra field decoding; remaining payload is raw.

## Study notes
- Credit field is decoded asymmetrically for request (`PID 0x0001` outbound) and response (`PID 0x0002` inbound).
