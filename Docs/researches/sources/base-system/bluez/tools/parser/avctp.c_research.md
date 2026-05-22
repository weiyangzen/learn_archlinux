# Research: sources/base-system/bluez/tools/parser/avctp.c

## Purpose
`avctp.c` decodes AVCTP transport headers and forwards AVRCP payloads when the profile UUID matches remote-control PIDs.

## Important symbols and config
- Packet type mapper: `pt2str` (Single/Start/Cont/End semantics via header bits).
- Entry point: `avctp_dump(int level, struct frame *frm, uint16_t psm)`.
- AVCTP header extraction: transaction label, packet type, command/response bit, PID.

## Dependencies
- `parser.h` for byte reads and output.
- `sdp.h` constants (`SDP_UUID_AV_REMOTE`, `SDP_UUID_AV_REMOTE_TARGET`).
- Calls `avrcp_dump` for recognized AVRCP PID; otherwise `raw_dump`.

## Integration role
Sits between L2CAP and AVRCP parser. It decides whether payload is AVRCP control/browsing and performs the bridge call.

## Risks
- Minimal validation on payload length before reading AVCTP header.
- Unknown/other PIDs are not decoded further.

## Study notes
- `psm == 23` maps to AVCTP control and others (notably 27) to browsing labels in output.
- Very small file, high fan-out significance because it gates all AVRCP decode.
