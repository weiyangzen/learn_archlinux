# Research: sources/security/openssl/test/provider_status_test.c

Source group: `group-027098-ecb9eb61c11c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/provider_pkey_test.c`
- **Purpose:** Exercises provider selection and interoperability for `EVP_PKEY` operations (sign/init, keygen init, equality, `can_sign`, STORE load/delete/open_ex, and decoder property resolution).
- **Important symbols/config:** `fetch_sig`, `reset_ctx_providers`, `test_pkey_provider_decoder_props`, `fake_rsa_start/finish`, global `fake_rsa_query_operation_name`, property strings like `provider=fake-rsa`, `?provider=...`.
- **Dependencies:** OpenSSL provider/key APIs (`EVP_*`, `OSSL_STORE_*`, decoder/PKCS8/PEM APIs), test harness macros, and `fake_rsaprov` test provider hooks/state.
- **Integration role:** Regression coverage for provider dispatch correctness when key material is non-exportable, when default properties and explicit properties interact, and when STORE/decoder paths choose keymgmt provider.
- **Risks:** Heavily stateful globals (`fake_rsa_query_operation_name`, fake store state); ordering assumptions (default provider loaded first in STORE tests); easy to create flaky cross-test contamination if reset paths change.
- **Study notes:** Focus on `properties_test[]` matrix and `reset_ctx_providers` lifecycle; it encodes the core “libctx default properties vs explicit properties” precedence rules.

## `sources/security/openssl/test/provider_status_test.c`
- **Purpose:** Verifies provider status/gettable params and self-test behavior, especially FIPS-style self-test callbacks and failure transition to status `0`.
- **Important symbols/config:** CLI options `-provider_name`, `-config`; callbacks `self_test_on_load`, `self_test_on_demand`, `self_test_on_demand_fail`; `get_provider_params`.
- **Dependencies:** `OSSL_PROVIDER_*`, `OSSL_SELF_TEST_*`, `OSSL_PARAM`, EVP fetch/keygen APIs, test option parser.
- **Integration role:** Confirms provider health signaling influences algorithm fetch availability, and that self-test corruption path is wired to disable provider functionality.
- **Risks:** `provider_name` is assumed valid/non-NULL; behavior differs sharply for `"fips"` vs others; relies on external config loading for FIPS path.
- **Study notes:** The key contract is: failed on-demand self test -> provider status becomes bad -> `EVP_MD_fetch(...SHA256...)` must fail.

## `sources/security/openssl/test/provider_test.c`
- **Purpose:** Tests provider load/unload behavior for built-in and module providers, parameter passing via `OSSL_PROVIDER_load_ex`, property mirroring interactions, and child-libctx behavior.
- **Important symbols/config:** `test_provider`, `test_provider_ex`, params `greeting`, `digest-check`, `stop-property-mirror`; option `-loaded`.
- **Dependencies:** Provider APIs, `OSSL_PARAM_BLD`, ERR stack checks (`ERR_GET_REASON(err)==1`), legacy/default/base providers.
- **Integration role:** Validates provider lifecycle semantics and property propagation boundaries across contexts; ensures provider-side expected error signaling survives unload.
- **Risks:** Conditional coverage depends on `OPENSSL_NO_MD4` and module support; assumes legacy provider presence for child-context checks.
- **Study notes:** This file is more about provider framework semantics than crypto correctness; read with emphasis on context ownership and unload side effects.

## `sources/security/openssl/test/proxy.cnf`
- **Purpose:** OpenSSL config fixture for proxy certificate test generation.
- **Important symbols/config:** Sections `[proxy]`, `[proxy_2]`, `[proxy_ext]`; `proxyCertInfo` critical extension with `language`, `pathlen`, `policy`; multi-CN subject DNs.
- **Dependencies:** OpenSSL config parser and X509 extension handling in tests that reference this file.
- **Integration role:** Supplies deterministic cert request/extension templates for proxy-cert chain/pathlen policy scenarios.
- **Risks:** `config_diagnostics = 1` makes parse errors fatal; extension syntax is strict and easy to break.
- **Study notes:** Distinguishes two proxy levels (`pathlen:1` then `pathlen:0`) to test constrained delegation.

