# Research: sources/security/openssl/test/provider_default_search_path_test.c

Source group: `group-027097-f6e15e0e2258`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/pkcs12_api_test.c`
- **Purpose:** API-level PKCS#12 regression tests for parse/create/password-change and PBMAC1/PBKDF2 edge cases.
- **Key symbols/config:** `testctx`/`nullprov` library context setup; CLI options `-in`, `-pass`, `-has-key/-has-cert/-has-ca`, `-legacy`; `pkcs12_create_ex2_test()` callback behavior matrix; PBMAC tests for salt length `0` and invalid `-1`.
- **Dependencies:** OpenSSL PKCS12/X509/PEM APIs, provider-aware init (`PKCS12_init_ex`), `testutil.h`, `helpers/pkcs12.h`.
- **Integration role:** Verifies modern provider-context behavior plus legacy-option wiring in the OpenSSL test harness.
- **Risks/study notes:** Depends on fixture file `out6.p12` and user-provided `-in`; tests are sensitive to provider availability and expected key/cert presence flags.

## `sources/security/openssl/test/pkcs12_format_test.c`
- **Purpose:** End-to-end format/encoding tests for PKCS#12 safe bags, attributes, encryption/MAC combinations, and provider-context behavior.
- **Key symbols/config:** Embedded DER fixtures (`CERT1/2`, `KEY1/2`), attribute sets (`ATTRS1..4`), algorithm matrices (`enc_nids_all`, `enc_nids_no_legacy`, `mac_nids`), password/iteration permutations, custom OID via `OBJ_create`.
- **Dependencies:** Builder/check helper API (`helpers/pkcs12.h`), provider loading (`default`, optional `legacy`, optional standalone `OSSL_LIB_CTX`), PKCS12 create/parse/set-attrs APIs.
- **Integration role:** Broad compatibility coverage across algorithms/providers and regression checks for attribute mutation (`PKCS12_SAFEBAG_set0_attrs`) and recreate flows.
- **Risks/study notes:** Very data-heavy; behavior varies with compile flags (`OPENSSL_NO_DES`, etc.) and whether legacy provider loads. Some tests only run in default libctx mode.

## `sources/security/openssl/test/pkcs7-1.pem`
- **Purpose:** Static PKCS#7 PEM sample fixture.
- **Key symbols/config:** Standard `-----BEGIN PKCS7-----` envelope.
- **Dependencies:** Consumed by PKCS#7 parsing/verification tests elsewhere.
- **Integration role:** Known-good historical sample for decoder/parser paths.
- **Risks/study notes:** Fixture integrity is critical; any whitespace/base64 mutation can break parser regressions.

## `sources/security/openssl/test/pkcs7.pem`
- **Purpose:** Additional PKCS#7 test fixture content (base64 block).
- **Key symbols/config:** Raw base64-encoded PKCS#7 payload text (without visible PEM header/footer in this snippet).
- **Dependencies:** Used by tests/tools expecting this exact encoded sample.
- **Integration role:** Expands corpus for PKCS#7 parser handling.
- **Risks/study notes:** Formatting/newline handling can affect decoding; appears legacy-style fixture.

## `sources/security/openssl/test/pkcs7_test.c`
- **Purpose:** PKCS#7/S/MIME verification regression tests, including detached and embedded-content signatures.
- **Key symbols/config:** `pkcs7_verify_test()` builds multipart/signed message and verifies with `PKCS7_TEXT`; `pkcs7_inner_content_verify_test()` verifies embedded Authenticode-like signedData with code-signing purpose.
- **Dependencies:** `PKCS7_verify`, `SMIME_read_PKCS7`, `X509_STORE`, `X509_VERIFY_PARAM_set_purpose`, embedded cert/signature DER vectors.
- **Integration role:** Validates signature verification semantics, content handling rules, and trust-store/purpose enforcement.
- **Risks/study notes:** Compiled out with `OPENSSL_NO_EC`; tests rely on fixed DER blobs and strict error-stack expectations.

## `sources/security/openssl/test/pkey_meth_kdf_test.c`
- **Purpose:** Validates `EVP_PKEY_CTX_set_*` KDF control macros for TLS1-PRF, HKDF, and scrypt.
- **Key symbols/config:** Split-seed/info equivalence checks (`index` variants), deterministic expected outputs, scrypt max-memory failure/success sequence.
- **Dependencies:** EVP PKEY KDF APIs (`EVP_PKEY_TLS1_PRF`, `EVP_PKEY_HKDF`, `EVP_PKEY_SCRYPT`), optional `EVP_PKEY_derive_SKEY` path under newer FIPS provider.
- **Integration role:** Guards legacy PKEY-based KDF control surface correctness and provider behavior shifts.
- **Risks/study notes:** Test count changes with `fips_provider_version_ge(NULL, 3, 3, 1)`; scrypt path excluded with `OPENSSL_NO_SCRYPT`.

## `sources/security/openssl/test/pkits-test.pl`
- **Purpose:** Perl harness to run PKITS (RFC3280-era) path-validation/CMS verification compliance tests via `openssl cms -verify`.
- **Key symbols/config:** Massive `@testlists` table maps chapter/test names to expected return codes and policy outputs; dynamic command includes strict CRL/policy flags and optional `-attime` for expired trust anchor datasets.
- **Dependencies:** External `openssl` app binary, PKITS corpus under `pkits/smime` and trust anchor DER cert.
- **Integration role:** High-volume interoperability/compliance regression sweep outside unit-style C tests.
- **Risks/study notes:** Platform/path assumptions, shell command parsing, and brittle expected return-code mapping; script also scans output for leak indicators in policy-print mode.

## `sources/security/openssl/test/poly1305_internal_test.c`
- **Purpose:** Internal Poly1305 MAC vector test suite across many edge cases and historical regressions.
- **Key symbols/config:** `TESTDATA` corpus with RFC7539, Poly1305-AES paper, Google/Hanno Böck/Andrew Moon vectors, SIMD/carry/pathological-length regressions; `test_poly1305()` also tests chunked update splits.
- **Dependencies:** Internal API `crypto/poly1305.h` (`Poly1305_Init/Update/Final`), `testutil`.
- **Integration role:** Defends low-level implementation correctness across architecture-specific code paths.
- **Risks/study notes:** Extremely vector-heavy; failures can be subtle platform/optimization dependent.

## `sources/security/openssl/test/priority_queue_test.c`
- **Purpose:** Functional/stress/regression tests for internal generic priority queue.
- **Key symbols/config:** `DEFINE_PRIORITY_QUEUE_OF(size_t/INFO)`, parameterized combinatorial test generator (`reserve/order/random/remove/popfree`), `MAX_SAMPLES` stress test, `test_22644()` reproducer for prior crash bug.
- **Dependencies:** `internal/priority_queue.h`, test RNG, sorting reference checks.
- **Integration role:** Validates heap ordering, removal by handle, reserve/grow behavior, pop/free callbacks, and known bug fix stability.
- **Risks/study notes:** Large randomized runs may be time-intensive; stochastic paths can mask rare edge bugs without deterministic seed control.

## `sources/security/openssl/test/property_memfail.c`
- **Purpose:** Focused memory-failure harness for property method-store cache paths.
- **Key symbols/config:** Custom `CRYPTO_set_mem_functions` allocators with fail-at injection; `property_cache_workload()` performs add/cache_set/delete/providerless cache_get sequence and checks refcount balance.
- **Dependencies:** Internal property/hashtable/refcount structures, method-store internals, standalone `main` (`count` and `run <allocation-number>` modes).
- **Integration role:** Fault-injection regression test to catch leaks/refcount issues under allocation failures.
- **Risks/study notes:** Intentionally depends on internal struct layout assumptions and shard/key behavior (`TEST_NID` comment); brittle to internal refactors.

## `sources/security/openssl/test/property_test.c`
- **Purpose:** Comprehensive tests for property parsing, matching, merging, method-store registration/fetch/cache, and default-property behavior.
- **Key symbols/config:** Large tables (`parser_tests`, `parse_error_tests`, `merge_tests`, etc.), fake provider structs, counted up/down refs, cache duplicate handling, FIPS default property toggling, property-list stringification bounds.
- **Dependencies:** Internal property APIs and method store internals (`property_local.h`), EVP default properties.
- **Integration role:** Core regression shield for OpenSSL’s property language and fetch-resolution engine.
- **Risks/study notes:** Many tests rely on pristine property-name/value ordering and internal semantics; can fail on subtle parser or caching changes.

## `sources/security/openssl/test/prov_config_test.c`
- **Purpose:** Provider config loading regression tests: repeated load, recursive section detection, module path handling.
- **Key symbols/config:** `test_double_config()`, `test_recursive_config()` expecting `CONF_R_RECURSIVE_SECTION_REFERENCE`, `test_path_config()` validating provider module path via env `OPENSSL_MODULES`.
- **Dependencies:** `OSSL_LIB_CTX_load_config`, provider load APIs, filesystem `stat`, command-line file args.
- **Integration role:** Ensures config parser and provider-module activation are robust and leak-free.
- **Risks/study notes:** Environment-dependent (`OPENSSL_MODULES`, test module presence); path test can skip.

## `sources/security/openssl/test/provfetchtest.c`
- **Purpose:** Tests fetching provider-based decoders/encoders/store loaders/RAND from a built-in dummy provider in a child libctx setup.
- **Key symbols/config:** Dummy algorithm dispatch tables (`dummy_decoders`, `dummy_encoders`, `dummy_store`, `dummy_rand`), built-in provider init using `OSSL_LIB_CTX_new_child`, `fetch_test()` matrix (with/without query string).
- **Dependencies:** Provider core dispatch API, fetch APIs (`OSSL_DECODER_fetch`, `OSSL_ENCODER_fetch`, `OSSL_STORE_LOADER_fetch`, `RAND_set_DRBG_type`).
- **Integration role:** Validates provider query-operation plumbing and fetch/property filtering mechanics.
- **Risks/study notes:** Dummy encoder dispatch appears to use `OSSL_FUNC_DECODER_DECODE` constant in table entry; intentional for test wiring but worth double-checking when debugging fetch failures.

## `sources/security/openssl/test/provider_default_search_path_test.c`
- **Purpose:** Verifies provider default search path getters/setters for default and explicit library contexts.
- **Key symbols/config:** `OSSL_PROVIDER_set_default_search_path` / `get0_default_search_path`; compares path isolation between default ctx and new ctx.
- **Dependencies:** Provider/libctx core APIs.
- **Integration role:** Guards context-scoped module search path behavior.
- **Risks/study notes:** Simple API contract test; relies on string lifetime behavior from setter.

## `sources/security/openssl/test/provider_fallback_test.c`
- **Purpose:** Confirms fallback/default provider availability and explicit provider load behavior via RSA keymgmt fetch.
- **Key symbols/config:** `test_provider()` checks `OSSL_PROVIDER_available(ctx, "default")` and fetched keymgmt provider name.
- **Dependencies:** Provider APIs, EVP keymgmt fetch.
- **Integration role:** Ensures default provider fallback and explicit-context provider behavior stay consistent.
- **Risks/study notes:** Assumes `default` provider and RSA keymgmt are build-available.

## `sources/security/openssl/test/provider_internal_test.c`
- **Purpose:** Internal-provider lifecycle tests (builtin, loadable, configured), parameter retrieval, and cache-flush behavior.
- **Key symbols/config:** `ossl_provider_new/find/activate/deactivate/get_params`; greeting parameter request; optional module/config tests gated by build macros; `test_cache_flushes()` checks provider unload invalidates fetch cache.
- **Dependencies:** Internal provider API (`internal/provider.h`), test provider init symbol `PROVIDER_INIT_FUNCTION_NAME`, EVP fetch APIs.
- **Integration role:** Exercises internals not covered by public provider API tests, including configured provider via test config.
- **Risks/study notes:** Behavior depends on build flags (`NO_PROVIDER_MODULE`, `OPENSSL_NO_AUTOLOAD_CONFIG`) and external test provider module availability.

## `sources/security/openssl/test/provider_internal_test.cnf.in`
- **Purpose:** Template config used by provider internal tests to autoload and activate `p_test_configured`.
- **Key symbols/config:** `openssl_conf = openssl_init`; provider section mapping with `module = {- platform->dso('p_test') -}` and custom `greeting`.
- **Dependencies:** OpenSSL config processing and build-time template substitution (`.cnf.in`).
- **Integration role:** Supplies deterministic configured-provider activation path for `test_configured_provider`.
- **Risks/study notes:** Module path substitution must resolve correctly per platform; greeting string must match test expectation exactly.

