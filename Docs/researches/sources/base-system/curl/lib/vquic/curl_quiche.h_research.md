# Research: sources/base-system/curl/lib/vquic/curl_quiche.h

Source group: `group-001350-adf6bc333b62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/vquic/curl_ngtcp2.c`
- **Purpose:** Full HTTP/3 connection filter implementation on top of `ngtcp2` (QUIC transport) + `nghttp3` (HTTP/3 framing), including connect, send/recv, stream lifecycle, flow control, timers, and shutdown.
- **Important symbols/config:** `cf_ngtcp2_ctx`, `h3_stream_ctx`, `pkt_io_ctx`; constants like `QUIC_MAX_STREAMS`, `QUIC_HANDSHAKE_TIMEOUT`, window/buffer sizes (`H3_STREAM_WINDOW_SIZE_*`, `H3_STREAM_SEND_BUFFER_MAX`); callback tables `ng_callbacks` and `ngh3_callbacks`.
- **Dependencies:** `ngtcp2`, `nghttp3`, backend-specific TLS glue (OpenSSL/GnuTLS/wolfSSL), curl filter stack (`cfilters`, UDP socket filter), shared QUIC helpers (`vquic.c`, `vquic-tls.c`), hash/buffer/dynbuf utilities.
- **Integration role:** Registered as `Curl_cft_http3`; created by `Curl_cf_ngtcp2_create()`, chained above UDP filter, used by generic QUIC selector in `vquic.c`.
- **Key behavior:** Handles handshake completion + peer verify, optional 0-RTT/session reuse, H1 request parsing to H3 headers, stream map keyed by `data->mid`, explicit ingress/egress progression, expiry scheduling via `ngtcp2_conn_get_expiry()`, and graceful-ish close packet emission.
- **Risks:** High state-machine complexity (multi-callback interactions), version-dependent API branches (`NGTCP2_CALLBACKS_V2/V3`, `NGTCP2_VERSION_NUM`), subtle flow-control coupling (`sendbuf_len_in_flight`, rx window growth), and race-prone stream close/error ordering across transfer vs connection paths.
- **Study notes:** Trace control path `connect -> cf_progress_ingress/egress -> send/recv -> shutdown`; focus on how errors are converted (`cf_ngtcp2_err_set`, `cf_ngtcp2_h3_err_set`) and how early-data acceptance alters timing/accounting.

### `sources/base-system/curl/lib/vquic/curl_ngtcp2.h`
- **Purpose:** Build-gated public interface for ngtcp2/nghttp3 backend in curl’s QUIC layer.
- **Important symbols/config:** Compile guard requires `!CURL_DISABLE_HTTP && USE_NGTCP2 && USE_NGHTTP3`; declares `Curl_ngtcp2_ver()` and `Curl_cf_ngtcp2_create()`.
- **Dependencies:** Includes QUIC/TLS headers conditionally (`ngtcp2_crypto`, `nghttp3`, TLS backend headers).
- **Integration role:** Bridge header consumed by `vquic.c` to instantiate ngtcp2 backend when selected.
- **Risks:** Mostly compile-time wiring; backend-specific include combinations are the primary fragility point.
- **Study notes:** Keep this aligned with feature macros in build system and `vquic.c` backend selection logic.

### `sources/base-system/curl/lib/vquic/curl_quiche.c`
- **Purpose:** Alternative HTTP/3 connection filter using `quiche` (transport + H3 APIs in one stack), parallel in role to `curl_ngtcp2.c`.
- **Important symbols/config:** `cf_quiche_ctx`, `h3_stream_ctx`; constants like `QUIC_MAX_STREAMS`, `H3_STREAM_WINDOW_SIZE`, `MAX_PKT_BURST`; event loop via `quiche_h3_conn_poll`.
- **Dependencies:** `quiche`, OpenSSL, shared QUIC helpers (`vquic.c`, `vquic-tls.c`), curl transfer/filter infra.
- **Integration role:** Exposes `Curl_cft_http3` and `Curl_cf_quiche_create()`, used when build enables `USE_QUICHE`.
- **Key behavior:** Builds quiche config, opens QUIC conn with TLS, verifies peer at establishment, parses request as H1->H3 headers, sends body via `quiche_h3_send_body`, polls/dispatches H3 events, and flushes egress with timer-driven retries.
- **Risks:** Event dispatch for non-calling transfers depends on hash iteration/mid lookup; flow-control and writability checks are heuristic (`c_exhaust` hardcoded false); error handling differs from ngtcp2 path so backend behavior may diverge.
- **Study notes:** Compare send/recv close semantics against ngtcp2 backend, especially reset handling and when response headers are considered complete.

### `sources/base-system/curl/lib/vquic/curl_quiche.h`
- **Purpose:** Public interface header for quiche backend.
- **Important symbols/config:** Guarded by `!CURL_DISABLE_HTTP && USE_QUICHE`; declares `Curl_quiche_ver()` and `Curl_cf_quiche_create()`.
- **Dependencies:** `quiche.h`, OpenSSL headers, curl core structs.
- **Integration role:** Included by `vquic.c` for backend selection and version reporting.
- **Risks:** Minimal runtime risk; correctness depends on compile-time feature alignment.
- **Study notes:** Mirror of ngtcp2 header pattern; useful for understanding backend pluggability shape.

