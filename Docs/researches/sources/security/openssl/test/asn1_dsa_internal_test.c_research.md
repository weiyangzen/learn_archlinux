# Research: sources/security/openssl/test/asn1_dsa_internal_test.c

Source group: `group-027082-f46b1798b75b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/CAtsa.cnf`
- **Purpose:** OpenSSL test config for TSA/CA test flows (timestamp signing, cert issuance, policy/digest constraints).
- **Important config/symbols:** `config_diagnostics=1`; OID aliases `tsa_policy{1,2,3}`; CA defaults in `[CA_default]`; request DN via `TSDNSECT`/`INDEX`; cert profiles `[tsa_cert]`, `[non_tsa_cert]`, `[v3_ca]`; TSA profiles `[tsa_config1]` (valid TSA EKU) and `[tsa_config2]` (intentionally non-timeStamping cert).
- **Dependencies:** OpenSSL config parser, test cert/key files (`demoCA/*`, `tsa_cert*.pem`, `tsa_key*.pem`, `tsa_serial`), TSA command/tests.
- **Integration role:** Drives positive/negative TSA behavior (policy acceptance, digest allowlist, EKU requirements, ordering/name/ESS chain behavior).
- **Risks:** Relative paths are fragile; SHA-1 still listed in acceptable digests for compatibility testing; env-driven DN/index can hide misconfiguration.
- **Study notes:** Compare `tsa_config1` vs `tsa_config2` to understand expected fail paths around EKU and validation.

## FILE: `sources/security/openssl/test/README-dev.md`
- **Purpose:** Contributor guide for adding OpenSSL tests (recipes + C executables).
- **Important items:** Naming conventions (`test/{name}test.c`, `recipes/{nn}-test_{name}.t`), group number taxonomy, `test/build.info` requirements (`PROGRAMS_NO_INST`, `SOURCE/INCLUDE/DEPEND`), `TEST_*` macro usage.
- **Dependencies:** Perl harness (`OpenSSL::Test`, `OpenSSL::Test::Simple`, `Test::More`), build system metadata.
- **Integration role:** Standardizes test additions so they are discoverable and runnable in CI/local harness.
- **Risks:** Wrong group ID or missing `build.info` wiring silently reduces coverage.
- **Study notes:** Start from `simple_test` template, then expand to `OpenSSL::Test` when command orchestration is needed.

## FILE: `sources/security/openssl/test/README-external.md`
- **Purpose:** How to run third-party suites against local OpenSSL (`enable-external-tests`).
- **Important items:** Targets include PYCA, krb5, OQSprovider, pkcs11-provider, ECH external tests; submodule update workflow.
- **Dependencies:** Git submodules, Python virtualenv, CMake/meson/expect/other system packages.
- **Integration role:** Extends confidence beyond internal tests by validating ecosystem interoperability.
- **Risks:** Platform/package drift; submodule revisions affect reproducibility; “no failures expected” can age quickly.
- **Study notes:** Track exact submodule commit + toolchain versions when triaging regressions.

## FILE: `sources/security/openssl/test/README.md`
- **Purpose:** Primary user/operator doc for running and debugging OpenSSL tests.
- **Important items:** `make test`, `TESTS` selector grammar, verbosity knobs (`V`, `VF`, `VFP`), parallelism (`HARNESS_JOBS`), random seed/order controls, mfail controls, valgrind integration.
- **Dependencies:** Perl Test::Harness behavior + OpenSSL test env vars.
- **Integration role:** Defines canonical execution and repro methods across platforms.
- **Risks:** Misusing test filters can hide failures; random ordering without captured seed harms reproducibility.
- **Study notes:** For flaky tests, first capture `OPENSSL_TEST_RAND_ORDER`/seed and rerun with the same value.

## FILE: `sources/security/openssl/test/README.ssltest.md`
- **Purpose:** Specification for SSL handshake test case format and workflow.
- **Important items:** `ssl_*.cnf.in` model, test expectations (`ExpectedResult`, alerts, protocol, resumption, ticket/session expectations), client/server `extra` callbacks/options, generation pipeline via `generate_ssl_tests.pl`.
- **Dependencies:** SSL test harness (`test_ssl_new`), generated `.cnf` artifacts, provider/config-specific expectations.
- **Integration role:** Encodes high-level protocol behavior into data-driven tests.
- **Risks:** Generated checked-in `.cnf` can diverge from non-default Configure builds; manual runs require correct env (`CTLOG_FILE`, `TEST_CERTS_DIR`).
- **Study notes:** Always regenerate from `.cnf.in` when changing scenario semantics.

