# Research: `sources/base-system/bluez/unit/avdtp.c`

## Purpose
Implements full AVDTP signaling/session state machine: discovery, capability exchange, stream lifecycle (configure/open/start/suspend/close/abort), packet fragmentation/reassembly, request queueing, timeout handling, and local SEP registration.

## Important symbols and configuration
- Signal IDs/constants: `AVDTP_DISCOVER`, `AVDTP_SET_CONFIGURATION`, `AVDTP_START`, etc.
- Session model: `struct avdtp` with `req_queue`, `prio_queue`, `req` (in-flight), `streams`, remote SEP cache, and input-fragment buffer (`struct in_buf`).
- Stream model: `struct avdtp_stream` tracks transport IO, SEP pointer, timers (`timer`, `start_timer`), role flags (`open_acp`, `close_int`, `abort_int`), delay reporting.
- State transitions centralized in `avdtp_sep_set_state` across `IDLE/CONFIGURED/OPEN/STREAMING/CLOSING/ABORTING`.
- Fragmented packet handling: `avdtp_send` builds START/CONTINUE/END segments; `avdtp_parse_data` reconstructs inbound payloads.

## Dependencies
- GLib event loop and containers.
- BlueZ shared queue (`src/shared/queue.h`) and util helpers.
- Socket primitives and priority tuning via `setsockopt(SO_PRIORITY)`.
- A2DP vendor-codec helpers for SEP matching (`a2dp-codecs.h`).

## Integration role
- Supplies stream/control-plane for A2DP profile logic (local SEP callbacks + remote SEP discovery).
- Exposes callback-driven API (`avdtp_sep_ind`/`avdtp_sep_cfm`) allowing profile modules to enforce policy and allocate transports.

## Risks and edge cases
- High complexity around collision and timeout handling (`check_*_collision`, `cancel_request`, `handle_unanswered_req`); regressions likely if altered without protocol tests.
- Bitfield packet headers and manual size checks are sensitive to malformed input and compiler packing.
- Stream teardown path touches multiple queues/timers; partial cleanup bugs can orphan requests.
- Several commands reject with generic errors; interoperability may depend on strict peer expectations.

## Study notes
- Best comprehension path: `session_cb` -> `avdtp_parse_data` -> `avdtp_parse_cmd/resp/rej`.
- For client request behavior, follow `send_request` + `send_req` + `process_queue` + `request_timeout`.
- Stream lifecycle correctness hinges on `avdtp_sep_set_state`; audit it before any behavior change.
