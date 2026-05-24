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
