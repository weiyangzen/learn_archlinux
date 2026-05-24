# Research: sources/security/openssl/providers/fips/self_test_kats.c

Source group: `group-027037-8c8d3eee3ad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/fips/self_test_data.c`

**Purpose**
- Central registry of FIPS self-test vectors and metadata for provider POST/KAT coverage, aligned to FIPS 140-3 IG notes in comments.
- Defines all algorithm-specific known-answer inputs/outputs plus `st_all_tests[ST_ID_MAX]` mapping each `self_test_id_t` to execution parameters.

**Important symbols / configuration**
- Data/param helper macros: `ITM`, `ITM_STR`, `ITM_BUF`, `ST_KAT_PARAM_*`, `ST_KAT_PARAM_END`.
- Massive static vector sets for digest, cipher, DRBG, KDF, KA/KEM, signature, asym-cipher, MAC.
- Compile-time gating via `OPENSSL_NO_*` around each algorithm family.
- Dependency wiring arrays (`*_depends_on`) used to trigger related tests as a bundle.
- Canonical dispatch table: `ST_DEFINITION st_all_tests[ST_ID_MAX]` with category, desc, expected output, union payload (`.u.*`), and optional dependencies.

**Dependencies**
- Uses OpenSSL core names/types from `<openssl/kdf.h>`, `<openssl/core_names.h>`, and local `self_test.h`.
- Uses ML-KEM constants from `crypto/ml_kem.h`, and size helpers from `internal/nelem.h`.
- Hard-coupled to `self_test_kats.c` category handlers and `self_test.h` enum/layout definitions.

**Integration role**
- Acts as declarative test manifest consumed by runtime self-test executor.
- Encodes algorithm naming expected by fetch APIs (`"SHA256"`, `OSSL_KDF_NAME_*`, `"ML-DSA-65"`, etc.).
- Supplies deterministic seeds/entropy and expected digests/signatures so runtime code can verify exact outputs.

**Risks**
- High typo risk in very large byte arrays; any edit can silently break KATs.
- Multiple fixed-size expectations (often 256 bytes) rely on executor buffer sizing staying consistent.
- Dependency graph correctness is manual; wrong `depends_on` can skip or loop coverage intent.
- Conditional compilation can unintentionally remove required FIPS coverage if flags are misconfigured.

**Study notes**
- Treat this file as immutable test corpus plus execution metadata, not algorithm logic.
- Start with `st_all_tests` entries to understand what is actually exercised, then trace each referenced vector block.
- Pay attention to comments with IG references; they explain why some vectors/counters look atypical (e.g., PBKDF2 iterations, LMS/ML-DSA specifics).


## FILE: `sources/security/openssl/providers/fips/self_test_kats.c`

**Purpose**
- Runtime engine that executes each self-test category defined in `st_all_tests`: digest, cipher, KDF, DRBG, KA, signature, asym keygen, KEM, asym cipher, MAC.
- Handles lifecycle/state transitions, dependency execution, corruption hooks, and result marking.

**Important symbols / configuration**
- Core executors: `self_test_digest`, `self_test_cipher`, `self_test_kdf`, `self_test_drbg`, `self_test_ka`, `self_test_digest_sign`, `self_test_asym_keygen`, `self_test_kem`, `self_test_asym_cipher`, `self_test_mac`.
- Parameter conversion path: `add_params` + `kat_params_to_ossl_params(...)` (varargs + sentinel portability macro).
- DRBG control for deterministic KAT signing: `set_kat_drbg`, `reset_main_drbg`, `setup_main_random`; globals `kat_rand`, `main_rand`.
- Orchestration: `SELF_TEST_kats_execute`, `SELF_TEST_kats`, dependency helper `SELF_TEST_kat_deps`, category switch `SELF_TEST_kats_single`.
- State semantics rely on `SELF_TEST_STATE_*` and `ossl_set/get_self_test_state`.

**Dependencies**
- Heavy EVP/provider APIs: `EVP_MD`, `EVP_CIPHER`, `EVP_KDF`, `EVP_RAND`, `EVP_SIGNATURE`, `EVP_PKEY`.
- OpenSSL param and BN builders: `OSSL_PARAM_BLD`, `BN_CTX`.
- Shared registry/types from `self_test.h` and `st_all_tests` from `self_test_data.c`.
- Uses error signaling via `ERR_raise(ERR_LIB_PROV, PROV_R_SELF_TEST_KAT_FAILURE)`.

**Integration role**
- Called during provider self-test flow to enforce FIPS startup integrity checks.
- Executes dependency chains and marks implicit/explicit tests consistently.
- Temporarily swaps private RNG in libctx for deterministic KAT behavior, then restores prior RNG.

**Risks**
- Global `kat_rand/main_rand` and DRBG swapping are sensitive; incorrect cleanup/restoration can affect later randomness.
- Several stack buffers are fixed-size (`out[256]`, `secret[256]`), so correctness depends on dataset bounds checks being maintained.
- Varargs + sentinel helper is compiler-sensitive; portability handled but still subtle.
- State model assumes serialized execution context (comments note lock assumptions); concurrency misuse could corrupt state transitions.

**Study notes**
- Best reading order: `SELF_TEST_kats_execute` → category dispatch → one category handler (e.g., signature path) end-to-end.
- Focus on where `OSSL_SELF_TEST_onbegin/oncorrupt_byte/onend` are called; this is how fault-injection and reporting are integrated.
- Compare each handler’s expected-buffer checks with corresponding vectors in `self_test_data.c` to understand exact KAT criteria.

