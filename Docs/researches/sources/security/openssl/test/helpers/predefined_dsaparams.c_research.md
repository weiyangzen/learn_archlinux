# Research: sources/security/openssl/test/helpers/predefined_dsaparams.c

Source group: `group-027114-1692fb6a0078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/helpers/cmp_testlib.c`
- **Purpose:** Small CMP test helpers for loading CMP PKI messages, ASN.1 sanity checks, stack-of-cert comparisons, and ref-count-safe push.
- **Important symbols/config:**
  - `load_pkimsg()`: wraps `OSSL_CMP_MSG_read`.
  - `valid_asn1_encoding()`: checks DER-encodability via `i2d_OSSL_CMP_MSG`.
  - `STACK_OF_X509_cmp()` (ordered compare), `STACK_OF_X509_cmp_deep()` (unordered compare intent).
  - `STACK_OF_X509_push1()`: `X509_up_ref` + push with rollback on failure.
  - `print_to_bio_out()`: routes CMP logging to global `bio_out`.
- **Dependencies:** OpenSSL CMP/X509 APIs, test framework macros (`TEST_ptr`), `testutil` global output BIO.
- **Integration role:** Shared utility layer for CMP-focused tests.
- **Risks:** In `STACK_OF_X509_cmp_deep()`, `idx < 0` returns `0` (equal) despite mismatch intent; this can mask failures.
- **Study notes:** Compare helper semantics with call sites; verify whether “0 means equal” is consistently assumed.

## FILE: `sources/security/openssl/test/helpers/cmp_testlib.h`
- **Purpose:** Public test-helper interface for CMP tests.
- **Important symbols/config:**
  - Guarded by `#ifndef OPENSSL_NO_CMP`.
  - `CMP_TEST_REFVALUE_LENGTH` constant.
  - Prototypes matching `cmp_testlib.c`.
- **Dependencies:** `<openssl/cmp.h>`, `<openssl/pem.h>`, `<openssl/rand.h>`, internal `cmp_local.h`, `testutil.h`.
- **Integration role:** Central declaration point consumed by CMP test sources.
- **Risks:** Exposes internal CMP header path (`../../crypto/cmp/cmp_local.h`), coupling tests to internals.
- **Study notes:** Useful map of available CMP helper primitives.

## FILE: `sources/security/openssl/test/helpers/handshake.c`
- **Purpose:** Full TLS/DTLS handshake test harness driving client/server in-process, with configurable callbacks/features and rich result capture.
- **Important symbols/config:**
  - `HANDSHAKE_RESULT_new/free`.
  - `configure_handshake_ctx()` / `configure_handshake_ssl()`: wires SNI/ClientHello, OCSP, NPN/ALPN, CT, SRP, session-ticket callbacks, max fragment settings, cert verification behavior.
  - Peer state machine: `PEER`, `peer_status_t`, connect phases (`HANDSHAKE`, `APPLICATION_DATA`, `SHUTDOWN`, etc.).
  - Core loop: `do_handshake_internal()` with alternating half-duplex progress and retry/error classification.
  - `do_handshake()`: supports second pass for resumption tests.
- **Dependencies:** OpenSSL SSL/OCSP/X509 internals, `ssl_test_ctx` configs, `testutil`, optional SCTP/SRP/CT/NPN features via compile-time guards.
- **Integration role:** Primary execution engine behind SSL test recipe scenarios.
- **Risks:**
  - Global/static state (`ex_data_idx`, `n_retries`, OCSP globals) is not thread-safe.
  - Heavy compile-time feature branching changes behavior materially.
  - Long retry loops/time-based exits can hide deadlock-ish states as generic internal errors.
- **Study notes:** Read alongside `ssl_test_ctx.[ch]`; most behavior is config-driven through those enums/fields.

## FILE: `sources/security/openssl/test/helpers/handshake.h`
- **Purpose:** Types and API for handshake helper harness.
- **Important symbols/config:**
  - `CTX_DATA`: per-CTX runtime data (NPN/ALPN/SRP/session-ticket appdata).
  - `HANDSHAKE_RESULT`: dense outcome struct (alerts, protocol, ticket/session info, negotiated protocols, key/signature types, CA names, cipher, appdata).
  - `do_handshake()` and SRP configurator prototype.
