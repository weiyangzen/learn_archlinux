# Research: sources/security/gnutls/tests/gnutls_ocsp_resp_list_import2.c

Source group: `group-026696-92f244c5e646`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/dtls-rehandshake-cert.c`
- **Purpose:** End-to-end DTLS rehandshake test with certificates for both client-initiated and server-initiated flows.
- **Key symbols/config:** `start(server_initiated, prio)`, `client()`, `server()`, `gnutls_rehandshake()`, handling `GNUTLS_E_REHANDSHAKE`; priorities force `+VERS-DTLS1.2` and broad alg sets.
- **Dependencies/integration:** Uses `cert-common.h` test certs, `utils.h` harness (`global_init`, `fail`, `check_wait_status`), fork + `socketpair`.
- **Risks/study notes:** Uses `SOCK_STREAM` transport for DTLS tests (simulation, not real UDP path); `sec_sleep(60)` makes runtime long/flaky; good reference for required rehandshake state transitions.

### `sources/security/gnutls/tests/dtls-repro-20170915.c`
- **Purpose:** Minimal reproducer test for a DTLS cert/key-exchange issue (dated 2017-09-15).
- **Key symbols/config:** Single call to `dtls_try_with_key_mtu(...)` with explicit KX/signature expectations and MTU `1452`.
- **Dependencies/integration:** Relies on `common-cert-key-exchange.h` helper framework and `cert-repro-20170915.h` fixture cert/key.
- **Risks/study notes:** Label says “DTLS 1.2” while priority string enables `+VERS-DTLS1.0`; likely intentional repro detail worth validating when triaging regressions.

### `sources/security/gnutls/tests/dtls-session-ticket-lost.c`
- **Purpose:** Reproducer for DTLS timeout behavior when `NewSessionTicket` is lost (issue #543).
- **Key symbols/config:** `server_push()` drops first packet where `d[13] == GNUTLS_HANDSHAKE_NEW_SESSION_TICKET`; ticket enabled via `gnutls_session_ticket_enable_server`.
- **Dependencies/integration:** Uses cert fixtures and forked client/server over socketpair; timeout set with `gnutls_record_set_timeout`.
- **Risks/study notes:** Packet parsing by fixed byte offset (`d[13]`) is brittle to record layout assumptions; useful for retransmission/timeout logic regression coverage.

### `sources/security/gnutls/tests/dtls-sliding-window.c`
- **Purpose:** Unit tests DTLS anti-replay sliding-window logic.
- **Key symbols/config:** Includes internal `../lib/dtls-sw.c` with `DTLS_SW_NO_INCLUDES`; tests `_dtls_record_check` across sequence gaps, duplicates (`-3`), epoch mismatch (`-1`), large counters.
- **Dependencies/integration:** `cmocka`; local stub `record_parameters_st` mirrors required internal fields.
- **Risks/study notes:** Tight coupling to internal implementation contracts; strong edge-case corpus for wraparound/64-bit sequence handling.

### `sources/security/gnutls/tests/dtls-with-seccomp.c`
- **Purpose:** Verifies DTLS handshake/data path still works after syscall filtering.
- **Key symbols/config:** `disable_system_calls()` invoked server-side before handshake; runs DTLS 1.0, 1.2, and default priorities.
- **Dependencies/integration:** Built only with `HAVE_LIBSECCOMP`; uses cert fixtures and `utils.h`.
- **Risks/study notes:** Sensitive to seccomp profile completeness; failures can be environment/kernel-policy dependent.

### `sources/security/gnutls/tests/dtls1-2-mtu-check.c`
- **Purpose:** Validates DTLS data-MTU calculation and large-packet rejection across cipher/MAC combinations.
- **Key symbols/config:** `dtls_mtu_try(...)`, checks `gnutls_dtls_get_data_mtu`, `GNUTLS_E_LARGE_PACKET`, `gnutls_dtls_set_data_mtu`, and `gnutls_dtls_get_mtu`.
- **Dependencies/integration:** Uses nonblocking in-memory transport helpers from `eagain-common.h`; cert fixtures for handshake.
- **Risks/study notes:** Large hardcoded expectation matrix; high-value canary for padding/EtM/AEAD overhead regressions but brittle to intentional formula changes.

### `sources/security/gnutls/tests/dtls10-cert-key-exchange.c`
- **Purpose:** Coverage test for DTLS 1.0 key exchange + client-cert policy permutations.
- **Key symbols/config:** `dtls_try`, `dtls_try_cli`, `dtls_try_with_key` with KX/sign expectations and modes `USE_CERT` / `ASK_CERT`.
- **Dependencies/integration:** Delegates handshake/assert logic to `common-cert-key-exchange.h`; cert material from `cert-common.h`.
- **Risks/study notes:** Matrix-driven smoke/regression coverage; limited protocol-behavior introspection in this file itself.

### `sources/security/gnutls/tests/dtls12-cert-key-exchange.c`
- **Purpose:** DTLS 1.2 variant of key-exchange/signature/cert-auth matrix, including RSA-PSS and ECDSA paths.
- **Key symbols/config:** Extensive `dtls_try*` calls with explicit `GNUTLS_SIGN_*` expectations and cert modes.
- **Dependencies/integration:** Same helper-based pattern as DTLS1.0 file.
- **Risks/study notes:** Good compatibility net for signature negotiation; failures usually indicate helper/library behavior shifts, not local logic bugs.

### `sources/security/gnutls/tests/duplicate-extensions.c`
- **Purpose:** Ensures server rejects ClientHello containing duplicate TLS extensions.
- **Key symbols/config:** Static crafted `tls1_hello` blob; server expects `GNUTLS_E_RECEIVED_ILLEGAL_EXTENSION` then sends alert.
- **Dependencies/integration:** Raw socket I/O client + GnuTLS server endpoint with TLS1.0–1.2 enabled.
- **Risks/study notes:** Test correctness depends on crafted wire image validity; useful for parser hardening against malformed hellos.

### `sources/security/gnutls/tests/eagain-auto-auth.c`
- **Purpose:** Tests nonblocking behavior for TLS1.2 rehandshake and TLS1.3 post-handshake auth with automatic reauth handling.
- **Key symbols/config:** `GNUTLS_AUTO_REAUTH`, `GNUTLS_POST_HANDSHAKE_AUTH`, `gnutls_reauth`, `gnutls_rehandshake`, `cert_callback` setting `cert_asked`.
- **Dependencies/integration:** In-memory EAGAIN transport from `eagain-common.h`; `cmocka` assertions.
- **Risks/study notes:** Complex state machine; strong reference for driving handshake progress loops under partial I/O.

### `sources/security/gnutls/tests/eagain-common.h`
- **Purpose:** Shared nonblocking transport simulation and handshake/transfer macros for EAGAIN-centric tests.
- **Key symbols/config:** `HANDSHAKE*`, `TRANSFER*`, `RETURN_RND_EAGAIN`, `client_push/pull`, `server_push/pull`, in-memory buffers.
- **Dependencies/integration:** Consumed by multiple tests (`eagain.c`, DTLS MTU tests, session-id tests).
- **Risks/study notes:** Macro-heavy and side-effect-prone; `RETURN_RND_EAGAIN` randomness based on `time(NULL)` can be coarse and timing-sensitive.

### `sources/security/gnutls/tests/eagain.c`
- **Purpose:** Nonblocking TLS1.2/TLS1.3 handshake + TLS1.2 rehandshake behavior validation.
- **Key symbols/config:** `async_handshake(..., rehsk)` modes include server-triggered rehandshake and app-data-during-rehandshake (`GNUTLS_E_GOT_APPLICATION_DATA`).
- **Dependencies/integration:** Uses `eagain-common.h` transport macros and cmocka harness.
- **Risks/study notes:** Good behavioral spec for EAGAIN retry handling; failures often indicate state-transition regressions.

### `sources/security/gnutls/tests/ecdh-compute.c`
- **Purpose:** Tests legacy/internal FIPS-only ECDH compute/generate APIs.
- **Key symbols/config:** `_gnutls_ecdh_generate_key`, `_gnutls_ecdh_compute_key`; vectors include invalid public points and a known CAVS case.
- **Dependencies/integration:** Compiled only under `ENABLE_FIPS140`; uses `utils.h` for fail/hexprint.
- **Risks/study notes:** Direct dependency on internal symbols makes it fragile to internal refactors; valuable for strict validation semantics.

### `sources/security/gnutls/tests/ecdh-compute2.c`
- **Purpose:** Same ECDH validation goals as above but through public abstract key APIs.
- **Key symbols/config:** `gnutls_privkey_generate/import_ecc_raw`, `gnutls_pubkey_import_ecc_raw`, `gnutls_privkey_derive_secret`; separate expected errors for import vs derive.
- **Dependencies/integration:** Public API regression coverage complementary to internal test.
- **Risks/study notes:** Better long-term stability than internal-symbol tests; useful to compare error-surface differences between APIs.

### `sources/security/gnutls/tests/empty_retrieve_function.c`
- **Purpose:** Verifies behavior when client certificate retrieval callbacks return no cert/key.
- **Key symbols/config:** `cert_cb1/2/3` for three callback API generations; expects `GNUTLS_E_CERTIFICATE_REQUIRED`.
- **Dependencies/integration:** Uses `_test_cli_serv` helper from test harness and server cert chain fixture.
- **Risks/study notes:** Good compatibility test across callback ABI variants; ensures empty callback results are handled consistently.

### `sources/security/gnutls/tests/fallback-scsv.c`
- **Purpose:** Tests TLS fallback signaling cipher suite value (`%FALLBACK_SCSV`) handling.
- **Key symbols/config:** Multiple `start(server_prio, cli_prio, expect_fail)` combinations; expected server error `GNUTLS_E_INAPPROPRIATE_FALLBACK`.
- **Dependencies/integration:** Fork/socketpair client-server harness with cert auth.
- **Risks/study notes:** Covers TLS1.3 + TLS1.2 interaction edge cases; priority-string correctness is central to interpreting failures.

### `sources/security/gnutls/tests/fastopen.sh`
- **Purpose:** CLI/serv integration test for `--fastopen`.
- **Key symbols/config:** Launches `gnutls-serv --echo`; runs `gnutls-cli --fastopen` in TLS1.2 and default mode with `--attime`.
- **Dependencies/integration:** Uses `scripts/common.sh` (`GETPORT`, `launch_server`, `wait_server`, `fail`).
- **Risks/study notes:** Time-based cert validity logic (`ATTIME_VALID`) is platform-dependent (`time_t` width).

### `sources/security/gnutls/tests/fips-mode-pthread.c`
- **Purpose:** Confirms FIPS mode APIs behave correctly with thread-local overrides vs global mode.
- **Key symbols/config:** `gnutls_fips140_set_mode(..., GNUTLS_FIPS140_SET_MODE_THREAD)`, `gnutls_fips140_mode_enabled`, MD5 HMAC allowed/blocked by mode.
- **Dependencies/integration:** `pthread` test, skipped off-Windows if not in FIPS mode.
- **Risks/study notes:** Concurrency-sensitive; validates isolation guarantees and global propagation behavior.

### `sources/security/gnutls/tests/fips-override-test.c`
- **Purpose:** Tests runtime FIPS override modes and audit logging behavior.
- **Key symbols/config:** `try_crypto()` exercises disallowed/legacy primitives; checks audit callback in `LOG` mode and mode coercion for invalid/selftests values.
- **Dependencies/integration:** Uses global audit log hook + FIPS mode macros.
- **Risks/study notes:** Assumes library already in FIPS environment; mode transitions are global and may affect surrounding tests if reused process-wide.

### `sources/security/gnutls/tests/fips-rsa-sizes.c`
- **Purpose:** Validates RSA size policy under FIPS, including generation/sign/verify state classification.
- **Key symbols/config:** `generate_successfully/unsuccessfully`, `sign_verify_*`, `nosign_verify`, `FIPS_PUSH_CONTEXT`/`FIPS_POP_CONTEXT`.
- **Dependencies/integration:** Uses abstract and X.509 key APIs + FIPS context APIs.
- **Risks/study notes:** Encodes nuanced policy (e.g., small-key verify exceptions); high-value for compliance regressions.

### `sources/security/gnutls/tests/fips-test.c`
- **Purpose:** Broad FIPS behavior test suite across ciphers, MAC/HMAC, PBKDF2, keygen, signatures, RNG, and error-state lockout.
- **Key symbols/config:** Extensive `FIPS_PUSH_CONTEXT` state assertions; `_gnutls_lib_simulate_error()` to force global error state.
- **Dependencies/integration:** Uses internal + public APIs, on-disk test keys, and signature fixtures.
- **Risks/study notes:** Large and policy-dense; best treated as reference map for approved/not-approved/error classifications.

### `sources/security/gnutls/tests/global-init-override.c`
- **Purpose:** Tests whether implicit global init can be disabled/overridden and weak symbol interposition works.
- **Key symbols/config:** `GNUTLS_SKIP_GLOBAL_INIT` on `doit`; overrides `gnutls_subject_alt_names_init`.
- **Dependencies/integration:** Requires linker honoring weak/protected symbol semantics.
- **Risks/study notes:** Platform/toolchain dependent (may skip via exit 77 semantics if weak-symbol behavior unavailable).

### `sources/security/gnutls/tests/global-init.c`
- **Purpose:** Verifies repeated `gnutls_global_init`/`gnutls_global_deinit` safety and refcount behavior.
- **Key symbols/config:** Multiple init/deinit calls, including extra deinit calls.
- **Dependencies/integration:** Minimal standalone API lifecycle smoke test.
- **Risks/study notes:** Detects crashes/leaks/refcount regressions, but does not assert memory directly.

### `sources/security/gnutls/tests/gnutls-asan.supp`
- **Purpose:** ASan suppression file for known third-party leak in `libsofthsm2`.
- **Key symbols/config:** `leak:libsofthsm2`.
- **Dependencies/integration:** Used by sanitizer-enabled test runs.
- **Risks/study notes:** Broad suppression can hide unrelated leaks inside same library; keep scope reviewed.

### `sources/security/gnutls/tests/gnutls-cli-debug.sh`
- **Purpose:** Validates `gnutls-cli-debug` capability-detection output across server configurations.
- **Key symbols/config:** Checks many expected output lines (`TLS versions`, `EtM`, `EMS`, `RFC7919`, ciphers, small-record behavior, GOST optional).
- **Dependencies/integration:** `gnutls-serv`, `gnutls-cli-debug`, `common.sh`, optional `GNUTLS_SYSTEM_PRIORITY_FILE`.
- **Risks/study notes:** Output-string matching is brittle to wording changes; good integration guard for feature probing logic.

### `sources/security/gnutls/tests/gnutls-cli-earlydata.sh`
- **Purpose:** Tests TLS1.3 resumption + early data (`0-RTT`) behavior in CLI/server tools.
- **Key symbols/config:** Server `--earlydata --maxearlydata`; client `--resume --waitresumption --earlydata=file`; asserts resumed session and echoed data.
- **Dependencies/integration:** Uses temp testdir helpers from `common.sh`.
- **Risks/study notes:** Requires stable resumption/ticket timing; sensitive to server early-data configuration defaults.

### `sources/security/gnutls/tests/gnutls-cli-invalid-crl.sh`
- **Purpose:** Ensures CLI reports expected error when provided CRL is invalid/inconsistent.
- **Key symbols/config:** Generates temp key/cert/CA/CRL fixtures; expects handshake failure and specific CRL-verification error string.
- **Dependencies/integration:** CLI + server integration through `common.sh`.
- **Risks/study notes:** Grep-based message assertion may fail if wording changes, even when behavior is correct.

### `sources/security/gnutls/tests/gnutls-cli-rawpk.sh`
- **Purpose:** Validates raw public key (RFC 7250 style) interoperability in multiple client/server certificate-type combinations.
- **Key symbols/config:** Priority toggles `CTYPE-SRV-RAWPK`, `CTYPE-CLI-RAWPK`, mixed RAW/X.509 and client-cert-required paths.
- **Dependencies/integration:** Uses generated temp cert/key blobs and CLI/serv executables.
- **Risks/study notes:** Matrix is comprehensive but string-grep success checks are coarse; failures can come from priority negotiation subtleties.

### `sources/security/gnutls/tests/gnutls-cli-resume.sh`
- **Purpose:** Stress-tests session resumption reliability for TLS1.3, TLS1.2, and TLS1.2 `%NO_TICKETS`.
- **Key symbols/config:** Parallel background invocations of `gnutls-cli --resume`; checks log for “resumed session”.
- **Dependencies/integration:** Requires `gnutls-serv` running once; shell loops/waits manage parallel runs.
- **Risks/study notes:** Shell loop/quoting around PID wait handling is fragile; still useful as a practical flaky-resumption detector.

### `sources/security/gnutls/tests/gnutls-cli-save-data.sh`
- **Purpose:** Checks `gnutls-cli` can save server certificate and OCSP response even when handshake fails.
- **Key symbols/config:** `--save-cert`, `--save-ocsp`; server sends OCSP response fixture.
- **Dependencies/integration:** CLI/serv + `ocsp-tests/response1.der`.
- **Risks/study notes:** Validates diagnostic artifact path independent of successful trust validation.

### `sources/security/gnutls/tests/gnutls-cli-self-signed.sh`
- **Purpose:** Verifies user-facing trust error for self-signed certificate without trust anchor.
- **Key symbols/config:** Temp self-signed cert/key fixture; expects specific “issuer is unknown” status line.
- **Dependencies/integration:** CLI/serv integration.
- **Risks/study notes:** Message-text coupling may create false negatives on wording updates.

### `sources/security/gnutls/tests/gnutls-ids.c`
- **Purpose:** Validates mapping from profile-name strings to certificate verification profile IDs.
- **Key symbols/config:** `gnutls_certificate_verification_profile_get_id(...)` for known names and unknown fallback.
- **Dependencies/integration:** Minimal API mapping test.
- **Risks/study notes:** Confirms case-insensitive handling (`"MedIum"`).

### `sources/security/gnutls/tests/gnutls-strcodes.c`
- **Purpose:** Checks string/name lookup APIs return non-null and non-repeated values over enum ranges.
- **Key symbols/config:** Iterates over error codes, handshake names, PK/sign algorithms, alerts, sec params, ECC curve names/OIDs.
- **Dependencies/integration:** Uses internal `_gnutls_ecc_curve_is_supported`.
- **Risks/study notes:** Sentinel/enum-range assumptions can break when enums change; helpful as broad API surface sanity check.

### `sources/security/gnutls/tests/gnutls_ext_raw_parse.c`
- **Purpose:** Tests `gnutls_ext_raw_parse` on TLS ClientHello extension blocks.
- **Key symbols/config:** Hook on `GNUTLS_HANDSHAKE_CLIENT_HELLO` post-processing; parses SNI and status_request extensions; tests both full-ClientHello flag and manually sliced extension block.
- **Dependencies/integration:** Uses `tls13/ext-parse.h` offset helpers and forked client/server harness.
- **Risks/study notes:** Manual offset math for non-flag mode is error-prone; good practical example for extension parser API usage.

### `sources/security/gnutls/tests/gnutls_ext_raw_parse_dtls.c`
- **Purpose:** DTLS counterpart of raw extension parsing test.
- **Key symbols/config:** Uses `GNUTLS_EXT_RAW_FLAG_DTLS_CLIENT_HELLO`; verifies SNI/status_request discovered in callback.
- **Dependencies/integration:** DTLS client/server setup over socketpair.
- **Risks/study notes:** Reinforces that DTLS ClientHello wire layout requires dedicated parse flag.

### `sources/security/gnutls/tests/gnutls_hmac_fast.c`
- **Purpose:** Verifies `gnutls_hmac_fast` correctness and error behavior.
- **Key symbols/config:** Known-answer tests for SHA1/MD5 digests; expects `GNUTLS_E_INVALID_REQUEST` for GMAC/UMAC algorithms.
- **Dependencies/integration:** Uses FIPS mode override to allow MD5 where needed.
- **Risks/study notes:** Good compact KAT-based check; catches accidental acceptance of unsupported MAC families.

### `sources/security/gnutls/tests/gnutls_ktls.c`
- **Purpose:** End-to-end kernel TLS (KTLS) send/recv enablement and data path test.
- **Key symbols/config:** Checks `gnutls_transport_is_ktls_enabled` flags; exercises `gnutls_record_send` and `gnutls_record_send_file`.
- **Dependencies/integration:** Uses `ktls_utils.h` socket creation and platform-dependent cipher coverage; cert fixtures.
- **Risks/study notes:** Environment/kernel-feature dependent; failures may reflect kernel support gaps rather than library logic.

### `sources/security/gnutls/tests/gnutls_ocsp_resp_list_import2.c`
- **Purpose:** Tests multi-response OCSP import API (`gnutls_ocsp_resp_list_import2`) for PEM/DER and error cases.
- **Key symbols/config:** `load_list(...)` validates count and expected error; includes valid chain, broken chain, and empty input.
- **Dependencies/integration:** Uses OCSP fixtures from `ocsp-common.h`.
- **Risks/study notes:** Large inline PEM fixtures increase maintenance burden but provide strong parser regression coverage.

### `sources/security/gnutls/tests/gnutls_record_overhead.c`
- **Purpose:** Unit test for internal `_gnutls_record_overhead` calculations.
- **Key symbols/config:** Asserts expected min/max overhead for TLS1.2 CBC-SHA1 and constant overhead for AEAD (TLS1.2/TLS1.3 GCM).
- **Dependencies/integration:** Includes internal headers `gnutls_int.h`, `algorithms.h`; cmocka.
- **Risks/study notes:** Internal-header coupling; concise guard for record-size/MTU-related regressions.

### `sources/security/gnutls/tests/gnutls_session_set_id.c`
- **Purpose:** Tests explicit client session ID setting and server DB callback interaction in nonblocking harness.
- **Key symbols/config:** `gnutls_session_set_id`, wrapped DB `store/fetch/delete`, expected behavior with and without resumable DB data.
- **Dependencies/integration:** Uses `eagain-common.h` transport simulation and cert-based TLS1.2 handshake.
- **Risks/study notes:** Includes negative case expecting protocol-level failure when resume data mismatches; useful for custom session-cache integrations.

### `sources/security/gnutls/tests/gnutls_x509_crq_sign.c`
- **Purpose:** Deterministic CSR generation/signing regression test for X.509 CRQ API.
- **Key symbols/config:** Fixed-time hook `gnutls_global_set_time_function(mytime)`, generated CSR byte-compared to saved PEM fixture, then verified.
- **Dependencies/integration:** Uses embedded RSA private key fixture and X.509 CRQ APIs.
- **Risks/study notes:** Exact PEM byte comparison is strict and may fail on benign serialization changes; high signal for output stability.