## `sources/security/openssl/test/punycode_test.c`
- **Purpose:** Validates punycode and A-label decoding, including RFC3492 vectors, Unicode edge cases, and overflow/invalid-input hardening.
- **Important symbols/config:** `puny_cases[]`, `bad_decode_tests[]`, `test_a2ulabel`, `test_puny_overrun`, `test_dotted_overflow`.
- **Dependencies:** Internal punycode functions (`ossl_punycode_decode`, `ossl_a2ulabel`), buffer helpers (`WPACKET`, `BUF_MEM`), test macros.
- **Integration role:** Security regression coverage for IDN decoding logic used by hostname/cert verification pipelines.
- **Risks:** Buffer-boundary logic is central; malformed inputs intentionally probe parser assumptions and fixed internal buffer size limits.
- **Study notes:** The most security-relevant tests are the negative/overflow cases, not the RFC happy-path vectors.

## `sources/security/openssl/test/quic_ackm_test.c`
- **Purpose:** Script-driven unit tests for QUIC ACK manager (ACK/loss inference, PTO probe signaling, ACK generation/deadline behavior, PN processability).
- **Important symbols/config:** `helper_init/destroy`, `tx_ack_cases`, `tx_ack_time_scripts`, `rx_test_scripts`, callbacks for ack/loss/discard/deadlines.
- **Dependencies:** Internal QUIC ACKM/CC/statm APIs, synthetic time (`fake_time`), QUIC PN space constants.
- **Integration role:** Core behavioral guardrail for QUIC reliability machinery across Initial/Handshake/App spaces.
- **Risks:** Complex scripted expectations can drift from implementation intent; global fake clock and callback state require careful isolation.
- **Study notes:** `expect_ack` bitmask encoding (`1 ack`, `2 lost`, `4 discarded`) is the quickest way to read TX-case intent.

## `sources/security/openssl/test/quic_cc_test.c`
- **Purpose:** Tests congestion-control API sanity and a simulator-based throughput/convergence check (NewReno).
- **Important symbols/config:** `net_sim` model, `test_simulate`, `test_sanity`, diagnostics binding (`OSSL_CC_OPTION_*`), optional `GENERATE_LOG`.
- **Dependencies:** Internal QUIC CC interface, priority queue, synthetic time and network event scheduling.
- **Integration role:** Verifies controller reacts coherently to ACK/loss/invalidation and can approximate channel capacity under modeled conditions.
- **Risks:** Simulator assumptions are simplified (drop/latency model); estimated-capacity check appears weak (`v=1` accumulation), so sensitivity may be limited.
- **Study notes:** Useful for API contract and regressions, less so for realistic internet behavior validation.

## `sources/security/openssl/test/quic_cfq_test.c`
- **Purpose:** Validates QUIC control-frame queue ordering/state transitions across PN spaces and retransmission lifecycle.
- **Important symbols/config:** `ossl_quic_cfq_add_frame`, `ossl_quic_cfq_mark_tx`, `ossl_quic_cfq_mark_lost`, `ossl_quic_cfq_release`, expected ordering table `expect`.
- **Dependencies:** Internal CFQ and wire constants, packet parsing helpers, free callback behavior.
- **Integration role:** Ensures control frames are prioritized and re-queued correctly, which feeds packet assembly/retransmit logic.
- **Risks:** Ordering expectations are hardcoded; future priority policy changes require synchronized test updates.
- **Study notes:** `check()` is the central invariant checker for per-space priority list correctness.

