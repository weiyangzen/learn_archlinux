# Research: sources/security/openssl/ssl/ssl_lib.c

Source group: `group-027063-fa190d30f07e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/ssl/ssl_lib.c`

**Purpose**
- Core `libssl` orchestration file: implements most public `SSL_*` / `SSL_CTX_*` APIs, object lifecycle, I/O entry points, protocol dispatch, and shared policy/state handling.
- Acts as glue between high-level API and lower layers (`SSL_METHOD`, record layer, state machine, X509 verification, session cache, QUIC adapters).

**Important symbols and configuration**
- Dispatch and defaults:
  - `ssl3_undef_enc_method`, `ssl_undefined_function*` guard unsupported method slots.
  - Heavy use of virtual-method calls via `s->method->...`.
- Lifecycle:
  - `SSL_CTX_new_ex`, `SSL_CTX_free`, `SSL_new`, `SSL_free`, `ossl_ssl_connection_new_int`, `ossl_ssl_connection_reset`.
  - Refcount APIs: `SSL_up_ref`, `SSL_CTX_up_ref`.
- Error plumbing:
  - `ssl_reset_error_state`, `ssl_update_error_state`, `ossl_ssl_get_error`.
- I/O and handshake:
  - `SSL_read*`, `SSL_write*`, `SSL_peek*`, `SSL_do_handshake`, `SSL_shutdown`, async path via `ssl_start_async_job`.
- Security/cert/session features:
  - DANE: `dane_ctx_enable`, `SSL_dane_enable`, `SSL_dane_tlsa_add`, `SSL_CTX_dane_mtype_set`.
  - CT: `SSL_get0_peer_scts`, `ssl_validate_ct`, CT callback setup.
  - ALPN/NPN: `SSL_*_set_alpn_*`, `SSL_select_next_proto`, NPN callbacks.
  - Session/cache: `ssl_update_cache`, hash/cmp (`ssl_session_hash`, `ssl_session_cmp`), session-id context setters.
- QUIC split-path:
  - Many APIs short-circuit to `ossl_quic_*` when `IS_QUIC(...)`.
- Compile-time feature gates:
  - Large behavior differences under `OPENSSL_NO_*` (`QUIC`, `CT`, `OCSP`, `PSK`, `KTLS`, `SSLKEYLOG`, etc.).

**Dependencies**
- Internal: `ssl_local.h`, `ossl_statem_*`, `RECORD_LAYER_*`, QUIC internals, thread/refcount primitives.
- Crypto/X509: `EVP_*`, `X509_*`, `OCSP_*`, `CTLOG_*`, RAND/KDF/provider fetch APIs.
- BIO abstraction for fd/socket/datagram handling and retry semantics.
- External policy/system hooks: environment `SSLKEYLOGFILE`, system SSL config (`ssl_ctx_system_config`).

**Integration role**
- Central integration layer for all protocol families (TLS/DTLS/QUIC), translating user API calls into:
  1. state-machine transitions,
  2. record-layer operations,
  3. certificate/session policy enforcement,
  4. method-specific protocol logic.
- Maintains compatibility surface (legacy controls, deprecated APIs) while routing modern features (TLS 1.3, early data, QUIC, CT, DANE).

**Risks / sharp edges**
- Ownership/refcount complexity (`BIO`, `SSL_SESSION`, `CERT`, `SSL_CTX`) makes leak/UAF regressions easy.
- Return-code inconsistency across APIs (`0/-1` vs boolean) plus async retries can cause caller misuse.
- QUIC vs non-QUIC bifurcation: same API name may have very different behavior or be unsupported.
- Security-footgun surfaces:
  - key logging (`SSLKEYLOGFILE`),
  - permissive CT mode,
  - DANE record parsing/ordering complexity,
  - early-data state-machine corner cases.
- Version-bound logic (`ssl_check_allowed_versions`) is macro-sensitive and error-prone in custom builds.

**Study notes**
- Best reading order:
  1. Object lifecycle (`SSL_CTX_new_ex` → `SSL_new` → `SSL_free` / `SSL_CTX_free`).
  2. I/O path (`ssl_read_internal` / `ssl_write_internal` / `SSL_get_error`).
  3. Handshake control (`SSL_set_*_state`, `SSL_do_handshake`, `SSL_shutdown`).
  4. Feature modules (DANE, CT, ALPN/NPN, session cache).
  5. QUIC wrappers to understand divergence points.
- Track compile-time guards while reading; they materially change reachable code paths.

