# Research: sources/base-system/bluez/profiles/audio/avctp.c

## Purpose
Implements AVCTP transport and AVRCP command plumbing for BlueZ: server sockets, incoming/outgoing session handling, control+browsing channel management, AV/C command dispatch, passthrough key/uinput integration, request queues with timeouts/retries, and handler registration APIs.

## Important symbols and config
- Timeouts/queue constants:
  - `AVC_PRESS_TIMEOUT` 2s, `AVC_HOLD_TIMEOUT` 1s, `CONTROL_TIMEOUT` 10s, `BROWSING_TIMEOUT` 10s.
  - Queue indices: `PASSTHROUGH_QUEUE`, `CONTROL_QUEUE`.
- Core data structures:
  - `avctp_server` (adapter sockets + sessions).
  - `avctp` session (device, state, control/browsing channels, uinput, key state, handlers).
  - `avctp_channel` (I/O, MTUs, RX buffer, handlers, request queues, processed list).
  - `avctp_pending_req`, `avctp_queue` and specific req payloads for control/browsing.
- Protocol parsing/sending:
  - Packed `avctp_header` and `avc_header` with endian variants.
  - `avctp_send` / `avctp_browsing_send` for outgoing messages.
  - `session_cb` / `session_browsing_cb` for inbound control/browsing frames.
- Command handling:
  - Built-in PDU handlers for passthrough (`AVC_OP_PASSTHROUGH`), `UNITINFO`, `SUBUNITINFO`.
  - Dynamic handler registration for control/browsing opcodes.
- Request orchestration:
  - Per-queue pending slot + FIFO backlog; `process_queue`, `req_timeout`, processed-response matching by transaction/opcode.
- Input integration:
  - `key_map` maps AV/C passthrough ops to Linux uinput key codes.
  - Quirk support (`QUIRK_NO_RELEASE`) for devices like `Nokia CK-20W`.

## Dependencies
- BlueZ adapter/device/error/log layers, btio transport helpers.
- AVRCP helper module (`avrcp.*`) for fallback/reject payload construction.
- GLib mainloop/timers and shared uinput abstraction.
- Linux headers for uinput and sockets.

## Integration role
Provides the transport/control foundation used by AVRCP profile logic:
- Accepts inbound AVCTP channels from remote controllers/targets.
- Initiates outbound control/browsing sessions.
- Delivers commands/responses through callback APIs and translates passthrough keys to local input events.

## Risks and edge cases
- Complex async queue matching: transaction reuse and delayed responses can cause hard-to-debug request lifecycle issues.
- Session teardown destroys channels and pending requests; callback users must tolerate reject/timeout callbacks during disconnect.
- Browsing channel behavior is state-sensitive (`CONNECTED` vs `BROWSING_CONNECTED`) and can silently queue until connection completes.
- Input auto-release/hold-repeat logic depends on timers; incorrect remote behavior may trigger repeated key events.

## Study notes
- For response timeout issues, inspect `req_timeout`, `process_control`, `control_response` transaction matching.
- For key handling anomalies, inspect `handle_panel_passthrough`, `hold_pressed`, `release_pressed`, and device quirk setup in `init_uinput`.
- For connection races, inspect `avctp_control_confirm` and disconnect-on-simultaneous-connect behavior.
