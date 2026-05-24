# Research: sources/security/openssl/test/endecoder_legacy_test.c

Source group: `group-027089-423eb786e66f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/ectest.c`
- **Purpose:** Broad ECC conformance/regression suite for `EC_GROUP`/`EC_POINT`/`EC_KEY` behavior across prime-field and binary-field curves, named-vs-explicit params, encoding formats, and arithmetic edge cases.
- **Important symbols/config:**
  - Core test helpers: `group_order_tests()`, `prime_field_tests()`, `char2_curve_test()`, `char2_field_tests()`, `nistp_single_test()`.
  - Named-curve integrity checks: `check_named_curve_test()`, `check_named_curve_lookup_test()`, `check_named_curve_from_ecparameters()`, `are_ec_nids_compatible()`.
  - Serialization/parameter paths: `parameter_test()`, `ossl_parameter_test()`, `ec_d2i_publickey_test()`.
  - Explicit-curve behavior and generator mutation: `custom_generator_test()`, `custom_params_test()`, `do_test_custom_explicit_fromdata()`.
  - Build gates: `OPENSSL_NO_EC2M`, `OPENSSL_NO_EC_EXPLICIT_CURVES`, `OPENSSL_NO_DEPRECATED_3_0`, `OPENSSL_NO_EC_NISTP_64_GCC_128`.
- **Dependencies:** OpenSSL low-level EC/BN APIs plus provider-era EVP/OSSL_PARAM APIs (`EVP_PKEY_fromdata`, `EC_GROUP_to_params`, `OSSL_PARAM_BLD`, ASN.1 `i2d/d2i` paths), and test harness macros from `testutil.h`.
- **Integration role:** Acts as a high-value regression net for ECC math correctness, alias handling, explicit parameter import/export, and interoperability between legacy and provider APIs.
- **Risks/fragility:**
  - Heavy compile-time branching means coverage differs significantly per build configuration.
  - Uses random values (`BN_rand`) in some checks; logic is invariant-driven, but failures can be harder to reproduce.
  - Uses deprecated EC_KEY/legacy EC APIs for internal testing; future API removals may require refactors.
- **Study notes:** Focus first on `group_order_tests()` and named-curve checks; they encode many invariants reused throughout. Then trace explicit-param roundtrips (`*_from_ecparameters`, `*_to_params`) to understand provider/legacy bridge behavior.

## `sources/security/openssl/test/encap_out.bin`
- **Purpose:** Binary test vector artifact (opaque payload).
- **Important symbols/config:** None in-file; consumed by other tests/scripts externally.
- **Dependencies:** File I/O by test harness or KEM/encapsulation tests not shown here.
- **Integration role:** Likely golden output for deterministic compare tests.
- **Risks:** Binary fixture drift or line-ending/tool corruption can silently break vector tests.
- **Study notes:** Treat as immutable fixture; inspect caller tests to determine exact semantics (ciphertext vs encapsulated key package).

## `sources/security/openssl/test/encap_secret.bin`
- **Purpose:** Binary secret/reference artifact paired with encapsulation output fixture.
- **Important symbols/config:** None in-file.
- **Dependencies:** Loaded by tests expecting exact byte equality.
- **Integration role:** Golden shared-secret vector for KEM/encapsulation validation.
- **Risks:** Accidental regeneration or encoding damage invalidates reproducibility.
- **Study notes:** Verify provenance in the consuming test before updating; changes should be tightly audited.

## `sources/security/openssl/test/endecode_test.c`
- **Purpose:** Large matrix test for provider-based encode/decode of keys/params across formats (`DER`, `PEM`, `MSBLOB`, `PVK`) and algorithm families (classical + PQC where enabled).
- **Important symbols/config:**
  - Core driver: `test_encode_decode()` with pluggable encode/decode/check/dump callbacks.
  - Encoder/decoder implementations: `encode_EVP_PKEY_prov()`, `decode_EVP_PKEY_prov()`, legacy bridges (`encode_EVP_PKEY_legacy_PEM`, `encode_EVP_PKEY_i2d`, `encode_EVP_PKEY_MSBLOB`, `encode_EVP_PKEY_PVK`).
  - Massive macro-generated suites: `IMPLEMENT_TEST_SUITE*`, `ADD_TEST_SUITE*`.
  - Context/provider knobs: CLI options (`-context`, `-provider`, `-config`, RSA file paths), flags `is_fips`, `is_fips_3_0_0`, `is_fips_lt_3_5`.
  - Explicit EC param builders for named-curve-equivalent and altered-generator cases.
- **Dependencies:** EVP keymgmt/encoder/decoder, provider loading, PEM/X509/legacy serializers, predefined DH params helper, FIPS version helpers, `testutil`.
- **Integration role:** Central interoperability test between legacy and provider serialization, including FIPS-conditional behavior and new algorithm onboarding.
- **Risks/fragility:**
  - Behavior depends on provider availability/version; expected-pass matrix changes with FIPS version.
  - Encrypted-key output is nondeterministic by design; comparisons are conditional.
  - Macro-generated test surface is large; failures can be noisy and harder to localize.
