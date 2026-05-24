# Research: sources/multimedia/pipewire/src/modules/module-raop/rtsp-client.c

Source group: `group-025641-786448de8d61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-raop/base64.h`

- **Purpose**: Header-only Base64 helpers for RAOP/RTSP paths, providing inline encode/decode without extra linkage.
- **Important symbols/config**
  - `pw_base64_encode(const uint8_t *data, size_t len, char *enc, char pad)`: standard Base64 with caller-provided padding char (usually `'='`), null-terminates output.
  - `pw_base64_decode(const char *data, size_t len, uint8_t *dec)`: decodes in 4-byte blocks and returns decoded byte count.
- **Dependencies**: only `<stdint.h>` (plus `size_t` via surrounding includes in callers).
- **Integration role**: utility likely used by RAOP auth/challenge-response formatting where Base64 tokens are embedded in RTSP headers.
- **Risks**
  - Decoder assumes valid input: no checks for `len % 4 == 0`, invalid characters, or bounds on `data[i]-43`; malformed input can cause out-of-range table access.
  - Decode table stores `-1` in `uint8_t`, which becomes `255`; safe only if invalid chars never reach decode path.
  - Caller must pre-size output buffers; no length guards here.
- **Study notes**
  - Fast/simple for trusted protocol data.
  - Not suitable as a hardened public-input decoder without validation wrapper.

---

### `sources/multimedia/pipewire/src/modules/module-raop/rtsp-client.c`

- **Purpose**: Non-blocking RTSP client implementation for PipeWire RAOP module, handling connect/send/receive, request tracking, and event emission.
- **Important symbols/config**
  - Core object: `struct pw_rtsp_client` with loop integration (`pw_loop`), socket source, recv state machine, message queues.
  - Send queue item: `struct message` (`len`, `offset`, `cseq`, optional reply callback, payload).
  - Receive states: `CLIENT_RECV_STATUS`, `CLIENT_RECV_HEADERS`, `CLIENT_RECV_CONTENT`.
  - Limits/buffers:
    - `line_buf[1024]` for status/header lines.
    - Content cap: `Content-Length` max `64 * 1024`.
    - `pw_array_init(&content, 4096)` initial dynamic body storage.
  - Connection behavior:
    - `getaddrinfo` + nonblocking `connect`.
    - `handle_connect()` derives local RTSP URL as `rtsp://ip/session_id` (IPv6 bracketed).
  - I/O callback: `on_source_io()` drives connect completion, input parsing, output flushing, error/disconnect flow.
- **Dependencies**
  - POSIX networking/syscalls (`socket`, `connect`, `send`, `read`, `getsockopt`, `getsockname`, etc.).
  - PipeWire/SPA infra: `pw_loop`, `spa_source`, `spa_list`, `spa_hook_list`, `pw_properties`, `pw_array`, logging helpers.
  - Local helper: `network-utils.h` (`pw_net_get_ip`).
- **Integration role**
  - Transport/control plane component for RAOP session setup and RTSP command exchange.
  - Correlates responses using `CSeq` and dispatches either per-request callbacks (`reply`) or generic unsolicited `message` event.
- **Risks**
  - Parser is strict/minimal: no support for folded headers; oversize lines are silently truncated in `read_line()`.
  - Pending requests are freed on disconnect without callback notification; callers must handle lost replies.
  - No decode/validation of arbitrary protocol anomalies beyond basic checks (status format, content-length cap).
  - `cseq` is `uint32_t`; wrap-around is possible in long-lived sessions.
- **Study notes**
  - Good example of event-loop-driven protocol client with separate outgoing queue and pending-reply queue.
  - `open_memstream` + flexible-array message packing is compact but subtle; worth tracing memory layout when debugging send path.

---

### `sources/multimedia/pipewire/src/modules/module-raop/rtsp-client.h`

- **Purpose**: Public interface for the RTSP client used by module-raop.
- **Important symbols/config**
  - Opaque type: `struct pw_rtsp_client`.
  - Event vtable: `struct pw_rtsp_client_events` with `PW_VERSION_RTSP_CLIENT_EVENTS 0`.
  - Lifecycle/API:
    - `pw_rtsp_client_new/destroy`
    - `pw_rtsp_client_connect/disconnect`
    - `pw_rtsp_client_send` and `pw_rtsp_client_url_send`
    - accessors for `user_data`, `url`, properties, local IP.
  - Callback split:
    - per-request reply callback includes body (`const struct pw_array *content`),
    - generic `message` event exposes status + headers only.
- **Dependencies**: `<pipewire/pipewire.h>` and SPA dict/array/property types transitively.
- **Integration role**: contract boundary between RAOP module logic and transport implementation in `rtsp-client.c`.
- **Risks**
  - Async contract requires caller discipline around object lifetime and callback timing.
  - Interface does not expose timeout/cancel primitives for pending requests.
- **Study notes**
  - Header cleanly separates unsolicited RTSP messages (`message` event) from solicited request/response handlers (reply callback passed to send).

