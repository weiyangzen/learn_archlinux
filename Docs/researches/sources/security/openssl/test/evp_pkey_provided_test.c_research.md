# Research: sources/security/openssl/test/evp_pkey_provided_test.c

Source group: `group-027091-323fea2e4e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/evp_pkey_provided_test.c`

**Purpose**
- Provider-oriented regression test suite for `EVP_PKEY` and related context APIs.
- Verifies import/export (`fromdata`, `todata`), key validation checks, encoding/printing paths (PEM + `OSSL_ENCODER`), duplication behavior, and provider algorithm support across RSA/DH/DSA/EC/ECX/KDF and selected PQ names.

**Important symbols / configuration**
- Output type constants: `PRIV_TEXT..PUB_DER` drive expected reference file matching; comment warns loop bounds depend on order.
- File comparison helpers: `compare_with_file()`, `stripcr()` normalize CRLF for text/PEM; DER treated binary.
- Encoding tests: `test_print_key_using_pem()`, `test_print_key_type_using_encoder()`, `test_print_key_using_encoder()`, and ECX public-only variant.
- RSA paths:
  - `test_fromdata_rsa()` imports small RSA key via `OSSL_PARAM_ulong`.
  - `do_fromdata_rsa_derive()` + callers validate CRT derivation from `p/q`, including multiprime (`FACTOR3`, `EXPONENT3`, `COEFFICIENT2`).
  - `test_evp_pkey_get_bn_param_large()` stresses large BN extraction.
- DH/DSA/EC/ECX:
  - DH named-group + FIPS186-4 style parameter retrieval and metadata checks (`gindex`, `h`, `pcounter`, seed/cofactor behavior).
  - DSA FIPS186-4 import/check path and empty-context negative checks.
  - EC import with compressed/uncompressed/affine point input and explicit curve parameter round-trip.
  - ECX import matrix (`4 * 3`) tests full/private-only/public-only flows for X25519/X448/Ed25519/Ed448.
- Context duplication tests:
  - Positive and negative EC `EVP_PKEY_CTX_dup` scenarios.
  - HKDF derive ctx duplication (`EVP_PKEY_derive_init_ex` + params).
  - `test_name_dup()` validates fresh-factory ctx duplication for name-based algs (`ED25519`, optional `ML-KEM-512`, `ML-DSA-44`).
- Build-time gates: `OPENSSL_NO_{DES,DH,DSA,EC,ECX,ML_KEM,ML_DSA}` alter coverage.
- `datadir` test argument is mandatory for reference artifacts (`*.priv/pub.{txt,pem,der}`).

**Dependencies**
- OpenSSL public EVP/provider/encoder/params APIs plus internal headers (`crypto/ecx.h`, `crypto/bn_dh.h`, `crypto/evp.h`) and test harness macros (`TEST_*`, `ADD_TEST`).
- Depends on reference key files in `datadir` for strict serialization comparisons.
- Uses known constants from RFC test vectors and generated static key material.

**Integration role**
- Acts as broad compatibility/contract test between keymgmt implementations, serializers/encoders, and high-level EVP API.
- Catches regressions in provider-backed key construction, parameter semantics, validation logic, and ctx lifecycle (`dup`, `copy_parameters`, `eq`).
- Exercises behavior differences where provider support is partial (public-only keys, unsupported ciphers, missing params).

**Risks / fragility**
- Golden-file comparisons are strict; any formatting change in text/PEM output can break tests.
- Conditional compilation can hide failures on builds with disabled algorithms.
- Uses fixed generated key blobs; if provider semantics evolve (e.g., default point format or derived-param policy), expectations may require coordinated updates.
- Some negative checks rely on exact failure behavior (`EVP_PKEY_CTX_dup` during keygen, invalid cipher `"FOO"`).

**Study notes**
- Good map of modern `EVP_PKEY_fromdata` usage patterns across key types.
- Shows how to probe gettable params and how absent params should fail (`cofactor`, seed in some groups).
- Useful reference for migration from legacy PEM print APIs to `OSSL_ENCODER`.
- Highlights difference between “parameters present” vs “copyable” semantics per algorithm.

---

## `sources/security/openssl/test/evp_skey_test.c`

**Purpose**
- Focused tests for `EVP_SKEY` / `EVP_SKEYMGMT` APIs: import/export, raw-key access, provider transfer, and cipher initialization using secret-key objects.

**Important symbols / configuration**
- Global test context: `OSSL_LIB_CTX *libctx`; providers loaded per test (`default`, `fake_cipherprov`).
- `KEY_SIZE` fixed at 16 for sample key bytes.
- Export callback: `ossl_pkey_todata_cb()` duplicates `OSSL_PARAM` arrays for validation.
- Core tests:
  - `test_skey_cipher()`: imports fake-provider key with name + raw bytes, initializes fake cipher via `EVP_CipherInit_SKEY`, validates export and raw bytes.
  - `test_skey_skeymgmt()`: fetches generic `EVP_SKEYMGMT`, checks settable import params, imports/exports `OSSL_SKEY_PARAM_RAW_BYTES`.
  - `test_aes_raw_skey()`: imports `AES-128` raw `EVP_SKEY`, encrypts via SKEY path and raw-key path, compares ciphertext equivalence.
  - `test_des_raw_skey()` (if DES enabled): same parity check for a likely “skey-unaware” cipher provider path.
  - `test_skey_to_same_provider()`: `EVP_SKEY_to_provider` should return same pointer for same provider.
  - `test_skey_to_diff_provider()`: crossing providers should produce distinct object with preserved secret bytes.
- `cleanup_tests()` frees only `libctx`; provider unload mostly done per-test.

**Dependencies**
- OpenSSL EVP/provider/params APIs and `fake_cipherprov.h` test helper provider.
- Relies on default provider availability for generic SKEYMGMT and AES/DES ciphers.
- Uses test harness macros for assertions and test registration.

**Integration role**
- Validates new secret-key abstraction across provider boundaries and cipher consumers.
- Confirms interoperability of `EVP_SKEY` with both SKEY-aware and legacy-style cipher init paths.
- Ensures provider-to-provider key translation preserves key material and object identity rules.

**Risks / fragility**
- Provider loading/unloading state is test-order sensitive if globals are reused unexpectedly (`deflprov` reassigned in multiple tests).
- Success depends on provider feature presence (`default`, fake provider, optional DES).
- Cipher output equality checks assume deterministic IV/key/data and equivalent padding behavior across both init paths.

**Study notes**
- Clear reference for minimal `EVP_SKEY_import` / `EVP_SKEY_import_raw_key` usage.
- Demonstrates expected semantics of `EVP_SKEY_to_provider` (same-provider alias vs cross-provider reimport).
- Useful pattern for validating exported params with `OSSL_PARAM_locate_const` + typed getters.

