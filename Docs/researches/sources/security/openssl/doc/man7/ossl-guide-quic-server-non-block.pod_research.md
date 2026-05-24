# Research: sources/security/openssl/doc/man7/ossl-guide-quic-server-non-block.pod

Source group: `group-027003-e1b260ce0c6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/man7/ossl-guide-migration.pod`
- **Purpose:** Master migration guide across OpenSSL 3.0→4.1, documenting API removals/deprecations, semantic changes, provider/FIPS model, and upgrade paths from 1.0.2/1.1.1/3.x.
- **Important symbols/config:** `OSSL_LIB_CTX`, provider APIs (`EVP_*_fetch`, `OSSL_PROVIDER_*`), FIPS toggles (`EVP_default_properties_enable_fips`), deprecated low-level APIs, QUIC/TLS behavioral changes, `SSL_OP_*` compatibility notes.
- **Dependencies:** Cross-references many manpages (`crypto(7)`, `fips_module(7)`, EVP/PKEY/X509 docs, provider docs), and build docs (`INSTALL.md`, `README-FIPS.md`).
- **Integration role:** Canonical compatibility map for maintainers modernizing codebases from legacy ENGINE/low-level APIs to provider/high-level EVP usage.
- **Risks:** Very broad; easy to miss subtle semantic changes (constification, error-code behavior, shutdown/read semantics, provider vs legacy key behavior). Partial migrations can silently weaken security/compliance.
- **Study notes:** Prioritize sections on providers/libctx, low-level deprecations, FIPS behavior, and “Deprecated function mappings”; treat as checklist during refactors.

## `sources/security/openssl/doc/man7/ossl-guide-quic-client-block.pod`
- **Purpose:** Tutorial for a simple blocking QUIC client sending HTTP/1.1-like request over a single stream.
- **Important symbols/config:** `OSSL_QUIC_client_method`, UDP socket via `BIO_s_datagram`, mandatory nonblocking socket (`BIO_socket_nbio`), ALPN via `SSL_set_alpn_protos`, peer address via `SSL_set1_initial_peer_addr`, conclude writes via `SSL_write_ex2(..., SSL_WRITE_FLAG_CONCLUDE)`.
- **Dependencies:** Builds on TLS blocking client guide; references demo `demos/guide/quic-client-block.c`.
- **Integration role:** Baseline QUIC client pattern and delta-from-TLS reference.
- **Risks:** Confusion between stream EOF (`SSL_ERROR_ZERO_RETURN`) vs connection close; forgetting peer address/ALPN; assuming blocking socket semantics.
- **Study notes:** Internalize QUIC-specific shutdown loop and stream-state error handling (`SSL_get_stream_read_state`).

## `sources/security/openssl/doc/man7/ossl-guide-quic-client-non-block.pod`
- **Purpose:** Nonblocking variant of QUIC client flow.
- **Important symbols/config:** `SSL_set_blocking_mode(ssl, 0)`, `SSL_net_read_desired`, `SSL_net_write_desired`, `SSL_get_event_timeout`, optional thread-assisted mode via `OSSL_QUIC_client_thread_method`, retry loop discipline with `SSL_get_error`.
- **Dependencies:** Extends blocking QUIC client guide; sample mirrored in `demos/guide/quic-client-non-block.c`.
- **Integration role:** Shows event-loop-compatible QUIC client patterns.
- **Risks:** Retrying with changed buffers/operations; not calling I/O or `SSL_handle_events` often enough; misclassifying retryable vs fatal stream/connection errors.
- **Study notes:** QUIC retry semantics differ from TLS because WANT_READ/WANT_WRITE may reflect stream state, not just socket readiness.

## `sources/security/openssl/doc/man7/ossl-guide-quic-introduction.pod`
- **Purpose:** Conceptual QUIC primer in OpenSSL.
- **Important symbols/config:** QUIC streams, connection vs stream `SSL` objects, `SSL_handle_events`, `SSL_get_event_timeout`, thread-assisted mode, `SSL_set_blocking_mode`.
- **Dependencies:** Links to TLS intro and QUIC client/server guides.
- **Integration role:** Foundation document explaining why QUIC API usage diverges from TLS (event timers, UDP datagrams, stream model).
- **Risks:** Treating QUIC like TLS/TCP can cause idle-time liveness failures or misuse of connection/stream APIs.
- **Study notes:** Learn object model first: connection `SSL` vs stream `SSL`, default stream behavior, and event servicing requirements.

## `sources/security/openssl/doc/man7/ossl-guide-quic-multi-stream.pod`
- **Purpose:** Introduces multi-stream QUIC client design and APIs.
- **Important symbols/config:** `SSL_set_default_stream_mode(..., SSL_DEFAULT_STREAM_MODE_NONE)`, `SSL_new_stream`, `SSL_accept_stream`, `SSL_get_accept_stream_queue_len`, `SSL_get_stream_type`, `SSL_stream_conclude`, `SSL_stream_reset`.
- **Dependencies:** Builds on QUIC intro and blocking client guide; sample in `demos/guide/quic-multi-stream.c`.
- **Integration role:** Bridges single-stream demos to realistic multiplexed QUIC design.
- **Risks:** Thread-safety violations by sharing one `SSL` across threads; accidental default-stream coupling; using `SSL_shutdown` on stream objects.
- **Study notes:** Separate lifecycle and error handling for streams vs connection; disable default stream for clean architecture.

