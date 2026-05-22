# Research: `sources/base-system/bluez/unit/avdtp.h`

## Purpose
Public AVDTP contract: protocol constants, capability structures, SEP/stream/session callback interfaces, and API for session control and SEP management.

## Important symbols and configuration
- Core categories and errors (`AVDTP_MEDIA_CODEC`, `AVDTP_DELAY_REPORTING`, `AVDTP_BAD_STATE`, etc.).
- State enum: `avdtp_state_t` (`IDLE` to `ABORTING`).
- Callback surfaces:
  - confirmations: `struct avdtp_sep_cfm`
  - incoming command indications: `struct avdtp_sep_ind`
  - stream state notifications: `avdtp_stream_state_cb`
- Main APIs: `avdtp_new`, `avdtp_discover`, `avdtp_set_configuration`, `avdtp_open/start/suspend/close/abort`, delay reporting, SEP register/unregister.

## Dependencies
- Uses GLib types and `struct queue` for local SEP collections.
- Requires consumers to manage capability lists (`GSList` of `avdtp_service_capability`).

## Integration role
Defines how profile components (e.g., A2DP endpoints) plug into AVDTP signaling and transport handoff.

## Risks and edge cases
- API expects strict ownership and lifetime rules for callbacks/caps; misuse can leak or dereference stale stream/sep objects.
- Error structure multiplexes protocol vs POSIX errors (`AVDTP_ERRNO`), so callers must inspect category before interpreting `err` union.

## Study notes
- Treat this header as protocol-facing API map; implementation details (queues, collision logic) are in `avdtp.c`.
- `avdtp_stream_set_transport/get_transport` are key handoff points between signaling and media sockets.
