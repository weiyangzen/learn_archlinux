# Research: sources/security/openssl/test/evp_pkey_ctx_new_from_name.c

Source group: `group-027090-584f5df849a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/evp_extra_test2.c`
- **Purpose:** Broad EVP regression suite focused on `OSSL_LIB_CTX`/provider behavior, `EVP_PKEY_{to,from}data`, key import/export, PEM/DER decode paths, KEM/sign APIs, and digest context copy/serialize edge cases.
- **Important symbols/config:**
  - Global test context: `mainctx`, `nullprov`; builtin test provider hook `tls_provider_init`.
  - Large static DER fixtures (`kExampleRSAKeyDER`, PKCS8, EC/ECX/DH/DSA blobs) plus `keydata[]` dispatch table.
  - Helpers: `do_pkey_tofrom_data_select`, `pkey_has_private`, `do_fromdata_key_is_equal`, DSA param validation helpers.
  - Compile gates: `OPENSSL_NO_*` blocks (`DH`, `EC`, `ECX`, `DSA`, `DES`, `SM2`, deprecated 3.0 APIs).
- **Dependencies:** EVP/PKEY/provider/core param APIs, PEM/BIO/UI, internal test harness (`testutil.h`), internal EVP headers (`crypto/evp.h`, `evp_local.h`), and DSA/DH/RSA legacy APIs for compatibility checks.
- **Integration role:** Registers many `ADD_TEST` / `ADD_ALL_TESTS` cases in `setup_tests()`, and cleans libctx/provider in `cleanup_tests()`. Acts as a high-surface compatibility net across provider and legacy boundaries.
- **Risks:** Heavy reliance on fixed vectors and deprecated/internal APIs can be brittle across provider changes; some tests assert specific error reasons/behavior ordering; conditional compilation can hide coverage gaps in feature-reduced builds.
- **Study notes:** Key themes are provider isolation/fallback (`null` vs main libctx), strict param typing/selection semantics, and ensuring round-trip integrity between legacy and provider-native key paths.

## `sources/security/openssl/test/evp_fetch_prov_test.c`
- **Purpose:** Validates algorithm fetch semantics (`EVP_MD_fetch`, `EVP_CIPHER_fetch`) under configurable provider loading, properties, and implicit-vs-explicit fetch paths.
- **Important symbols/config:**
  - CLI options: `-config`, `-type`, `-property`, `-fetchfail`, `-defaultctx`.
  - Global controls: `alg`, `use_default_ctx`, `fetch_property`, `expected_fetch_result`.
  - Provider lifecycle helpers: `load_providers`, `unload_providers`.
  - Negative case: `test_cipher_no_getparams()` via `fake_cipherprov`.
- **Dependencies:** EVP digest/cipher APIs, provider APIs, X509 OID helpers for fetch-by-`X509_ALGOR`, test option framework, fake provider test module.
- **Integration role:** Parameterized fetch harness for provider-resolution behavior and reference counting (`*_up_ref`) correctness.
- **Risks:** Config/provider assumptions are externalized (command-line/config-file dependent); argument count limits (max 2 providers) are enforced; fake-provider behavior must track core fetch contract.
- **Study notes:** Good reference for how property queries and context selection alter fetch success/failure deterministically.

## `sources/security/openssl/test/evp_kdf_test.c`
- **Purpose:** Comprehensive EVP_KDF functional/negative/regression suite across many KDFs (TLS1-PRF, HKDF, PBKDF1/2, scrypt, SSKDF, X963, KBKDF, SSHKDF, X942 ASN.1, KRB5KDF, HMAC-DRBG-KDF).
- **Important symbols/config:**
  - Common constructors: `construct_*_params()` helpers for OSSL_PARAM arrays.
  - `get_kdfbyname[_libctx]` central fetch wrapper.
  - Extensive known-answer tests plus failure-mode tests (bad digest/mac/mode, size bounds, unset params, wrong param types).
  - Version-conditional checks (notably FIPS provider behavior gates).
- **Dependencies:** EVP/KDF/core names APIs, provider loading (default/legacy), `EVP_SKEY` import/export paths, internal helpers (`internal/numbers.h`, `sizes.h`).
- **Integration role:** Primary conformance and regression coverage for provider KDF implementations, including parameter schema (`settable/gettable`) behavior.
- **Risks:** Very broad surface with provider/version-specific branching can produce fragile expectations across releases; legacy-provider reliance for PBKDF1 can skip in constrained environments.
- **Study notes:** Strong example of testing both derive outputs and API contract semantics (reset/dup/get_params, fixed-digest invariants).

