# Research: sources/security/openssl/test/mldsa_wycheproof_parse.py

Source group: `group-027096-14f5778938b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/mldsa_wycheproof_parse.py`
- **Purpose:** Converts Wycheproof ML-DSA v1 JSON vectors into OpenSSL EVP test recipe text format (sign/verify).
- **Important symbols/config:** `parse_ml_dsa_sig_gen`, `parse_ml_dsa_sig_ver`, `-alg` CLI option, `FIPSversion >=3.5.0`, flag-based handling (`InvalidPrivateKey`, `InvalidPublicKey`, `InvalidContext`).
- **Dependencies:** Python `json`, `argparse`, `datetime`; expects Wycheproof schema (`algorithm`, `testGroups`, `tests`, `flags`, `ctx`).
- **Integration role:** Generator for files under `test/recipes/30-test_evp_data/evppkey_ml_dsa_*_wycheproof_*.txt`.
- **Risks:** Hardcoded schema/version assumptions; imports `_ast.Or` unused; no robust input validation for missing keys.
- **Study notes:** Distinguishes key-loading failures (`KEY_FROMDATA_ERROR`) from control/sign/verify failures (`PKEY_CTRL_ERROR`, `VERIFY_ERROR`).

### `sources/security/openssl/test/mlkem_parse.py`
- **Purpose:** Converts ACVP ML-KEM JSON vectors into EVP data test files (keygen and encap/decap).
- **Important symbols/config:** `parse_ml_kem_key_gen`, `parse_ml_kem_encap_decap`, title/version headers from `vsId`, `mode`, `revision`.
- **Dependencies:** Python `json`, `argparse`, `datetime`, `sys`; ACVP `internalProjection.json` structure.
- **Integration role:** Produces `evppkey_ml_kem_keygen.txt` and `evppkey_ml_kem_encapdecap.txt`.
- **Risks:** Minimal error handling; strict field-name assumptions; unsupported modes/functions only printed to stderr.
- **Study notes:** Uses deterministic controls (`seed = d||z`) and checks expected key/ciphertext/shared-secret outputs.

### `sources/security/openssl/test/modes_internal_test.c`
- **Purpose:** Internal regression tests for low-level modes code (CTS128 variants and GCM128).
- **Important symbols/config:** `execute_cts128`, `CTS128_FIXTURE`, `last_blocks_correction[_nist]`, `test_gcm128`, large RFC/NIST vector tables, `ADD_ALL_TESTS`.
- **Dependencies:** Deprecated low-level AES (`AES_set_encrypt_key`, `AES_encrypt`), `CRYPTO_cts128_*`, `CRYPTO_nistcts128_*`, `CRYPTO_gcm128_*`, `testutil`.
- **Integration role:** Guards correctness of internal `crypto/modes` logic independent of EVP.
- **Risks:** Static key schedule init is not thread-safe; tightly coupled to exact vector semantics; large static fixtures are maintenance-heavy.
- **Study notes:** Good reference for CTS “tail block” behavior and IV post-conditions; GCM tests include special zero-length and long-IV cases.

### `sources/security/openssl/test/moduleloadtest.c`
- **Purpose:** Tiny executable to load a DSO/module and optionally resolve one symbol.
- **Important symbols/config:** `test_load(path, symbol)`, `SD_INIT` conditional, `simpledynamic.h`.
- **Dependencies:** platform abstraction via `simpledynamic` (`sd_load`, `sd_sym`, `sd_close`), C stdlib.
- **Integration role:** Sanity check for provider/module loadability in test pipelines.
- **Risks:** Very limited diagnostics (`No dynamic loader` / usage); no richer error reporting.
- **Study notes:** Designed to avoid linking anything beyond libc for cleaner loader behavior.

### `sources/security/openssl/test/namemap_internal_test.c`
- **Purpose:** Verifies internal name-to-id mapping and EVP name alias behavior.
- **Important symbols/config:** `ossl_namemap_*`, tests for `EVP_get_digestbyname`, `EVP_get_cipherbyname`, `EVP_*_is_a`, plus memory-failure test.
- **Dependencies:** `internal/namemap.h`, EVP APIs, `testutil` MFAIL framework.
- **Integration role:** Ensures alias canonicalization and fallback path from legacy DB to namemap.
- **Risks:** Uses stored/global namemap in some tests; state pollution possible if ordering changes.
- **Study notes:** Confirms case-insensitive alias merge and that fetched/legacy algorithms honor `is_a` relationships.