- **Study notes:** Start with `test_encode_decode()` and one path (`test_unprotected_via_DER`) before reading macro expansions. Track which suites are intentionally skipped/failed under FIPS gates.

## `sources/security/openssl/test/endecoder_legacy_test.c`
- **Purpose:** Verifies parity between legacy key-type-specific i2d/d2i/PEM APIs and OSSL_ENCODER/OSSL_DECODER outputs for supported key types.
- **Important symbols/config:**
  - Capability table: `test_stanzas[]` maps each key type to available legacy functions.
  - Key inventory: `keys[]` with template params for DH/DSA/EC and loaded RSA/DH fixtures.
  - Comparison engines: `test_protected_PEM()`, `test_unprotected_PEM()`, `test_DER()`, and per-stanza dispatcher `test_key()`.
  - Uses `OPENSSL_SUPPRESS_DEPRECATED` to exercise deprecated APIs intentionally.
- **Dependencies:** Legacy PEM/ASN.1 key APIs, EVP downgrade helpers (`evp_pkey_copy_downgraded`), OSSL encoder/decoder framework.
- **Integration role:** Regression guard ensuring modern provider encoders remain wire-compatible with legacy key-specific formats where both exist.
- **Risks/fragility:**
  - Coverage is uneven by key type because many legacy functions are absent (`NULL` in stanzas).
  - Requires external RSA and DH key files via CLI arguments.
  - Any legacy-format behavior change can break strict byte-equality assertions.
- **Study notes:** The stanza table is the map of truth; read it first to see exactly which conversions are expected per algorithm.

## `sources/security/openssl/test/engine_stubs_test.c`
- **Purpose:** Confirms removed/deprecated ENGINE APIs are stubbed with expected null/zero semantics when `OPENSSL_ENGINE_STUBS` is enabled.
- **Important symbols/config:**
  - `OPENSSL_ENGINE_STUBS` and `OPENSSL_SUPPRESS_DEPRECATED`.
  - Tests: `test_engine_stubs()` and `test_other_stubs()`.
  - Compile gates: `OPENSSL_NO_DEPRECATED_3_0`, `OPENSSL_NO_DEPRECATED_1_1_0`, `OPENSSL_NO_STATIC_ENGINE`, platform BSD guards.
- **Dependencies:** `<openssl/engine.h>` plus a few related legacy entry points (`RAND_set_rand_engine`, `SSL_CTX_set_client_cert_engine`, TS config helpers).
- **Integration role:** Ensures ABI/API compatibility surface for legacy callers without functional ENGINE implementation.
- **Risks:** Extremely sensitive to signature/return-contract changes in stubs; intentionally broad assertion list can fail with minor semantic shifts.
- **Study notes:** This is contract testing, not crypto testing; every asserted return value documents expected deprecation behavior.

## `sources/security/openssl/test/errtest.c`
- **Purpose:** Validates OpenSSL error-stack mechanics: formatting, marks, save/restore, data attachment, reason/string helpers, and OS error preservation.
- **Important symbols/config:**
  - Tests: `preserves_system_error()`, `vdata_appends()`, `raised_error()`, `test_marks()`, `test_save_restore()`, `test_clear_error()`, `test_error_reason()`, `test_error_string()`.
  - Conditional format test `test_print_error_format()` under `!OPENSSL_NO_DEPRECATED_3_0`.
  - Cross-platform errno handling (`errno` vs `GetLastError()`).
- **Dependencies:** `ERR_*` API set, `OSSL_ERR_STATE_*`, BIO memory output, testutil error helpers (`TEST_err_r`, `TEST_err_s`).
- **Integration role:** Protects core diagnostics behavior relied on across libcrypto/libssl and tests.
- **Risks:** Format assertions can be brittle across configuration knobs (`OPENSSL_NO_ERR`, filename stripping).
- **Study notes:** `test_marks()` and `test_save_restore()` encode subtle historical behavior (e.g., marking empty stacks) that is easy to break unintentionally.

## `sources/security/openssl/test/evp_byname_test.c`
- **Purpose:** Minimal smoke test that legacy name lookups resolve modern alias names for digest/cipher.
- **Important symbols/config:**
  - `test_evp_get_digestbyname()` checks `"SHA2-256"`.
  - `test_evp_get_cipherbyname()` checks `"AES-256-WRAP"`.
- **Dependencies:** `EVP_get_digestbyname`, `EVP_get_cipherbyname`, testutil.
- **Integration role:** Quick guard against regressions in algorithm name registry/alias mapping.
- **Risks:** Very narrow coverage; passing test does not validate provider availability or runtime fetch behavior broadly.
- **Study notes:** Useful as a canary for naming regressions; pair with broader fetch/provider tests for full diagnosis.

