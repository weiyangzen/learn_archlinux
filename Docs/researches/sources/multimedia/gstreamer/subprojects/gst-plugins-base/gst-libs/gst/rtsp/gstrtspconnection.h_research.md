# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtspconnection.h

Source group: `group-024771-a69bc5e17a2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtsp.h`
- **Purpose:** Umbrella header for the RTSP library surface in `gst-plugins-base`; gives one include point for connection, defs, message, range, transport, URL, enum types, and extension APIs.
- **Important symbols/config:** Only include guard and `#include` fan-out; no logic/state.
- **Dependencies:** Internal RTSP headers under `gst/rtsp/*`.
- **Integration role:** Public convenience entrypoint for consumers who need broad RTSP functionality without managing include order.
- **Risks:** Coarse include can increase compile coupling/rebuild scope.
- **Study notes:** Use this when surveying API breadth; use specific headers when tracing implementation boundaries.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtspconnection.c`
- **Purpose:** Core implementation of synchronous and asynchronous RTSP connection handling, including socket lifecycle, message serialization/parsing, HTTP tunneling, TLS hooks, auth headers, timeout/flush behavior, proxy support, DSCP QoS, and watch-based async IO.
- **Important symbols/config:**
  - `struct _GstRTSPConnection`: full private runtime state (streams/sockets, tunnel state, auth, TLS, session/CSeq, parser state, cancel state, extra HTTP headers).
  - `GstRTSPSerializedMessage`: write-path staging for message header/body and async queue offsets.
  - Parser state machine (`STATE_*`) in `build_next()` for `$` interleaved data vs RTSP/HTTP text frames.
  - Tunneling flow: `setup_tunneling()`, `gst_rtsp_connection_do_tunnel()`, `ctxp` base64 decode path.
  - Async watch: `struct _GstRTSPWatch`, `gst_rtsp_source_dispatch_read/write`, queue backlog controls.
  - TLS callbacks: `socket_client_event()`, `tls_accept_certificate()`, user override via `gst_rtsp_connection_set_accept_certificate_func()`.
- **Dependencies:**
  - GLib/GIO (`GSocketClient`, `GIOStream`, pollable streams, `GCancellable`, `GSource`).
  - GStreamer core/base and RTSP/message/url helpers.
  - Networking socket options (`IP_TOS`, `IPV6_TCLASS`) for DSCP.
- **Integration role:** Central transport engine used by higher RTSP client/server layers; all protocol text/data IO flows through here.
- **Risks:**
  - Complex state transitions (manual HTTP vs auto tunnel, GET/POST pairing, redirect loops capped at 5) are regression-prone.
  - Concurrency correctness depends on `socket_use_mutex`, watch queue locks, and cancellable replacement semantics.
  - Parser intentionally tolerates non-ideal line endings/LWS; robustness is good, but malformed edge cases can be subtle.
  - Memory/ownership paths are non-trivial (`borrowed` vs copied bodies, mapped `GstMemory`, queue drain/error cleanup).
  - `gst_rtsp_connection_add_extra_http_request_header()` uses `strdup` instead of GLib allocators (still freed with `g_free`, usually compatible but notable style mismatch).
- **Study notes:**
  - Read in order: creation/connect, send serialization, receive parser, tunnel setup/do_tunnel, then async watch queue.
  - Track `conn->may_cancel` toggling during parse/read states; it explains cancellation behavior.
  - Backchannel method (`POST` vs `GET`) changes data routing semantics for tunneled interleaved data.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtspconnection.h`
- **Purpose:** Public API declaration for RTSP connections and async watches.
- **Important symbols/config:**
  - Opaque types: `GstRTSPConnection`, `GstRTSPWatch`.
  - Sync APIs: create/connect/read/write/send/receive/poll/flush/close/free.
  - TLS config APIs (validation flags, DB, interaction, custom cert callback).
  - Tunnel controls (`set_tunneled`, `do_tunnel`, tunnel id, ignore `X-Server-IP-Address`, backchannel method).
  - Backlog/async watch control APIs and callback table `GstRTSPWatchFuncs`.
  - Deprecated `GTimeVal` wrappers mapped to `_usec` APIs.
