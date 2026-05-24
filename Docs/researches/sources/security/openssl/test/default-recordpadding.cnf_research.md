# Research: sources/security/openssl/test/default-recordpadding.cnf

Source group: `group-027086-46d566d44604`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/crltest.c`
- **Purpose:** High-coverage CRL/X.509 regression tests for parsing, extension semantics, revocation decisions, and error reporting.
- **Important symbols/config:** Embedded PEM fixtures (`kRoot`, `kLeaf`, many malformed/edge-case CRLs), fixed verification times (`kVerify`, `PARAM_TIME`, `PARAM_TIME2`), helper flows `verify()` and `make_CRL_stack()`.
- **Dependencies:** OpenSSL X509/CRL/EVP/ASN1 APIs, test harness macros (`TEST_*`, `ADD_TEST`, `ADD_ALL_TESTS`, `ADD_MFAIL_TEST`), memory-failure test hooks (`MFAIL_*`).
- **Integration role:** Exercises certificate validation engine behavior under RFC 5280 edge cases and reported GitHub issues; validates both success and precise `X509_V_ERR_*` / ASN.1 errors.
- **Risks/notes:** Heavy static fixture maintenance burden; subtle ownership/refcount handling in `verify()` and `make_CRL_stack()` is correctness-critical; many tests assert exact error strings/codes (fragile across parser changes).

## FILE: `sources/security/openssl/test/ct_test.c`
- **Purpose:** Certificate Transparency tests for SCT extraction/printing/serialization/validation in cert extensions and TLS SCT lists.
- **Important symbols/config:** `CT_TEST_FIXTURE`, `execute_cert_test()`, expected text snapshots (`*.sct`), fixed policy time (`epoch_time_in_ms`), optional validity checking.
- **Dependencies:** `openssl/ct.h`, `x509v3`, CT log store APIs (`CTLOG_STORE_*`), SCT APIs (`o2i_SCT_LIST`, `i2o_SCT_LIST`, `SCT_LIST_validate`), env vars `CT_DIR` / `CERTS_DIR`.
- **Integration role:** Verifies CT parsing/validation plumbing and output formatting consistency used by OpenSSL CT codepaths.
- **Risks/notes:** Depends on external test files and default CT log list; tests compare exact text output, so formatter changes can break expectations.

## FILE: `sources/security/openssl/test/ctype_internal_test.c`
- **Purpose:** Conformance checks for internal ctype wrappers (`ossl_is*`, `ossl_to*`) against system `ctype` behavior.
- **Important symbols/config:** `test_ctype_chars` over 0..255, `case_change[]`, explicit `EOF` tests, platform fallback `isblank` for legacy VMS/OSF.
- **Dependencies:** `crypto/ctype.h`, standard `ctype.h`, test macros.
- **Integration role:** Guards portability and correctness of OpenSSL-internal character classification utilities.
- **Risks/notes:** Behavior intentionally mirrors host ctype for ASCII; locale/implementation differences are contained by ASCII gating.

## FILE: `sources/security/openssl/test/curve448_internal_test.c`
- **Purpose:** Internal RFC vector validation for X448 key exchange and Ed448 signatures (including prehash/context variants).
- **Important symbols/config:** Large static vectors (`in_*`, `out_*`, `sig*`), `test_x448()`, `test_ed448()`, CLI options `-f` (slow million-iteration X448) and `-v` (progress dots).
- **Dependencies:** Internal ECX/curve448 interfaces (`crypto/ecx.h`, `curve448_local.h`), EVP SHAKE256 for prehash path.
- **Integration role:** Deep algorithm regression guard for low-level Curve448/Ed448 implementations.
- **Risks/notes:** Uses internal symbols, so internal refactors can break test linkage; slow mode materially increases runtime.

## FILE: `sources/security/openssl/test/d2i_test.c`
- **Purpose:** Generic ASN.1 decode/encode regression harness for malformed DER cases.
- **Important symbols/config:** CLI args (`item_name`, `expected_error`, `test_file`), `expected_error_t`, `test_bad_asn1()` decode→reencode→byte-compare pipeline.
- **Dependencies:** ASN.1 item registry (`ASN1_ITEM_lookup`, `ASN1_ITEM_get`), BIO, error stack.
- **Integration role:** Reusable negative/roundtrip test driver for parser bugs across ASN.1 item types.
- **Risks/notes:** Buffer fixed at 2048 bytes (test-data size assumption); exact expected failure phase (`BIO/decode/encode/compare`) must match crafted input.

## FILE: `sources/security/openssl/test/dane-cross.in`
- **Purpose:** Data-driven DANE test vector file for cross-signed chain scenarios.
- **Important symbols/config:** Block format: header `<TLSA-count> <cert-count> <nonamechecks> <want-verify> <want-depth>`, TLSA records, followed by PEM chain entries.
- **Dependencies:** Consumed by `danetest.c` parser/runner.
- **Integration role:** Encodes cross-root/cross-cert trust-path expectations without code changes.
- **Risks/notes:** Format is strict; malformed whitespace/counts can invalidate entire run.

## FILE: `sources/security/openssl/test/danetest.c`
- **Purpose:** Test executable for DANE TLSA validation across many chain/TLSA combinations.
- **Important symbols/config:** `run_tlsatest()`, `test_tlsafile()`, TLSA parsers (`checked_uint8`, `hexdecode`, `tlsa_import_rr`), `verify_chain()` with `store_ctx_dane_init`.
- **Dependencies:** SSL/DANE APIs (`SSL_dane_*`, `SSL_CTX_dane_*`), X509 store context, input files (`CAfile`, `tlsafile`, `basedomain`).
- **Integration role:** Main DANE policy verification harness that evaluates expected OpenSSL verify codes and match depth.
- **Risks/notes:** Uses internal DANE hook (`internal/dane.h`) at file end; parser uses static buffers/state and assumes well-formed test data.

## FILE: `sources/security/openssl/test/danetest.in`
- **Purpose:** Primary large DANE test corpus (positive/negative/mixed precedence cases).
- **Important symbols/config:** Dozens of numbered scenarios including DANE-EE vs DANE-TA precedence, name-check behavior, missing intermediates, wrong digests, PKIX interplay.
- **Dependencies:** Parsed by `danetest.c`; relies on numeric OpenSSL verify result codes (e.g., `0`, `62`, `65`, etc.) and TLSA encodings.
- **Integration role:** Defines behavioral contract for DANE verification semantics and edge-case precedence.
- **Risks/notes:** Very high maintenance complexity; brittle to verification-code changes and cert fixture drift.

## FILE: `sources/security/openssl/test/danetest.pem`
- **Purpose:** Root CA PEM trust anchor fixture used by DANE tests.
- **Important symbols/config:** Single self-signed Root CA cert.
- **Dependencies:** Loaded by `SSL_CTX_load_verify_file()` in `danetest.c`.
- **Integration role:** Baseline PKIX trust material for mixed PKIX+DANE scenarios.
- **Risks/notes:** Expiry/format changes would cascade into many `danetest.in` outcomes.

## FILE: `sources/security/openssl/test/data.bin`
- **Purpose:** Small generic binary/text fixture placeholder.
- **Important symbols/config:** Contains short marker text about test executable additions.
- **Dependencies:** Indirect; used by tests needing deterministic input file bytes.
- **Integration role:** Minimal fixture for file I/O style tests.
- **Risks/notes:** Low risk; changes can still break byte-equality expectations.

## FILE: `sources/security/openssl/test/data2.bin`
- **Purpose:** Alternate fixture with clearly different contents from `data.bin`.
- **Important symbols/config:** Large lorem ipsum payload.
- **Dependencies:** Used where tests need non-identical file comparisons.
- **Integration role:** Supports negative/contrast file-data test cases.
- **Risks/notes:** Any content edits can invalidate hardcoded expected hashes/lengths elsewhere.

## FILE: `sources/security/openssl/test/decap_out.bin`
- **Purpose:** Binary expected-output artifact (likely KEM/decapsulation regression output).
- **Important symbols/config:** Opaque non-text bytes.
- **Dependencies:** Consumed by tests comparing raw binary outputs.
- **Integration role:** Golden output for deterministic crypto test verification.
- **Risks/notes:** Difficult to review manually; accidental text-mode edits/corruption are easy.

## FILE: `sources/security/openssl/test/decoder_propq_test.c`
- **Purpose:** Verifies decoder fetch behavior with property queries under FIPS default properties.
- **Important symbols/config:** `test_decode_nonfipsalg()`, global libctx/provider setup, config/provider CLI options, password callback fixed to `"pass"`.
- **Dependencies:** `PEM_read_bio_PrivateKey_ex`, provider/libctx helpers (`test_get_libctx`), default properties APIs.
- **Integration role:** Ensures decoder path obeys/overrides property query semantics as intended.
- **Risks/notes:** Test assumes non-FIPS algorithm in input and specific provider availability; property semantics are subtle and regression-prone.

## FILE: `sources/security/openssl/test/default-and-fips.cnf`
- **Purpose:** OpenSSL config enabling both default and FIPS providers.
- **Important symbols/config:** `openssl_conf`, `config_diagnostics=1`, `.include fipsmodule.cnf`, provider activation sections.
- **Dependencies:** Used by provider/configuration tests.
- **Integration role:** Baseline “default+fips loaded” runtime profile.
- **Risks/notes:** Requires valid `fipsmodule.cnf`; diagnostics hard-fail config errors.

## FILE: `sources/security/openssl/test/default-and-jitter.cnf`
- **Purpose:** Config enabling default provider and JITTER RNG seeding.
- **Important symbols/config:** `[random] seed=JITTER`.
- **Dependencies:** RAND/config parsing tests.
- **Integration role:** Validates config-driven RNG source selection behavior.
- **Risks/notes:** Platform/provider support differences for jitter source may affect portability.

## FILE: `sources/security/openssl/test/default-and-legacy.cnf`
- **Purpose:** Config loading default + legacy providers.
- **Important symbols/config:** `legacy_sect activate = 1`.
- **Dependencies:** Provider-availability tests requiring legacy algorithms.
- **Integration role:** Enables mixed modern/legacy algorithm test matrix.
- **Risks/notes:** Legacy provider deprecations can change expected algorithm fetch outcomes.

## FILE: `sources/security/openssl/test/default-for-evptest.cnf`
- **Purpose:** Config for EVP tests with custom default property string.
- **Important symbols/config:** `alg_section = evp_properties`, `default_properties="test.fizzbuzz=buzzfizz"`, default provider active, legacy inactive.
- **Dependencies:** EVP property-query tests.
- **Integration role:** Verifies property propagation into algorithm fetch logic.
- **Risks/notes:** Test-only property keys may conflict with future property naming assumptions.

## FILE: `sources/security/openssl/test/default-recordpadding.cnf`
- **Purpose:** Config that sets TLS record padding defaults.
- **Important symbols/config:** `ssl_conf` + `system_default_section`, `RecordPadding = 128,256`, default provider active.
- **Dependencies:** SSL config parsing/application tests.
- **Integration role:** Ensures global SSL defaults can configure record/block padding (with note that QUIC ignores it).
- **Risks/notes:** Semantic changes in SSL config interpretation could silently alter behavior.

## FILE: `sources/security/openssl/test/default.cnf`
- **Purpose:** Baseline default OpenSSL test config.
- **Important symbols/config:** default provider active, legacy provider explicitly inactive, diagnostics enabled.
- **Dependencies:** General test harness config loading.
- **Integration role:** Common predictable provider baseline for many tests.
- **Risks/notes:** Changing legacy activation affects broad algorithm availability in tests.

## FILE: `sources/security/openssl/test/defltfips_test.c`
- **Purpose:** Validates early/default FIPS-mode state detection and provider consistency.
- **Important symbols/config:** CLI modes: none / `fips` / `badfips`; `test_is_fips_enabled()` checks `EVP_default_properties_is_fips_enabled`, provider availability, SHA2-256 fetch source.
- **Dependencies:** EVP default properties, provider APIs, test argument helpers.
- **Integration role:** Guards startup/config behavior around FIPS property state, including misconfigured-FIPS path.
- **Risks/notes:** Sensitive to auto-loading order and provider naming assumptions; intentionally must run first before other libcrypto side effects.