### `sources/security/openssl/test/nocache-and-default.cnf`
- **Purpose:** OpenSSL config enabling both `test` and `default` providers.
- **Important symbols/config:** `[provider_sect] test=... default=...`, `test` module path `../test/p_test.so`, `activate = true`.
- **Dependencies:** Runtime provider loader and relative module path resolution.
- **Integration role:** Used in tests that need explicit provider activation with diagnostics on config errors.
- **Risks:** Relative `module` path can break under different working directories/layouts.
- **Study notes:** `config_diagnostics = 1` turns config mistakes into visible failures.

### `sources/security/openssl/test/nodefltctxtest.c`
- **Purpose:** Confirms custom `OSSL_LIB_CTX` usage does not implicitly initialize default libctx/config.
- **Important symbols/config:** `test_no_deflt_ctx_init`, `OPENSSL_INIT_NO_LOAD_CONFIG`, checks `OSSL_PROVIDER_available(NULL, "default"/"null")`.
- **Dependencies:** EVP fetch, provider availability APIs, external config setup (expects `null` provider configured if default ctx loads config).
- **Integration role:** Regression guard for libctx isolation semantics.
- **Risks:** Test validity depends on harness/config preconditions.
- **Study notes:** Key assertion: using non-default ctx should keep default ctx uninitialized until explicitly touched.

### `sources/security/openssl/test/null.cnf`
- **Purpose:** Config that activates only the `null` provider.
- **Important symbols/config:** `[provider_sect] null = null_sect`, `activate = 1`.
- **Dependencies:** Provider config loader.
- **Integration role:** Negative/control config in provider initialization tests.
- **Risks:** If loaded unexpectedly, can block algorithm availability from default provider.
- **Study notes:** Often paired with tests that verify config-loading boundaries.

### `sources/security/openssl/test/ocspapitest.c`
- **Purpose:** Unit tests for OCSP helper APIs, signer discovery, and object lifecycle robustness.
- **Important symbols/config:** `make_dummy_resp`, `test_resp_signer`, `test_access_description`, `test_ocsp_url_svcloc_new`.
- **Dependencies:** OCSP/X509/ASN.1/PEM APIs, external cert+key test files.
- **Integration role:** Validates OCSP signing/signer extraction and catches leak/regression paths.
- **Risks:** Time-based fields (`time(NULL)`) are dynamic; relies on external fixtures from CLI args.
- **Study notes:** Includes edge mutation of `ACCESS_DESCRIPTION->location` to exercise free/replace safety.

### `sources/security/openssl/test/ossl_store_test.c`
- **Purpose:** Broad tests for OSSL_STORE open/search/load paths, including URI schemes and error behavior.
- **Important symbols/config:** `test_store_open`, winstore-specific test, `get_params` + `test_store_get_params`, `OSSL_STORE_attach` error check, `OSSL_STORE_delete(NULL,...)`.
- **Dependencies:** OSSL_STORE, UI, provider/libctx, optional Windows cert store support, CLI options (`--dir`, `--in`, `--sm2`, `--data`).
- **Integration role:** Regression coverage for store loaders and scheme handling.
- **Risks:** Platform-conditional behavior; uses embedded cert bytes for winstore assumptions; path formatting branches (VMS).
- **Study notes:** Explicitly checks that `OSSL_STORE_attach` does not leave misleading “unregistered scheme” errors.

### `sources/security/openssl/test/p_minimal.c`
- **Purpose:** Minimal provider DSO implementing only `OSSL_provider_init` success.
- **Important symbols/config:** `OSSL_provider_init` returns `1` without dispatch table usage.
- **Dependencies:** `<openssl/core.h>`.
- **Integration role:** Baseline “provider can load” fixture.
- **Risks:** No operations exported; only useful for load-path tests.
- **Study notes:** Good template for verifying init signature only.

### `sources/security/openssl/test/p_ossltest.c`
- **Purpose:** Deterministic/fake provider for TLS and provider-path unit tests (digest/cipher/rand).
- **Important symbols/config:** Fake digest finals (`fill_known_data`), fake AES-CBC/GCM/CBC-HMAC-SHA1 implementations, fake CTR-DRBG, `ossltest_query`, provider dispatch table.
- **Dependencies:** Heavy provider internals (`prov/*`), EVP subcalls to default provider, core/provider APIs.
- **Integration role:** Supplies predictable outputs independent of cryptographic correctness to test higher layers.
- **Risks:** Intentionally non-cryptographic behavior can confuse misuse; large code surface with custom padding/TLS logic is brittle.
- **Study notes:** Cipher wrappers often run real EVP then overwrite output with controlled data; GCM tag handling is stubbed to zeros.

