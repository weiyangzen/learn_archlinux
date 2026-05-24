# Research: sources/security/openssl/test/ml_kem_evp_extra_test.c

Source group: `group-027095-ddfb39c207e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/ml_dsa.inc`
- **Purpose:** Static ML-DSA ACVP-derived test corpus used by C tests; includes keygen, sign-gen, and sign-ver inputs/expected outputs.
- **Important symbols/config:** `ML_DSA_SIG_GEN_TEST_*` / `ML_DSA_KEYGEN_TEST_ITEM` / `ML_DSA_SIG_VER_TEST_ITEM` macros, `ML_DSA_SIG_GEN_TEST_DATA`, `ML_DSA_KEYGEN_TEST_DATA`, `ML_DSA_SIG_VER_TEST_DATA`, and arrays like `ml_dsa_siggen_testdata`, `ml_dsa_keygen_testdata`, `ml_dsa_sigver_testdata`.
- **Data design note:** Signature tests store SHA-256 digests of signatures (`*_sig_gen_digest`) instead of full signature blobs to reduce source size for comparisons.
- **Dependencies:** Consumed by `ml_dsa_test.c` via `#include "ml_dsa.inc"`; relies on standard integer/size types in the including TU.
- **Integration role:** Single source of truth for deterministic/non-deterministic ML-DSA vector material in EVP-side tests.
- **Risks/study notes:** Very large hex blocks are hard to review and easy to desync with upstream ACVP versions; macro-based assembly hides field ordering mistakes; re-generation path is via `mldsa_parse.py`.

## FILE: `sources/security/openssl/test/ml_dsa_internal_test.c`
- **Purpose:** Internal low-level ML-DSA sign/verify round-trip, primarily for constant-time validation under Valgrind (`enable-ct-validation` builds).
- **Important symbols/config:** `test_seed`, `test_msg`, `test_sign_verify()`, wrappers `test_ml_dsa_44/65/87`, deterministic sign mode (`rnd=NULL`), encoded signature mode.
- **Dependencies:** Internal API from `crypto/ml_dsa.h` (`ossl_ml_dsa_*`), EVP key type constants, `testutil.h`.
- **Integration role:** Complements ACVP correctness tests by exercising secret-dependent control-flow checks in direct internal paths.
- **Risk focus:** Uses deterministic execution intentionally; good for reproducibility, but not a randomness-path test.
- **Study notes:** Good entry point to understand minimum internal call sequence: key alloc → set prekey(seed) → keygen → sign → verify.

## FILE: `sources/security/openssl/test/ml_dsa_test.c`
- **Purpose:** Main EVP-level ML-DSA functional and negative test suite across keygen/sign/verify/import/duplication/error paths.
- **Important symbols/config:** `do_gen_key()`, `ml_dsa_create_keypair()`, `ml_dsa_keygen_test`, `ml_dsa_siggen_test`, `ml_dsa_sigver_test`, update-API variants, `sig_params` matrix, `setup_tests()` with provider/libctx wiring.
- **Configuration behavior:** Forces keygen/import property query `?fips=yes`; update-style sign/verify tests are gated by `fips_provider_version_ge(..., 3, 6, 0)`.
- **Dependencies:** `ml_dsa.inc` vectors, EVP signature APIs, provider/libctx helpers (`test_get_libctx`), internal ML-DSA key APIs for some internal checks.
- **Integration role:** Validates vector conformance, API surface behavior, and robustness against malformed inputs.
- **Risks/study notes:** Hardcoded parameter assertions in `ml_dsa_keygen_test` assume ML-DSA-65 characteristics; if reused for other sets without care this can mislead; fromdata-size boundary tests are valuable for parser hardening.

## FILE: `sources/security/openssl/test/ml_kem_evp_extra_test.c`
- **Purpose:** EVP-side ML-KEM/MLX-KEM extra coverage: normal encaps/decaps flow, deterministic vector mode (`--test-rand`), property-query behavior, and MLX dup regression.
- **Important symbols/config:** `test_ml_kem()`, `test_non_derandomised_ml_kem()`, fixed seeds (`gen_seed`, `enc_seed`, `dec_seed`), expected `rho`, ciphertext SHA-256, shared secrets, `test_mlx_kem_dup_partial_selection`.
- **Dependencies:** EVP KEM APIs, RAND test DRBG path (`RAND_set_DRBG_type(... "TEST-RAND")`), `ossl_ml_kem_get_vinfo()` for algorithm sizes, optional EC/ECX build features for MLX tests.
- **Integration role:** Bridges high-level EVP behavior with known-answer checks and catches lifecycle bugs (not just cryptographic mismatch).
- **Risk focus:** Deterministic mode assumes exact internal RNG consumption order; sensitive to implementation refactors.
- **Study notes:** The MLX partial-dup test documents a concrete historical double-free hazard and verifies no source-key corruption after failed partial copy.

## FILE: `sources/security/openssl/test/ml_kem_internal_test.c`
- **Purpose:** Internal (non-EVP) ML-KEM deterministic sanity test using low-level `ossl_ml_kem_*` APIs and TEST-RAND entropy injection.
- **Important symbols/config:** `sanity_test()`, entropy fixtures (`ml_kem_private_entropy`, `ml_kem_public_entropy`), expected `rho`, ciphertext hash, shared secret tables.
- **Dependencies:** `crypto/ml_kem.h`, RAND public/private contexts, SHA-256 digest via EVP.
- **Integration role:** Verifies low-level keygen/encap/decap behavior and decap fallback secret behavior for malformed ciphertext length.
- **Risk focus:** Like EVP deterministic test, tightly coupled to entropy draw sequence and encoded-layout invariants.
- **Study notes:** Useful to compare against `ml_kem_evp_extra_test.c` for parity between internal and EVP pathways.

## FILE: `sources/security/openssl/test/mldsa_parse.py`
- **Purpose:** Utility script to transform ACVP ML-DSA JSON vectors (keyGen/sigGen/sigVer, versioned format) into OpenSSL evp_data recipe text.
- **Important symbols/config:** `parse_ml_dsa_key_gen`, `parse_ml_dsa_sig_gen`, `parse_ml_dsa_sig_ver`; filters out unsupported combos (`preHash`, non-external/non-pure cases); emits `Ctrl` fields like `mu`, `deterministic`, `test-entropy`, `context`.
- **Dependencies:** Python stdlib (`json`, `argparse`, `datetime`); expects ACVP schema fields (`algorithm`, `mode`, `testGroups`, `tcId`, etc.).
- **Integration role:** Maintenance tooling feeding recipe files and indirectly the C vector include workflow.
- **Risk focus:** Schema/version drift in ACVP JSON can silently break output assumptions; script has minimal validation/error handling.
- **Study notes:** It toggles inclusion of `mu:0` for non-external mode (`includeMu` flip), so generated control-lines are intentionally not uniform across all cases.

