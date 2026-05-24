# Research: sources/security/openssl/test/sslapitest.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/sslapitest.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/sslapitest.c/chunk-f3ce369c4e9e-00001-of-00002_research.md` |
| 2 | 262144-478039 | `Docs/researches/chunks/sources/security/openssl/test/sslapitest.c/chunk-f3ce369c4e9e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f3ce369c4e9e-00001-of-00002`

## CHUNK Notes — `sources/security/openssl/test/sslapitest.c` (bytes 0–262144)

### Purpose
This chunk is the core of OpenSSL’s SSL/TLS API regression and behavior test suite. It validates handshake behavior, session/ticket semantics, key logging, OCSP stapling, TLS 1.3 early data, PSK flows, key updates, ciphersuite/group negotiation, BIO ownership/refcount rules, KTLS paths, and related edge cases across protocol versions and build modes.

### Important symbols / configuration
- Compile-time gates heavily shape coverage: `OPENSSL_NO_*`, `OSSL_NO_USABLE_TLS1_3`, KTLS feature macros, FIPS checks.
- Shared global test state:
  - Context/cert paths: `libctx`, `cert*`, `privkey*`, `certsdir`, `tmpfilename`, etc.
  - PSK/ticket/session counters and objects: `clientpsk`, `serverpsk`, `use_session_cb_cnt`, `find_session_cb_cnt`, `new_called`, `remove_called`, `get_called`.
  - Keylog buffers and counters.
  - OCSP callback state and signer controls.
- Reusable helpers:
  - Keylog parsing/validation: `test_keylog_output`, `compare_hex_encoded_buffer`.
  - Early-data setup/control: `setupearly_data_test`, `check_early_data_timeout`.
  - Cookie/stateless helpers, custom extension callbacks, group/cipher setup helpers.
- Uses internal structs/APIs in places (`SSL_CONNECTION_FROM_SSL_ONLY`, record-layer sequence access), not just public API surface.

### Dependencies
- Public OpenSSL subsystems: `ssl`, `ocsp`, `srp`, `x509`, providers, params, RAND, DH.
- Test framework and utilities: `helpers/ssltestlib.h`, `testutil.h`, `testutil/output.h`.
- Internal headers for advanced assertions: `ssl_local.h`, record internals, KTLS internals, group internals.
- Environment/corpus dependencies: certificate/key fixtures and SRP/OCSP files under test data dirs.

### Integration role
This file acts as an integration stress-test for `libssl` behavior under many runtime and compile-time combinations. It verifies contract-level semantics that other code assumes:
- session cache lifecycle and callbacks,
- PSK callback precedence (new vs old style),
- early-data accept/reject rules including HRR/replay paths,
- custom extension API behavior (old/new API and TLS context mapping),
- TLS 1.3 ticket and key update state-machine behavior,
- protocol/ciphersuite/group negotiation invariants,
- OCSP stapling single/multi-response logic.

### Risks and fragility points
- Global mutable counters/state can cause order-dependence or leakage across tests if cleanup is missed.
- Timing-sensitive early-data checks (`check_early_data_timeout`) can still be flaky in slow CI.
- KTLS tests are platform/kernel/cipher dependent and frequently skip; behavior differs by TX/RX capability.
- Internal-structure assertions (sequence numbers, record buffers) are brittle across refactors.
- Buffer/token parsing assumptions:
  - fixed-size keylog buffers (`LOG_BUFFER_SIZE`) can overflow test expectations,
  - `strtok` mutates buffers and is stateful.
- FIPS/version-conditional behavior causes divergent pass/fail/skip expectations.
- Network/BIO state-machine tests (`SSL_set_bio`, retry BIOs, partial handshake driving) are sensitive to subtle ownership/refcount changes.

### Study notes
- The chunk is organized as feature clusters; read in this order for comprehension:
  1. Keylog and cert-chain verification tests.
  2. ClientHello/EMS/CCS/large-record tests.
  3. KTLS and sendfile tests.
  4. Session cache/ticket machinery (incl. post-handshake auth interactions).
  5. Early data matrix (normal, replay, skip/HRR, PSK consistency checks, per-ciphersuite).
  6. TLS 1.3 ciphersuite/group/key-exchange and negotiated-group semantics.
  7. BIO ownership/refcount regression tests and custom extension APIs.
  8. Key exporter and KeyUpdate state-machine tests.
- The chunk ends mid-SRP test setup (`test_srp`), so SRP coverage is incomplete in this partial view.

### Chunk 2: `chunk-f3ce369c4e9e-00002-of-00002`

## Chunk Notes: `sources/security/openssl/test/sslapitest.c` (chunk 2/2)

