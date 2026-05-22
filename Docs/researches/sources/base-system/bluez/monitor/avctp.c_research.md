# Research: sources/base-system/bluez/monitor/avctp.c

## Purpose
`avctp.c` decodes AVCTP frames and AVRCP control/browsing PDUs for monitor output, translating protocol fields into readable media-control semantics.

## Important Symbols and Structures
- `struct avctp_frame`: wraps AVCTP header/PT/PID plus mutable `l2cap_frame` cursor.
- Extensive mapping helpers: `ctype2str`, `subunit2str`, `opcode2str`, `pdu2str`, `event2str`, `error2str`, `charset2str`, etc.
- AVRCP continuation tracking:
  - static `avrcp_continuing { num, size }` manages segmented attribute-response reconstruction.
- PDU handler registry:
  - `avrcp_ctrl_pdu_table[]` maps AVRCP control PDU IDs to decode functions.
- Main entrypoint:
  - `void avctp_packet(const struct l2cap_frame *frame)`.

## Dependencies
- Monitor/L2CAP stack helpers: `l2cap.h`, `packet.h`, `display.h`, `bt.h`.
- Bluetooth UUID utilities and SDP/keys headers in surrounding monitor context.
- Relies on robust `l2cap_frame_get_*` cursor operations and fallback `packet_hexdump`.

## Integration Role
- Parses AVCTP transport header, determines Control vs Browsing by PSM, then dispatches into AVRCP control (`avrcp_control_packet`) or browsing (`avrcp_browsing_packet`) decoders.
- Handles a broad AVRCP command/response set: capabilities, player settings, metadata, notifications, browsing item trees, addressed/browsed player flows, and general reject/status reporting.

## Risks and Edge Cases
- Some stateful decodes rely on static context (`avrcp_continuing`, static attr variables), which can be fragile if traces interleave independent sessions heavily.
- Several malformed-path checks return `false` and emit fallback dumps; partial packets can terminate deep parse paths.
- Some format strings/labels show minor inconsistencies (e.g., typos) that do not break decoding but reduce output polish.

## Study Notes
- The file is decoder-centric and intentionally tolerant: unknown PDUs are dumped rather than rejected.
- Good reference for AVRCP packet layering:
  - AVCTP header -> AV/C frame -> Vendor dependent company ID -> AVRCP PDU.
- Browsing and control channels are clearly separated through PSM handling (`0x17` control, `0x1B` browsing).
