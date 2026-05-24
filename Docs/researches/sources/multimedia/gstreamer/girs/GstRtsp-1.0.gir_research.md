# Research: sources/multimedia/gstreamer/girs/GstRtsp-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstRtsp-1.0.gir`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstRtsp-1.0.gir/chunk-f9cac73e5ae8-00001-of-00002_research.md` |
| 2 | 262144-339413 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstRtsp-1.0.gir/chunk-f9cac73e5ae8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f9cac73e5ae8-00001-of-00002`

## `sources/multimedia/gstreamer/girs/GstRtsp-1.0.gir` (Chunk `00001/00002`)

### Purpose
Auto-generated GObject Introspection metadata for `gstreamer-rtsp-1.0` (`libgstrtsp-1.0.so.0`). This chunk defines the public RTSP type system and API surface used by language bindings (not implementation logic), especially connection/message/transport/url/time-range handling.

### Important Symbols / Configuration
- **Namespace and linkage**
  - `namespace GstRtsp 1.0`, package `gstreamer-rtsp-1.0`, C include `gst/rtsp/rtsp.h`.
  - Includes `Gio-2.0`, `Gst-1.0`, `GstBase-1.0`, `GstSdp-1.0`.
- **Authentication**
  - `RTSPAuthMethod` (`none/basic/digest`), `RTSPAuthParam`, `RTSPAuthCredential`.
  - `gst_rtsp_message_parse_auth_credentials()` and connection auth config (`set_auth`, `set_auth_param`, `clear_auth_params`).
- **Connection core (`RTSPConnection`)**
  - Lifecycle: `create`, `connect*_usec`, `close`, `free`, `flush`.
  - IO: `read/write/send/receive/poll` plus newer `*_usec` variants; many pre-1.18 timeout APIs are deprecated.
  - HTTP tunnel and backchannel: `set_tunneled`, `do_tunnel`, `set_http_mode`, `set_backchannel_method` (`post/get` enum, since 1.30).
  - TLS hooks: `get_tls`, `set_tls_database`, `set_tls_validation_flags`, custom `set_accept_certificate_func`.
  - Hardening knobs: `set_content_length_limit`, `set_ignore_x_server_reply`, session-id remember flag.
- **Protocol structures**
  - `RTSPMessage` with typed union (request/response/data), header/body manipulation, copy/steal/take semantics, and `GstBuffer` body support.
  - Header/method/status/result/version/state enums and bitfields are extensively enumerated.
  - `RTSPTransport`, `RTSPUrl`, `RTSPRange`/`RTSPTimeRange` helpers for SETUP transport strings, URL parsing, and range conversion.
- **Extension points**
  - `RTSPExtension` interface + `RTSPExtensionInterface` virtual methods (`before_send`, `after_send`, `parse_sdp`, `setup_media`, etc.) for vendor/protocol extensions.

### Dependencies
- **GLib/GObject/GIO:** `GType`, `GMainContext`, `GSocket`, `GTls*`, callbacks/signals, ownership annotations.
- **GStreamer core:** `GstBuffer`, `GstCaps`, `GstStructure`, `GstClockTime`.
- **GstSdp:** `GstSDPMessage`, `GstSDPMedia` for SDP-driven RTSP flows.

### Integration Role
This GIR file is the ABI/API contract consumed by bindings (Python, Rust via GI, etc.) for RTSP client/server control planes. It bridges RTSP message parsing/serialization, connection IO/tunneling/TLS, and SDP/transport negotiation with the rest of GStreamer pipelines.

### Risks / Gotchas
- **Deprecated API drift:** legacy `GTimeVal` and non-`_usec` methods are still exposed; mixed usage can cause maintenance/runtime inconsistency.
- **Ownership sensitivity:** many APIs differ between copy/take/steal/full-transfer; binding or app misuse can leak or double-free.
- **TLS validation pitfalls:** docs explicitly warn against naïvely masking cert errors.
- **Tunnel behavior complexity:** GET/POST backchannel fallback and manual HTTP mode can alter parsing/connection setup expectations.
- **Generated-file limitation:** edits must happen in C headers/sources + gtk-doc annotations, not in this GIR.

### Study Notes (for next chunk)
- Continue mapping remaining `RTSPWatch` async API and callback contracts.
- Verify additional records/enums/functions not yet seen (chunk is partial).
- Build a deprecation migration table (`old` -> `*_usec`/new equivalents) for downstream binding consumers.

### Chunk 2: `chunk-f9cac73e5ae8-00002-of-00002`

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
