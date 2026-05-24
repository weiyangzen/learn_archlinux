# Research: sources/security/gnutls/tests/dtls-client-with-seccomp.c

Source group: `group-026695-c754474ba155`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/tests/crlverify.c`
- **Purpose:** Validates CRL signature/issuer verification behavior across success and failure cases.
- **Important symbols/config:** `crl_list[]` test matrix; fixed-time hook `mytime()` via `gnutls_global_set_time_function`; expected flags like `GNUTLS_CERT_SIGNATURE_FAILURE`, `GNUTLS_CERT_SIGNER_NOT_FOUND`.
- **Dependencies:** GnuTLS X.509 CRL/CRT APIs, trust-list APIs, `utils.h` harness (`global_init`, `fail`, `debug`).
- **Integration role:** Cross-checks `gnutls_x509_crl_verify()` vs `gnutls_x509_trust_list_add_crls()` to prevent behavior divergence.
- **Risks:** Windows skipped (`exit(77)`), reliance on symbol-overridden time behavior, hardcoded PEM fixtures may age if parser semantics change.
- **Study notes:** Good reference for expected CRL verify status bitmasks and trust-list ingestion failure semantics.

## `sources/security/gnutls/tests/crq-basic.c`
- **Purpose:** Basic parser/metadata extraction tests for CSR (CRQ) objects.
- **Important symbols/config:** `crq_list[]` with expected signature algo/OID, PK algo/OID, and version; tests both `BEGIN CERTIFICATE REQUEST` and `BEGIN NEW CERTIFICATE REQUEST`.
- **Dependencies:** `gnutls_x509_crq_*` getters/import/print APIs.
- **Integration role:** Guards stable decoding of CSR algorithm identifiers and version fields.
- **Risks:** Debug labels say “CRL” while handling CRQ (cosmetic); only RSA/SHA256 fixtures covered.
- **Study notes:** Minimal canonical example for signature OID and PK OID extraction checks.

## `sources/security/gnutls/tests/crq_apis.c`
- **Purpose:** Broad CSR API coverage: generation, extensions, SAN, challenge password, EKU, custom extensions, signing, export stability.
- **Important symbols/config:** `TIME1/TIME2`, `CPASS`, `CPASS_OID`; `generate_crq()`, `test_crq()`, `run_set_extensions()`, `run_set_extension_by_oid()`; libidn2-conditional SAN behavior.
- **Dependencies:** X.509 CRQ/CRT APIs, abstract key import, ASN.1 value comparisons, `assert`.
- **Integration role:** Regression net for write/read roundtrip and extension propagation from CSR to certificate.
- **Risks:** Many exact DER byte comparisons are brittle to encoding-order changes; behavior differs when `HAVE_LIBIDN2` absent.
- **Study notes:** Strong source for buffer-size probe patterns (`GNUTLS_E_SHORT_MEMORY_BUFFER`) and extension-by-OID workflows.

## `sources/security/gnutls/tests/crq_key_id.c`
- **Purpose:** Ensures CSR key ID equals underlying private key key ID for generated keys.
- **Important symbols/config:** Loop over `GNUTLS_PK_RSA..GNUTLS_PK_DSA` (`ENABLE_DSA` gated); two-pass key-id retrieval.
- **Dependencies:** X.509 private key generation, abstract key signing (`gnutls_x509_crq_privkey_sign`), key-id APIs.
- **Integration role:** Validates identity consistency across key and CSR representations.
- **Risks:** Algorithm range iteration depends on enum continuity assumptions; malloc failures not explicitly handled.
- **Study notes:** Useful template for key-id extraction and CRQ signing through `gnutls_privkey_t`.

## `sources/security/gnutls/tests/crt_apis.c`
- **Purpose:** Comprehensive certificate construction/sign/export/verify API test.
- **Important symbols/config:** Fixed-time hook; SAN variants (DNS, RFC822, IP, Registered ID), EKU setup, unique IDs, PEM/DER export equivalence, `REGISTERED_OID`.
- **Dependencies:** `cert-common.h` fixtures (`key_dat`, `server_ecc_cert`), X.509 CRT APIs, libidn/libidn2 conditionals.
- **Integration role:** Core regression for certificate writer correctness and parser roundtrips.
- **Risks:** Strict DER byte expectations and exact PEM comparison (`HAVE_LIBIDN2`) can break with benign encoding changes.
- **Study notes:** High-value reference for end-to-end CRT authoring and validating exported artifacts.

## `sources/security/gnutls/tests/crt_inv_write.c`
- **Purpose:** Negative tests for invalid certificate versions/fields at signing time.
- **Important symbols/config:** `do_crt_with_exts(version)` (v1/v2 with v3 extensions), `do_v1_invalid_crt()` (v1 + unique ID); expects `GNUTLS_E_X509_CERTIFICATE_ERROR`.
- **Dependencies:** X.509 cert writer/signer APIs and shared test key fixture.
- **Integration role:** Enforces rejection of structurally invalid cert constructions.
- **Risks:** Calls `global_init/global_deinit` inside each helper repeatedly; could hide global-state issues.
- **Study notes:** Clear map of invalid field combinations GnuTLS must reject.

## `sources/security/gnutls/tests/crt_type-neg-common.c`
- **Purpose:** Shared handshake helper for certificate-type negotiation tests (X.509 vs raw public key, including divergence cases).
- **Important symbols/config:** `test_case_st`; credential flags `CRED_EMPTY/CRED_X509/CRED_RAWPK`; `gnutls_certificate_type_get2()` checks; optional `request_cli_crt`.
- **Dependencies:** Transport/test macros (`HANDSHAKE`, `HANDSHAKE_EXPECT`, `server_pull/push`), cert fixtures.
- **Integration role:** Central validator for cert-type negotiation correctness and API reporting consistency (`OURS/PEERS`).
- **Risks:** Assumes handshake macros and buffers are correctly reset externally; divergence logic complexity can mask subtle expectation mistakes.
- **Study notes:** Best entry point for cert-type negotiation semantics across client/server views.

## `sources/security/gnutls/tests/custom-urls-override.c`
- **Purpose:** Tests custom URL handler registration and usage for cert/key loading, using `system:` namespace.
- **Important symbols/config:** `gnutls_custom_url_st custom_url_st`; callbacks `url_import_key/url_import_crt`; `url_used` must reach 2.
- **Dependencies:** `gnutls/urls.h`, fork/socketpair local handshake harness, cert fixtures.
- **Integration role:** Verifies pluggable URL loader path is actually invoked by `gnutls_certificate_set_x509_key_file`.
- **Risks:** POSIX-only; parent kills child with SIGTERM after client path, so teardown timing is fragile.
- **Study notes:** Good callback contract example for custom key/cert URI importers.

## `sources/security/gnutls/tests/custom-urls.c`
- **Purpose:** Baseline custom URL support test plus negative prefix check.
- **Important symbols/config:** Registers `myurl:` handlers; first expects `GNUTLS_E_FILE_ERROR` for `nomyurl:*`, then success for `myurl:*`.
- **Dependencies:** Same URL/callback and local handshake framework as override variant.
- **Integration role:** Confirms unknown prefixes fall back to file path behavior while registered prefixes route to callbacks.
- **Risks:** Same fork/signal lifecycle caveats; no explicit callback invocation counter.
- **Study notes:** Complements `custom-urls-override.c` by validating non-registered scheme behavior.

## `sources/security/gnutls/tests/cve-2008-4989.c`
- **Purpose:** Regression for CVE-2008-4989 chain verification behavior/crash path.
- **Important symbols/config:** Hardcoded chain/CA/self-signed certs; verifies expected `GNUTLS_CERT_SIGNER_NOT_FOUND|GNUTLS_CERT_INVALID` then single-cert self-verify success.
- **Dependencies:** `gnutls_x509_crt_list_verify` with flags `GNUTLS_VERIFY_DISABLE_TIME_CHECKS` and `GNUTLS_VERIFY_ALLOW_BROKEN`.
- **Integration role:** Security regression to prevent past crash/logic bugs in list verification.
- **Risks:** Uses historical cert material and permissive flags; only specific pathological cases covered.
- **Study notes:** Shows intended status semantics for broken/intermediate-signing scenarios.

## `sources/security/gnutls/tests/cve-2009-1415.c`
- **Purpose:** Reproduces/guards against historical DSA-related double-free in pubkey verify path.
- **Important symbols/config:** `ENABLE_DSA` gated; imports DSA cert, runs `gnutls_pubkey_verify_data2` expecting either verify-failed or success path without crash.
- **Dependencies:** X.509 + abstract pubkey APIs.
- **Integration role:** Memory-safety regression test (crash prevention).
- **Risks:** Minimal assertions beyond “no crash”; only one signature algorithm path.
- **Study notes:** Useful historical marker for bug class tied to invalid signature processing.

## `sources/security/gnutls/tests/cve-2009-1416.c`
- **Purpose:** Regression for bad DSA key generation issue.
- **Important symbols/config:** Skips in FIPS mode; generates 512-bit DSA and checks exported `q` is not `0x010001`.
- **Dependencies:** DSA keygen/export raw APIs.
- **Integration role:** Guards key parameter generation quality.
- **Risks:** Legacy 512-bit DSA path; may be skipped in modern compliant builds.
- **Study notes:** Narrow but precise check for a known malformed-parameter signature.

## `sources/security/gnutls/tests/dane-strcodes.c`
- **Purpose:** Sanity test for DANE string/name helper APIs (non-null, non-repeating outputs).
- **Important symbols/config:** `_check_unique_non_null`; loops over cert usage/type/match type and `dane_strerror` range.
- **Dependencies:** `gnutls/dane.h`.
- **Integration role:** Prevents table/index regressions in human-readable DANE status mapping.
- **Risks:** Uniqueness check is sequential only (not full set uniqueness proof), but adequate for static tables.
- **Study notes:** Quick guard for documentation/UI-facing string APIs.

## `sources/security/gnutls/tests/dane.c`
- **Purpose:** End-to-end DANE raw TLSA parse/export/verify tests across many cases.
- **Important symbols/config:** `data_entries[]` matrix with TLSA blobs, security flags, expected verify status/ret; `crt_to_der`; `dane_verify_crt_raw`.
- **Dependencies:** DANE state/query APIs, X.509 import/export for DER conversion.
- **Integration role:** Main DANE verification regression coverage (single/multi entries, invalid hash, CA constraints).
- **Risks:** Large embedded cert fixtures; strict expected statuses depend on precise DANE policy interpretation.
- **Study notes:** Best practical example for driving `dane_raw_tlsa` and verifying raw cert chains.

## `sources/security/gnutls/tests/danetool.sh`
- **Purpose:** CLI-level regression for `danetool --tlsa-rr` output formatting/content.
- **Important symbols/config:** Compares exact expected TLSA RR strings for ECC and RSA certs; checks `--no-domain` and `--ca` variants.
- **Dependencies:** Built `../src/danetool`, shell harness `scripts/common.sh`.
- **Integration role:** Confirms command-line behavior aligns with library expectations.
- **Risks:** Exact-string matching is brittle to formatting changes; skipped on Windows or missing binary.
- **Study notes:** Good golden-output reference for TLSA RR generation modes.

## `sources/security/gnutls/tests/dh-compute.c`
- **Purpose:** FIPS-oriented tests for internal legacy DH compute/generate APIs and input validation.
- **Important symbols/config:** Internal symbols `_gnutls_dh_generate_key/_gnutls_dh_compute_key`; peer key edge cases (`y==0`, `y<2`, `y>p-2`, subgroup test), KAT using `dh-compute.h`.
- **Dependencies:** `ENABLE_FIPS140`, DH group constants (`gnutls_ffdhe_2048_*`), FIPS context helpers.
- **Integration role:** Ensures legacy internal DH path enforces FFC checks and reports correct FIPS op states.
- **Risks:** Relies on non-public APIs (test tightly coupled to internals); compiled out when FIPS not enabled.
- **Study notes:** Maps expected error codes for invalid DH public values under FIPS validation.

## `sources/security/gnutls/tests/dh-compute.h`
- **Purpose:** Test vectors for DH KAT (private/public/shared secret bytes).
- **Important symbols/config:** `ffdhe_2048_priv_key`, `ffdhe_2048_pub_key`, `ffdhe_2048_result`.
- **Dependencies:** Included by DH compute tests.
- **Integration role:** Stable vector source to detect behavioral drift in DH derivation.
- **Risks:** Vector updates require synchronized expected-state logic in both compute tests.
- **Study notes:** Pure data fixture; no runtime logic.

## `sources/security/gnutls/tests/dh-compute2.c`
- **Purpose:** Public-API DH compute test counterpart to internal legacy test.
- **Important symbols/config:** Uses `gnutls_privkey_generate2` with `GNUTLS_KEYGEN_DH`, import/export raw DH keys, derive secret via `gnutls_privkey_derive_secret`; expected-ret matrix with FIPS/non-FIPS variants.
- **Dependencies:** Abstract key APIs, DH param APIs, FIPS context tracking, `dh-compute.h`.
- **Integration role:** Validates user-facing DH key lifecycle and validation semantics.
- **Risks:** Complex expected-state matrix can be hard to maintain; behavior split by FIPS mode.
- **Study notes:** Strong reference for modern DH API flow including param roundtrip validation.

## `sources/security/gnutls/tests/dh-fips-approved.sh`
- **Purpose:** Integration test that approved DH parameter groups succeed (and disallowed groups fail in strict FIPS mode).
- **Important symbols/config:** `ALLOWED_PARAMS`, `DISALLOWED_PARAMS`; TLS1.2 DHE-RSA priority; conditional expectation on `GNUTLS_FORCE_FIPS_MODE`.
- **Dependencies:** `gnutls-serv`, `gnutls-cli`, DH parameter PEM files in docs, common shell harness.
- **Integration role:** Confirms policy enforcement at handshake level, not just API checks.
- **Risks:** Environment-dependent (`time_t` handling, binaries availability); outcome conditional on runtime FIPS mode.
- **Study notes:** Useful operational coverage for group policy acceptance.

## `sources/security/gnutls/tests/dh-params.c`
- **Purpose:** Validates DH params import/copy/export consistency, especially importing DH params from DSA key.
- **Important symbols/config:** `compare()` ignores leading zero padding; checks `bits` vs `q` size.
- **Dependencies:** DSA key fixture from `cert-common.h`, DH params APIs, DSA raw export API.
- **Integration role:** Guards canonicalization and structural integrity of DH parameter handling.
- **Risks:** Assumes DSA fixture remains valid and representative.
- **Study notes:** Good example of comparing MPI-style values robustly across encoding differences.

## `sources/security/gnutls/tests/dhepskself.c`
- **Purpose:** Self-contained DHE-PSK client/server handshake and echo test over socketpair.
- **Important symbols/config:** PSK identity `"test"` and key `DEADBEEF`; server `pskfunc`; imported PKCS#3 DH params.
- **Dependencies:** PSK credential APIs, DH params APIs, fork/socketpair harness.
- **Integration role:** Validates DHE-PSK key exchange and record I/O path.
- **Risks:** POSIX-only, single algorithm/cipher profile, global state variables.
- **Study notes:** Practical sample for wiring PSK + DHE in GnuTLS.

## `sources/security/gnutls/tests/dhex509self.c`
- **Purpose:** DHE-RSA X.509 handshake with rehandshake and optional client cert request mid-session.
- **Important symbols/config:** Priority `+DHE-RSA`; server triggers `gnutls_rehandshake()` after first data; explicit DH params and `gnutls_dh_set_prime_bits`.
- **Dependencies:** X.509 credentials from `cert-common.h`, helper includes `ex-session-info.c`, `ex-x509-info.c`.
- **Integration role:** Regression for rehandshake behavior in certificate-authenticated DHE sessions.
- **Risks:** Rehandshake patterns are historically fragile/interoperability-sensitive; POSIX-only.
- **Study notes:** Demonstrates dynamic server cert-request behavior and credential retrieval (`gnutls_credentials_get`).

## `sources/security/gnutls/tests/dn.c`
- **Purpose:** Tests DN extraction APIs and ordering compatibility behavior.
- **Important symbols/config:** `print_dn()` via `gnutls_x509_dn_get_rdn_ava`; compares `gnutls_x509_dn_get_str`, `gnutls_x509_dn_get_str2` with/without `GNUTLS_X509_DN_FLAG_COMPAT`.
- **Dependencies:** X.509 cert import and DN APIs.
- **Integration role:** Ensures stable subject/issuer DN serialization semantics.
- **Risks:** Exact string checks can break if canonicalization rules evolve.
- **Study notes:** Concise reference for legacy vs new DN string ordering behavior.

## `sources/security/gnutls/tests/dn2.c`
- **Purpose:** Validates one-line certificate print output against expected canonical text (including SHA1 “broken” annotation).
- **Important symbols/config:** `info` golden string; conditional skip of comparison when `ALLOW_SHA1` set.
- **Dependencies:** `gnutls_x509_crt_print(..., GNUTLS_CRT_PRINT_ONELINE)`.
- **Integration role:** Regression on human-readable certificate summary formatting/policy annotation.
- **Risks:** Very brittle to wording/order changes in print formatter.
- **Study notes:** Tracks security messaging change (“RSA-SHA1 (broken!)”) in output.

## `sources/security/gnutls/tests/dss-sig-val.c`
- **Purpose:** Tests DSA/ECDSA-style ASN.1 `r,s` signature encoding/decoding helpers.
- **Important symbols/config:** `encode_tests[]` corpus; `gnutls_decode_rs_value` and `gnutls_encode_rs_value`.
- **Dependencies:** `gnutls/crypto.h` utility APIs.
- **Integration role:** Protects against DER integer-length/leading-zero regressions in signature handling.
- **Risks:** Only fixed vectors; no malformed-input fuzzing in this file.
- **Study notes:** Clear examples of when leading zero byte is required in DER INTEGERs.

## `sources/security/gnutls/tests/dtls-client-with-seccomp.c`
- **Purpose:** Ensures DTLS client handshake/record path works after syscall filtering (`seccomp`) is enabled.
- **Important symbols/config:** `disable_system_calls()` before handshake; DTLS over socketpair; priority argument passed to `run`.
- **Dependencies:** `HAVE_LIBSECCOMP`, DTLS APIs, cert fixtures.
- **Integration role:** Security-hardening compatibility test (runtime sandbox constraints).
- **Risks:** Linux/seccomp specific; failures can be environment-policy-dependent.
- **Study notes:** Useful sequence for “initialize creds then enable seccomp then run DTLS”.

## `sources/security/gnutls/tests/dtls-etm.c`
- **Purpose:** Verifies Encrypt-then-MAC (EtM) negotiation behavior in DTLS across cipher suites.
- **Important symbols/config:** Priority presets `AES_CBC`, `AES_CBC_SHA256`, `AES_GCM`; checks both `gnutls_session_etm_status()` and `GNUTLS_SFLAGS_ETM`.
- **Dependencies:** DTLS client/server harness with anon + cert creds.
- **Integration role:** Guards EtM negotiation policy and session-flag exposure.
- **Risks:** Assumes expected EtM by cipher/MAC profile; future policy shifts could require updates.
- **Study notes:** Good dual-check pattern (API status + session flags) for negotiated features.

## `sources/security/gnutls/tests/dtls-handshake-versions.c`
- **Purpose:** Tests server reaction to crafted client hello version fields in DTLS.
- **Important symbols/config:** Internal hook `_gnutls_hello_set_default_version`; expects specific errors for unsupported versions.
- **Dependencies:** Nonblocking in-memory transport from `eagain-common.h`, certificate fixtures.
- **Integration role:** Regression for protocol-version validation logic and fallback behavior.
- **Risks:** Uses internal symbol; tightly coupled to handshake parser internals.
- **Study notes:** Captures expected boundary behavior for weird DTLS version tuples.

## `sources/security/gnutls/tests/dtls-max-record.c`
- **Purpose:** Validates max-record-size extension enforcement in DTLS.
- **Important symbols/config:** Client sets `gnutls_record_set_max_size(512)`; server send of 513 should fail with `GNUTLS_E_LARGE_PACKET`; custom `SERVER_PUSH_ADD` length assertion.
- **Dependencies:** DTLS nonblocking transport scaffold (`eagain-common.h`), cert fixtures.
- **Integration role:** Confirms negotiated record size limits affect sender behavior.
- **Risks:** Header/overhead assumptions in push-size assertion may vary with cipher changes.
- **Study notes:** Direct test pattern for max-size extension at record layer.

## `sources/security/gnutls/tests/dtls-pthread.c`
- **Purpose:** Concurrency test: DTLS send/recv from different threads, in both client-threaded and server-threaded modes.
- **Important symbols/config:** `NO_MSGS` looped echo traffic; `recv_thread`; optional false-start mode; multiple priority scenarios.
- **Dependencies:** `pthread`, DTLS APIs, socketpair/fork harness, cert fixtures.
- **Integration role:** Detects thread-safety and synchronization regressions in record I/O paths.
- **Risks:** Timing-sensitive (`sec_sleep`), can be flaky under heavy load.
- **Study notes:** Strong stress-style integration test for duplex DTLS operation across threads.

## `sources/security/gnutls/tests/dtls-rehandshake-anon.c`
- **Purpose:** Tests DTLS rehandshake in anonymous mode, for both client-initiated and server-initiated flows.
- **Important symbols/config:** Priority enables `ANON-ECDH`; handles `GNUTLS_E_REHANDSHAKE` on recv path.
- **Dependencies:** DTLS anon credential APIs, socketpair/fork harness.
- **Integration role:** Regression for rehandshake control-flow/state transitions in DTLS anon sessions.
- **Risks:** Uses long sleep (`sec_sleep(60)`) in client-initiated path; runtime-costly and potentially flaky.
- **Study notes:** Demonstrates required handshake retry loops around rehandshake notifications.

## `sources/security/gnutls/tests/dtls-rehandshake-cert-2.c`
- **Purpose:** Tests DTLS rehandshake transition from anonymous ciphersuite to certificate-authenticated ciphersuite.
- **Important symbols/config:** Initial priority `+ANON-ECDH`, then updated to `+ECDHE-RSA`; checks `gnutls_kx_get()` before/after rehandshake.
- **Dependencies:** Both anon and certificate credentials, DTLS APIs, cert fixtures.
- **Integration role:** Ensures auth-mode upgrade during rehandshake works and is reflected in negotiated KX.
- **Risks:** Similar timing/retry fragility as other rehandshake tests; large behavioral surface.
- **Study notes:** Useful for dynamic priority update and verifying negotiated KX migration.

## `sources/security/gnutls/tests/dtls-rehandshake-cert-3.c`
- **Purpose:** Harder variant of anon→cert DTLS rehandshake test with packet delay/reordering simulation for large certificate flight.
- **Important symbols/config:** Custom `push()` delays first large (>1200B) server packet and injects reordered fragment; `pkt_found/pkt_delivered` state.
- **Dependencies:** Same as cert-2 plus transport fault injection logic.
- **Integration role:** Regression for DTLS handshake reassembly robustness under packet loss/reordering.
- **Risks:** Highly timing/MTU dependent (`MTU=1500`); test assumptions tied to packet sizing.
- **Study notes:** Valuable model for deterministic DTLS packet-manipulation fault injection in tests.