### `sources/security/openssl/test/p_test.c`
- **Purpose:** Lightweight provider focused on parameter exchange with core and child-libctx behavior.
- **Important symbols/config:** `p_get_params` keys (`greeting`, `digest-check`, `stop-property-mirror`), core callback wiring, `p_set_error`, `p_teardown`.
- **Dependencies:** Core dispatch funcs, optional linked-libcrypto path via `PROVIDER_INIT_FUNCTION_NAME`, provider availability/fetch APIs.
- **Integration role:** Exercises provider<->core param plumbing, error propagation, and provider inheritance behavior.
- **Risks:** Uses dynamically allocated file/function strings intentionally to catch UAF if core misuses pointers.
- **Study notes:** `no_cache=1` in query operation; provider returns no algorithms, only provider-global behavior.

### `sources/security/openssl/test/packettest.c`
- **Purpose:** Exhaustive unit tests for `PACKET` parsing helpers, including QUIC varint helpers.
- **Important symbols/config:** Many `test_PACKET_*` cases, `smbuf` deterministic pattern, QUIC tests under `!OPENSSL_NO_QUIC`.
- **Dependencies:** `internal/packet_quic.h`, `testutil`.
- **Integration role:** Protects low-level parser primitives used across TLS/QUIC codepaths.
- **Risks:** Edge conditions tightly specified; behavior changes in helpers can break many dependent tests.
- **Study notes:** Covers forward/remaining semantics, prefixed subpackets, copying/dup APIs, and “message start” pointer invariants.

### `sources/security/openssl/test/pairwise_fail_test.c`
- **Purpose:** Validates that keygen pairwise self-test failures in FIPS provider propagate as operation failure.
- **Important symbols/config:** `self_test_on_pairwise_fail` callback corrupts selected self-test phase/type; `--pairwise` selector; per-alg keygen branches.
- **Dependencies:** FIPS provider, self-test callback API, EVP keygen APIs, optional DSA params file.
- **Integration role:** Negative-path compliance/regression test for PCT/PCT_KAT handling.
- **Risks:** Depends on config loading and FIPS availability; branch selection by string prefixes can be fragile.
- **Study notes:** Covers RSA, EC, DSA, EdDSA, ML-DSA, SLH-DSA, ML-KEM failure paths.

### `sources/security/openssl/test/param_build_test.c`
- **Purpose:** Tests `OSSL_PARAM_BLD` creation/merge/dup semantics for public and secure-memory data.
- **Important symbols/config:** `template_public_*`, `template_private_*`, `builder_limit_test`, `builder_merge_test`.
- **Dependencies:** `OSSL_PARAM_BLD`, `OSSL_PARAM_*`, BN APIs, secure malloc APIs.
- **Integration role:** Guards encoding/types/ownership of built parameter arrays.
- **Risks:** Complex cleanup paths; secure-memory-dependent branches are conditional.
- **Study notes:** Confirms zero/positive/negative BN mapping to unsigned/signed param types and secure allocation preservation.

### `sources/security/openssl/test/params_api_test.c`
- **Purpose:** Deep conversion/constructor/modification tests for OSSL_PARAM get/set APIs across integer, real, BN, strings, pointers.
- **Important symbols/config:** `raw_values[]` corpus, `le_copy`, per-type tests (`test_param_int*`, `test_param_bignum*`), construct/merge/dup/clear-free tests.
- **Dependencies:** `openssl/params.h`, BN, endian helpers, testutil.
- **Integration role:** Regression suite for numeric conversion correctness and API contract behavior.
- **Risks:** Endianness-sensitive logic; relies on sentinel `OSSL_PARAM_UNMODIFIED` behavior.
- **Study notes:** Strong reference for widening/narrowing expectations and NULL-data failure semantics by type.

