# Research: `sources/base-system/bluez/unit/avrcp-lib.c`

## Purpose
Implements AVRCP protocol library on top of AVCTP: inbound PDU dispatch for target role, outbound controller requests, response parsing, browsing channel support, notification handling, and response builders for HAL/profile callbacks.

## Important symbols and configuration
- Wire structures for virtually all AVRCP PDUs (`avrcp_header`, `avrcp_browsing_header`, request/response structs).
- Session object `struct avrcp` encapsulates AVCTP connection, handler tables, MTU state, and continuing-fragment state.
- Control handler table `player_handlers[]` and browsing handler table `browsing_handlers[]` map PDU IDs to callbacks.
- Fragment continuation support: `continuing_new`, `request_continuing`, `abort_continuing`, `avrcp_send_internal` packet-type selection.
- Parser helpers: `parse_pdu`, `parse_browsing_pdu`, `parse_status`, `parse_attribute_list`, `parse_elements`, `parse_items`.

## Dependencies
- AVCTP APIs for command send/request callbacks and browsing channel.
- GLib allocation and string helpers.
- BlueZ endian/util helpers for packed field conversion.

## Integration role
- Central glue between transport (`avctp.c`) and business logic callbacks (`avrcp_control_ind`/`avrcp_control_cfm`).
- Provides both controller-side convenience APIs (`avrcp_get_play_status`, etc.) and target-side response emitters (`*_rsp`).

## Risks and edge cases
- Packed parsing is length-sensitive; many handlers assume trusted `number` fields and can fail protocol with `-EPROTO` on malformed peers.
- `avrcp_search` uses `strnlen(..., UINT8_MAX)` while wire length is 16-bit; effective truncation to 255 bytes may be intentional but is a practical cap.
- Some conversion helpers mutate input buffers in place for notification responses (`put_be*` on `data`), requiring caller-provided mutable buffers.
- Continued-fragment handling is single in-flight (`session->continuing`), so concurrent fragmented responses are not supported.

## Study notes
- To understand request/response flows, pair each API `avrcp_*()` with corresponding `*_rsp` callback parser.
- Browsing status model differs from control channel (`parse_browsing_status` vs AV/C code parsing).
- `errno2status`/`status2errno` define cross-layer error contract; critical for HAL correctness.
