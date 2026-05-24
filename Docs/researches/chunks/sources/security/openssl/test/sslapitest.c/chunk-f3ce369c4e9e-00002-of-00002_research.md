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