### Purpose
This chunk is a large regression/behavior test suite for OpenSSL `libssl`, focusing on handshake state transitions, session/ticket handling, shutdown semantics, cert/group/sigalgs configuration, retry/error paths, ALPN/NPN, QUIC-TLS adapter APIs, GREASE, and API contract edge cases. It also contains the `setup_tests()`/`cleanup_tests()` registration and fixture lifecycle.

### Important Symbols and Configuration
- `info_cb_states`, `sslapi_info_callback()`, `test_info_callback()`:
  hard-coded expected handshake callback traces for TLS 1.2/1.3, resumption, early data, and cert compression.
- Ticket callback path:
  `gen_tick_cb`, `dec_tick_cb`, `tick_key_cb` (deprecated), `tick_key_evp_cb`, `test_ticket_callbacks()`.
- Leak regression:
  `dec_tick_abort_cb`, `test_ticket_abort_session_leak()` verifies abort path in TLS 1.3 resumption does not leak `SSL_SESSION`.
- Shutdown/EOF behavior:
  `test_shutdown`, `test_async_shutdown`, `test_incorrect_shutdown`, `test_ssl_bio_eof`.
- Cert callback and chain validation:
  `cert_cb`, `load_chain`, `test_cert_cb_int`, `test_client_cert_cb`, `test_ca_names_int`.
- Cipher/group/sigalgs coverage:
  `test_ssl_get_shared_ciphers`, `test_unknown_sigalgs_groups`, `test_configuration_of_groups`, `test_sigalgs_available`, `test_ssl_set_groups_unsupported_keyshare`.
- Pluggable provider tests:
  `test_pluggable_group`, `create_cert_key`, `test_pluggable_signature` using `"tls-provider"`.
- DH/FFDHE:
  `test_set_tmp_dh`, `test_dh_auto`, `test_no_shared_ffdhe_group`, `test_shared_ffdhe_group`.
- QUIC TLS adapter:
  callback set (`crypto_send_cb`, `crypto_recv_rcd_cb`, `yield_secret_cb`, etc.), `test_quic_tls`, `test_quic_tls_early_data`.
- Protocol negotiation helpers:
  `test_select_next_proto`, `test_npn`, `test_alpn`, plus ALPN setter/getter validation.
- GREASE:
  `grease_msg_cb`, `check_grease_in_client_hello`, `test_grease`.
- Test harness wiring:
  `setup_tests()` parses args, loads providers/config, registers all tests with `ADD_TEST`/`ADD_ALL_TESTS`; `cleanup_tests()` frees global resources.

### Dependencies
- OpenSSL internals/APIs: `SSL_*`, `SSL_CTX_*`, `SSL_SESSION_*`, `OSSL_PROVIDER_*`, `OSSL_LIB_CTX_*`, EVP, X509, BIO, PACKET parsing, QUIC TLS callback dispatch.
- Test framework helpers/macros: `TEST_*`, `create_ssl_ctx_pair`, `create_ssl_objects`, `create_ssl_connection`, `setupearly_data_test`, etc. (defined elsewhere).
- Compile-time feature gates: extensive `#ifdef` on TLS versions, DTLS, DH, EC, deprecated APIs, providers, NPN, QUIC, FIPS behavior.
- Runtime inputs from `setup_tests` args: cert/key paths, SRP files, config/provider module names, optional `dhfile`, optional `datadir`.

### Integration Role
- This is a central compatibility/regression matrix for `libssl` behavior across protocol versions and provider combinations.
- It validates both public API contracts and subtle state-machine/memory-management paths.
- `setup_tests()` is the integration point with OpenSSL’s test runner, conditionally enabling tests based on build/runtime capabilities.

### Risks and Fragility
- Heavy global mutable state (`info_cb_*`, ticket globals, QUIC secret history) can cause cross-test coupling if reset logic regresses.
- Many tests are index-driven (`tst`, `idx`) with implicit semantics; wrong index mapping can silently test wrong behavior.
- Some checks depend on exact internal state strings/order (brittle to implementation refactors).
- Direct/internal field checks (`ctx->cert->...`) increase coupling to internal structure layout.
- File-writing side effects (`create_cert_key` outputs PEM files) can conflict in parallelized runs.
- Feature-guard complexity can hide regressions in less common build variants.

### Study Notes
- Treat this chunk as “API behavior spec by example”; the test names + index comments are the quickest map.
- For maintenance, prioritize understanding tables/fixtures:
  `info_cb_states`, `shared_ciphers_data`, `next_proto_tests`.
- If debugging failures, first verify build flags/provider config because many tests short-circuit based on capabilities.
- QUIC tests here validate TLS adaptation callbacks, not full QUIC transport semantics.
