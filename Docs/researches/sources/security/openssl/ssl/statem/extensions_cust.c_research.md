# Research: sources/security/openssl/ssl/statem/extensions_cust.c

Source group: `group-027077-bf253a2399e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/ssl/statem/README.md`

- **Purpose**: Design notes for the newer OpenSSL handshake state machine (post-1.0.2), focused on reducing duplication and centralizing transition logic.
- **Important symbols/config**: Conceptual split between:
  - message-flow state (I/O flow, retries, flush behavior)
  - handshake state (which handshake message/state is active)
  Also defines module boundaries: `statem.c` core + client/server specializations + common helpers.
- **Dependencies**: Ties into `statem.h`, `statem_local.h`, and per-role/per-protocol files (`statem_clnt.c`, `statem_srvr.c`, `statem_dtls.c`, `statem_lib.c`).
- **Integration role**: Architecture contract for how handshake processing should be structured and maintained across TLS/DTLS and client/server.
- **Risks**: Drift from stated rules (especially “only state machine changes state”) can reintroduce hard-to-validate transition bugs.
- **Study notes**: Read this first, then `statem.c` state comments, then extension handling files to see how policy is enforced in code.

---

## FILE: `sources/security/openssl/ssl/statem/extensions.c`

- **Purpose**: Central extension framework for TLS/DTLS handshake messages: validate, collect, parse, construct, init/finalize, and enforce context legality.
- **Important symbols/configuration**:
  - `EXTENSION_DEFINITION` and `ext_defs[]` are the core registry.
  - Registry order is semantic (dependency ordering) and coupled to `TLSEXT_IDX_*` indexes.
  - Context flags (`SSL_EXT_*`) and helpers: `validate_context()`, `extension_is_relevant()`, `should_add_extension()`.
  - Core flow APIs: `tls_collect_extensions()`, `tls_parse_extension()`, `tls_parse_all_extensions()`, `tls_construct_extensions()`.
  - ECH-specific handling via `ech_handling` values and helpers (`ossl_ech_same_ext`, `ossl_ech_2bcompressed`, etc.).
- **Dependencies**: `ssl_local.h`, `statem_local.h`, PACKET/WPACKET APIs, custom extension subsystem, TLS 1.3 key share/PSK logic, optional features behind compile flags (`OPENSSL_NO_ECH`, `OPENSSL_NO_OCSP`, etc.).
- **Integration role**: Dispatcher and policy gate between handshake state-machine and per-extension parser/constructor implementations (`extensions_clnt.c`, server analogs, custom callbacks).
- **Risks**:
  - **Order-coupling risk**: changing `ext_defs[]` order/count impacts index constants and tests.
  - **Compile-time variance risk**: feature flags alter effective extension set/order; ECH compression ordering can affect fixed test vectors.
  - **Protocol correctness risk**: unsolicited/duplicate extension handling and TLS1.3 mandatory-extension checks are strict and easy to regress.
- **Study notes**: Trace one handshake path as: collect -> parse-all (+finalizers) and construct -> mark sent flags. Keep a separate map of TLS1.3 finalizers (`final_key_share`, `final_psk`, `final_early_data`) since they enforce key invariants.

---

## FILE: `sources/security/openssl/ssl/statem/extensions_clnt.c`

- **Purpose**: Client-side built-in extension constructors (`ctos_*`) and server-response parsers (`parse_stoc_*`).
- **Important symbols/configuration**:
  - Constructors for most client-offered extensions (SNI, groups, sigalgs, key_share, PSK, ALPN, early_data, cert type, ECH, GREASE).
  - `negotiate_dhe()` drives whether groups/point formats should be sent based on enabled ciphers + groups.
  - TLS 1.3 key exchange and PSK internals: `add_key_share()`, `tls_construct_ctos_psk()`, binder flow via `tls_psk_do_binder()` (in `extensions.c`).
  - HRR and resumption handling paths in `tls_parse_stoc_key_share()`, `tls_parse_stoc_psk()`, `tls_parse_stoc_early_data()`.
- **Dependencies**: TLS group APIs (`tlsgroups`), EVP/PKEY, session/ticket state, callback hooks (OCSP/NPN/etc.), ECH helpers, option flags (`SSL_OP_GREASE`, `SSL_OP_TLSEXT_PADDING`, NO_* toggles).
- **Integration role**: Function implementations referenced by `ext_defs[]`; this file is the client half of extension behavior while orchestration remains in `extensions.c`.
- **Risks**:
  - **State coupling risk**: HRR paths mutate `s->s3.tmp.*` keyshare arrays; mishandling can break retry or leak stale assumptions.
  - **Cross-feature interaction risk**: early data gating depends on ALPN/SNI/session consistency; ECH inner/outer dual-pass logic adds branching complexity.
  - **Interop risk**: GREASE, padding workaround, and legacy extensions (NPN/renegotiate) are compatibility-sensitive.
- **Study notes**: Study by extension families: (1) version/group/keyshare, (2) PSK/0-RTT, (3) identity/privacy (SNI/ECH), then legacy interop extensions.

---

## FILE: `sources/security/openssl/ssl/statem/extensions_cust.c`

- **Purpose**: Custom extension framework for application-registered TLS extensions, including legacy callback compatibility wrappers.
- **Important symbols/configuration**:
  - Registration/search/lifecycle: `ossl_tls_add_custom_ext_intern()`, `custom_ext_find()`, `custom_ext_init()`, `custom_ext_add()`, `custom_ext_parse()`.
  - Copy/free support for SSL object duplication: `custom_exts_copy()`, `custom_exts_copy_flags()`, `custom_exts_free()`.
  - Legacy API bridge wrappers: `custom_ext_add_old_cb_wrap`, `custom_ext_parse_old_cb_wrap`, etc.
  - Support checks: `SSL_extension_supported()` and registration restrictions.
- **Dependencies**: `custom_ext_method` tables on `SSL_CTX/SSL`, context/role enums, built-in extension policy (`should_add_extension`, `extension_is_relevant`), callback alert plumbing (`SSLfatal`).
- **Integration role**: Extends built-in extension pipeline with app-defined handlers while enforcing protocol/context/sent-received rules.
- **Risks**:
  - **Misregistration risk**: conflicting ext types, wrong contexts, or missing callbacks can silently skip behavior or hard-fail handshake.
  - **State-flag risk**: `SSL_EXT_FLAG_SENT/RECEIVED` correctness is critical to unsolicited-extension checks.
  - **Legacy-wrapper ownership risk**: old-style callback wrapper allocations must be copied/freed correctly.
- **Study notes**: Follow registration constraints first (`SSL_extension_supported`, CT exception), then runtime flow (`custom_ext_add` on send, `custom_ext_parse` on receive), then object-copy semantics for session/thread safety.