- **Dependencies:** `ssl_test_ctx.h`, OpenSSL SSL/X509 stack types.
- **Integration role:** Contract between handshake engine and test assertions.
- **Risks:** Large mutable result struct increases maintenance burden when protocol features evolve.
- **Study notes:** This header is the quickest way to see what handshake outcomes tests can assert.

## FILE: `sources/security/openssl/test/helpers/handshake_srp.c`
- **Purpose:** SRP-specific handshake configuration split from generic handshake code.
- **Important symbols/config:**
  - `OPENSSL_SUPPRESS_DEPRECATED` due SRP deprecation.
  - `client_srp_cb`, `server_srp_cb`.
  - `configure_handshake_ctx_for_srp()`: copies SRP credentials into `CTX_DATA`, sets callbacks/args.
- **Dependencies:** Deprecated SRP APIs (`<openssl/srp.h>`), `handshake.h`, `testutil`.
- **Integration role:** Optional extension called from `configure_handshake_ctx()` when SRP is enabled at build/runtime config.
- **Risks:** SRP is deprecated; eventual API removal will require pruning dependent test paths.
- **Study notes:** Memory ownership is explicit (duplicated strings into context data, later freed by handshake cleanup).

## FILE: `sources/security/openssl/test/helpers/noisydgrambio.c`
- **Purpose:** Custom BIO filter to simulate lossy/noisy/bandwidth-limited datagram networks for QUIC/DTLS-style tests.
- **Important symbols/config:**
  - `BIO_CTRL_NOISE_*` control handling in `noisy_dgram_ctrl`.
  - `bandwidth_limit()` with sliding 10ms window.
  - Noise modes: drop/duplicate/delay/bitflips (`get_noise`, `flip_bits`).
  - `noisy_dgram_recvmmsg()` mutates incoming message vector; supports reinjection scheduling and backoff.
  - `bio_f_noisy_dgram_filter()` method factory.
- **Dependencies:** OpenSSL BIO/BIO_MSG APIs, `quictestlib` helpers (`bio_msg_copy`), internal time helpers.
- **Integration role:** Transport-fault injection layer used by QUIC tests.
- **Risks:**
  - Not thread-safe static BIO method singleton.
  - Assumes uniform `data_len` across `BIO_MSG` array.
  - Approximate limiter (drops all subsequent packets once threshold hit).
- **Study notes:** Control-plane knobs (`noise_rate`, bandwidth, backoff, custom clock) are key for deterministic stress tests.

## FILE: `sources/security/openssl/test/helpers/pkcs12.c`
- **Purpose:** Builder/checker utilities for constructing and validating PKCS#12 test artifacts in-memory (and optionally on disk).
- **Important symbols/config:**
  - Global toggles: `write_files`, `legacy`, `test_ctx`, `test_propq`.
  - Builder lifecycle: `new_pkcs12_builder` → `start_*`/`add_*` → `end_*`.
  - Encoding paths: legacy vs provider-aware `_ex` APIs.
  - Attribute support (`add_attributes`), bag types (cert/key/secret), MAC handling.
  - Validation helpers: decode safes/contentinfo, compare attrs and payload objects.
- **Dependencies:** OpenSSL PKCS12/X509/EVP/ASN.1 APIs, test macros.
- **Integration role:** Reusable fixture machinery for PKCS#12 parser/encoder tests across algorithm/provider modes.
- **Risks:**
  - Global mutable mode/context flags are process-wide and non-thread-safe.
  - `check_attrs()` confirms present attrs but does not explicitly fail on unexpected extras.
- **Study notes:** Good reference for old vs new provider-aware PKCS#12 API migration patterns.

## FILE: `sources/security/openssl/test/helpers/pkcs12.h`
- **Purpose:** Public test utility interface and data structs for PKCS#12 helper module.
- **Important symbols/config:**
  - `PKCS12_ATTR`, `PKCS12_ENC`, `PKCS12_BUILDER`.
  - Global-setting APIs (`*_set_legacy/libctx/propq/write_files`).
  - Build/check function families for safes/contentinfo/bags.