### `sources/security/openssl/test/params_conversion_test.c`
- **Purpose:** Data-driven conversion validation from stanza files for `OSSL_PARAM_get/set_*` cross-type behavior.
- **Important symbols/config:** `PARAM_CONVERSION`, `param_conversion_load_stanza`, `param_conversion_test`, file-driven `run_param_file_tests`.
- **Dependencies:** test stanza parser utilities, `<inttypes.h>` (or disabled).
- **Integration role:** Externalized conversion matrix checks without recompiling test logic.
- **Risks:** Input-file correctness is critical; disabled entirely on platforms lacking inttypes.
- **Study notes:** Explicitly checks invalid conversions produce errors (`ERR_get_error()!=0`) and validates round-trip writes.

### `sources/security/openssl/test/params_test.c`
- **Purpose:** End-to-end simulation of provider/application parameter exchange using both raw and API styles.
- **Important symbols/config:** simulated object fields `p1..p6`, raw/api provider handlers, static and constructed param arrays, `test_case_variant`.
- **Dependencies:** OSSL_PARAM APIs, BN, core headers, testutil.
- **Integration role:** Integration-level check that different producer/consumer styles interoperate.
- **Risks:** Manual raw handling (`strncpy`, buffer sizing) can hide subtle truncation assumptions.
- **Study notes:** Includes `OSSL_PARAM_allocate_from_text` coverage for integer and hex-octet parsing edge cases.

### `sources/security/openssl/test/pathed.cnf`
- **Purpose:** Provider config with explicit module path for test provider and controlled activation flags.
- **Important symbols/config:** `default` active, `legacy` inactive, `test` module path set but inactive.
- **Dependencies:** Provider config loader.
- **Integration role:** Fixture for tests around provider loading/discovery/path resolution without auto-activation.
- **Risks:** Relative path sensitivity.
- **Study notes:** Useful to validate “configured but not active” provider behavior.

### `sources/security/openssl/test/pbelutest.c`
- **Purpose:** Verifies EVP PBE lookup table consistency and ordering.
- **Important symbols/config:** Iterates `EVP_PBE_get`, validates each entry via `EVP_PBE_find`, emits full table on failure.
- **Dependencies:** EVP/OBJ APIs, testutil.
- **Integration role:** Detects broken lookup ordering or registration issues in PBE methods.
- **Risks:** Failure diagnostics rely on NID table integrity and symbol naming availability.
- **Study notes:** Checks monotonic order by `(pbe_type, pbe_nid)` when reporting errors.

### `sources/security/openssl/test/pbetest.c`
- **Purpose:** PKCS#5 PBE interoperability regression test against known ciphertext vectors.
- **Important symbols/config:** `test_pkcs5_pbe`, RC4+MD5 and DES-CBC+SHA1 cases, fixed password/salt/iter/plaintext.
- **Dependencies:** EVP, X509_ALGOR, optional legacy/default providers if autoload config disabled.
- **Integration role:** Confirms deterministic key/IV derivation and encrypt/decrypt compatibility.
- **Risks:** Algorithms may be disabled by build options/providers; provider-loading path differs under `OPENSSL_NO_AUTOLOAD_CONFIG`.
- **Study notes:** Expected outputs pinned to OpenSSL 1.1.1 behavior.

### `sources/security/openssl/test/pem_read_depr_test.c`
- **Purpose:** Tests deprecated PEM read APIs for DH/DSA/RSA objects.
- **Important symbols/config:** `OPENSSL_SUPPRESS_DEPRECATED`, file loader `getfile`, per-object read tests.
- **Dependencies:** Deprecated key APIs (`PEM_read_bio_DHparams`, `...DSA...`, `...RSA...`), data-dir CLI arg.
- **Integration role:** Compatibility guard ensuring deprecated entry points still function in supported builds.
- **Risks:** Conditional compilation by algorithm disables can reduce coverage.
- **Study notes:** Simple existence/load tests; no deep semantic key validation.

### `sources/security/openssl/test/pemtest.c`
- **Purpose:** Tests PEM base64 parsing strictness and selected PEM read edge cases.
- **Important symbols/config:** `test_b64`, `test_invalid` (tab in base64 line), `test_empty_payload`, `test_protected_params`, `test_cert_key_cert`.
- **Dependencies:** BIO/PEM APIs, helper `load_pkey_pem`, input PEM file arg.
- **Integration role:** Guards parser behavior under strict flags and malformed/unsupported payloads.
- **Risks:** Some tests rely on subtle PEM parser rules (`PEM_FLAG_ONLY_B64`, empty payload semantics).
- **Study notes:** Negative tests intentionally assert failure for non-base64 chars, empty cert body, and encrypted PEM parameters parsing.