## FILE: `sources/security/openssl/test/aborttest.c`
- **Purpose:** Minimal crash-path test executable that calls `OPENSSL_die`.
- **Important symbols:** `OPENSSL_die("Voluntary abort", __FILE__, __LINE__)`.
- **Dependencies:** `<openssl/crypto.h>`.
- **Integration role:** Validates harness/process behavior for forced-abort scenarios.
- **Risks:** If run outside harness safeguards, it intentionally terminates process.
- **Study notes:** Useful for checking expected fatal-error reporting paths.

## FILE: `sources/security/openssl/test/acvp_test.c`
- **Purpose:** Large ACVP/CAVS-style crypto test driver covering keygen/sign/verify/KDF-like flows, ciphers, DRBG, and provider/FIPS behavior gates.
- **Important symbols/config:**
  - Global context/provider: `libctx`, `prov_null`, `test_get_libctx()`.
  - Version-gated behavior: `fips_provider_version_{ge,lt,match}` controls RSA/DSA/EdDSA/cofactor tests and parameter support.
  - Key helpers: `pkey_get_bn_bytes`, `pkey_get_octet_bytes`, `*_create_pkey`.
  - Signature/cipher helpers: `sig_gen`, `aes_ccm_enc_dec`, `aes_gcm_enc_dec`.
  - FIPS verify-message parameter check: `OSSL_SIGNATURE_PARAM_FIPS_VERIFY_MESSAGE`.
  - Self-test callback: `OSSL_SELF_TEST_set_callback` + `self_test_events`.
  - Test registration via `ADD_ALL_TESTS(...)` in `setup_tests`.
- **Dependencies:** EVP/provider APIs, OSSL_PARAM/OSSL_PARAM_BLD, algorithm-specific objects (ECDSA/DSA/etc.), `acvp_test.inc` vectors, testutil framework.
- **Integration role:** End-to-end provider-facing validation of algorithm correctness + policy/version enforcement.
- **Risks:** Heavy version-conditional logic can mask regressions if gates are wrong; many dynamic allocations and parse/convert paths increase maintenance complexity.
- **Study notes:** Read `setup_tests()` first to map enabled cases per provider version, then trace each family (`rsa_*`, `dsa_*`, `ecdsa_*`, `drbg_test`).

## FILE: `sources/security/openssl/test/acvp_test.inc`
- **Purpose:** Static test vectors and per-case metadata used by `acvp_test.c`.
- **Important contents:** Struct definitions for each algorithm family; macros (`PASS/FAIL`, `ITM`, `COFACTOR_NOT_SET`); large KAT vectors for RSA/DSA/ECDSA/EdDSA/AES/DH/DRBG.
- **Dependencies:** Consumed directly by `acvp_test.c`; requires compile-time algo guards (`OPENSSL_NO_*`).
- **Integration role:** Data source separating vector payloads from test logic.
- **Risks:** Vector updates are error-prone due to size/format; mismatch with logic assumptions can create false failures.
- **Study notes:** Treat as canonical fixtures; avoid “refactoring” data layout without updating matching accessor logic.

## FILE: `sources/security/openssl/test/aesgcmtest.c`
- **Purpose:** Focused AES-GCM EVP tests (KAT, bad key length rejection, generated-IV roundtrip).
- **Important symbols:** `do_encrypt`, `do_decrypt`, `kat_test`, `badkeylen_test`, `ivgen_test`; checks `EVP_CIPHER_CTX_get_tag_length`, `EVP_CTRL_AEAD_GET/SET_TAG`, `EVP_CIPHER_CTX_get_original_iv`.
- **Dependencies:** EVP AES-GCM implementation, testutil macros.
- **Integration role:** Fast regression coverage for AEAD API behavior and common misuse.
- **Risks:** Fixed test vectors only cover narrow parameter space.
- **Study notes:** Good reference for minimal correct GCM API call order.

