# Research: sources/base-system/bluez/profiles/audio/avdtp.c

## Purpose
`avdtp.c` is BlueZ's full AVDTP signaling/session engine for A2DP. It owns AVDTP command/response framing, packet fragmentation/reassembly, stream endpoint lifecycle, request queuing/timeouts, and transport-channel open/close sequencing.

## Important Symbols and Configuration
- Protocol constants and framing:
  - AVDTP signal IDs (`AVDTP_DISCOVER`, `AVDTP_SET_CONFIGURATION`, `AVDTP_OPEN`, etc.)
  - Packet/message types (`AVDTP_PKT_TYPE_*`, `AVDTP_MSG_TYPE_*`)
  - Timeouts (`REQ_TIMEOUT`, `SUSPEND_TIMEOUT`, `ABORT_TIMEOUT`, `DISCONNECT_TIMEOUT`, `START_TIMEOUT`)
- Core structs:
  - `struct avdtp` (session state, req queues, remote SEPs, stream list, MTUs, IO/watch state)
  - `struct avdtp_stream` (stream FSM state, callbacks, transport IO, delay-reporting state)
  - `struct avdtp_local_sep` / `struct avdtp_remote_sep`
  - `struct pending_req` and `struct in_buf` (in-flight command and reassembly)
- Key lifecycle/state functions:
  - `avdtp_new`, `avdtp_ref`, `avdtp_unref`, `connection_lost`, `session_cb`
  - `avdtp_stream_set_state`, `stream_new`, `stream_free`, `release_stream`
- Public API operations:
  - Discovery/configuration: `avdtp_discover`, `avdtp_set_configuration`, `avdtp_get_configuration`
  - Runtime control: `avdtp_open`, `avdtp_start`, `avdtp_suspend`, `avdtp_close`, `avdtp_abort`, `avdtp_delay_report`
  - SEP registration/query helpers: `avdtp_register_sep`, `avdtp_unregister_sep`, `avdtp_find_remote_sep`

## Dependencies
- BlueZ stack pieces: `btio`, `src/shared/io.h`, `src/shared/timeout.h`, `src/shared/queue.h`, `src/device.h`, `src/adapter.h`.
- SDP parsing for version discovery (`get_version` via `sdp_*` APIs).
- A2DP profile modules for stream setup fallback/timers: `sink.h`, `source.h`.
- GLib eventing (`GIOChannel`, watches, `GSList`).

## Integration Role
- This file is the protocol spine between A2DP profile logic and raw L2CAP signaling/transport channels.
- Local SEP callbacks (`avdtp_sep_ind`/`avdtp_sep_cfm`) are the integration seam used by sink/source profile implementations to apply codec policy and respond to commands.
- It also enforces orderly teardown/open semantics used by upper media transport layers.

## Risks and Edge Cases
- Complex timeout interplay (`req`, start timer, disconnect timer, pending open timer) can cause subtle race conditions under remote misbehavior.
- Collision handling (`avdtp_check_collision`) is stateful and only partially command-specific; regressions here can break interoperability.
- Manual packet fragmentation/reassembly paths are sensitive to MTU assumptions and malformed peers.
- State transitions may trigger immediate frees (`AVDTP_STATE_IDLE` -> `stream_free`), so callback callers must not retain stale pointers.
- `avdtp_getconf_cmd` appears to validate `stream` but checks `sep` variable instead; worth focused audit/testing.

## Study Notes
- Read in this order for onboarding: send path (`send_req/send_request/avdtp_send`) -> receive path (`session_cb/avdtp_parse_data`) -> per-command handlers -> state transitions.
- Useful debugging pivot points: `session->req`, `session->pending_open`, `stream->open_acp/close_int/abort_int`, and `session->dc_timer`.
- Delay reporting (`AVDTP 1.3`) is negotiated and gated by both SEP capability and discovered version.
