# Research: sources/base-system/bluez/profiles/audio/source.h

## Purpose
Header for A2DP source role control/state APIs.

## Important Symbols / Config
- `source_state_t` enum (`DISCONNECTED`, `CONNECTING`, `CONNECTED`, `PLAYING`).
- `source_state_cb` callback type and add/remove functions.
- Source lifecycle/API declarations:
  - `source_init`, `source_unregister`, `source_connect`, `source_new_stream`, `source_setup_stream`, `source_disconnect`.

## Dependencies
- Forward declaration of `struct btd_service`; uses `struct avdtp` and `struct avdtp_stream` in signatures.

## Integration Role
- Used by higher-level audio/profile code to manage source services similarly to sink path.

## Risks / Edge Cases
- Same callback lifetime/ordering concerns as sink header usage.

## Study Notes
- Keep alongside `sink.h` when reviewing call sites; APIs are intentionally parallel.