## FILE: `sources/security/openssl/test/aeswrap_test.c`
- **Purpose:** Negative tests for AES key wrap semantics.
- **Important symbols:** `aeswrap_multi_update_fail_test` (second `EVP_CipherUpdate` fails for `AES-256-WRAP-PAD`), `aeswrap_input_size_fail_test` (invalid block size fails for `AES-256-WRAP`).
- **Dependencies:** Provider fetch (`EVP_CIPHER_fetch`), EVP cipher API, testutil.
- **Integration role:** Guards against permissive behavior that would violate wrap mode rules.
- **Risks:** Provider naming/availability differences can affect test portability.
- **Study notes:** Highlights mode-specific API constraints often missed by callers.

## FILE: `sources/security/openssl/test/algorithmid_test.c`
- **Purpose:** Verifies provider-exposed `algorithm-id` matches legacy ASN.1 AlgorithmIdentifier encodings for SPKI and X.509 signature contexts.
- **Important symbols:** `test_spki_aid`, `test_x509_sig_aid`, `ALGORITHMID_NAME`, `evp_pkey_export_to_provider`, `EVP_KEYMGMT_gettable_params`, `EVP_PKEY_CTX_get_params`.
- **Dependencies:** ASN.1/X.509/PEM loaders, provider keymgmt/ctx params, CLI options parsing.
- **Integration role:** Cross-check between legacy encoding and provider parameterization.
- **Risks:** Skips when provider lacks support; pass-with-skip can hide missing coverage.
- **Study notes:** Useful model for dual-path compatibility checks (legacy vs provider APIs).

## FILE: `sources/security/openssl/test/asn1_decode_test.c`
- **Purpose:** Validates decoder handling of malformed/edge ASN.1 integers/time values/templates and object reuse.
- **Important symbols:** type-specific embedded ASN.1 templates (`INT32/UINT32/INT64/UINT64`), underflow tests (`test_gentime`, `test_utctime`), invalid CHOICE tagging (`test_invalid_template`), reuse/leak check (`test_reuse_asn1_object`).
- **Dependencies:** ASN.1 template macros (`ASN1_SEQUENCE`, `ASN1_EMBED`), decoder functions.
- **Integration role:** Hardens decoder against malformed input and template misuse.
- **Risks:** Some expectations are subtle (e.g., rejected underflow encodings) and can regress with parser changes.
- **Study notes:** The invalid-template case is a concise example of CHOICE + implicit-tagging pitfalls.

## FILE: `sources/security/openssl/test/asn1_dsa_internal_test.c`
- **Purpose:** Unit tests for internal DER DSA signature decoder `ossl_decode_der_dsa_sig`.
- **Important symbols:** positive vectors (`t_dsa_sig`, `t_dsa_sig_msb`, etc.) and negative vectors (zero-length int, leading-zero int, negative int, truncation).
- **Dependencies:** Internal header `crypto/asn1_dsa.h`, BN APIs, testutil.
- **Integration role:** Ensures strict DER/INTEGER validation for DSA sig parsing.
- **Risks:** Internal API tests are sensitive to parser strictness policy changes.
- **Study notes:** Good compact map of DER integer rejection conditions.

## FILE: `sources/security/openssl/test/asn1_encode_test.c`
- **Purpose:** Comprehensive encode/decode roundtrip and custom-DER expectation tests for ASN.1 integer-like template types (`LONG`, `INT32/64`, `UINT32/64`, defaults, optional explicit tags).
- **Important symbols:** `TEST_PACKAGE` harness, `do_encode/do_decode/do_enc_dec`, custom DER builder `make_custom_der`, per-type expectation tables (`*_expected`, `*_encdec_data`), invalid-template encode failure test.
- **Dependencies:** ASN.1 template engine, random bytes for print coverage, testutil.
- **Integration role:** Regression net for boundary conditions (padding legality, signedness, overflow, defaults handling).
- **Risks:** Architecture-dependent branches (`sizeof(long)` 32/64-bit) can hide platform-specific failures.
- **Study notes:** Start with `TEST_PACKAGE` abstraction; it explains how all type families share one validation pipeline.

