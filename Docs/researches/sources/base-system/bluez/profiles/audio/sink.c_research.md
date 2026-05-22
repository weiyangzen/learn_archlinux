# Research: sources/base-system/bluez/profiles/audio/sink.c

## Purpose
Implements A2DP sink service state machine: connection/discovery/configuration, stream state transitions, and teardown for sink role.

## Important Symbols / Config
- State enum mapping strings: `SINK_STATE_*`.
- `struct sink` tracks service/session/stream, callback IDs, current AVDTP session/stream states, connect/disconnect transaction IDs.
- Main flow:
  - `sink_connect()` -> `sink_setup_stream()` -> `a2dp_discover` -> `a2dp_select_capabilities(SEP_TYPE_SINK)` -> `a2dp_config`.
  - Stream callbacks drive state (`OPEN` => connected, `STREAMING` => playing, `IDLE` => cleanup).
- Public callback registration:
  - `sink_add_state_cb` / `sink_remove_state_cb` per-service observers.

## Dependencies
- AVDTP/A2DP internals (`avdtp.h`, `a2dp.h`) and BlueZ service/device framework.
- D-Bus and GLib only for utility/logging; primary logic is protocol state handling.

## Integration Role
- Used by A2DP profile plumbing to establish and manage sink streams.
- Emits service completion events via `btd_service_connecting_complete` / `btd_service_disconnecting_complete`.
- Provides `sink_new_stream()` path for externally created stream objects to bind callbacks.

## Risks / Edge Cases
- Connect/disconnect IDs must be canceled carefully to avoid stale transactions on state resets.
- On `AVDTP_STATE_IDLE`, it aggressively tears down stream/session refs; callers must not retain stale stream assumptions.
- `disconnect_id` tracking exists but close path returns `avdtp_close` directly; behavior depends on lower layer callbacks for final completion.

## Study Notes
- Compare with `source.c`; logic is near-symmetric with SEP direction changed.
- Debugging is easiest by correlating `stream_state_changed` and `avdtp_state_callback` logs with service completion callbacks.
