# Research: `sources/base-system/bluez/monitor/sdp.h`

## Purpose
Declares the SDP decoder entrypoint for L2CAP payload handling.

## Important symbols/config
- `void sdp_packet(const struct l2cap_frame *frame);`

## Dependencies
- Requires `struct l2cap_frame` definition from `l2cap.h` in users.

## Integration role
Used by `l2cap.c` to route PSM 0x0001 traffic into SDP-specific parsing.

## Risks
- Very thin interface; version mismatch with `l2cap_frame` layout would break decoder expectations.

## Study notes
- All substantive SDP schema/logic lives in `sdp.c`; this header is a focused bridge declaration.

