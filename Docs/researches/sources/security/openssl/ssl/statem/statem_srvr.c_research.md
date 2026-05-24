# Research: sources/security/openssl/ssl/statem/statem_srvr.c

Source group: `group-027081-3d98d2dedbc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/ssl/statem/statem_srvr.c`

**Purpose**
- Implements the server-side TLS/DTLS handshake state machine: read transitions, write transitions, message construction, message parsing, and per-state pre/post work.
- Handles both TLS 1.3 and pre-1.3 flows, including special paths for DTLS, resumption tickets, client auth, early data, and post-handshake auth.

**Important symbols and configuration points**
- State transition cores:
  - `ossl_statem_server13_read_transition`, `ossl_statem_server_read_transition`
  - `ossl_statem_server13_write_transition`, `ossl_statem_server_write_transition`
- Work hooks:
  - `ossl_statem_server_pre_work`, `ossl_statem_server_post_work`
- Message dispatch:
  - `ossl_statem_server_construct_message`
  - `ossl_statem_server_process_message`
  - `ossl_statem_server_post_process_message`
- Handshake parsing/construction highlights:
  - ClientHello path: `tls_process_client_hello`, `tls_early_post_process_client_hello`, `tls_post_process_client_hello`
  - Key exchange handlers: `tls_process_cke_*` (PSK/RSA/DHE/ECDHE/SRP/GOST)
  - Server flight builders: `tls_construct_server_hello`, `tls_construct_server_key_exchange`, `tls_construct_certificate_request`, `tls_construct_server_certificate`, `tls_construct_new_session_ticket`
- Feature/compile guards:
  - `OPENSSL_NO_ECH`, `OPENSSL_NO_OCSP`, `OPENSSL_NO_COMP_ALG`, `OPENSSL_NO_NEXTPROTONEG`, `OPENSSL_NO_SRP`, `OPENSSL_NO_GOST`, `OPENSSL_NO_SCTP`, `OPENSSL_NO_PSK`
- Key policy/config influences:
  - `SSL_VERIFY_*`, `SSL_OP_*` flags (renegotiation, no-ticket, middlebox compat, cert compression, anti-replay)
  - `session_cache_mode`, ALPN/NPN callbacks, status callbacks, ticket callbacks.

**Dependencies**
- Internal SSL machinery: `ssl_local.h`, `statem_local.h`, record layer methods, handshake transcript/digest helpers, extension parsing/serialization.
- Crypto primitives and APIs: EVP, X509, OCSP, ASN.1, BN, RAND, HMAC/cipher contexts.
- Packet serializers/parsers: `WPACKET`, `PACKET`.
- Protocol-specific helpers: DTLS cookie verify/generation, TLS 1.3 key schedule updates, ECH helper routines.

**Integration role**
- Central coordinator between:
  - low-level message framing/parsing,
  - crypto/key schedule transitions,
  - session cache/ticket lifecycle,
  - extension negotiation (ALPN, status, ECH, cert compression),
  - application callbacks (client_hello_cb, cert_cb, status_cb, ALPN select, ticket key/gen callbacks).
- Enforces protocol legality by state, message type, and negotiated version.

**Risks and sensitive areas**
- High state complexity across TLS versions and feature flags increases regression risk (especially HRR + ECH + early data + PHA combinations).
- Security-critical parsing and transition validation; malformed length/state handling must remain strict to avoid downgrade/confusion bugs.
- Ticket issuance logic has subtle policy branches (`SSL_OP_NO_TICKET`, cache mode, anti-replay, PSK mode); behavior changes can affect resumption/0-RTT semantics.
- Many callback-controlled branches can alter control flow (`*_cb` return codes) and are easy to mis-handle in apps.
- Memory ownership is delicate in session replacement paths (post-handshake auth, cert/RPK updates, ticket duplication); leaks or stale pointers are plausible failure modes.

**Study notes**
- Read this file in three passes: state transitions first, message constructors/processors second, ticket/session handling third.
- Trace TLS 1.3 “happy path” first (`ClientHello -> ServerHello -> EncryptedExtensions -> [Cert*] -> Finished -> NST`) before legacy TLS.
- Pay attention to invariants:
  - `received_client_cert()` drives `CertificateVerify` expectations.
  - Record-boundary checks for TLS 1.3 (`ClientHello`, `EndOfEarlyData`) are explicit.
  - Session immutability is preserved by duplicating cached sessions before mutation.
- Good audit hotspots: `tls_process_client_hello`, `tls_construct_server_hello` (HRR/ECH transcript effects), `tls_construct_new_session_ticket`, and all `tls_process_cke_*` handlers.