- **Dependencies:** OpenSSL PKCS12/X509 headers, `testutil.h`.
- **Integration role:** Shared contract for PKCS#12 test cases.
- **Risks:** API relies on strict call ordering and mutable `success` flag discipline.
- **Study notes:** Read as a mini-DSL for scripted PKCS#12 fixture assembly.

## FILE: `sources/security/openssl/test/helpers/pktsplitbio.c`
- **Purpose:** Custom BIO filter that splits multi-packet QUIC datagrams into one-packet datagrams.
- **Important symbols/config:**
  - `pkt_split_dgram_recvmmsg()`: parses QUIC headers, slices remainder into new `BIO_MSG` slots.
  - `bio_f_pkt_split_dgram_filter()` singleton method factory.
- **Dependencies:** OpenSSL BIO APIs, QUIC wire parser (`ossl_quic_wire_decode_pkt_hdr`), `QTEST_DATA`.
- **Integration role:** Enables tests that require packet-per-datagram behavior.
- **Risks:** Assumes equal `data_len` across incoming messages and available output slots; minimal robustness for malformed packet layout.
- **Study notes:** Complements noisy filter; both are stackable in `quictestlib`.

## FILE: `sources/security/openssl/test/helpers/predefined_dhparams.c`
- **Purpose:** Supplies deterministic predefined DH/DHX parameter sets as `EVP_PKEY` for tests.
- **Important symbols/config:**
  - Generic builders: `get_dh_from_pg_bn()`, `get_dh_from_pg()`.
  - Exported sets: `get_dh512`, `get_dhx512`, `get_dh1024dsa`, `get_dh2048`, `get_dh4096`.
  - Uses `EVP_PKEY_fromdata` with FFC params (`P`, `G`, optional `Q`).
- **Dependencies:** EVP/OSSL_PARAM_BLD/BN APIs; compile-guarded by `OPENSSL_NO_DH`.
- **Integration role:** Stable parameter fixtures for key-exchange and compatibility tests.
- **Risks:** Includes weak legacy sizes (512/1024) intentionally for test coverage; must not be treated as production guidance.
- **Study notes:** Illustrates provider-era param import flow for FFC keys.

## FILE: `sources/security/openssl/test/helpers/predefined_dhparams.h`
- **Purpose:** Declarations for predefined DH parameter helper functions.
- **Important symbols/config:** Prototypes for five DH/DHX getters under `#ifndef OPENSSL_NO_DH`.
- **Dependencies:** `<openssl/evp.h>`.
- **Integration role:** Header bridge for tests needing deterministic DH params.
- **Risks:** Prototype arg name typo (`libct`) in `get_dh1024dsa` is harmless but noisy.
- **Study notes:** Minimal header; behavior details live entirely in `.c`.

## FILE: `sources/security/openssl/test/helpers/predefined_dsaparams.c`
- **Purpose:** Loads fixed DSA parameters (p/q/g) for tests via low-level deprecated DSA APIs.
- **Important symbols/config:**
  - `load_dsa_params()`: `DSA_new` + `BN_bin2bn` + `DSA_set0_pqg`.
  - Large static byte arrays sourced from test PEM conversion.
- **Dependencies:** Deprecated DSA/BN APIs, internal deprecation allowance, compile guard `OPENSSL_NO_DSA`.
- **Integration role:** Deterministic DSA domain parameter fixture for legacy tests.
- **Risks:** Deprecation surface; future cleanup likely needed when low-level DSA paths are retired.
- **Study notes:** Ownership transfer in `DSA_set0_pqg` is handled correctly with fallback frees on failure.

## FILE: `sources/security/openssl/test/helpers/predefined_dsaparams.h`
- **Purpose:** Declaration for DSA param loader helper.
- **Important symbols/config:** `DSA *load_dsa_params(void);`
- **Dependencies:** `<openssl/dsa.h>`.
- **Integration role:** Small API surface for tests that need static DSA params.
- **Risks:** Implicitly ties consumers to deprecated DSA type usage.
- **Study notes:** Straightforward companion to `.c`.

