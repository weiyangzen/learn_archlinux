# Research: sources/security/gnutls/tests/tls13-without-timeout-func.c

Source group: `group-026707-568e9bc1a388`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/tls12-server-kx-neg.c`
- Purpose: Table-driven TLS 1.2 key-exchange negotiation test matrix across ANON-DH, DHE-RSA, DHE/ECDHE-PSK, ECDHE-{RSA,ECDSA}, RSA-PSK, optional SRP and GOST.
- Important symbols/config:
  - `test_case_st tests[]` entries encode expected `client_ret`/`server_ret`, required creds/certs/params, and priority strings.
  - Priority strings aggressively constrain KX/version/curves/signatures (e.g., `-KX-ALL:+...:-VERS-ALL:+VERS-TLS1.2`).
- Dependencies:
  - `server-kx-neg-common.c` provides `test_case_st` and `try()`.
  - `cert-common.h`, `eagain-common.h`, `utils.h`, GnuTLS API.
  - Feature gates: `ENABLE_SRP`, `ENABLE_GOST`.
- Integration role: Regression guard for credential/certificate compatibility logic and error-code behavior in TLS 1.2 negotiation.
- Risks:
  - High coupling to exact error codes (`GNUTLS_E_NO_CIPHER_SUITES`, etc.) can break on internal behavior changes.
  - FIPS/non-FIPS conditional behavior (`not_on_fips`) can mask failures depending on environment.
- Study notes: Use this file as a capability matrix; compare with TLS 1.3 counterpart for legacy/fallback differences.

### `sources/security/gnutls/tests/tls13-cert-key-exchange.c`
- Purpose: Validates TLS 1.3 certificate/key/signature/group negotiation, client auth, TLS 1.2 fallback, raw public key mode, and illegal setup handling.
- Important symbols/config:
  - Global `server_priority` string is reassigned per scenario.
  - Helper calls: `try_x509`, `try_with_key_ks`, `try_x509_ks`, `try_rawpk`, `try_with_key_fail`, `try_with_rawpk_key_fail`.
  - Tests RSA-PSS/RSAE distinctions, Ed25519, optional ML-DSA (`HAVE_LEANCRYPTO`).
- Dependencies: `common-cert-key-exchange.h`, `cert-common.h`, GnuTLS enums for KX/sign/group/cert types.
- Integration role: Core interoperability and policy test for TLS 1.3 cert selection and signature algorithm filtering.
- Risks:
  - Relies on many test cert fixtures; fixture drift breaks expectations.
  - Subtle algorithm naming/priority semantics can change across GnuTLS versions.
- Study notes: This is one of the best references for how priority-string knobs map to TLS 1.3 cert/signature behavior.

### `sources/security/gnutls/tests/tls13-cipher-neg.c`
- Purpose: Exercises TLS 1.3 cipher negotiation precedence (server vs client), groups, and some TLS 1.2 fallback interactions.
- Important symbols/config:
  - `SPRIO` / `CPRIO` base priorities (`NORMAL:-VERS-ALL:+VERS-TLS1.3`).
  - `tests[]` in `cipher-neg-common.c` format includes expected `cipher`, `group`, and negotiated descriptor string.
- Dependencies: `cipher-neg-common.c`, `eagain-common.h`, `cert-common.h`.
- Integration role: Regression coverage for ciphersuite/group selection under priority ordering and `%SERVER_PRECEDENCE`.
- Risks:
  - Test assumptions depend on deterministic group ordering and default cert/sign behavior.
  - `not_on_fips` entries (NULL, CHACHA20) are environment-sensitive.
- Study notes: Useful for diagnosing precedence regressions after priority-engine changes.

### `sources/security/gnutls/tests/tls13-compat-mode.c`
- Purpose: Verifies TLS 1.3 middlebox compatibility mode toggles ClientHello session ID emptiness.
- Important symbols/config:
  - `COMPAT_PRIO` vs `NO_COMPAT_PRIO` (`:%DISABLE_TLS13_COMPAT_MODE`).
  - `handshake_callback` inspects ClientHello byte at `HANDSHAKE_SESSION_ID_POS`.
- Dependencies: handshake hook API (`gnutls_handshake_set_hook_function`), in-memory transport from `eagain-common.h`.
- Integration role: Protocol-wire-level guard for compat-mode extension behavior.
- Risks:
  - Hard-coded offset (`34`) is fragile if parser assumptions change.
- Study notes: Minimal, targeted wire-format assertion; good for understanding compat-mode effects.

### `sources/security/gnutls/tests/tls13-early-data-neg.c`
- Purpose: Tests TLS 1.3 early data acceptance on first resumption and anti-replay rejection on replay.
- Important symbols/config:
  - `SESSIONS=3`, fixed `hrnd`, custom exported `gnutls_rnd()` override to stabilize randomness.
  - Captures and replays ClientHello (`handshake_callback`, `client_hello_msg`) in third session.
  - `storage_add` backing `gnutls_anti_replay_t` deduplicates ClientHello keys.
- Dependencies: process fork/socketpair plumbing, `virt-time.h`, session tickets, anti-replay API.
- Integration role: End-to-end replay defense validation for 0-RTT.
- Risks:
  - Depends on symbol interposition for `gnutls_rnd`; if override fails, replay checks are partially skipped.
  - Multi-process timing/IPC complexity can create flaky failures.
- Study notes: Good reference for anti-replay callback contract (`GNUTLS_E_DB_ENTRY_EXISTS` semantics).

### `sources/security/gnutls/tests/tls13-early-data-neg2.c`
- Purpose: Ensures early data is refused when resumption fails and validates client-observed max early-data-size behavior.
- Important symbols/config:
  - `DEFAULT_MAX_EARLY_DATA_SIZE=16384`.
  - Server intentionally rotates ticket key after first session to force non-resumption.
  - Client checks `gnutls_record_get_max_early_data_size()` before/after loading session data.
- Dependencies: same core infrastructure as `tls13-early-data-neg.c`.
- Integration role: Guards negotiation semantics around `early_data` extension and failed resumption path.
- Risks:
  - Expectations are strict about size advertisement timing; behavior changes could require updates.
- Study notes: Complements `early-data-neg` by testing “no resume => no early data” path.

### `sources/security/gnutls/tests/tls13-early-data.c`
- Purpose: Deep 0-RTT test covering secret derivation callbacks, cipher transition across resumptions, data-size edge cases, and replay behavior.
- Important symbols/config:
  - Four fixtures: `normal`, `small`, `empty`, `explicit`.
  - Secret-capture callback (`gnutls_handshake_set_secret_function`) stores per-level read/write secrets.
  - Expected secrets come from `client-secrets.h` / `server-secrets.h`; optional `TRACE` can regenerate vectors.
  - Forces first handshake AES-GCM, resumptions CHACHA20, then checks early secrets still use initial suite.
- Dependencies: session tickets, anti-replay, virtual time, secret callback API.
- Integration role: High-value cryptographic-regression test for TLS 1.3 key schedule and early-data correctness.
- Risks:
  - Very brittle to internal/key-schedule changes; fixture updates required on legitimate crypto changes.
  - Skips meaningful checks if `gnutls_rnd` override cannot hook.
- Study notes: Best file to study GnuTLS’s exposed TLS 1.3 secret lifecycle in tests.

### `sources/security/gnutls/tests/tls13-early-start.c`
- Purpose: Tests TLS 1.3 server-side early-start mode (`GNUTLS_ENABLE_EARLY_START`) and when it is disallowed.
- Important symbols/config:
  - `try_with_key_ks` expects `GNUTLS_SFLAGS_EARLY_START` on server only.
  - `try_with_key_fail` confirms no early-start flag in incompatible contexts (e.g., client cert auth).
- Dependencies: in-memory transport helpers, cert fixtures from `cert-common.h`.
- Integration role: Policy regression for early-start gating vs authentication requirements.
- Risks:
  - “Fail” helper still performs successful handshake; naming can confuse maintenance.
- Study notes: Distinguish early-start (server can send app data earlier) from early-data (0-RTT resumption).

### `sources/security/gnutls/tests/tls13-rehandshake-cert.c`
- Purpose: Confirms legacy rehandshake APIs don’t break TLS 1.3 sessions, where renegotiation is not supported.
- Important symbols/config:
  - `gnutls_rehandshake(server)` called post-handshake.
  - Client expects `gnutls_record_recv` result consistent with no renegotiation (`GNUTLS_E_AGAIN` here).
  - Separate server-initiated and client-initiated attempts.
- Dependencies: `eagain-common.h` macros (`HANDSHAKE`, `TRANSFER`).
- Integration role: Backward-API behavior contract under TLS 1.3.
- Risks:
  - Semantics around rehandshake APIs may vary across versions; assertions are strict.
- Study notes: Useful for legacy API compatibility audits.

### `sources/security/gnutls/tests/tls13-server-kx-neg.c`
- Purpose: Tests “legacy” KX methods under TLS 1.3-capable configurations and expected fallback to TLS 1.2 where needed.
- Important symbols/config:
  - `PVERSION "-VERS-ALL:+VERS-TLS1.3:+VERS-TLS1.2"`.
  - Per-test `exp_version` indicates whether negotiation should end up on TLS 1.3 or 1.2.
- Dependencies: `server-kx-neg-common.c`, cert/PSK/SRP/GOST fixtures.
- Integration role: Verifies mixed-version KX policy and graceful fallback behavior.
- Risks:
  - Optional feature blocks (SRP/GOST) and FIPS gating create config-dependent coverage.
- Study notes: Compare directly to `tls12-server-kx-neg.c` to understand what remains usable in TLS 1.3 context.

### `sources/security/gnutls/tests/tls13-without-timeout-func.c`
- Purpose: Ensures `gnutls_session_get_data2()` on TLS 1.3 does not require pull-timeout callback and does not unexpectedly read from transport.
- Important symbols/config:
  - Replaces server pull function with `server_pull_fail()` before `gnutls_session_get_data2(client, &data)`.
  - Fixed global time function `mytime`.
- Dependencies: in-memory transport helpers; certificate verification setup.
- Integration role: Regression for nonblocking/timeout callback assumptions in session export.
- Risks:
  - Relies on no internal side-effect reads during `session_get_data2`.
- Study notes: Good minimal reproducer for API purity (no I/O during serialization).

### `sources/security/gnutls/tests/tlsext-decoding.c`
- Purpose: Fuzz-like test that corrupts ClientHello extensions-length and expects `GNUTLS_E_UNEXPECTED_EXTENSIONS_LENGTH`.
- Important symbols/config:
  - `odd_push` mutates extension length field by ±1 (`reduce` flag toggles overflow/underflow).
  - Positioning logic parses variable-length session ID/ciphers/compression fields.
- Dependencies: socketpair/fork harness, custom push hook.
- Integration role: Parser hardening test for malformed handshake extension lengths.
- Risks:
  - Byte-offset logic is fragile across format assumptions.
- Study notes: Compact example of transport-layer packet mutation testing without external fuzzer infra.

### `sources/security/gnutls/tests/tlsfeature-crt.c`
- Purpose: Tests extraction and checking of TLS Feature (Must-Staple-style) extension from an X.509 cert.
- Important symbols/config:
  - Embedded PEM cert contains feature `5`.
  - Uses `gnutls_x509_tlsfeatures_get`, `..._check_crt`, `..._add`.
- Dependencies: X.509 extension APIs (`gnutls/x509-ext.h`).
- Integration role: Validates feature parsing and matching semantics between requested features and cert extension.
- Risks:
  - Behavior around “any single matching feature is enough” should be clearly understood by maintainers.
- Study notes: Simple API-level sanity test for TLS feature extension handling.

### `sources/security/gnutls/tests/tlsfeature-ext.c`
- Purpose: Tests encode/decode behavior and limits for TLS Feature X.509 extension container.
- Important symbols/config:
  - Exports/imports feature sets; tests empty set handling.
  - Stresses add-limit and import of oversized DER list (`der_feat_long`), expecting `GNUTLS_E_INTERNAL_ERROR`.
- Dependencies: `gnutls_x509_tlsfeatures_*`, `gnutls_x509_ext_*`.
- Integration role: Extension codec robustness and boundary-condition coverage.
- Risks:
  - Internal limits (e.g., around 32 items) are asserted indirectly; limit changes may require test updates.
- Study notes: Good boundary-test template for other X.509 extension APIs.

### `sources/security/gnutls/tests/tpm2.sh`
- Purpose: Integration test for TPM2-backed key generation and certificate creation via `tpm2tss-genkey` + `certtool` using software TPM.
- Important symbols/config:
  - Starts `swtpm` and helper `ncat`, sets TCTI env (`TPM2TOOLS_TCTI`, `TPM2TSSENGINE_TCTI`).
  - `run_tests` executes ECDSA and RSA key cases; RSA also tests RSA-PSS cert generation.
- Dependencies: external tools (`swtpm`, `ncat`, `tpm2_startup`, `tpm2tss-genkey`, `base64`, `certtool`).
- Integration role: End-to-end plumbing check between GnuTLS tooling and TPM2 TSS engine.
- Risks:
  - Heavily environment-dependent; race/process-startup failures possible.
  - Uses many shell globals; cleanup robustness is important.
- Study notes: Good ops reference for local TPM2 CI setup with software emulator.

### `sources/security/gnutls/tests/tpmtool_test.sh`
- Purpose: Legacy TPM (TrouSerS/TPM1.2 path) end-to-end test for `tpmtool` operations (`--register`, `--list`, `--delete`, pubkey export, signing, certtool integration).
- Important symbols/config:
  - Requires root (`id -u == 0`), uses `expect` scripts for interactive commands.
  - Starts `swtpm` + `tcsd`, runs ownership provisioning (`tpm_createek`, `tpm_takeownership`).
- Dependencies: `swtpm`, `tcsd`, `tpm-tools`, `ncat`, `expect`, `tpmtool`, `certtool`.
- Integration role: System-level validation of TPM URL workflows (`tpmkey:uuid=...` / `tpmkey:file=...`).
- Risks:
  - Strong dependency on legacy stack and permissions; likely flaky/non-portable in modern CI.
  - Comments note TrouSerS password bug influencing test parameters.
- Study notes: Useful historical/compatibility test; less representative of TPM2-only deployments.

### `sources/security/gnutls/tests/trust-store.c`
- Purpose: Checks `gnutls_certificate_set_x509_system_trust()` loads system CAs.
- Important symbols/config:
  - Accepts `GNUTLS_E_UNIMPLEMENTED_FEATURE` as skip (`77`).
  - Fails if return `0` (no certs found) or negative non-unimplemented error.
- Dependencies: platform trust-store backend.
- Integration role: Smoke test for system trust store integration.
- Risks:
  - Environment variability (container images with empty stores) can cause failure.
- Study notes: Minimal health check, not a semantic certificate validation test.

### `sources/security/gnutls/tests/trustdb-tofu.c`
- Purpose: Tests TOFU/known-hosts public key and hash commitment storage/verification for X.509 and raw public keys.
- Important symbols/config:
  - Uses `gnutls_store_commitment`, `gnutls_store_pubkey`, `gnutls_verify_stored_pubkey`.
  - Covers explicit file path and default homedir storage (`HOME/.gnutls/known_hosts`).
  - Expects mismatch error `GNUTLS_E_CERTIFICATE_KEY_MISMATCH`.
- Dependencies: cert/rawpk fixtures in `cert-common.h`, filesystem side effects.
- Integration role: Regression for trust-on-first-use storage backend and matching semantics.
- Risks:
  - File cleanup and cwd/home assumptions can affect repeatability.
  - Uses SHA1 with `GNUTLS_SCOMMIT_FLAG_ALLOW_BROKEN` for compatibility testing.
- Study notes: Good reference for host-key pinning APIs across cert and raw-pk modes.

### `sources/security/gnutls/tests/urls.c`
- Purpose: Validates URL scheme support detection.
- Important symbols/config:
  - `gnutls_url_is_supported("pkcs11:...")` under `ENABLE_PKCS11`.
  - `...("tpmkey:...")` under `HAVE_TROUSERS`.
  - Unknown scheme must return `0`.
- Dependencies: build-time feature macros.
- Integration role: Fast sanity check for URI backend registration.
- Risks: Limited depth; only checks support probe, not operational behavior.
- Study notes: Useful for conditional feature wiring checks in build variants.

### `sources/security/gnutls/tests/utils-adv.c`
- Purpose: Advanced reusable test helpers for client/server handshake orchestration and post-handshake checks.
- Important symbols/config:
  - Core `_test_cli_serv(...)` supports different priorities, hostname verification, expected failures, optional client cert request.
  - Wrappers: `test_cli_serv`, `test_cli_serv_cert`, `test_cli_serv_expect`, `test_cli_serv_vf`, plus anon/psk variants.
  - `_gnutls_server_name_set_raw` internal call supports raw SNI byte tests.
- Dependencies: `eagain-common.h` handshake macros; GnuTLS verify APIs.
- Integration role: Shared harness reducing duplication across many test files.
- Risks:
  - Central helper changes can ripple across many tests.
  - Uses internal symbol `_gnutls_server_name_set_raw` (API stability risk).
- Study notes: Start here to understand common handshake patterns used by the suite.

### `sources/security/gnutls/tests/utils.c`
- Purpose: Core test runtime utilities and `main()` driver for test binaries.
- Important symbols/config:
  - Global flags `debug`, `error_count`, `break_on_error`.
  - Logging/error helpers: `_fail`, `fail_ignore`, `success`.
  - temp-file tracking (`get_tmpname`, `track_temp_files`, `delete_temp_files`).
  - test DH parameter constants (`pkcs3`, `pkcs3_2048`, `pkcs3_3072`).
- Dependencies: GnuTLS RNG for tmp names; platform socket/time APIs.
- Integration role: Base infrastructure used by nearly all C tests (`doit()` convention).
- Risks:
  - `_fail` exits immediately; no deferred cleanup unless caller handles it.
  - `break_on_error` is parsed but not used in shown snippet.
- Study notes: Essential entry point for understanding how each test binary is executed.

### `sources/security/gnutls/tests/utils.h`
- Purpose: Shared declarations/macros for test framework.
- Important symbols/config:
  - `global_init()/global_deinit()` wrappers with PKCS#11 init/deinit.
  - `fail` macro annotates function/line; timeout helpers from env vars.
  - wait-status checking helpers, FIPS context helpers, callback type definitions.
- Dependencies: many tests include this as foundational API.
- Integration role: Contract layer between individual tests and utility implementations.
- Risks:
  - Inline behavior (timeouts/FIPS checks) affects all consumers uniformly.
- Study notes: Read alongside `utils.c` and `utils-adv.c` to understand full harness API.

### `sources/security/gnutls/tests/version-checks.c`
- Purpose: Verifies protocol version negotiation behavior for TLS/DTLS under specific priority strings.
- Important symbols/config:
  - `try(client_prio, expected)` handles TLS vs DTLS mode selection.
  - Includes policy assertion: if server has TLS 1.3 enabled, prefer latest possible regardless of client order for 1.2/1.3 mix.
- Dependencies: `eagain-common.h` transport/handshake macros, cert fixtures.
- Integration role: Regression for version-selection rules and DTLS legacy support (`DTLS0.9` special case).
- Risks:
  - Behavior-specific expectations may need updates when negotiation policy evolves.
- Study notes: Good map of priority-string syntax variants (`-VERS-TLS-ALL` vs `-VERS-ALL`).

### `sources/security/gnutls/tests/virt-time.h`
- Purpose: Header-only virtual time helper for deterministic tests.
- Important symbols/config:
  - Global static `_now`, `virt_time_init[_at]`, `virt_sec_sleep`, `mytime`.
  - Hooks global time via `gnutls_global_set_time_function`.
- Dependencies: included by early-data/time-sensitive tests.
- Integration role: Eliminates wall-clock flakiness and long waits.
- Risks:
  - Global state and global time hook can conflict if mixed with tests expecting real time.
- Study notes: Lightweight but high-impact for determinism.

### `sources/security/gnutls/tests/win-certopenstore.c`
- Purpose: Windows-only validation that `CertOpenStore(...CERT_SYSTEM_STORE_CURRENT_USER...)` and `CertOpenSystemStore("ROOT")` enumerate equivalently.
- Important symbols/config:
  - Iterates both stores in lockstep; compares serial numbers.
- Dependencies: Win32 CryptoAPI.
- Integration role: Guards platform assumption used by Windows trust-store code paths.
- Risks:
  - Assumes enumeration order parity; if OS behavior changes, test could fail despite functional equivalence.
- Study notes: Platform-specific sanity check, excluded off-Windows.

### `sources/security/gnutls/tests/x509-cert-callback-legacy.c`
- Purpose: Tests legacy X.509 retrieve callback API (`gnutls_certificate_set_retrieve_function`) for both client and server.
- Important symbols/config:
  - Callback fills `gnutls_retr2_st` with cert chain and private key (`deinit_all=1`).
  - Verifies `gnutls_certificate_get_ours` and peer verification behavior (hostname/purpose success/fail cases).
- Dependencies: cert fixtures, handshake helpers.
- Integration role: Backward compatibility coverage for deprecated/legacy callback interface.
- Risks:
  - Memory lifecycle correctness depends on callback contract (`deinit_all`).
- Study notes: Compare with modern callback tests (`x509-cert-callback.c`, `...-ocsp.c`) to track API evolution.

### `sources/security/gnutls/tests/x509-cert-callback-ocsp.c`
- Purpose: Tests certificate retrieval callback v3 with stapled OCSP response delivery.
- Important symbols/config:
  - Uses `gnutls_certificate_set_retrieve_function3`.
  - Returns two certs and two mock OCSP responses (`OCSP_DATA`).
  - Client validates via `gnutls_ocsp_status_request_get` / `get2`.
- Dependencies: pcert/privkey import APIs, OCSP status APIs.
- Integration role: Ensures callback-based certificate selection integrates with OCSP stapling, including TLS 1.3 multi-response retrieval.
- Risks:
  - Static globals cache cert/key objects; potential cross-test contamination if reused improperly.
- Study notes: Practical reference for retrieve_function3 output fields (`pcert`, `ocsp`, lengths).

### `sources/security/gnutls/tests/x509-cert-callback.c`
- Purpose: Tests callback API v2 (`gnutls_certificate_set_retrieve_function2`) for dynamic cert/key provisioning.
- Important symbols/config:
  - Client/server callbacks build and cache `gnutls_pcert_st` arrays and `gnutls_privkey_t`.
  - Validates own cert exposure and peer verification outcomes.
- Dependencies: handshake helpers, cert fixtures, abstract key APIs.
- Integration role: Compatibility and functional test for widely used callback-style credential provisioning.
- Risks:
  - Global cached objects (`g_pkey`, `server_pkey`) are never explicitly deinitialized in this file.
- Study notes: Main reference for retrieve_function2 callback signatures and expected behavior.

