# Research: sources/security/openssl/test/load_key_certs_crls_memfail.c

Source group: `group-027094-a6a94cdc6d98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/keymgmt_internal_test.c`
- **Purpose:** Validates internal key export/import behavior across `EVP_PKEY` and provider keymgmt layers, especially RSA and multi-prime fields.
- **Important symbols/config:** `FIXTURE` with two `OSSL_LIB_CTX` + default providers; `get_ulong_via_BN()` workaround for `OSSL_PARAM_get_ulong`; `export_cb()` extracts RSA params (`N,E,D,P,Q,F3,DP,DQ,E3,QINV,C2`); `test_evp_pkey_export_to_provider()` covers export paths with/without keymgmt hints.
- **Dependencies:** Internal EVP APIs (`evp_pkey_export_to_provider`, `evp_keymgmt_export`), deprecated low-level RSA APIs, `X509`/`PEM` loader for certificate input.
- **Integration role:** Regression-style coverage for provider key conversion correctness and mismatch rejection (`RSA` vs `RSA-PSS` keymgmt).
- **Risks:** Uses tiny synthetic 32-bit RSA values and unsigned-long conversion assumptions; this proves plumbing, not cryptographic strength/real-key behavior.
- **Study notes:** Good reference for how OpenSSL tests cross-libctx key export and checks provider object compatibility.

## FILE: `sources/security/openssl/test/legacy.cnf`
- **Purpose:** Minimal OpenSSL config to activate only the `legacy` provider.
- **Important symbols/config:** `openssl_conf = openssl_init`, `config_diagnostics = 1`, provider section maps `legacy` -> `activate = 1`.
- **Dependencies:** OpenSSL config module and provider loader.
- **Integration role:** Test harness config input when legacy algorithms are required.
- **Risks:** If config parsing/provider load fails, diagnostics are strict (`config_diagnostics = 1`) and tests fail fast.
- **Study notes:** Useful template for provider-targeted test runs.

## FILE: `sources/security/openssl/test/lhash_test.c`
- **Purpose:** Broad validation of legacy `LHASH` and new internal hashtable (`HT`) behavior: CRUD, iteration, filtering, stress, multithreading, and malloc-failure paths.
- **Important symbols/config:** `DEFINE_LHASH_OF_EX(int)`, `HT_*` key/type macros, `HT_CONFIG` toggles (`collision_check`, `lockless_reads`, `no_rcu`), MFAIL tests, worker-thread stress constants.
- **Dependencies:** `openssl/lhash.h`, `internal/hashtable.h`, threading/test harness (`threadstest.h`), allocation-failure framework.
- **Integration role:** Core correctness/perf/concurrency regression coverage for OpenSSL’s hash table infrastructure.
- **Risks:** Very large stress loops (2.5M ops) and multithreaded randomness can be expensive/flaky on constrained CI; global state (`worker_num`, `shutting_down`) increases test coupling risk.
- **Study notes:** Key file for understanding migration path from `LHASH` semantics to `HT` semantics, including RCU vs non-RCU behavior.

## FILE: `sources/security/openssl/test/libctx_config_test.c`
- **Purpose:** Verifies TLS protocol version settings from config apply correctly in global config mode and per-`OSSL_LIB_CTX` mode.
- **Important symbols/config:** `cfg_proto_version[]` maps config file to expected `{minver,maxver}`; `test_config_libctx_global()` uses `CONF_modules_load_file`; `test_config_libctx_local()` uses `OSSL_LIB_CTX_load_config`.
- **Dependencies:** `openssl/conf.h`, `openssl/ssl.h`, test option parsing (`test_get_argument`).
- **Integration role:** Ensures configuration scoping works: process-global modules vs library-context-local behavior.
- **Risks:** Global module load/unload can influence adjacent tests if isolation is imperfect.
- **Study notes:** Useful for debugging config precedence issues in multi-libctx applications.

## FILE: `sources/security/openssl/test/list_test.c`
- **Purpose:** Tests internal intrusive list macros (`internal/list.h`) for insert/remove/traversal across multiple list memberships in one struct.
- **Important symbols/config:** `TESTL` has two list links (`fizz`, `buzz`); `INTL` has one list link; macro-generated APIs (`ossl_list_*`).
- **Dependencies:** `internal/list.h`, `testutil.h`.
- **Integration role:** Unit coverage for list primitive correctness (head/tail/middle insert/remove, bidirectional traversal, counts).
- **Risks:** No negative misuse cases (e.g., double insert/remove of same node) covered here.
- **Study notes:** Clear example of OpenSSL’s typed intrusive-list API style.