### `sources/base-system/curl/lib/vquic/vquic-tls.c`
- **Purpose:** Shared QUIC-TLS abstraction layer across OpenSSL/GnuTLS/wolfSSL for HTTP/3 backends.
- **Important symbols/config:** `Curl_vquic_tls_init/cleanup/before_recv/verify_peer/get_ssl_info/report_handshake`.
- **Dependencies:** Backend-specific vtls adapters (`vtls/openssl.h`, `vtls/gtls.h`, `vtls/wolfssl.h`), session cache APIs, ssl peer config.
- **Integration role:** Called by both ngtcp2 and quiche implementations to avoid duplicating TLS context and verification code.
- **Key behavior:** Initializes TLS contexts with ALPN and optional setup callbacks; lazily sets trust/X509 store before receive; verifies hostname/cert/pinning per backend; purges session cache on verification failure.
- **Risks:** Backend divergence (different verification primitives and trust setup timing) can create behavior differences across builds.
- **Study notes:** Read alongside backend-specific vtls implementations to understand what each wrapper actually guarantees.

### `sources/base-system/curl/lib/vquic/vquic-tls.h`
- **Purpose:** Header for shared QUIC TLS abstraction API and callback contracts.
- **Important symbols/config:** `struct curl_tls_ctx` (backend-variant union-by-ifdef), `Curl_vquic_tls_ctx_setup`, `Curl_vquic_session_reuse_cb`, exported lifecycle/verify/info functions.
- **Dependencies:** vtls internal headers and backend context structs.
- **Integration role:** Common contract used by QUIC backends (`curl_ngtcp2.c`, `curl_quiche.c`).
- **Risks:** Conditional struct layout means compile flags must remain consistent across translation units.
- **Study notes:** Central place to understand extension points (early TLS setup and session reuse hooks).

### `sources/base-system/curl/lib/vquic/vquic.c`
- **Purpose:** Core shared QUIC transport utilities: UDP send/recv batching, GSO/GRO handling, qlog file setup, backend factory/selection, and generic HTTP/3 eligibility checks.
- **Important symbols/config:** `cf_quic_ctx` helpers (`vquic_ctx_init/free/update_time`), send path (`vquic_send`, `vquic_flush`, `vquic_send_tail_split`), recv path (`vquic_recv_packets` with `recvmmsg/recvmsg/recvfrom` variants), `Curl_cf_quic_create`, `Curl_conn_may_http3`.
- **Dependencies:** OS socket APIs, curl buffer/poll/progress/tracing utilities, backend headers (`curl_ngtcp2.h`, `curl_quiche.h`).
- **Integration role:** Shared runtime substrate both QUIC backends depend on for socket I/O and timing behavior.
- **Risks:** Platform-specific branches are complex; GSO fallback logic on `EIO`/`EMSGSIZE` and GRO parsing can be subtle; send/recv error translation affects higher-layer retry behavior.
- **Study notes:** Start here for transport-level behavior before diving into backend-specific callback logic.

### `sources/base-system/curl/lib/vquic/vquic.h`
- **Purpose:** Public-facing QUIC module header exposing version/init, qlog helper, connection-filter creation, and HTTP/3 eligibility check.
- **Important symbols/config:** `Curl_quic_ver`, `Curl_vquic_init`, `Curl_qlogdir`, `Curl_cf_quic_create`, `Curl_conn_may_http3`, `extern Curl_cft_http3`.
- **Dependencies:** Compile-gated on `USE_HTTP3` and HTTP not disabled.
- **Integration role:** Entry points used by broader curl connection setup logic.
- **Risks:** Primarily API/feature-gate consistency risk.
- **Study notes:** Use with `vquic.c` to map external API to concrete backend dispatch.

### `sources/base-system/curl/lib/vquic/vquic_int.h`
- **Purpose:** Internal QUIC shared definitions for HTTP/3 backends.
- **Important symbols/config:** `vquic_h3_error` enum (RFC 9114 codes), `cf_quic_ctx` transport state struct, `H3_STREAM_CTX` lookup macro, send/recv helper prototypes, ngtcp2/nghttp3 allocator accessor prototypes.
- **Dependencies:** `bufq`, socket/time types, feature macros (`USE_HTTP3`, `USE_NGTCP2`, `USE_NGHTTP3`).
- **Integration role:** Common private contract between `vquic.c` and backend implementations (`curl_ngtcp2.c`, `curl_quiche.c`).
- **Risks:** Shared struct field semantics (`gsolen`, split state, `got_first_byte`) must stay synchronized with all callers; macro-based stream lookup assumes hash map lifecycle correctness.
- **Study notes:** Good anchor for understanding what transport state every backend is expected to manage.

