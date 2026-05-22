# Research: sources/base-system/bluez/profiles/audio/sink.h

## Purpose
Header for A2DP sink role control/state APIs.

## Important Symbols / Config
- `sink_state_t` enum (`DISCONNECTED`, `CONNECTING`, `CONNECTED`, `PLAYING`).
- State callback signature `sink_state_cb` and registration functions.
- Service lifecycle/API declarations:
  - `sink_init`, `sink_unregister`, `sink_is_active`, `sink_connect`, `sink_new_stream`, `sink_setup_stream`, `sink_disconnect`.

## Dependencies
- Forward declaration of `struct btd_service` and use of `struct avdtp`/`struct avdtp_stream` in signatures.

## Integration Role
- Consumed by higher-level profile code that orchestrates A2DP sink services and listens for sink state transitions.

## Risks / Edge Cases
- Callback IDs are global incremental values; consumers must remove callbacks explicitly.
- `sink_new_stream`/`sink_setup_stream` ordering matters for avoiding duplicate stream binding.

## Study Notes
- This header mirrors `source.h`; role-specific behavior lives entirely in corresponding `.c`.