## `sources/security/openssl/test/quic_client_test.c`
- **Purpose:** End-to-end nonblocking QUIC client smoke test against localhost UDP server, including connect-first socket path.
- **Important symbols/config:** `DST_ADDR/DST_PORT`, `test_quic_client_ex`, ALPN `http/0.9`, write request then read-until-shutdown loop.
- **Dependencies:** Public QUIC SSL APIs, datagram BIO/sockets, event pumping (`SSL_handle_events`), timing via `OSSL_TIME`.
- **Integration role:** Integration-level confidence that client handshake, stream write/read, and shutdown function under event-driven polling.
- **Risks:** Environment-dependent (requires reachable test server), 10s timeout sensitivity, busy-loop style progression.
- **Study notes:** `is_want()` handling is the key nonblocking pattern used throughout.

## `sources/security/openssl/test/quic_fc_test.c`
- **Purpose:** Tests QUIC flow control primitives: TXFC credit/blocking and RXFC window/error evolution via scripted scenarios.
- **Important symbols/config:** `test_txfc`, `run_rxfc_script`, opcodes `RX_OPC_*`, initial window constants (`INIT_WINDOW_SIZE`, `INIT_S_WINDOW_SIZE`).
- **Dependencies:** Internal `quic_fc` and error codes, fake clock callback.
- **Integration role:** Guards stream/connection flow-control invariants (credit accounting, window bumping, FC violation signaling, changed/error latches).
- **Risks:** Script complexity and many state assertions increase maintenance burden; misordered state transitions can produce subtle failures.
- **Study notes:** Script 2 is especially important for connection-vs-stream coupling behavior.

## `sources/security/openssl/test/quic_fifd_test.c`
- **Purpose:** Tests QUIC frame-in-flight dispatcher behavior on ACK, loss, and PN-space discard for stream data and control frames.
- **Important symbols/config:** `test_generic(kind)`, callbacks `get_sstream_by_id`, `regen_frame`, CFQ free callback, `TEST_KIND_*`.
- **Dependencies:** ACKM, CFQ, TXPIM, FIFD, sstream, dummy CC/statm; all internal QUIC components.
- **Integration role:** Verifies cross-component coordination: stream retransmit marking, FIN ack/loss handling, control-frame regeneration, packet resource release.
- **Risks:** High coupling to callback ordering/count (`regen_count==7` etc.); easy to break with benign internal refactors.
- **Study notes:** Loss path assertions are strongest: they simultaneously validate stream retransmission and FC/control frame regeneration contracts.

## `sources/security/openssl/test/quic_lcidm_test.c`
- **Purpose:** Validates local connection ID manager lifecycle: ODCID enrollment/retire, LCID generation, lookup, retirement by sequence, culling.
- **Important symbols/config:** `ossl_quic_lcidm_*` calls, generated `NEW_CONNECTION_ID` frames, `did_retire` checks.
- **Dependencies:** Internal LCIDM and QUIC frame structs.
- **Integration role:** Ensures server/client CID routing state can be maintained and cleaned safely as peer retires CIDs.
- **Risks:** Dense chained assertions reduce debuggability when one step fails; sequence-number semantics are easy to regress.
- **Study notes:** Good reference for expected active-LCID counts across enrollment/generation/retirement phases.

## `sources/security/openssl/test/quic_memfail_test.c`
- **Purpose:** Memory-failure regression around `ossl_quic_port_create_incoming`, with explicit ownership cleanup checks to avoid leaks.
- **Important symbols/config:** `ADD_MFAIL_TEST`, `MFAIL_start/end`, listener peeloff mode `PEELOFF_ACCEPT`, cleanup path using `user_ssl` from inner TLS.
- **Dependencies:** Internal QUIC channel/port/ssl internals, SSL unwrap helpers, memfail test framework.
- **Integration role:** Targets robustness under allocation failure and clarifies correct ownership teardown path for created incoming channels.
- **Risks:** Relies on internal structure access and ownership assumptions; brittle if channel/user_ssl ownership model changes.
- **Study notes:** The end-of-test comment documents the critical cleanup contract; treat it as canonical when refactoring channel creation.

