## Chunk Notes: `sources/multimedia/gstreamer/girs/GstRtsp-1.0.gir` (chunk `f9cac73e5ae8` 00002/00002)

### Purpose
This chunk is GIR introspection metadata for GStreamer RTSP APIs, mainly:
- Async connection watching (`GstRTSPWatch`)
- RTSP callback contract (`GstRTSPWatchFuncs`)
- RTSP utility/parse/format helpers (`defs`, `message`, `range`, `transport`, `url`)

It describes signatures, ownership rules, deprecations, and version gating for language bindings.

### Important symbols and configuration
- `RTSPWatch` methods: `send_message`, `send_messages` (since 1.16), `write_data`, `set_send_backlog` (since 1.2), `wait_backlog` (deprecated since 1.18), `wait_backlog_usec` (since 1.18), `set_flushing`, `reset`, `unref`.
- Queue/backpressure semantics:
  - Backlog limits via `set_send_backlog(bytes, messages)`.
  - Overflow returns `GST_RTSP_ENOMEM`.
  - Flushing forces `GST_RTSP_EINTR` and clears queue.
- `RTSPWatchFuncs` callbacks:
  - Core: `message_received`, `message_sent`, `closed`, `error`.
  - Tunnel lifecycle: `tunnel_start`, `tunnel_complete`, `tunnel_lost`, `tunnel_http_response`.
  - Extended error path: `error_full` (includes message + id).
- Utility constants/macros:
  - `GST_RTSP_DEFAULT_PORT = 554`
  - `GST_RTSP_CHECK(stmt, label)`
  - Type/macros for extension/message casting.
- Procedural helpers (many marked `moved-to` modern methods):
  - Connection creation/accept/from-socket
  - Header/method/status/version text conversion
  - Digest auth response generation (MD5 only)
  - RTSP message constructors (`new`, `new_request`, `new_response`, etc.)
  - Range parse/convert/to-string/get-times
  - Transport parse/init/new/get_manager/get_mime(deprecated)
  - URL parse

### Dependencies
- GLib/GObject conventions: `gboolean`, `guint`, `gsize`, `gchar*`, `GDestroyNotify`, `GTimeVal`.
- GIO networking: `GSocket`, `GCancellable`.
- GStreamer core types: `GstClockTime`, `GstElement`, and RTSP enums/structs (`GstRTSPResult`, `GstRTSPMessage`, `GstRTSPTransport`, etc.).
- API evolution metadata: `version`, `deprecated`, `deprecated-version`, `moved-to`, `introspectable="0"`.

### Integration role
- Serves as ABI/API contract consumed by GIR-based bindings (Python/JS/etc.).
- Bridges legacy C-style free functions to newer method-style bindings via `moved-to`.
- Encodes async behavior and memory ownership so non-C callers can safely interop with RTSP runtime.

### Risks and sharp edges
- Ownership pitfalls:
  - `write_data` takes full ownership of buffer and frees it.
  - Many out params are transfer-full; binding mistakes can leak/double-free.
- Backpressure behavior is easy to mishandle:
  - `ENOMEN`/`EINTR` paths require retry/flush-aware logic.
- API drift risk:
  - `wait_backlog` deprecated; prefer `wait_backlog_usec`.
  - `get_mime` deprecated in favor of media-type-aware API.
- Security/protocol limitation:
  - Digest helpers currently support only MD5 algorithm.
- Partial-chunk caveat:
  - This is metadata only; runtime behavior details depend on underlying C implementations.

### Study notes
- Treat this GIR as binding-facing contract, not authoritative algorithmic behavior.
- When implementing clients/servers, prioritize:
  1. Correct transfer-ownership handling.
  2. Non-blocking send/backlog strategy with flush interruption.
  3. Callback completeness (`error_full` + tunnel callbacks).
- Prefer symbols marked by `moved-to` targets for forward-compatible binding usage.
