# Research: sources/security/openssl/ssl/statem/statem_local.h

Source group: `group-027080-a3ba945b857e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/ssl/statem/statem_lib.c`

**Purpose**
- Core shared implementation for TLS/DTLS handshake state-machine mechanics: message I/O, transcript hashing, cert/signature processing, protocol version negotiation, handshake finalization, and alert/error mapping.
- Provides logic used by both client and server paths, including TLS 1.3-specific flows (HRR, KeyUpdate, PHA, compressed certs, RPK).

**Important Symbols / Configuration**
- `hrrrandom[]`: fixed HelloRetryRequest ServerHello.random marker (RFC 8446 behavior).
- `ssl3_do_write()`, `tls_get_message_header()`, `tls_get_message_body()`: low-level handshake message framing/read-write + transcript feed points.
- `tls_construct_cert_verify()` / `tls_process_cert_verify()`: CertificateVerify sign/verify with provider-based EVP APIs and TLS version/digest params.
- `tls_construct_finished()` / `tls_process_finished()` / `ssl3_take_mac()`: Finished MAC generation/verification and cipher-state transition hooks.
- `tls_process_key_update()` / `tls_construct_key_update()`: TLS 1.3 key update semantics and request handling.
- Version machinery: `ssl_version_cmp()`, `ssl_version_supported()`, `ssl_choose_server_version()`, `ssl_choose_client_version()`, `ssl_get_min_max_version()`, `ssl_set_client_hello_version()`, plus `tls_version_table[]` and `dtls_version_table[]`.
- Certificate transport helpers: `ssl3_output_cert_chain()`, `ssl_add_cert_chain()`, `tls_process_rpk()`, `tls_output_rpk()`, `tls_get_peer_pkey()`.
- Post-handshake auth transcript handling: `tls13_save_handshake_digest_for_pha()`, `tls13_restore_handshake_digest_for_pha()`.
- Validation/alerts: `x509table[]`, `ssl_x509err2alert()`.
- Feature gates via compile-time macros (`OPENSSL_NO_GOST`, `OPENSSL_NO_COMP_ALG`, `OPENSSL_NO_ECH`, `OPENSSL_NO_SCTP`, etc.) and runtime options (`SSL_OP_NO_COMPRESSION`, `SSL_MODE_NO_AUTO_CHAIN`, protocol min/max, security level).

**Dependencies**
- Internal SSL state and APIs via `ssl_local.h` / `statem_local.h`.
- Packet builders/parsers (`WPACKET`, `PACKET`) and record-layer read/write methods.
- EVP/provider stack for signatures and digests (`EVP_DigestSignInit_ex`, `EVP_DigestVerifyInit_ex`, params such as `OSSL_SIGNATURE_PARAM_TLS_VERSION`).
- X.509 and chain-building (`X509_STORE_CTX`, `ssl_security_cert_chain`), plus extension parsing/constructing functions.
- Compression framework (`COMP_*`) for TLS 1.3 compressed certificate support.

**Integration Role**
- Acts as the “shared backbone” for `ossl_statem_client_*` and `ossl_statem_server_*` flows declared elsewhere.
- Bridges handshake state transitions with cryptographic operations, certificate handling, extension framework, and record-layer state changes.
- Centralizes policy checks (version/cipher/digest availability) before and during handshake progression.

**Risks / Sensitive Areas**
- Transcript correctness is critical: special-case exclusions (HRR synthetic hash, TLS 1.3 KeyUpdate/NewSessionTicket) can cause interop or security failures if altered.
- Version negotiation and downgrade sentinel logic are easy to regress, especially across TLS 1.2/1.3 boundaries and fallback behavior.
- Legacy compatibility branches (GOST reversal, DTLS1_BAD_VER, TLS 1.2 RPK zero-length interpretation) are subtle and security-sensitive.
- Buffer growth and message-length validation paths must remain strict to avoid memory pressure or parsing bugs.
- Cert/signature provider parameter handling (digest/TLS version) is compatibility-sensitive with older providers.

**Study Notes**
- Trace handshake data path in order: `tls_get_message_header/body` → per-message processors → `tls_finish_handshake`.
- Map TLS 1.3-only branches first (HRR, key updates, PHA, RPK/compressed cert), then compare TLS <=1.2 behavior.
- When auditing changes, verify transcript-hash inputs and record-boundary checks before checking higher-level state transitions.

---

## FILE: `sources/security/openssl/ssl/statem/statem_local.h`

**Purpose**
- Private state-machine header defining internal limits, enums, and function contracts for TLS/DTLS handshake processing.
- Declares all client/server read-write transition hooks, message constructors/parsers, and extension handlers used across statem modules.

**Important Symbols / Configuration**
- Handshake message size caps (e.g., `SERVER_HELLO_MAX_LENGTH`, `CERTIFICATE_VERIFY_MAX_LENGTH`, `SESSION_TICKET_MAX_LENGTH_TLS13`) enforcing parser bounds.
- Internal message/extension constants: `SSL3_MT_DUMMY`, `TLSEXT_TYPE_invalid`, GREASE placeholders.
- `MSG_PROCESS_RETURN` and `confunc_f`: core control-flow interfaces for state-machine message processing.
- Full prototype surface for:
  - client/server state-transition functions (`ossl_statem_client_*`, `ossl_statem_server_*`);
  - common message I/O and processing (`tls_get_message_header/body`, `tls_process_finished`, `tls_finish_handshake`);
  - extension collection/validation/parse/construct pipeline;
  - certificate/RPK helpers and PHA digest save/restore;
  - optional feature handlers (compressed cert, NPN, SRTP, ECH, GOST).

**Dependencies**
- Internal packet/state headers (`internal/packet.h`, `internal/statem.h`) and `ssl_local.h`.
- Strong compile-time feature partitioning via `#ifndef OPENSSL_NO_*` guards.

**Integration Role**
- Serves as the internal contract tying together `statem_lib.c`, client/server state modules, and extension modules.
- Enables consistent dispatch and strict context typing for each handshake phase and extension context.

**Risks / Sensitive Areas**
- Size constants and prototypes are protocol-safety boundaries; mismatches against implementation can cause parse bugs or silent truncation assumptions.
- Large API surface increases coupling; signature or context changes require synchronized updates across many translation units.
- Feature-guard complexity can hide dead paths or break builds in specific config matrices.

**Study Notes**
- Use this file as the index for navigating state-machine code paths and extension handlers.
- For any handshake message, locate the declared constructor/parser here, then follow into implementation files for behavior and state transitions.
- Keep a matrix of feature guards (`OPENSSL_NO_*`) when reviewing portability or CI build failures.