## FILE: `sources/security/openssl/test/lms.inc`
- **Purpose:** Builds compact LMS test case table from shared vectors.
- **Important symbols/config:** `LMS_ACVP_TEST_DATA`; `LMS_ACVP_ITEM(name)` strips 4-byte HSS single-level headers from public key/signature; `lms_testdata[]` with 3 parameter sets.
- **Dependencies:** Includes `lms_common.inc` vector blobs.
- **Integration role:** Data bridge used by `lms_test.c` for decode/verify checks.
- **Risks:** Assumes vector format/header layout is stable; only single-level HSS-compatible cases included.
- **Study notes:** The header-offset macro is the key normalization logic.

## FILE: `sources/security/openssl/test/lms_common.inc`
- **Purpose:** Static LMS/HSS test vectors (pub/priv/msg/sig) sourced from IETF draft test cases.
- **Important symbols/config:** Arrays like `sha256_192_*`, `shake256_192_*`, `shake256_256_*`; signatures include LMS/HSS metadata fields.
- **Dependencies:** Included by LMS tests, no standalone logic.
- **Integration role:** Canonical deterministic fixtures for LMS verification and parser/data checks.
- **Risks:** Large embedded blobs are hard to review manually; errors are likely copy/paste or truncation related.
- **Study notes:** Treat as immutable fixtures; focus review on indexing/length usage in consumer tests.

## FILE: `sources/security/openssl/test/lms_parse.py`
- **Purpose:** Converts ACVP LMS JSON projection data into OpenSSL `evp_data`-style test text.
- **Important symbols/config:** `parse_lms_sig_ver()` (AFT-only), emits `PublicKeyRaw`, `Verify-Message-Public`, `Input`, `Output`, conditional `Result = VERIFY_ERROR`; prints license/header metadata with current year.
- **Dependencies:** Python stdlib (`json`, `argparse`, `datetime`); expects ACVP JSON schema (`vsId`, `revision`, `algorithm`, `testGroups`).
- **Integration role:** One-off/maintenance tool to regenerate LMS verification corpus.
- **Risks:** Schema assumptions are strict; no robust error handling for missing keys; comment example mentions `mldsa_parse.py` (likely stale typo).
- **Study notes:** Output format coupling to `evppkey_lms.txt` recipe is the main maintenance concern.

## FILE: `sources/security/openssl/test/lms_test.c`
- **Purpose:** Comprehensive LMS public-key decode/validate/equality/verification negative+positive tests using provider-based EVP APIs.
- **Important symbols/config:** `lms_pubkey_from_data()` via `EVP_PKEY_fromdata`; many fail-mode tests (`*_fail_test` for pub length, decode, sig corruption, bad sig length, bad pubkey, unsupported sign/keygen/paramgen/streaming verify); optional config via `--config`.
- **Dependencies:** `crypto/lms.h`, decoder APIs, provider/libctx helpers (`test_get_libctx`, `fips_provider_version_match`), `lms.inc` data.
- **Integration role:** Primary regression suite for LMS provider behavior and API contract (one-shot verify only, no signing from pubkey).
- **Risks:** Heavy negative testing loops can be costly; assumptions around FIPS provider version behavior require consistent environment.
- **Study notes:** Good map of intended LMS capability boundaries in OpenSSL 3.x/4.x transition period.

## FILE: `sources/security/openssl/test/load_key_certs_crls_memfail.c`
- **Purpose:** Regression for memory leak in `load_key_certs_crls()` when cert/CRL push into stacks fails.
- **Important symbols/config:** `do_load_key_certs_crls()`, mode switch by argument (`count` vs failure mode), alloc count snapshots (`CRYPTO_get_alloc_counts`).
- **Dependencies:** App-layer helpers (`apps.h`, `app_libctx.h`), loader `load_key_certs_crls`, test malloc-failure harness.
- **Integration role:** Ensures cleanup paths free cert/CRL on mid-operation allocation failure.
- **Risks:** Depends on external cert file input and harness behavior; alloc-count diagnostics can be environment-sensitive.
- **Study notes:** Focus is leak regression, not semantic cert parsing behavior.

## FILE: `sources/security/openssl/test/localetest.c`
- **Purpose:** Verifies OpenSSL case-insensitive string handling and X509 PUBKEY extraction remain correct under current locale.
- **Important symbols/config:** Uses locale `setlocale(LC_ALL, "")`; compares `strcasecmp` vs `OPENSSL_strcasecmp`; decodes hardcoded DER cert and calls `X509_PUBKEY_get0`.
- **Dependencies:** Locale APIs (`locale.h`), X509 decode APIs.
- **Integration role:** Guards against locale-sensitive regressions in identifier handling affecting certificate code paths.
- **Risks:** Locale availability/platform differences can skip or alter behavior; only one DER fixture.
- **Study notes:** Distinguishes libc `strcasecmp` behavior from OpenSSL’s locale-stable function.

