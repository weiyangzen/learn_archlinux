# Research: sources/security/gnutls/tests/x509sign-verify-common.h

Source group: `group-026709-de025b6b7476`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/x509-verify-duplicate.c`
- **Purpose:** Regression test for duplicate cert handling in chain verification.
- **Important symbols/config:** `GNUTLS_VERIFY_DO_NOT_ALLOW_SAME`, `GNUTLS_VERIFY_DISABLE_TIME_CHECKS`, `gnutls_x509_crt_list_import2()`, `gnutls_x509_trust_list_verify_crt()`, `CHECK` macro.
- **Dependencies:** GnuTLS X.509 trust-list APIs; `utils.h` test helpers (`global_init`, `fail`).
- **Integration role:** Ensures trust-list verification accepts a chain where duplicate cert appears in input under expected semantics (status `out == 0` in this test).
- **Risks:** Behavior is flag-sensitive; duplicate-policy regressions may silently alter security posture. Hardcoded PEM chain can age but time checks are disabled.
- **Study notes:** Last cert in PEM bundle is added as CA trust anchor (`certs + certs_size - 1`).

### `sources/security/gnutls/tests/x509-verify-with-crl.c`
- **Purpose:** Validates revocation checking via CRL during certificate path verification.
- **Important symbols/config:** `gnutls_global_set_time_function(mytime)`, `gnutls_x509_trust_list_add_trust_mem()` for CA then CRL, `gnutls_x509_trust_list_verify_crt2()`, expected revoked status `GNUTLS_CERT_INVALID | GNUTLS_CERT_REVOKED`.
- **Dependencies:** GnuTLS trust list + CRL processing; runtime `time()` override (disabled on `_WIN32`).
- **Integration role:** Guards revocation logic correctness: `server1` valid, `server2` revoked, `server3` valid.
- **Risks:** Test depends on symbol interposition/time override assumptions; Windows skipped (`exit(77)`).
- **Study notes:** Uses fixed historical timestamp to avoid test “time bomb”.

### `sources/security/gnutls/tests/x509_altname.c`
- **Purpose:** Tests issuer alternative name extraction/parsing from certificate extensions.
- **Important symbols/config:** `gnutls_x509_crt_get_issuer_alt_name()`, expected SAN types `GNUTLS_SAN_URI` and `GNUTLS_SAN_RFC822NAME`, `MAX_DATA_SIZE`.
- **Dependencies:** GnuTLS X.509 cert parsing and SAN decoding.
- **Integration role:** Verifies iteration behavior (`GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE`) and exact extracted values.
- **Risks:** Strict string checks can fail if normalization/parsing behavior changes.
- **Study notes:** Confirms exactly 2 issuer alt names; resets `data_len` each loop iteration.

### `sources/security/gnutls/tests/x509cert-ct.c`
- **Purpose:** Verifies Certificate Transparency SCT extension parsing and re-serialization.
- **Important symbols/config:** `gnutls_x509_ext_ct_scts_init()`, `gnutls_x509_ext_ct_import_scts()`, `gnutls_x509_ct_sct_get*()`, `GNUTLS_X509EXT_OID_CT_SCT_V1`, hardcoded `ct_extension_der`.
- **Dependencies:** GnuTLS CT extension APIs (`x509-ext.h`), memory management via `gnutls_free`.
- **Integration role:** Ensures SCT list fields (version/log ID/sig alg/signature) match known expected values and export is byte-identical.
- **Risks:** Very brittle to encoding changes; exact DER byte comparisons catch low-level regressions but may require fixture updates.
- **Study notes:** Expects 4 SCT entries and ECDSA-SHA256 signatures.

### `sources/security/gnutls/tests/x509cert-dntypes.c`
- **Purpose:** Confirms issuer/subject matching works even when ASN.1 string types differ.
- **Important symbols/config:** `gnutls_x509_crt_check_issuer()`, server/CA PEM fixtures intentionally use differing DN ASN.1 types.
- **Dependencies:** GnuTLS DN comparison logic, X.509 import.
- **Integration role:** Protects permissive-but-correct DN matching path against over-strict type checks.
- **Risks:** If DN comparison becomes canonicalization-sensitive, interop may break.
- **Study notes:** Test is narrowly scoped: import both certs and assert `check_issuer` returns true.

### `sources/security/gnutls/tests/x509cert-invalid.c`
- **Purpose:** Verifies import rejects certificates with inconsistent signature algorithm fields.
- **Important symbols/config:** Two malformed certs: mismatch between `tbsCertificate.signature` and outer `signatureAlgorithm`; expects `gnutls_x509_crt_import()` failure.
- **Dependencies:** GnuTLS X.509 parser/validator consistency checks; fixed time function set but not central.
- **Integration role:** Negative test for parser hardening against malformed cert metadata.
- **Risks:** If parser gets too permissive, malformed certs may be accepted.
- **Study notes:** Both malformed variants are tested independently.

### `sources/security/gnutls/tests/x509cert-tl.c`
- **Purpose:** Broad trust-list API regression test (named certs, path verification, add/remove trust material, algorithm introspection).
- **Important symbols/config:** `check_stored_algos()`, `gnutls_x509_trust_list_add_named_crt()`, `gnutls_x509_trust_list_verify_named_crt()`, `gnutls_x509_trust_list_verify_crt2()` with DNS `vdata`, `gnutls_x509_trust_list_add_trust_dir()`, add/remove via PEM and DER.
- **Dependencies:** GnuTLS trust-list stack, env var `X509CERTDIR` (fallback `./x509cert-dir`), time override.
- **Integration role:** High-coverage integration test for trust list behavior and cert metadata accessors.
- **Risks:** External directory fixture dependency (`X509CERTDIR`) and permissive flag usage (`GNUTLS_VERIFY_ALLOW_BROKEN`) can hide strict-validation regressions.
- **Study notes:** Includes both positive and negative status assertions after trust material removal.

### `sources/security/gnutls/tests/x509cert.c`
- **Purpose:** Tests certificate-credential object getters and issuer lookup behavior.
- **Important symbols/config:** `gnutls_certificate_get_issuer()`, `gnutls_certificate_get_x509_key()`, `gnutls_certificate_get_x509_crt()`, `gnutls_certificate_get_trust_list()`, `gnutls_x509_trust_list_iter_get_ca()`, `GNUTLS_TL_GET_COPY`.
- **Dependencies:** `cert-common.h` fixtures, trust-list iteration APIs.
- **Integration role:** Validates internal credential storage/export roundtrips and trust-list iterator lifecycle.
- **Risks:** Byte-for-byte PEM comparisons are strict; any serialization formatting change can break test.
- **Study notes:** Also verifies `gnutls_certificate_set_x509_trust()` path after importing CA list.

### `sources/security/gnutls/tests/x509dn.c`
- **Purpose:** End-to-end client/server handshake test focusing on requested CA DN parsing in cert callback.
- **Important symbols/config:** `gnutls_certificate_set_retrieve_function2(cert_callback)`, `gnutls_x509_dn_import()`, `gnutls_x509_dn_get_rdn_ava()`, expected first RDN value `CA-3`.
- **Dependencies:** Unix `socketpair`/`fork`; helper examples `ex-session-info.c`, `ex-x509-info.c`; skipped on Windows.
- **Integration role:** Validates DN request encoding/decoding path used in client cert selection.
- **Risks:** Process/socket timing and platform behavior; callback assumptions (`nreqs == 1`) are fixture-specific.
- **Study notes:** Runs under multiple priority strings (`TLS1.2`, `TLS1.3`, `NORMAL`).

### `sources/security/gnutls/tests/x509self.c`
- **Purpose:** Mutual-auth handshake and rehandshake behavior test with self-provided credentials.
- **Important symbols/config:** `gnutls_credentials_get()` sanity check, server-triggered `gnutls_rehandshake()`, delayed `gnutls_certificate_server_set_request()`.
- **Dependencies:** Unix `socketpair`/`fork`; `cert-common.h` cert/key fixtures; skipped on Windows.
- **Integration role:** Exercises credential retrieval correctness and rehandshake path under X.509 auth.
- **Risks:** Rehandshake semantics differ across protocol versions/stacks; timing-sensitive interaction loops.
- **Study notes:** Server requests client cert only after first application data to force rehandshake scenario.

### `sources/security/gnutls/tests/x509sign-verify-common.h`
- **Purpose:** Shared signature-generation/verification test harness for multiple PK/digest families.
- **Important symbols/config:** Known hash vectors (`sha1_data`, `sha256_data`, GOST/Streebog), `test_sig()`, `gnutls_privkey_sign_hash()`, `gnutls_pubkey_verify_hash2()`, RSA TLS1 signing flags.
- **Dependencies:** Abstract key API (`gnutls_privkey_t`, `gnutls_pubkey_t`), algorithm mapping via `gnutls_pk_to_sign()`.
- **Integration role:** Core reusable logic used by RSA/ECDSA/GOST sign/verify tests.
- **Risks:** 100-iteration keygen loop may be slow/flaky in constrained CI; algorithm availability/build flags affect behavior.
- **Study notes:** Explicit negative checks require `GNUTLS_E_PK_SIG_VERIFY_FAILED` on modified hash.

### `sources/security/gnutls/tests/x509sign-verify-ecdsa.c`
- **Purpose:** ECDSA-focused wrapper over shared sign/verify harness.
- **Important symbols/config:** Calls `test_sig(GNUTLS_PK_EC, ...)` over SHA1/SHA256 and secp256r1/secp384r1/secp521r1 bit sizes.
- **Dependencies:** `x509sign-verify-common.h`, ECC support in GnuTLS build.
- **Integration role:** Confirms ECDSA keygen/sign/verify works across major NIST curves.
- **Risks:** SHA1 path relies on relaxed verify flags in common harness; FIPS policies may constrain behavior.
- **Study notes:** No file-local assertions beyond shared harness outcomes.

### `sources/security/gnutls/tests/x509sign-verify-error.c`
- **Purpose:** Confirms signing APIs fail when library is forced into internal error state.
- **Important symbols/config:** Internal hooks `_gnutls_lib_simulate_error()` and `_gnutls_lib_force_operational()`, expected `GNUTLS_E_LIB_IN_ERROR_STATE`.
- **Dependencies:** GnuTLS internal test hooks, abstract private key signing API.
- **Integration role:** Defensive regression test for global error-state propagation to crypto operations.
- **Risks:** Depends on non-public/internal symbols; sensitive to internal refactoring.
- **Study notes:** Iterates over key fixtures (RSA, optionally DSA via `ENABLE_DSA`).

### `sources/security/gnutls/tests/x509sign-verify-gost.c`
- **Purpose:** GOST-specific sign/verify coverage using shared harness.
- **Important symbols/config:** Build gate `#ifndef ENABLE_GOST` -> `exit(77)`; tests `GNUTLS_PK_GOST_01`, `GNUTLS_PK_GOST_12_256`, `GNUTLS_PK_GOST_12_512` with GOST/Streebog digests and GOST curves.
- **Dependencies:** GOST-enabled build and curve support.
- **Integration role:** Ensures optional GOST crypto backend remains functional when enabled.
- **Risks:** Algorithm availability varies by build/provider; easily skipped in many environments.
- **Study notes:** Reuses harness flags for “broken/legacy” allowances where needed.

