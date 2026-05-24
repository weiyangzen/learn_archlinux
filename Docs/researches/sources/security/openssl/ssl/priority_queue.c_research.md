# Research: sources/security/openssl/ssl/priority_queue.c

Source group: `group-027061-847eec1497b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/ssl/bio_ssl.c`
- **Purpose**: Implements the SSL BIO filter (`BIO_f_ssl`) that bridges generic BIO I/O to `SSL` read/write/handshake operations.
- **Key symbols**: `BIO_SSL` state struct; `ssl_read`, `ssl_write`, `ssl_ctrl`, `ssl_new`, `ssl_free`; constructors `BIO_new_ssl`, `BIO_new_ssl_connect`, `BIO_new_buffer_ssl_connect`.
- **Important behavior/config**:
  - Maps `SSL_get_error()` states to BIO retry flags/reasons.
  - Supports renegotiation triggers by byte count/time (`BIO_C_SET_SSL_RENEGOTIATE_*`) but comment notes no proper TLS 1.3/QUIC support.
  - `BIO_CTRL_PUSH/POP` transfers/clears ownership of underlying rbio/wbio.
  - QUIC contexts avoid buffered connect BIO path.
- **Dependencies**: `ssl_local.h`, `internal/ssl_unwrap.h`, BIO core internals, socket BIO (`BIO_s_connect`), SSL object lifecycle.
- **Integration role**: Core adapter used by higher-level code expecting BIO chains rather than direct SSL API calls.
- **Risks**:
  - Legacy renegotiation hooks may be surprising/inert in modern TLS usage.
  - Ownership/refcount paths in `BIO_C_SET_SSL` and push/pop are subtle.
  - `SSL_clear` reset path is blocked for non-`SSL_CONNECTION` (notably QUIC future TODO).

### FILE: `sources/security/openssl/ssl/build.info`
- **Purpose**: Build manifest for `libssl` sources and conditional compilation.
- **Key symbols/config**:
  - `SUBDIRS=record rio quic` (+ optional `ech`).
  - Main source list includes `bio_ssl.c`, DTLS files, state machine, cipher/session code.
  - `SHARED_SOURCE` injects selected `crypto/` files into shared `libssl`.
  - Feature gates: `deprecated-3.0`, `quic`, `siphash`.
- **Dependencies**: OpenSSL unified build system conditionals (`IF[{- ... -}]` syntax).
- **Integration role**: Defines which protocol features/code paths are present in built artifacts.
- **Risks**:
  - Build-time options materially change runtime behavior/symbol availability.
  - QUIC/siphash path switches can alter object ownership and linkage expectations.

### FILE: `sources/security/openssl/ssl/d1_lib.c`
- **Purpose**: DTLS core state/lifecycle/timer/listen/MTU/shutdown logic.
- **Key symbols**:
  - `DTLSv1_enc_data`, `DTLSv1_2_enc_data` method tables.
  - Lifecycle: `dtls1_new/free/clear`, queue cleanup helpers.
  - Timer engine: `dtls1_start_timer`, `dtls1_get_timeout`, `dtls1_handle_timeout`, backoff and alert thresholds.
  - Stateless cookie listener: `DTLSv1_listen`.
  - MTU logic: `dtls1_query_mtu`, `dtls1_min_mtu`, `DTLS_get_data_mtu`.
- **Important behavior/config**:
  - Retransmit timeout doubles up to 60s unless custom callback installed.
  - MTU fallback after repeated timeout alerts; optional `SSL_OP_NO_QUERY_MTU`.
  - `DTLSv1_listen` intentionally drops malformed packets silently per RFC-style resilience.
- **Dependencies**: Record layer APIs, `PACKET/WPACKET`, datagram BIO controls, cookie callbacks in `SSL_CTX`, pqueue buffers.
- **Integration role**: Central DTLS transport reliability/state bootstrap layer used by DTLS handshake/state machine.
- **Risks**:
  - Complex packet parsing and partial-fragment assumptions in stateless listen path.
  - Timer callback behavior can destabilize retransmit cadence if misused.
  - MTU heuristics depend heavily on BIO transport correctness.

### FILE: `sources/security/openssl/ssl/d1_msg.c`
- **Purpose**: DTLS message send helpers for app data and alerts.
- **Key symbols**: `dtls1_write_app_data_bytes`, `dtls1_dispatch_alert`.
- **Important behavior**:
  - Enforces DTLS record plaintext max length.
  - Triggers handshake if needed before application write.
  - Dispatches alert through DTLS writer and callback hooks.
