# Research: sources/security/openssl/test/fake_pipelineprov.h

Source group: `group-027092-dd0a3836414f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/evp_test.c`
- **Purpose:** Main stanza-driven EVP regression harness; parses test-vector files and executes many algorithm families (Digest, Cipher, MAC, KEM, PKEY ops, RAND, KDF, PBE, Base64, keygen/keypair/fromdata).
- **Important symbols/config:** `EVP_TEST` + `EVP_TEST_METHOD` dispatch model, `evp_test_list[]`, `parse()/run_test()/run_file_tests()`, `ctrl2params()` (text control → `OSSL_PARAM`), `data_chunk_size`, `process_mode_in_place`, `propquery`, `expect_unapproved`, `security_category`, `Test-Entropy`.
- **Dependencies:** Heavy EVP/provider APIs (`EVP_*_fetch`, `OSSL_PARAM`, provider load/query), `testutil` stanza parser, fake rand hooks (`fake_rand_start`, callback injection), FIPS indicator callback (`OSSL_INDICATOR_set_callback`).
- **Integration role:** Central compatibility gate for provider/legacy behavior; validates init/update/final paths, context dup/copy behavior, paramized controls, expected failures (`Result`/`Reason`), and conditional skips by provider availability/version/features.
- **Risks:** Very high complexity and many global/static knobs (`libctx`, key lists, fake-rand state) increase coupling; skip-vs-fail logic can hide regressions if metadata is wrong; parameter array sizing is manual and error-prone; behavior differs by provider version (explicit compatibility branches).
- **Study notes:** Trace flow in order: stanza parse → method init/parse/run → error reconciliation; `memory_err_compare()` is key to expected-failure semantics; FIPS/security-category checks are cross-cutting and reused by multiple test families.

### `sources/security/openssl/test/evp_xof_test.c`
- **Purpose:** Focused tests for XOF digest semantics (SHAKE/CSHAKE), including KATs, absorb/squeeze chunking, XOFLEN behavior, and context duplication.
- **Important symbols/config:** `TEST_DATA`, `xof_test_data[]`, `xof_digest_setup()`, `xof_kat_*`, `xof_absorb_test()`, `do_xof_squeeze_test()`, `do_xof_squeeze_dup_test()`, stride/offset tables.
- **Dependencies:** EVP digest fetch/init/update/final APIs, `OSSL_DIGEST_PARAM_*` params (`FUNCTION_NAME`, `CUSTOMIZATION`, `XOFLEN`), random input from `RAND_bytes` for non-KAT stress paths.
- **Integration role:** Guards provider XOF contract details: `EVP_DigestFinalXOF` single-use behavior, `EVP_DigestSqueeze` continuity, `EVP_MD_CTX_dup` state fidelity, and `EVP_DigestFinal` default-length behavior differences (SHAKE vs CSHAKE).
- **Risks:** Random-message tests are deterministic only per-run reference (not fixed vectors), so failures may be harder to reproduce; assumes specific API failure modes after finalization.
- **Study notes:** Compare `xof_kat_digestfinal_test` vs `xof_kat_digestfinal_xoflen_test` to understand default vs explicit output sizing semantics.

### `sources/security/openssl/test/exdatatest.c`
- **Purpose:** Validates OpenSSL `CRYPTO_EX_DATA` lifecycle callbacks (new/dup/free) for app-defined object metadata.
- **Important symbols/config:** global saved callback args/indexes (`saved_idx*`, `saved_argl`, `saved_argp`), callback sets `exnew/exdup/exfree` and pre-allocated variant `exnew2/exdup2/exfree2`, test object `MYOBJ`.
- **Dependencies:** `CRYPTO_get_ex_new_index`, `CRYPTO_new_ex_data`, `CRYPTO_set/get_ex_data`, `CRYPTO_alloc_ex_data`, `CRYPTO_dup_ex_data`, `CRYPTO_free_ex_data`.
- **Integration role:** Ensures callback argument propagation, post-index-allocation behavior (`saved_idx3` allocated after object init), duplication semantics, and cleanup discipline.
- **Risks:** Relies on global mutable test state (`gbl_result`) and ordering; callback failures are aggregated indirectly, so debugging may require stepping through callback paths.
- **Study notes:** Good reference for two ex_data patterns: direct pointer storage vs allocated per-index extension struct.

### `sources/security/openssl/test/exptest.c`
- **Purpose:** Big-number modular exponentiation correctness checks across multiple BN implementations and corner cases.
- **Important symbols/config:** `test_mod_exp_zero()`, `test_mod_exp()`, `test_mod_exp_x2()`, helper `a_is_zero_mod_one()`, multi-round registration (`ADD_ALL_TESTS`).
- **Dependencies:** BN APIs (`BN_mod_exp*`, `BN_mod`, `BN_rand`, `BN_MONT_CTX`), RNG (`RAND_bytes`), test macros for bignum equality/printing.
- **Integration role:** Cross-validates algorithmic variants (`simple`, `recp`, `mont`, `mont_consttime`, `mont_consttime_x2`) and checks expected error paths (uninitialized mont ctx).
- **Risks:** Randomized inputs can make intermittent failures harder to isolate; broad loops (200/300 rounds) increase runtime and may hide exact failing case without captured seed.
- **Study notes:** `test_mod_exp_zero` is a precise edge-case oracle (`x^0 mod 1 == 0`) and also exercises codepaths with/without external mont context.

