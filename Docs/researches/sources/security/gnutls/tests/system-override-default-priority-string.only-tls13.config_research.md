# Research: sources/security/gnutls/tests/system-override-default-priority-string.only-tls13.config

Source group: `group-026705-d896c6aa0035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `status-request-revoked.c`
- **Purpose:** OCSP stapling + revocation-path test: client should receive certificate status and verify peer as `INVALID|REVOKED`.
- **Key symbols/config:** `handshake_callback` (marks receipt), `status_func` (returns hardcoded OCSP `RESP`), `cert_verify_callback` (checks exact verify flags), fixed `mytime()` for deterministic cert validity.
- **Dependencies:** GnuTLS core APIs, x509 creds, handshake hooks, `utils.h` harness (`global_init`, `fail`, `success`, `check_wait_status`).
- **Integration role:** Regression test for OCSP status delivery and certificate verification behavior across TLS1.2/TLS1.3/`NORMAL`.
- **Risks/study notes:** Very fixture-heavy (embedded cert chain/OCSP blob); time override and exact status mask make it brittle to verifier behavior changes.

### `status-request.c`
- **Purpose:** Ensures `GNUTLS_NO_DEFAULT_EXTENSIONS` suppresses client OCSP status-request extension.
- **Key symbols/config:** client init uses `GNUTLS_CLIENT | GNUTLS_NO_DEFAULT_EXTENSIONS`; server pre-hook `handshake_callback` fails if cert-status handshake appears; checks `GNUTLS_SFLAGS_CLI_REQUESTED_OCSP == 0`.
- **Dependencies:** `cert-common.h` static test certs/keys, GnuTLS hooks/session flags, fork+socketpair test harness.
- **Integration role:** Guards extension-default behavior and policy flag interaction.
- **Risks/study notes:** Comment text mismatches some behavior details; TLS1.2 path skipped in FIPS due to EMS extension constraints.

### `str-idna.c`
- **Purpose:** Unit tests for IDNA mapping/reverse mapping wrappers.
- **Key symbols/config:** macro-generated tests (`MATCH_FUNC`, `MATCH_FUNC_TWO_WAY`), version-gated cases via `IDN2_VERSION_NUMBER`, preflight skip on `GNUTLS_E_UNIMPLEMENTED_FEATURE`.
- **Dependencies:** `gnutls_idna_map`, `gnutls_idna_reverse_map`, `cmocka`.
- **Integration role:** Validates Unicode hostname normalization and punycode round-trips across library/version behaviors.
- **Risks/study notes:** Behavior intentionally tied to libidn2 version; some “valid in IDNA2003” compatibility expectations are policy-sensitive.

### `str-unicode.c`
- **Purpose:** Tests UTF-8 password normalization and error handling modes.
- **Key symbols/config:** `gnutls_utf8_password_normalize` with/without `GNUTLS_UTF8_IGNORE_ERRS`; macro-generated valid/invalid/contextual Unicode cases.
- **Dependencies:** GnuTLS string normalization API + `cmocka`.
- **Integration role:** Protects SASLprep-like password handling semantics and strict-vs-lenient parsing.
- **Risks/study notes:** Unicode edge cases are subtle; good reference for expected treatment of ignorable/contextual code points.

### `strict-der.c`
- **Purpose:** Negative test: malformed DER inside PEM cert must be rejected.
- **Key symbols/config:** `gnutls_x509_crt_import` expected to fail on `cert_pem`.
- **Dependencies:** `gnutls/x509.h`, `utils.h` logging/harness.
- **Integration role:** Regression protection against lenient/auto-correcting DER parsing.
- **Risks/study notes:** Single-corpus negative case; good to pair with additional malformed DER variants elsewhere.

### `suppressions.valgrind`
- **Purpose:** Central Valgrind suppression rules for known false positives/leaks in crypto/toolchain deps.
- **Key symbols/config:** suppressions for libgcrypt init leaks, p11-kit allocations, nettle memxor address checks, libidn paths, loader/bash noise.
- **Dependencies:** Used by Valgrind test runs.
- **Integration role:** Keeps CI memory checks actionable by filtering expected external noise.
- **Risks/study notes:** Can mask real regressions if patterns become too broad; periodic pruning is important.

### `system-override-allow-rsa-pkcs1-encrypt.sh`
- **Purpose:** Verifies system override toggles RSAES-PKCS1-v1_5 encryption allowance.
- **Key symbols/config:** writes `[overrides] allow-rsa-pkcs1-encrypt = true/false`, runs `${builddir}/rsaes-pkcs1-v1_5`.
- **Dependencies:** GnuTLS system priority env vars.
- **Integration role:** Policy enforcement test for legacy RSA encryption switch.
- **Risks/study notes:** Skips Windows/FIPS; relies on helper binary semantics.

### `system-override-compress-cert.sh`
- **Purpose:** Tests cert-compression override enablement and default disable behavior.
- **Key symbols/config:** requires `COMP-BROTLI` and `COMP-ZSTD` in `gnutls-cli --list`; override `cert-compression-alg = brotli/zstd`.
- **Dependencies:** `gnutls-cli`, `${builddir}/compress-cert-conf`.
- **Integration role:** Validates policy-controlled TLS cert compression activation.
- **Risks/study notes:** Hardcoded algorithm assumptions; feature-gated by build options.

### `system-override-curves-allowlist.c`
- **Purpose:** Runtime test helper for curve allowlist behavior and dynamic toggling.
- **Key symbols/config:** `assert_unblocked/assert_blocked`, `gnutls_ecc_curve_set_enabled`, env-driven `INITIALLY_ENABLED_CURVES` / `INITIALLY_DISABLED_CURVES`.
- **Dependencies:** GnuTLS abstract privkey generation APIs, `utils.h`.
- **Integration role:** Confirms both policy baseline and runtime enable/disable transitions.
- **Risks/study notes:** Supports a fixed curve-name set; unknown names fail hard.

### `system-override-curves-allowlist.sh`
- **Purpose:** End-to-end allowlist policy test for curves (`--list`, handshake impact, certtool keygen, C helper output).
- **Key symbols/config:** `[global] override-mode=allowlist`, `enabled-curve=...`; checks disabled curves absent; compares helper output via `diff`.
- **Dependencies:** `gnutls-cli`, `gnutls-serv`, `certtool`, optional `VALGRIND`, `common.sh`.
- **Integration role:** Comprehensive policy regression test spanning listing, negotiation, and keygen APIs.
- **Risks/study notes:** Complex and environment-sensitive; FIPS/Windows skipped.

### `system-override-curves.sh`
- **Purpose:** Blocklist variant for curve overrides.
- **Key symbols/config:** `disabled-curve = secp256r1/secp521r1`; verifies list filtering and handshake failures when only blocked curves offered.
- **Dependencies:** `gnutls-cli/serv`, `common.sh`.
- **Integration role:** Baseline coverage for non-allowlist curve disable semantics.
- **Risks/study notes:** Focused on TLS path; no keygen assertions.

### `system-override-default-priority-string.bad.config`
- **Purpose:** Invalid config fixture (empty `default-priority-string`).
- **Integration role:** Used to test fallback/non-strict handling.
- **Risks/study notes:** Behavior depends on `GNUTLS_SYSTEM_PRIORITY_FAIL_ON_INVALID`.

### `system-override-default-priority-string.none.config`
- **Purpose:** Config fixture forcing `default-priority-string = NONE`.
- **Integration role:** Should effectively disable negotiable defaults; used in negative connection test.

### `system-override-default-priority-string.only-tls13.config`
- **Purpose:** Config fixture limiting defaults to TLS1.3.
- **Integration role:** Used to verify protocol cap from system defaults.

### `system-override-default-priority-string.sh`
- **Purpose:** Tests default-priority-string override scenarios (`NONE`, TLS1.3-only, invalid-empty with non-strict fallback).
- **Key symbols/config:** switches `GNUTLS_SYSTEM_PRIORITY_FILE` between fixtures and stock; uses client/server connection outcomes as oracle.
- **Dependencies:** `gnutls-cli/serv`, `common.sh`.
- **Integration role:** Validates resolution precedence and invalid-config fallback behavior.
- **Risks/study notes:** Uses priority string typo-like token `-VERS-TLS-ALL` in one call; behavior depends on parser compatibility.

### `system-override-hash-allowlist.sh`
- **Purpose:** Allowlist policy for secure hashes/signatures.
- **Key symbols/config:** `override-mode=allowlist`, `secure-hash=sha384`, `secure-sig=rsa-pss-sha384`.
- **Dependencies:** `${builddir}/system-override-hash`.
- **Integration role:** Drives C-side API assertions under allowlist mode.

### `system-override-hash-filters-prf.sh`
- **Purpose:** Ensures `insecure-hash = SHA384` removes SHA384-based TLS suites (TLS1.2 + TLS1.3 PRF-linked).
- **Key symbols/config:** compares `gnutls-cli --list -d4` before/after config; checks positive/negative suite presence.
- **Dependencies:** `gnutls-cli`, grep.
- **Integration role:** Verifies hash policy propagates into ciphersuite filtering.
- **Risks/study notes:** Output-format dependent (`--list -d4` text parsing).

### `system-override-hash.c`
- **Purpose:** Library-side assertions for hash policy effects on signature security classification.
- **Key symbols/config:** `gnutls_sign_is_secure` checks for SHA256/SHA512-based signatures expected insecure under script-provided config.
- **Dependencies:** GnuTLS sign security API.
- **Integration role:** Confirms override reaches low-level sign security decisions.

### `system-override-hash.sh`
- **Purpose:** Blocklist policy driver disabling `sha256` and `sha512`.
- **Integration role:** Harness wrapper feeding config into `system-override-hash` binary.

### `system-override-invalid.sh`
- **Purpose:** Negative parser tests for unknown override key and unknown section.
- **Key symbols/config:** expects `gnutls-cli --list` failure when `GNUTLS_SYSTEM_PRIORITY_FAIL_ON_INVALID=1`.
- **Integration role:** Guards strict config validation path.

### `system-override-kx.sh`
- **Purpose:** Tests key-exchange disable overrides including invalid token handling.
- **Key symbols/config:** disables `dhe-dss`, `dhe-rsa`, and adds `unknown`; validates handshake outcomes with/without system file.
- **Dependencies:** `gnutls-cli/serv`, `common.sh`.
- **Integration role:** Ensures KX policy affects negotiation and invalid entries can be fatal in strict mode.
- **Risks/study notes:** Mixed expectation comments/messages (one string says “expected succeed” on failure-path check).

### `system-override-profiles.sh`
- **Purpose:** Tests `min-verification-profile` override effect on certificate acceptance.
- **Key symbols/config:** `medium` (accept ECC-256), `ultra` (reject ECC-256), plus explicit `%PROFILE_*` priorities.
- **Dependencies:** `gnutls-cli/serv`, static cert fixtures, `common.sh`.
- **Integration role:** Verifies system minimum profile can override per-priority profile choices.
- **Risks/study notes:** Time-pinned with `--attime` fixture date.

### `system-override-session-hash.sh`
- **Purpose:** Tests precedence of `tls-session-hash = request/require` over `%FORCE_SESSION_HASH` / `%NO_SESSION_HASH`.
- **Key symbols/config:** multiple server/client combinations under TLS1.2; config files created in temp dir.
- **Dependencies:** `gnutls-cli/serv`, `common.sh`, RSA-PSS cert fixtures.
- **Integration role:** Confirms system policy dominance over user priority modifiers.
- **Risks/study notes:** Explicitly skipped in FIPS; many scenario transitions, cleanup at end.

### `system-override-sig-allowlist.sh`
- **Purpose:** Allowlist signature/hash policy driver.
- **Key symbols/config:** allows `rsa-sha256` and `rsa-pss-sha384` only.
- **Dependencies:** `${builddir}/system-override-sig`.
- **Integration role:** Companion to C assertions in `system-override-sig.c`.

### `system-override-sig-tls.c`
- **Purpose:** Wire-level test: insecure signature algorithms are omitted from TLS `signature_algorithms` extension.
- **Key symbols/config:** `PRIO` includes SHA256+SHA384 PSS; ext parser validates only `rsa_pss_rsae_sha384` remains (`SIGALGS_EXP`).
- **Dependencies:** `eagain-common.h` transport simulator, `cert-common.h`, `gnutls_ext_raw_parse`.
- **Integration role:** Confirms policy impacts actual ClientHello extension bytes, not just API classification.
- **Risks/study notes:** Hand-parses ClientHello structure (offset macros), brittle if handshake framing assumptions change.

### `system-override-sig-tls.sh`
- **Purpose:** Driver disabling `rsa-pss-rsae-sha256` then executing TLS extension-byte test binary.
- **Integration role:** Supplies policy context for `system-override-sig-tls.c`.

### `system-override-sig.c`
- **Purpose:** API-level signature security checks under override policy.
- **Key symbols/config:** uses `gnutls_sign_is_secure` and `gnutls_sign_is_secure2(...SECURE_FOR_CERTS)`.
- **Integration role:** Verifies nuanced distinction between generally-secure and certificate-allowed signature algorithms.

### `system-override-sig.sh`
- **Purpose:** Config driver setting `insecure-sig-for-cert` and `insecure-sig`.
- **Integration role:** Feeds `system-override-sig` API assertions.

### `system-override-special-allowlist.sh`
- **Purpose:** Validates `%SPECIAL` priority options compatibility with allowlist mode; most should be no-op for `--list`, except `%NO_EXTENSIONS`.
- **Key symbols/config:** extracts special tokens from `lib/priority_options.gperf`; diffs normalized `gnutls-cli --list -d4` output.
- **Dependencies:** `gnutls-cli`, `sed/grep/diff`.
- **Integration role:** Regression net around parser/options interaction with strict allowlisted `@SYSTEM`.
- **Risks/study notes:** Highly output-format and source-layout dependent.

### `system-override-tls.sh`
- **Purpose:** Tests TLS-level disables (`cipher`, `mac`, `group`) across TLS1.3 and TLS1.2 with fallback scenarios.
- **Key symbols/config:** override file disables `aes-128-gcm`, `aes-128-cbc`, `sha1`, `ffdhe2048`; staged handshake expectations.
- **Dependencies:** `gnutls-cli/serv`, cert fixtures, `common.sh`.
- **Integration role:** End-to-end policy enforcement for protocol primitives.
- **Risks/study notes:** Uses many hand-crafted priority strings; failure messages encode stage numbers.

### `system-override-versions-allowlist.sh`
- **Purpose:** Allowlist protocol versions (TLS1.1 only) and verify list/handshake enforcement.
- **Key symbols/config:** `enabled-version = tls1.1`; tests `@SYSTEM` and custom `PRIO`.
- **Dependencies:** `gnutls-cli/serv`, `common.sh`.
- **Integration role:** Ensures version allowlist constrains both advertised capabilities and negotiation.

### `system-override-versions.sh`
- **Purpose:** Blocklist protocol versions (`tls1.2`, `tls1.3`) and validate effect.
- **Key symbols/config:** `disabled-version` entries; checks `--list` and handshake failures.
- **Integration role:** Baseline version disable policy test.

### `system-prio-file.c`
- **Purpose:** Unit test for system priority aliases and resolution logic.
- **Key symbols/config:** internal `_gnutls_resolve_priorities`, `try_prio()` cases covering alias chains/fallback and unknown aliases.
- **Dependencies:** `system.prio` fixture via env, `global_init`, `gnutls_get_system_config_file`.
- **Integration role:** Protects parsing/merging semantics of `@ALIAS` syntax.
- **Risks/study notes:** Uses internal symbol; tightly coupled to library internals.

### `system.prio`
- **Purpose:** Fixture mapping aliases (`HELLO1/2/3`) to concrete priority strings.
- **Integration role:** Data source for `system-prio-file.c` resolution tests.
- **Study notes:** `HELLO3` is a long fully-expanded profile useful as reference string for expected resolver output.

### `systemkey.sh`
- **Purpose:** Smoke test for `systemkey` tool availability/basic listing.
- **Key symbols/config:** runs `${SYSTEMKEY} --list`, accepts exit 0 or 1.
- **Integration role:** Minimal CLI health check, not functional deep test.

### `test-chains-issuer-aia.h`
- **Purpose:** Certificate fixtures for AIA-based missing-issuer chain tests.
- **Key symbols/config:** `missing_cert_aia`, `missing_cert_aia_insert`, `missing_cert_aia_ca`, `MAX_CHAIN`.
- **Integration role:** Supplies PEM blobs to chain-building test code elsewhere.
- **Risks/study notes:** Large embedded real-world certs; maintenance-heavy but reproducible.

### `test-chains-issuer.h`
- **Purpose:** Extensive fixture matrix for issuer-chain completion/reordering/duplication/unrelated insertion scenarios.
- **Key symbols/config:** many PEM macros (`SERVER_CERT`, `CA_CERT_*`, `UNRELATED`), scenario arrays, and `chains[]` expected verification flags/results.
- **Dependencies:** Consumed by test driver(s) for chain builder/verification behavior.
- **Integration role:** Core corpus for signer discovery and chain sorting policy regressions.
- **Risks/study notes:** Dense and easy to misread; scenario naming is critical for interpreting failures.

### `testpkcs11.pkcs15`
- **Purpose:** Backend-specific card init helper for PKCS#15 (`pkcs15-init`).
- **Key symbols/config:** `init_card(PIN,PUK)` erase + initialize flow.
- **Integration role:** Plugged into generic `testpkcs11.sh` by backend selector.

### `testpkcs11.sc-hsm`
- **Purpose:** Backend-specific init helper for SmartCard-HSM.
- **Key symbols/config:** `sc-hsm-tool --initialize`; finds token URL via `p11tool`; initializes with SO/user PIN.
- **Integration role:** Alternate backend module used by `testpkcs11.sh`.
- **Risks/study notes:** Hardcoded token search filter may be environment-sensitive.

### `testpkcs11.sh`
- **Purpose:** Comprehensive PKCS#11 integration test suite (key generation/import/export, object attributes, cert ops, signing, CLI/SRV interop, PIN management).
- **Key symbols/config:** many helper funcs (`write_privkey`, `generate_*`, `write_certificate_test`, `use_certificate_test`, `reset_pins`); backend loaded from `testpkcs11.<type>`.
- **Dependencies:** `p11tool`, `certtool`, `gnutls-serv`, `gnutls-cli`, backend toolchain, `common.sh`.
- **Integration role:** End-to-end validation of token operations and PKCS#11 URL handling in tooling and TLS usage.
- **Risks/study notes:** Very environment-dependent; long script with many side effects and fragile parsing of tool outputs.

### `testpkcs11.softhsm`
- **Purpose:** SoftHSM backend adapter for `testpkcs11.sh`.
- **Key symbols/config:** provider discovery, temp config generation (`SOFTHSM2_CONF`/`SOFTHSM_CONF`), token initialization.
- **Integration role:** Enables reproducible software-token test environment.
- **Risks/study notes:** Handles known broken `softhsm2-util 2.0.0` via flag; path detection may miss distro variants.

### `time.c`
- **Purpose:** Unit test for internal ASN.1 time parsing helpers.
- **Key symbols/config:** `_gnutls_x509_generalTime2gtime`, `_gnutls_utcTime2gtime`, fixed vector tables.
- **Dependencies:** internal symbols + `utils.h`.
- **Integration role:** Regression check for deterministic UTC/GeneralizedTime conversion.
- **Risks/study notes:** Currently logs mismatches but doesn’t fail explicitly.

### `tls-channel-binding.c`
- **Purpose:** Validates channel binding API across TLS1.2/TLS1.3 and credential types (X.509, rawpk, anon, PSK).
- **Key symbols/config:** `check_binding_data`, `GNUTLS_CB_TLS_UNIQUE/SERVER_END_POINT/TLS_EXPORTER`, scenario setup/teardown helpers.
- **Dependencies:** `eagain-common.h`, `cert-common.h`, anon/psk/rawpk credential APIs.
- **Integration role:** Ensures binding availability rules and peer consistency semantics.
- **Risks/study notes:** Negative-path checks rely on expected API failures per auth/protocol type.

### `tls-client-with-seccomp.c`
- **Purpose:** Confirms TLS client handshake/data path works after applying seccomp syscall restrictions.
- **Key symbols/config:** `disable_system_calls()` before client handshake; forked client/server over socketpair.
- **Dependencies:** libseccomp availability, GnuTLS cert APIs, `utils.h`.
- **Integration role:** Sandboxed-runtime compatibility regression test.
- **Risks/study notes:** Linux/seccomp-specific; skipped on Windows/no-libseccomp.

### `tls-crt_type-neg.c`
- **Purpose:** Matrix test for RFC7250 certificate type negotiation (X.509 vs Raw Public Key) across TLS versions and client-cert-request modes.
- **Key symbols/config:** large `tests[]` of `test_case_st` entries; delegated execution via `crt_type-neg-common.c::try`.
- **Dependencies:** common negotiation harness + test creds.
- **Integration role:** High-coverage behavior contract for cert-type negotiation and edge divergences (esp. TLS1.2 vs TLS1.3).
- **Risks/study notes:** Complex expectation matrix; comments explain subtle divergent outcomes.

### `tls-etm.c`
- **Purpose:** Verifies Encrypt-then-MAC negotiation status and session flags.
- **Key symbols/config:** `gnutls_session_etm_status`, `GNUTLS_SFLAGS_ETM`; scenarios for CBC/SHA1, CBC/SHA256 (expect EtM) and AEAD GCM (no EtM).
- **Dependencies:** anon+x509 creds, fork/socketpair harness.
- **Integration role:** Regression for EtM policy/flag reporting consistency.
- **Risks/study notes:** Uses legacy TLS1.0/1.2 profile strings; outcome tightly tied to ciphersuite class.

### `tls-ext-not-in-dtls.c`
- **Purpose:** Ensures TLS-only extensions are absent in DTLS ClientHello; tests custom extension registration flags behavior.
- **Key symbols/config:** parses raw DTLS ClientHello via `gnutls_ext_raw_parse(...DTLS_CLIENT_HELLO)`; checks absence of key_share/post_handshake and explicit TLS-only custom ext.
- **Dependencies:** DTLS sessions, ext registration APIs, x509 cert fixture.
- **Integration role:** Guards protocol scoping of extensions (TLS vs DTLS).
- **Risks/study notes:** Raw extension parsing assumes message layout correctness from helper flags.

### `tls-ext-register.c`
- **Purpose:** Tests custom TLS extension registration/send/receive paths on both client and server; includes stress loop for many registrations.
- **Key symbols/config:** global `gnutls_ext_register`, sample ext type `0xF1`, send/recv callbacks, session ext data get/set.
- **Dependencies:** socketpair+fork harness, x509 fixture, GnuTLS ext APIs.
- **Integration role:** Regression coverage for extension framework behavior and limits.
- **Risks/study notes:** Global extension registry state can be sensitive across tests; stress loop expects eventual registration failure.