- **Dependencies**: DTLS write path (`dtls1_write_bytes`, `do_dtls1_write`), callback plumbing in `SSL_CONNECTION`.
- **Integration role**: Thin glue between public SSL write semantics and DTLS record-level transmit.
- **Risks**: Nonblocking alert dispatch can leave `alert_dispatch` pending; caller must respect retry semantics.

### FILE: `sources/security/openssl/ssl/d1_srtp.c`
- **Purpose**: SRTP profile parsing/selection APIs for DTLS-SRTP extension.
- **Key symbols**:
  - Static `srtp_known_profiles`.
  - `SSL_CTX_set_tlsext_use_srtp`, `SSL_set_tlsext_use_srtp`.
  - Query APIs: `SSL_get_srtp_profiles`, `SSL_get_selected_srtp_profile`.
- **Important behavior**:
  - Colon-separated profile list parsing with duplicate/unknown checks.
  - QUIC methods bypass SRTP setup (`return 1` no-op).
- **Dependencies**: Stack macros (`sk_SRTP_PROTECTION_PROFILE_*`), SSL/SSL_CTX extension state.
- **Integration role**: Config frontend for SRTP negotiation state consumed during handshake extensions.
- **Risks**: Strict parser rejects unknown tokens; caller-visible failure on malformed or duplicate profile lists.

### FILE: `sources/security/openssl/ssl/methods.c`
- **Purpose**: Registers TLS/DTLS method constructors via macro expansions.
- **Key symbols**: `IMPLEMENT_tls_meth_func`, `IMPLEMENT_dtls1_meth_func` invocations for generic/client/server and fixed versions.
- **Important behavior/config**:
  - Compile-time exclusion of protocol methods via `OPENSSL_NO_*_METHOD`.
  - Maps each method to accept/connect handlers and encryption method tables.
- **Dependencies**: `ssl_local.h` macro machinery and method tables from other modules.
- **Integration role**: Factory surface for APIs like `TLS_method()`, `DTLS_client_method()`.
- **Risks**: Build flags can remove expected legacy methods, affecting compatibility.

### FILE: `sources/security/openssl/ssl/pqueue.c`
- **Purpose**: Legacy linked-list priority queue used by DTLS fragment/retransmit code.
- **Key symbols**: `pqueue_new/insert/pop/find/size`, `pitem_new/free`.
- **Important behavior**:
  - Priority key is 64-bit big-endian byte array; ordering via `memcmp`.
  - Rejects duplicate priorities.
  - `count` field exists in struct but is not maintained (size computed by traversal).
- **Dependencies**: `ssl_local.h`, OpenSSL allocators.
- **Integration role**: Supports DTLS buffered/sent handshake fragment ordering.
- **Risks**:
  - O(n) insert/find/size behavior.
  - Duplicate-key insert failure must be handled by callers.
  - Stale `count` field may confuse maintainers.

### FILE: `sources/security/openssl/ssl/priority_queue.c`
- **Purpose**: New generic binary-heap priority queue (`OSSL_PQUEUE`) with removable handles.
- **Key symbols**:
  - Public ops: `ossl_pqueue_new/push/peek/pop/remove/reserve/free/num`.
  - Internal heap helpers: swap/move/down/up/force-bottom, freelist management.
  - Growth strategy `compute_pqueue_growth` (factor 1.6) with safe math.
- **Important behavior**:
  - Stores stable element index handles for O(log n) removal.
  - Uses freelist across `elements[]` metadata.
  - Debug assertions validate structural invariants.
- **Dependencies**: `internal/priority_queue.h`, safe math helpers, OpenSSL alloc/realloc.
- **Integration role**: Newer performant queue infrastructure (enabled by `build.info` in QUIC-related builds).
- **Risks**:
  - Caller must use valid element handles; misuse can trip asserts in debug.
  - Allocation growth failure maps to internal error; must be propagated correctly.

### FILE: `sources/security/openssl/ssl/s3_enc.c`
- **Purpose**: SSLv3/TLS<=1.2 handshake transcript digest buffering and key-block cleanup utilities.
- **Key symbols**: `ssl3_cleanup_key_block`, `ssl3_init_finished_mac`, `ssl3_finish_mac`, `ssl3_digest_cached_records`, `ssl3_free_digest_list`.
- **Important behavior**:
  - Buffers handshake data in memory BIO until digest context is initialized.
  - Switches to `EVP_DigestUpdate` once digest context exists.
  - Fatal error paths call `SSLfatal` consistently.
