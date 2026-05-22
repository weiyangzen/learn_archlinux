# Research: `sources/base-system/bluez/unit/avctp.c`

## Purpose
Implements BlueZ AVCTP transport/session engine used by AVRCP layers, including control channel, optional browsing channel, request queueing, transaction matching, and passthrough-to-uinput key handling.

## Important symbols and configuration
- Core structs: `avctp`, `avctp_channel`, `avctp_pending_req`, `avctp_control_req`, `avctp_browsing_req`.
- Wire headers: `avctp_header`, `avc_header` with endian-dependent bitfields.
- Key constants: `AVCTP_COMMAND/RESPONSE`, `AVCTP_PACKET_*`, `AVC_PRESS_TIMEOUT`, `QUIRK_NO_RELEASE`.
- Built-in handlers registered in `avctp_new`: `AVC_OP_PASSTHROUGH`, `AVC_OP_UNITINFO`, `AVC_OP_SUBUNITINFO`.
- Queue flow: `pending_create` -> `g_queue_push_tail` -> `process_queue` -> timeout (`req_timeout`) -> callback routing in `control_response`/`browsing_response`.

## Dependencies
- GLib main loop/containers: `GIOChannel`, `GSList`, `GQueue`, idle/timeouts.
- Linux input stack: `/dev/uinput`, `input_event`, `UI_DEV_CREATE/DESTROY`.
- BlueZ shared helpers: `util_memdup`, logging macros, Bluetooth SDP constants.

## Integration role
- Lower transport abstraction for `avrcp-lib.c` (`avctp_send_vendor_req`, browsing send/recv, handler registration).
- Bridges AV/C passthrough operations to Linux input events for remote-control key injection.
- Encapsulates request/response correlation via 4-bit transaction labels and callback lifecycle.

## Risks and edge cases
- Concurrency assumptions rely on GLib loop ordering; misuse outside single-loop model can break pending/request state.
- Timeout behavior (`2s`) may be aggressive for slower peers and can cause early cancellation.
- Bitfield-defined packet headers are compiler/ABI-sensitive; portability depends on packing and endianness macros.
- `uinput_create` path is best-effort; failures degrade key event behavior and return protocol “not implemented” for passthrough.

## Study notes
- Good entry points: `session_cb`, `handle_vendordep_pdu` caller path (from AVRCP), `process_queue`, `avctp_send_req`.
- Observe ownership carefully: queued iov payloads are deep-copied and freed in request-destroy callbacks.
- Browsing channel supports exactly one browsing pdu handler (`avctp_register_browsing_pdu_handler` guard).
