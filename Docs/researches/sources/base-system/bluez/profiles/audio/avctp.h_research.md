# Research: sources/base-system/bluez/profiles/audio/avctp.h

## Purpose
Public AVCTP/AVRCP transport header for BlueZ audio stack: protocol constants, key/opcode definitions, session state model, callback types, and control/browsing request APIs.

## Important symbols and config
- L2CAP PSMs: `AVCTP_CONTROL_PSM` (23), `AVCTP_BROWSING_PSM` (27).
- Framing constants: `AVC_MTU`, `AVC_HEADER_LENGTH`.
- AV/C command types (`AVC_CTYPE_*`), opcodes (`AVC_OP_*`), subunits, and passthrough key codes (`AVC_PLAY`, `AVC_VOLUME_UP`, etc.).
- Session state enum `avctp_state_t` including control/browsing connect states.
- Callback contracts:
  - state transition, passthrough handling, control/browsing request-response handlers, inbound PDU handlers.
- APIs:
  - Register/unregister server per adapter.
  - Connect/disconnect and browsing connect.
  - Handler registration/unregistration for passthrough/control/browsing PDUs.
  - Send passthrough, vendor-dependent requests/responses, browsing requests.
  - Utility `avctp_supports_avc`.

## Dependencies
- Depends on BlueZ device/adapter and GLib types.
- Implemented by `profiles/audio/avctp.c`; consumed by AVRCP modules (`avrcp.c`) and other profile logic.

## Integration role
Defines the contract for AVRCP control-plane transport on top of AVCTP, including asynchronous request queues and inbound command dispatch.

## Risks and edge cases
- One constant duplication appears: `AVC_BLUE` and `AVC_YELLOW` both defined as `0x7c`; this mirrors source and should be validated against spec/intent by maintainers.
- Callback-based async API means callers must treat response ordering and potential disconnect-time callbacks carefully.

## Study notes
- Best read together with `avctp.c` queue and timeout handling to understand lifecycle of `avctp_send_*_req` APIs.