## `sources/security/openssl/doc/man7/ossl-guide-quic-server-block.pod`
- **Purpose:** Blocking, single-connection-at-a-time QUIC echo server tutorial.
- **Important symbols/config:** `OSSL_QUIC_server_method`, cert/key loading (`SSL_CTX_use_certificate_chain_file`, `SSL_CTX_use_PrivateKey_file`), ALPN callback (`SSL_CTX_set_alpn_select_cb`), listener APIs (`SSL_new_listener`, `SSL_listen`, `SSL_accept_connection`), stream conclude + shutdown.
- **Dependencies:** QUIC intro + libssl basics; demo `demos/guide/quic-server-block.c`.
- **Integration role:** Reference server-side QUIC setup with listener abstraction and post-handshake connection handling.
- **Risks:** Demo ALPN/protocol behavior is intentionally non-standard; minimal auth policy (`SSL_VERIFY_NONE`) unsuitable for production mutual-auth scenarios.
- **Study notes:** Understand listener object lifecycle and difference between accepting UDP-level traffic and accepted QUIC connection objects.

## `sources/security/openssl/doc/man7/ossl-guide-quic-server-non-block.pod`
- **Purpose:** Nonblocking QUIC echo server tutorial with select-based waiting.
- **Important symbols/config:** Nonblocking UDP socket + listener (`BIO_socket_nbio`, `SSL_set_blocking_mode(listener,0)`), readiness helpers (`SSL_net_*_desired`, `SSL_get_event_timeout`), retry/error handling loops.
- **Dependencies:** Mirrors blocking server guide; demo `demos/guide/quic-server-non-block.c`.
- **Integration role:** Event-loop adaptation of server accept/read/write/shutdown flow.
- **Risks:** Busy-loop or starvation if activity waits are wrong; incorrect EOF/stream-state handling; treating select-wrapper demo as scalable architecture.
- **Study notes:** Keep `handle_io_failure` logic consistent across accept/read/write/shutdown paths.

## `sources/security/openssl/doc/man7/ossl-guide-tls-client-block.pod`
- **Purpose:** Baseline blocking TLS client tutorial (HTTP request/response).
- **Important symbols/config:** `TLS_client_method`, `SSL_CTX_set_verify(...SSL_VERIFY_PEER)`, `SSL_CTX_set_default_verify_paths`, min proto `TLS1_2_VERSION`, SNI via `SSL_set_tlsext_host_name`, hostname verification via `SSL_set1_host`, blocking `SSL_connect/read/write/shutdown`.
- **Dependencies:** TLS intro; demo `demos/guide/tls-client-block.c`.
- **Integration role:** Core client flow that QUIC client docs extend/diff against.
- **Risks:** Omitting hostname verification/SNI; mishandling `SSL_ERROR_ZERO_RETURN`; trusting `s_client`-like permissive behavior in app code.
- **Study notes:** Treat certificate verification config and host binding as mandatory security baseline.

## `sources/security/openssl/doc/man7/ossl-guide-tls-client-non-block.pod`
- **Purpose:** Converts blocking TLS client to nonblocking socket model.
- **Important symbols/config:** `BIO_socket_nbio`, retry logic around `SSL_connect/SSL_read_ex/SSL_write_ex/SSL_shutdown`, `SSL_get_error` mapping (`WANT_READ/WRITE`, `ZERO_RETURN`, fatal cases), optional `SSL_MODE_ACCEPT_MOVING_WRITE_BUFFER`.
- **Dependencies:** Extends TLS blocking client; demo `demos/guide/tls-client-non-block.c`.
- **Integration role:** Canonical TLS nonblocking retry pattern.
- **Risks:** Retrying different operation/buffer; incorrect EOF semantics; insufficient backoff/event integration.
- **Study notes:** Nonblocking correctness hinges on “retry same operation” rule.

## `sources/security/openssl/doc/man7/ossl-guide-tls-introduction.pod`
- **Purpose:** Conceptual TLS/SSL primer for OpenSSL users.
- **Important symbols/config:** Protocol versions, cert chain/trust-store model, `SSL_CERT_DIR`/`SSL_CERT_FILE`, core objects (`SSL_CTX`, `SSL`, `BIO`, `SSL_SESSION`), connection phases (setup/handshake/data/shutdown).
- **Dependencies:** Links to client/server tutorials and QUIC intro.
- **Integration role:** Foundational context for all TLS/QUIC guides and configuration decisions.
- **Risks:** Misconfigured trust store and hostname checks lead to false security; outdated protocol allowances increase attack surface.
- **Study notes:** Keep clear mental model of trust chain + endpoint roles + handshake/data/shutdown phases.

## `sources/security/openssl/doc/man7/ossl-guide-tls-server-block.pod`
- **Purpose:** Blocking, single-threaded TLS echo server tutorial.
- **Important symbols/config:** `TLS_server_method`, min TLS 1.2, server options (`SSL_OP_IGNORE_UNEXPECTED_EOF`, `SSL_OP_NO_RENEGOTIATION`, `SSL_OP_SERVER_PREFERENCE`), cert/key load, session cache knobs (`SSL_CTX_set_session_id_context`, cache mode/size/timeout), accept BIO flow (`BIO_new_accept`, `BIO_do_accept`, `BIO_pop`), `SSL_accept`.
- **Dependencies:** TLS intro; demo `demos/guide/tls-server-block.c`.
- **Integration role:** Baseline server architecture and policy defaults for simple TLS services.
- **Risks:** Echo demo is not production-hardening; `SSL_VERIFY_NONE` and simplistic connection loop omit authz/rate-limit/DoS controls.
- **Study notes:** Good reference for separating one-time `SSL_CTX` policy from per-connection `SSL` setup and lifetime.