- **Dependencies**: EVP digest APIs, BIO memory BIO, `ssl_handshake_md`.
- **Integration role**: Feeds Finished/MAC transcript processing in pre-TLS1.3 and shared flows.
- **Risks**:
  - Memory growth proportional to cached handshake data before digest materialization.
  - Correctness depends on strict ordering of init/cache/digest transitions.

### FILE: `sources/security/openssl/ssl/s3_lib.c`
- **Purpose**: Large core SSL/TLS library module covering cipher catalogs, connection control APIs, negotiation, key exchange helpers, shutdown/read/write/renegotiation, and group utilities.
- **Key symbols**:
  - Static cipher tables: `tls13_ciphers`, `ssl3_ciphers`, `ssl3_scsvs`; sort/search helpers.
  - Lifecycle/control: `ssl3_new/free/clear`, `ssl3_ctrl`, `ssl3_ctx_ctrl`, callback control variants.
  - Negotiation: `ssl3_choose_cipher`, `ssl3_get_req_cert_type`, `ssl_get_algorithm2`.
  - I/O/shutdown: `ssl3_write/read/peek`, `ssl3_shutdown`, `ssl3_renegotiate_check`.
  - Crypto derivation: `ssl_generate_*`, `ssl_derive`, `ssl_decapsulate`, `ssl_encapsulate`, `ssl_gensecret`.
- **Important behavior/config**:
  - Extensive feature-gated branches (`PSK`, `SRP`, `OCSP`, deprecated APIs, weak/integrity-only ciphers).
  - Server cipher preference and optional ChaCha prioritization logic.
  - TLS1.3 downgrade sentinel insertion in random generation.
  - Supports classic KEX plus KEM encapsulation/decapsulation paths.
- **Dependencies**: Nearly all SSL internals: state machine, record layer, EVP/PKEY, cert store, group/signature logic, callbacks.
- **Integration role**: Central interoperability/control plane for most non-state-machine TLS behavior.
- **Risks**:
  - Very high complexity and broad API surface; regression risk is high.
  - Legacy/deprecated controls and weak/NULL cipher handling increase maintenance/safety burden.
  - Cipher selection correctness depends on many masks/options/callbacks.

### FILE: `sources/security/openssl/ssl/s3_msg.c`
- **Purpose**: ChangeCipherSpec and alert send/dispatch logic for SSL3/TLS-style record handling.
- **Key symbols**: `ssl3_do_change_cipher_spec`, `ssl3_send_alert`, `ssl3_dispatch_alert`.
- **Important behavior**:
  - Builds key block lazily on CCS if needed.
  - Maps/queues alerts, handles retry with record-layer pending state.
  - Fires message/info callbacks after successful alert write/flush.
- **Dependencies**: Record-layer write API, alert mapping (`tls13_alert_code`), callbacks.
- **Integration role**: Critical control-message transport between handshake/state machine and record layer.
- **Risks**:
  - Pending-write state machine (`SSL_ALERT_DISPATCH_*`) is sensitive to caller retry patterns.
  - Misordered CCS/handshake can trigger early-failure paths.

### FILE: `sources/security/openssl/ssl/ssl_asn1.c`
- **Purpose**: ASN.1 serialization/deserialization of `SSL_SESSION`.
- **Key symbols**:
  - ASN.1 schema `SSL_SESSION_ASN1`.
  - Encode/decode APIs: `i2d_SSL_SESSION`, `d2i_SSL_SESSION`, `d2i_SSL_SESSION_ex`.
  - Helpers for octet/string init and bounded copy.
- **Important behavior**:
  - Encodes cipher ID, session/master keys, timing, hostname/tickets, ALPN, group, optional PSK/SRP and peer RPK.
  - Strict length/version checks during decode.
  - Transfers ownership for some decoded ASN1 buffers into `SSL_SESSION`.
- **Dependencies**: OpenSSL ASN.1 framework, X509/PUBKEY codecs, cipher lookup via `ssl3_get_cipher_by_id`.
- **Integration role**: Persistence/resumption boundary for session cache/tickets and external storage.
- **Risks**:
  - Parsing untrusted blobs is high-sensitivity; length/version checks are key.
  - Ownership transfer patterns require care to avoid leaks/double-frees.
  - Unknown cipher IDs fail session restore gracefully but can reduce resumption rates.

**Cross-file study notes**
- DTLS reliability path spans `d1_lib.c` + `d1_msg.c` + `pqueue.c`; read together for timer/retransmit semantics.
- Cipher/method/session interplay spans `methods.c`, `s3_lib.c`, `ssl_asn1.c`.
- BIO adapter behavior (`bio_ssl.c`) is essential for understanding retry semantics observed by applications using BIO chains.