### `sources/security/openssl/test/ext_internal_test.c`
- **Purpose:** Internal TLS extension table consistency test (index order and type mapping).
- **Important symbols/config:** `EXT_LIST ext_list[]` with compile-time feature guards, `test_extension_list()`, `ossl_get_extension_type()`.
- **Dependencies:** Internal SSL headers (`ssl_local.h`, `statem_local.h`) and TLSEXT constants/macros.
- **Integration role:** Detects drift between `TLSEXT_IDX_*` ordering and runtime extension-type lookup, including disabled-feature “exception” entries.
- **Risks:** Tight coupling to internal enums/macros means refactors can break test expectations even when external behavior is unchanged.
- **Study notes:** The comment “order matters” is literal; this file is a canary for internal extension registry integrity.

### `sources/security/openssl/test/fake_cipherprov.c`
- **Purpose:** Test-only provider implementing a minimal XOR-based cipher plus SKEYMGMT to exercise provider plumbing and secret-key paths.
- **Important symbols/config:** `PROV_CIPHER_FAKE_CTX`, `fake_skeymgmt_import/export/free`, `fake_cipher`, dispatch tables (`ossl_fake_functions`, `fake_skeymgmt_funcs`), provider bootstrap `fake_cipher_start()/finish()`.
- **Dependencies:** Provider core interfaces (`OSSL_DISPATCH`, `OSSL_ALGORITHM`, `OSSL_PROVIDER_add_builtin/try_load`), `OSSL_PARAM` parsing/serialization, testutil checks.
- **Integration role:** Supplies deterministic lightweight cipher behavior for tests of fetch/properties, key import/export, SKEY initialization, and contexts with limited params (`FAKE_CIPHER_NO_GETPARAMS` variant).
- **Risks:** Not cryptographically real (intentional); `OSSL_FUNC_CIPHER_DUPCTX` maps to `fake_newctx` (fresh zeroed ctx), so state-copy semantics are intentionally incomplete and may surprise reused tests.
- **Study notes:** Useful example of minimal provider wiring across both cipher and secret-key management operations.

### `sources/security/openssl/test/fake_cipherprov.h`
- **Purpose:** Public test header for fake cipher provider entrypoints/constants.
- **Important symbols/config:** `fake_cipher_start`, `fake_cipher_finish`, `FAKE_PROV_NAME`, `FAKE_CIPHER_FETCH_PROPS`, `FAKE_CIPHER_NO_GETPARAMS`, `FAKE_CIPHER_PARAM_KEY_NAME`.
- **Dependencies:** `openssl/core_dispatch.h` and the implementation file.
- **Integration role:** Shared contract for tests that load/fetch this provider by property query.
- **Risks:** Constant/property string mismatch with `.c` would silently break algorithm fetch paths.
- **Study notes:** Keep these macros aligned with provider algorithm names/properties in `fake_cipherprov.c`.

### `sources/security/openssl/test/fake_pipelineprov.c`
- **Purpose:** Test-only provider that exposes AES-256-GCM pipeline cipher APIs (`OSSL_FUNC_CIPHER_PIPELINE_*`) by delegating to default provider EVP cipher contexts.
- **Important symbols/config:** `CIPHER_PIPELINE_CTX` with `EVP_MAX_PIPES`, `fake_pipeline_init/update/final`, AEAD tag param getters/setters for pipeline arrays, macro-generated dispatch via `IMPLEMENT_aead_cipher_pipeline`.
- **Dependencies:** Provider cipher common helpers (`prov/ciphercommon*.h`), EVP cipher fetch/init/update/final, provider query/teardown registration.
- **Integration role:** Enables tests of multi-pipe encrypt/decrypt behavior and pipeline AEAD tag handling via provider interface, without needing full custom cryptographic implementation.
- **Risks:** Relies on underlying default provider availability (`EVP_CIPHER_fetch(..., "provider=default")`); context setup does limited validation of `numpipes` vs array bounds assumptions from caller.
- **Study notes:** Good reference for bridging provider pipeline operations to existing EVP internals while exposing pipeline-specific params.

### `sources/security/openssl/test/fake_pipelineprov.h`
- **Purpose:** Header exposing fake pipeline provider start/finish helpers.
- **Important symbols/config:** `fake_pipeline_start`, `fake_pipeline_finish`.
- **Dependencies:** `openssl/core_dispatch.h`, paired implementation.
- **Integration role:** Entry point for tests that need to register/load the `fake-pipeline` built-in provider.
- **Risks:** Minimal surface; primary risk is lifecycle misuse (not unloading provider) in callers.
- **Study notes:** Companion scaffold only; operational behavior is entirely in `fake_pipelineprov.c`.

