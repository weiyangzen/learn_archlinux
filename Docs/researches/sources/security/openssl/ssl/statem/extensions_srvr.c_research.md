# Research: sources/security/openssl/ssl/statem/extensions_srvr.c

Source group: `group-027078-e793a9e26adc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/ssl/statem/extensions_srvr.c`

### Purpose
Server-side TLS extension engine for handshake state processing:
- Parses client-to-server (`ctos`) extensions from `ClientHello` / related messages.
- Constructs server-to-client (`stoc`) extensions for `ServerHello`, `HRR`, cert messages, and session ticket flows.
- Encodes policy and compatibility behavior across TLS 1.2, TLS 1.3, DTLS, legacy features, and optional subsystems.

### Important symbols / configuration
- Size/limit guards: `MAX_SUPPORTED_GROUPS`, `MAX_KEY_SHARES`, `MAX_PRE_SHARED_KEYS`, `MAX_COOKIE_SIZE`, `MAX_HRR_SIZE`.
- Cookie format/versioning: `COOKIE_STATE_FORMAT_VERSION`.
- Compile-time feature gates: `OPENSSL_NO_TLS1_3`, `OPENSSL_NO_OCSP`, `OPENSSL_NO_SRTP`, `OPENSSL_NO_ECH`, `OPENSSL_NO_SRP`, `OPENSSL_NO_NEXTPROTONEG`.
- High-impact helpers:
  - Key share path: `extract_keyshares()`, `check_overlap()`, `tls_accept_ksgroup()`.
  - PSK path: `tls_parse_ctos_psk()`, `tls_get_stateful_ticket()`.
  - Stateless retry cookie path: `tls_parse_ctos_cookie()` and `tls_construct_stoc_cookie()`.

### Dependencies
- Internal packet codecs and builders: `PACKET`, `WPACKET`.
- SSL internals: `SSL_CONNECTION`, `SSL_CTX`, `SSL_SESSION`, `SSLfatal`, `tls1_*`, `ssl_*`, group/cipher selection helpers.
- Crypto primitives: `EVP_MD_CTX`, HMAC via `EVP_DigestSign*`, key/cipher operations.
- Optional external domains: OCSP, SRTP, ECH, NPN, SRP callbacks.

### Integration role
- Sits on the handshake critical path: called by server handshake message processors to validate incoming extension semantics and synthesize outgoing extension blocks.
- Drives negotiated state in `s->ext`, `s->s3`, and `s->session`, influencing:
  - Key exchange mode/group selection and HRR behavior.
  - Resumption/PSK acceptance and binder validation.
  - Early data acceptance gates.
  - SNI/ALPN/status_request/cert_type extension outcomes.

### Risks / sharp edges
- Very high branching complexity; behavior depends on handshake phase, resumption status, TLS version, and options flags.
- Memory-lifecycle sensitivity with repeated parse/replace patterns (`OPENSSL_free`, stack frees, session swaps).
- Security-sensitive checks concentrated here:
  - Cookie HMAC verification and replay age tolerance.
  - PSK binder verification and identity matching.
  - Group/order/overlap validation for key shares.
- Compatibility-vs-strictness tradeoffs (e.g., tolerated out-of-order keyshares, legacy extension handling) may hide interoperability/security regressions if modified casually.

### Study notes
- Best read in clusters: identity/SNI, crypto negotiation (groups/key_share/psk), tickets/cookies/early_data, then legacy/optional extensions.
- Track where each parse function mutates connection state and where corresponding construct functions consume that state.
- For regressions, focus first on `key_share`, `psk`, and `cookie` flows; they couple parsing, crypto state setup, and transcript behavior.

---

## FILE: `sources/security/openssl/ssl/statem/statem.c`

### Purpose
Core SSL/TLS/DTLS handshake state machine driver:
- Orchestrates message flow (`READING`/`WRITING`) and handshake-state transitions.
- Handles nonblocking I/O continuation semantics, callback signaling, timer interactions, and fatal-state behavior.

### Important symbols / configuration
- Main control enums/functions:
  - `SUB_STATE_RETURN`, `state_machine()`.
  - `read_state_machine()` with `READ_STATE_HEADER/BODY/POST_PROCESS`.
  - `write_state_machine()` with `WRITE_STATE_TRANSITION/PRE_WORK/SEND/POST_WORK`.
- Public state helpers:
  - `SSL_get_state`, `SSL_in_init`, `SSL_is_init_finished`, `SSL_in_before`.
  - `ossl_statem_clear`, `ossl_statem_set_renegotiate`, `ossl_statem_fatal`, `ossl_statem_send_fatal`.
- Safety assertion macro: `check_fatal(s)`.

### Dependencies
- Delegates protocol-specific transitions/work to client/server side function tables:
  - `ossl_statem_{server,client}_{read_transition,process_message,post_process_message,...}`
  - `ossl_statem_{server,client}_{write_transition,pre_work,post_work,construct_message}`
- Relies on TLS/DTLS message IO helpers (`tls_get_message_*`, `dtls_get_message*`, `ssl_do_write`, `dtls1_do_write`), `WPACKET`, and BIO flushing.
- Uses record-layer hooks (`set_in_init`) and optional SCTP DTLS controls.

### Integration role
- Central handshake execution entrypoints: `ossl_statem_connect()` and `ossl_statem_accept()`.
- Bridges API calls and protocol engines:
  - Initializes handshake buffers/context.
  - Alternates read/write sub-state machines until success, NBIO pause, or fatal error.
  - Maintains flags consumed elsewhere (`in_init`, `in_handshake`, early-data transitions, app-data/export eligibility).

### Risks / sharp edges
- NBIO correctness depends on preserving sub-state and work-state exactly; small transition bugs can deadlock or mis-sequence handshake.
- Fatal-path invariants are strict; unexpected error paths trigger `check_fatal` assertions and fallback internal errors.
- Subtle state semantics around early data (`ossl_statem_check_finish_init`, `ossl_statem_skip_early_data`) and renegotiation/app-data allowances.
- DTLS/SCTP branches add protocol-specific behavior (timers, stream constraints) that can diverge from TLS code paths.

### Study notes
- Read top-down: initialization in `state_machine()`, then read loop, then write loop.
- Map each `SUB_STATE_ERROR` return to “NBIO or fatal” and verify caller expectations.
- For debugging, inspect transitions chosen by server/client callback sets rather than this file alone; this file is the dispatcher/scheduler.