- **Dependencies:** GLib, GIO, RTSP defs/url/message headers, GStreamer export macros.
- **Integration role:** Stable ABI contract between library implementation and client/server users.
- **Risks:** Large surface area; behavior differences between sync and async paths can surprise callers if they mix modes without clear ownership/thread model.
- **Study notes:** Use header as capability map, then verify semantics in `.c` for non-obvious return codes (`ETGET`, `ETPOST`, `OK_REDIRECT`, backlog behavior).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtspdefs.c`
- **Purpose:** Implements RTSP shared definitions/utilities: enum/string conversions, method/header lookup, status text, options parsing, digest-auth response generation.
- **Important symbols/config:**
  - Static tables: `rtsp_methods[]`, `rtsp_headers[]` (with `multiple` flag per header).
  - `gst_rtsp_strresult()`, `gst_rtsp_method_as_text()`, `gst_rtsp_version_as_text()`, `gst_rtsp_header_as_text()`, `gst_rtsp_status_as_text()`.
  - Parsers/mappers: `gst_rtsp_find_header_field()`, `gst_rtsp_find_method()`, `gst_rtsp_options_from_text()`.
  - Digest helpers: `gst_rtsp_generate_digest_auth_response*()` (MD5/RFC2069 style).
- **Dependencies:** GLib (`GHashTable`, `GChecksum`, string utilities), GStreamer core.
- **Integration role:** Shared conversion/auth utilities used by connection/message processing and extensions.
- **Risks:**
  - Status hash table is lazily initialized without explicit locking primitive in this file; relies on benign init context assumptions.
  - Digest implementation only supports MD5 paths (as documented), so newer algorithms are not handled.
- **Study notes:** Header multiplicity metadata directly affects parser splitting logic in `gstrtspconnection.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtspdefs.h`
- **Purpose:** Canonical RTSP enums/macros/types and function declarations.
- **Important symbols/config:**
  - `GST_RTSP_CHECK` error-propagation macro.
  - Core enums: `GstRTSPResult`, `GstRTSPEvent`, `GstRTSPFamily`, `GstRTSPState`, `GstRTSPVersion`, `GstRTSPMethod`, `GstRTSPAuthMethod`, `GstRTSPHeaderField`, `GstRTSPStatusCode`, `GstRTSPBackchannelHttpMethod`.
  - Includes “Since” annotations showing API evolution (`OK_REDIRECT`, 307/308, backchannel method).
- **Dependencies:** `gst/gst.h`, RTSP prelude/export macros.
- **Integration role:** Shared ABI/semantic vocabulary across all RTSP modules and callers.
- **Risks:** Enum-to-table ordering must stay aligned with `.c` lookup tables; mismatches would silently corrupt textual conversion/parse mapping.
- **Study notes:** This file is the best single reference for protocol-level constants and expected return-code semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtspextension.c`
- **Purpose:** Implements `GstRTSPExtension` GType interface plumbing and dispatch wrappers for RTSP extension points.
- **Important symbols/config:**
  - `gst_rtsp_extension_get_type()` registers interface type.
  - Interface init installs `"send"` signal (`GST_TYPE_RTSP_RESULT` return).
  - Wrapper functions call vfuncs when present: detect/before/after send, SDP parse/setup, stream configure/select, transport string generation, receive request.
  - `gst_rtsp_extension_send()` emits signal rather than direct vfunc call.
- **Dependencies:** GObject type/signal system, RTSP enumtypes, extension header.
- **Integration role:** Plugin-style extensibility layer for protocol variants (e.g., vendor RTSP dialect handling).
- **Risks:** Mixed vfunc + signal extensibility can create ordering/side-effect complexity across multiple extension implementations.
- **Study notes:** Distinguish “optional vfunc with default success” from “default ENOTIMPL” (`receive_request`) when interpreting behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtspextension.h`
- **Purpose:** Public interface contract for RTSP extension implementations.
- **Important symbols/config:**
  - Type macros for interface casting/checking.
  - `GstRTSPExtensionInterface` vfunc set: server detection, message pre/post hooks, SDP/media hooks, stream configuration, transport negotiation, stream selection, receive request, and `send` signal handler.
  - Reserved padding for ABI growth.
- **Dependencies:** GStreamer core, SDP message types, RTSP transport/message/url types.
- **Integration role:** Allows external modules to inject protocol-specific behavior into generic RTSP client/server flows.
- **Risks:** Implementers must keep callbacks side-effect-safe; returning non-`GST_RTSP_OK` can alter control flow significantly upstream.
- **Study notes:** Start extension analysis from this vfunc matrix, then locate concrete implementations (e.g., vendor-specific modules) to see real policy logic.