## `sources/security/openssl/test/evp_libctx_test.c`
- **Purpose:** Exercises EVP behavior under non-default library contexts where default context is intentionally constrained (`null` provider loaded).
- **Important symbols/config:**
  - CLI options: `-config`, `-provider`.
  - Globals: `libctx`, `nullprov`, `libprov`, `cipher_names`, `is_fips`, `is_fips_lt_3_5`.
  - Tests cover cipher ctx safety, DSA/DH param-keygen validation permutations, cipher reinit/reuse semantics, RSA KEM encaps/decaps APIs, and 3DES randkey behavior.
- **Dependencies:** EVP/provider/core APIs, deprecated DSA/DH low-level interfaces, X509/BIO parsing, internal DH constants (`crypto/bn_dh.h`), stack utilities.
- **Integration role:** Context-isolation regression layer, especially around provider fetch scope and API behavior differences in FIPS vs default provider.
- **Risks:** Uses internal constants and deprecated APIs; behavior gates on FIPS version comparisons; broad cipher iteration can be sensitive to provider algorithm set changes.
- **Study notes:** Especially useful for understanding reinit semantics (`EVP_EncryptInit_ex` with NULL args) and KEM argument-validation matrixes.

## `sources/security/openssl/test/evp_pkey_ctx_new_from_name.c`
- **Purpose:** Minimal repro-style executable that calls `EVP_PKEY_CTX_new_from_name(NULL, "NO_SUCH_ALGORITHM", NULL)` and frees result.
- **Important symbols/config:** No test harness; plain `main`, no assertions.
- **Dependencies:** EVP/ERR headers; links against libcrypto.
- **Integration role:** Likely smoke/regression target for algorithm lookup failure-path stability (no crash on unknown name).
- **Risks:** As written, it does not check return values or errors, so it only detects catastrophic failures.
- **Study notes:** Handy as a tiny harness seed for adding explicit error-stack assertions.

## `sources/security/openssl/test/evp_pkey_dhkem_test.c`
- **Purpose:** Dedicated DHKEM test suite (EC + ECX) covering KAT encaps/decaps, derive-key vectors, auth/no-auth modes, parameter validation, and malformed key/buffer/error paths.
- **Important symbols/config:**
  - Shared globals: `libctx`, `nullprov`, `libprov`, `opparam`, pre-generated recipient keys/contexts (`rkey[]`, `rctx[]`).
  - Vector include: `dhkem_test.inc` (core test data source).
  - Coverage helpers: `test_settables`, `test_init_multiple`, `test_set_params`, `test_input_size_small`, curve mismatch and invalid-point tests.
- **Dependencies:** EVP PKEY KEM APIs, core param names, provider error reasons (`<openssl/proverr.h>`), libctx/provider test setup.
- **Integration role:** Focused regression gate for provider-side DHKEM correctness and strict API contract behavior across EC P-256 and X25519 families.
- **Risks:** Tight coupling to expected provider error behavior and specific curve support policy (NIST curves for EC DHKEM); tests depend on vector/include consistency.
- **Study notes:** Strong reference for authenticated KEM init flows (`EVP_PKEY_auth_{en,de}capsulate_init`) and failure diagnostics (`PROV_R_INVALID_KEY`).

## `sources/security/openssl/test/evp_pkey_dparams_test.c`
- **Purpose:** Tests key-parameter DER I/O (`d2i/i2d_KeyParams_bio`) and `EVP_PKEY_set1_encoded_public_key()` validation for DH/DSA/EC parameter sets and public key blobs.
- **Important symbols/config:**
  - `pkey_params[]` table drives algorithm-specific parameter binary and candidate public keys with expected pass/fail (`bad` flag).
  - Guarded by `OPENSSL_NO_KEYPARAMS` aggregate logic.
  - Core tests: `params_bio_test`, `set_enc_pubkey_test`.
- **Dependencies:** EVP/BIO/BN/EC and test utilities; static embedded parameter/key fixtures.
- **Integration role:** Validates parameter serialization fidelity and encoded-public-key acceptance/rejection behavior per key type.
- **Risks:** Fixture-driven tests can become stale if parser/validation strictness changes; DSA case has params-only coverage (no public-key mutation vectors in table).
- **Study notes:** Useful for understanding what OpenSSL accepts as encoded public keys over pre-loaded domain parameters, especially negative-input handling with error-mark suppression.

