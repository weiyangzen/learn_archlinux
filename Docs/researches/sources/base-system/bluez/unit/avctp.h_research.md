# Research: `sources/base-system/bluez/unit/avctp.h`

## Purpose
Public AVCTP interface definition: packet-related constants, AV/C opcode/key constants, callback typedefs, and APIs for session creation, handler registration, and AV/C vendor/passthrough messaging.

## Important symbols and configuration
- Transport constants: `AVCTP_CONTROL_PSM` (23), `AVCTP_BROWSING_PSM` (27), header lengths and payload offsets.
- AV/C command/response codes (`AVC_CTYPE_*`) and opcode constants (`AVC_OP_VENDORDEP`, `AVC_OP_PASSTHROUGH`, etc.).
- Passthrough operation IDs (`AVC_PLAY`, `AVC_PAUSE`, `AVC_VOLUME_UP`, etc.) plus vendor unique operation tags.
- Callback contracts:
  - inbound command handlers: `avctp_control_pdu_cb`, `avctp_browsing_pdu_cb`
  - request response handlers: `avctp_rsp_cb`, `avctp_browsing_rsp_cb`
  - key handling: `avctp_passthrough_cb`

## Dependencies
- Requires GLib type `gboolean`, POSIX `ssize_t`, and `struct iovec` at call sites.
- Consumed by higher-level AVRCP code in this unit tree.

## Integration role
Defines stable boundary between AVCTP transport implementation (`avctp.c`) and higher protocol modules (`avrcp-lib.c`, tests).

## Risks and edge cases
- API exposes raw protocol fields (`code`, `subunit`, operand buffers); callers must validate lengths and semantics.
- Transaction handling for requests is internal; mixing raw send (`avctp_send_vendor`) and queued request APIs requires discipline.

## Study notes
- Distinguish `*_req` variants (queued, callback-driven) from direct send functions.
- Browsing and control channels are separate API paths and can be connected independently.