## FILE: `sources/security/openssl/test/helpers/quictestlib.c`
- **Purpose:** QUIC test orchestration and fault-injection framework: client/server object setup, connection loops, timeout/time simulation, packet/datagram mutation hooks.
- **Important symbols/config:**
  - `qtest_create_quic_objects()`: builds client SSL + `QUIC_TSERVER`, wires BIO chains (optional noise/pkt-split/filter BIOs), ALPN, fake time, trace callbacks.
  - Connection lifecycle: `qtest_create_quic_connection[_ex]`, `qtest_shutdown`, `qtest_wait_for_timeout`.
  - Fault injector `QTEST_FAULT` and listener registration for:
    - plaintext packet (`qtest_fault_set_packet_plain_listener`)
    - handshake message / EncryptedExtensions
    - cipher packet
    - datagram
  - Resize/edit helpers for mutated buffers.
  - Bandwidth/noise control via BIO ctrl wrappers.
- **Dependencies:** Internal QUIC test server + wire/packet internals, threading helpers, custom BIO methods from helper files.
- **Integration role:** Core infrastructure for QUIC conformance, robustness, and negative-path tests.
- **Risks:**
  - Significant global/static state (thread sync vars, fake time lock/state, BIO method singleton) limits thread-safe parallelism.
  - Mutation helpers rely on fixed growth allowances and assumptions about packet sizing/layout.
- **Study notes:** Central file for understanding QUIC test architecture; pair with `quictestlib.h` and noisy/pktsplit BIO helpers.

## FILE: `sources/security/openssl/test/helpers/quictestlib.h`
- **Purpose:** Public API for QUIC test object creation, handshake/shutdown driving, and fault injection callbacks/helpers.
- **Important symbols/config:**
  - `QTEST_FAULT`, `QTEST_DATA`, `QTEST_ENCRYPTED_EXTENSIONS`.
  - Flags: `QTEST_FLAG_BLOCK`, `FAKE_TIME`, `NOISE`, `PACKET_SPLIT`, `CLIENT_TRACE`.
  - Mutation callback typedefs and associated setters.
  - BIO noise control constants and custom BIO method declarations.
- **Dependencies:** `<openssl/ssl.h>`, internal QUIC tserver header.
- **Integration role:** Stable interface used by QUIC tests to compose transport conditions and protocol mutations.
- **Risks:** Public exposure of many low-level mutation points can make tests brittle against internal wire-format refactors.
- **Study notes:** Best entry point before diving into `quictestlib.c`.

## FILE: `sources/security/openssl/test/helpers/ssl_test_ctx.c`
- **Purpose:** Parser/loader for SSL test configuration sections into `SSL_TEST_CTX`, including enum parsing, defaults, nested client/server/resume configs, and cleanup.
- **Important symbols/config:**
  - Parse helpers/macros for boolean/string/int and enum mapping.
  - Enum tables and name helpers for result/protocol/alerts/modes/etc.
  - Section parsers: `parse_client_options`, `parse_server_options`.
  - Main loader: `SSL_TEST_CTX_create(conf, test_section, libctx)`.
  - Defaults: `app_data_size=256`, `max_fragment_size=512`.
- **Dependencies:** OpenSSL CONF API, SSL constants, internal TLS groups mapping, `testutil`.
- **Integration role:** Converts recipe/config files into structured inputs consumed by handshake/QUIC test harnesses.
- **Risks:**
  - Unknown option or bad value causes hard parse failure (strict by design).
  - Uses `atoi` for integer fields (no range/error diagnostics).
  - Extensive enum mapping must be kept synced with protocol feature growth.
- **Study notes:** This is the canonical source for supported test config keys and valid string values.

## FILE: `sources/security/openssl/test/helpers/ssl_test_ctx.h`
- **Purpose:** Type system and API for SSL test configuration and expectations.
- **Important symbols/config:**
  - Core enums: result, verify callback, servername modes, ticket/session/compression, method, handshake mode, CT/cert-status.
  - Config structs: `SSL_TEST_CLIENT_CONF`, `SSL_TEST_SERVER_CONF`, `SSL_TEST_EXTRA_CONF`, `SSL_TEST_CTX`.
  - API: enum-to-name helpers, context creation/new/free.
- **Dependencies:** OpenSSL CONF/SSL/X509 stack types.
- **Integration role:** Shared schema between config parser, handshake engine, and test assertion logic.
- **Risks:** Large monolithic struct with many optional fields can drift if producer/consumer assumptions diverge.
- **Study notes:** Treat as schema contract; `.c` defines parsing/ownership behavior.