### `sources/security/gnutls/tests/x509sign-verify-rsa.c`
- **Purpose:** RSA and RSA-PSS sign/verify regression coverage.
- **Important symbols/config:** FIPS-aware key-size selection (`2048` minimum in FIPS, else `512/1024`), tests SHA1/SHA256 plus `GNUTLS_PK_RSA_PSS`.
- **Dependencies:** Shared harness, FIPS mode query `gnutls_fips140_mode_enabled()`.
- **Integration role:** Verifies RSA signing/verification under both legacy and policy-constrained contexts.
- **Risks:** Non-FIPS tiny RSA sizes are test-only and not production-safe; behavior differs by policy mode.
- **Study notes:** Good example of mode-conditioned test parameters.

### `sources/security/gnutls/tests/x509sign-verify.c`
- **Purpose:** Tests `sign_data` / `verify_data` APIs using fixed key/cert fixtures from `common-key-tests.h`.
- **Important symbols/config:** `gnutls_x509_privkey_sign_data()`, `gnutls_x509_crt_verify_data2()`, `gnutls_pk_to_sign()`, skips DSA and Ed25519 entries.
- **Dependencies:** `common-key-tests.h` matrix of cert/key/digest/sign flags.
- **Integration role:** Cross-algorithm integration test for high-level X.509 sign/verify interfaces.
- **Risks:** Fixed signature buffer (`512`) may be tight for some algorithms if fixture set expands.
- **Study notes:** Includes both explicit sigalgo and derived sigalgo verification paths, with negative altered-data checks.

### `sources/security/gnutls/tests/xts-key-check.c`
- **Purpose:** Verifies XTS key validation rule (`key1 != key2`) in FIPS mode.
- **Important symbols/config:** `gnutls_cipher_init()` with `GNUTLS_CIPHER_AES_128_XTS` and `_AES_256_XTS`, deliberate equal-halves key then one-byte mutation.
- **Dependencies:** Cipher API (`gnutls/crypto.h`), FIPS mode gate (`exit(77)` if disabled).
- **Integration role:** Enforces compliance/security check on XTS key material acceptance.
- **Risks:** Only runs in FIPS mode; may be untested in common non-FIPS CI paths.
- **Study notes:** Asserts failure for identical halves and success after minimal differentiation.