## FILE: `sources/security/openssl/test/mdc2_internal_test.c`
- **Purpose:** Internal low-level MDC2 digest correctness check against known vector.
- **Important symbols/config:** Single `TESTDATA` vector; uses deprecated low-level `MDC2_Init/Update/Final`.
- **Dependencies:** `openssl/mdc2.h`, testutil.
- **Integration role:** Sanity coverage for internal MDC2 implementation path.
- **Risks:** Minimal coverage (one vector only).
- **Study notes:** Complements EVP-level MDC2 test in `mdc2test.c`.

## FILE: `sources/security/openssl/test/mdc2test.c`
- **Purpose:** EVP-level MDC2 tests, including provider load and digest parameterization (`pad_type`).
- **Important symbols/config:** Loads `legacy` provider; validates digest output for default and `OSSL_DIGEST_PARAM_PAD_TYPE=2`; conditional EBCDIC conversion.
- **Dependencies:** EVP digest APIs, provider APIs, MDC2.
- **Integration role:** Verifies legacy-provider MDC2 exposure and param handling through modern EVP interface.
- **Risks:** Requires legacy provider availability; MDC2 may be disabled when DES is disabled.
- **Study notes:** Good example of digest params via `EVP_MD_CTX_set_params`.

## FILE: `sources/security/openssl/test/mem_alloc_custom_fns_test.c`
- **Purpose:** Variant test entry that reruns `mem_alloc_test.c` with `USE_CUSTOM_ALLOC_FNS=1`.
- **Important symbols/config:** Preprocessor-only wrapper includes full test source.
- **Dependencies:** `mem_alloc_test.c` and its `global_init()` custom allocator hook.
- **Integration role:** Confirms allocator API behavior remains correct when app overrides malloc/realloc/free callbacks.
- **Risks:** Include-based compilation can hide coupling and duplicate logic if edited inconsistently.
- **Study notes:** This file is intentionally thin; real logic lives in `mem_alloc_test.c`.

## FILE: `sources/security/openssl/test/mem_alloc_test.c`
- **Purpose:** Exhaustive behavioral tests for OpenSSL allocation APIs (normal/secure/array/aligned/realloc/clear-realloc), including error-code/file/line and allocation-count validation.
- **Important symbols/config:** Test vector tables (`array_alloc_vectors`, `array_realloc_vectors`, `array_aligned_alloc_vectors`); expectation enum (`EXP_*`); optional custom allocators (`my_malloc` etc.); secure heap init; macro vs function API parity checks.
- **Dependencies:** `openssl/err.h`, allocator APIs, alloc-count APIs, secure heap APIs, optional `CRYPTO_set_mem_functions`.
- **Integration role:** Core contract tests for memory layer edge cases: zero-size, OOM, integer overflow, invalid alignment, data preservation on realloc.
- **Risks:** Platform-dependent allocation semantics (especially aligned alloc implementations) can make count expectations brittle; large matrix increases maintenance cost.
- **Study notes:** Strong reference for expected allocator error reporting (`ERR_R_MALLOC_FAILURE`, `CRYPTO_R_INTEGER_OVERFLOW`, etc.).

## FILE: `sources/security/openssl/test/membio_test.c`
- **Purpose:** Tests memory BIO EOF/retry semantics and datagram memory BIO packet behavior.
- **Important symbols/config:** `test_eof()` checks `BIO_set_mem_eof_return`; `test_dgram()` validates datagram packet boundaries, interleaved IO, short reads, zero-length write behavior, and MTU set/get.
- **Dependencies:** `openssl/bio.h`, optional datagram BIO support (`OPENSSL_NO_DGRAM` guard).
- **Integration role:** Regression coverage for BIO behavior contracts used by higher protocol/parsing layers.
- **Risks:** Datagram tests rely on exact packet semantics; future BIO behavior changes could break assumptions.
- **Study notes:** Clarifies key distinction: stream mem BIO EOF handling vs dgram mem BIO retry model.

## FILE: `sources/security/openssl/test/memleaktest.c`
- **Purpose:** Deliberately leaks memory unless `freeit` argument is passed, to validate sanitizer/leak-detection harness behavior.
- **Important symbols/config:** Custom `main()` bypasses normal test framework; exit-code inversion when ASan is absent; optional free path via argv.
- **Dependencies:** `OPENSSL_malloc/free`, compile-time sanitizer macros.
- **Integration role:** Meta-test for CI tooling correctness, not crypto logic.
- **Risks:** Assumes wrapper scripts understand inverted exit semantics in non-ASan builds.
- **Study notes:** Useful when debugging leak-test infrastructure rather than library functionality.

