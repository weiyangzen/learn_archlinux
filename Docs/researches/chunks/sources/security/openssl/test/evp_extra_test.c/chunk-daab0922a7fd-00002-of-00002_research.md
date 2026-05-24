### `sources/security/openssl/test/evp_extra_test.c` (chunk `daab0922a7fd-00002-of-00002`)

**Purpose**
- This tail section focuses on EVP regression/compat tests for:
  - Cipher pipeline AEAD encrypt/decrypt parity vs non-pipeline EVP calls.
  - Legacy low-level method hook behavior (RSA/DSA/EC/DH) when provider-based APIs are active.
  - Test registration and provider/libctx setup in `setup_tests()` and cleanup in `cleanup_tests()`.

**Important symbols and configuration**
- Pipeline AEAD test path:
  - `EVP_CipherPipelineEncryptInit`, `EVP_CipherPipelineUpdate`, `EVP_CipherPipelineFinal`
  - `OSSL_CIPHER_PARAM_PIPELINE_AEAD_TAG` (pipeline tag array)
  - Cross-check against `EVP_EncryptInit/Update/Final_ex` + `OSSL_CIPHER_PARAM_AEAD_TAG`.
- Legacy-method hit counters:
  - `sign_hits`, `encap_hits`, `flen_ne_ret_hits`, `compute_key_hits`.
  - Method overrides like `tst_rsa_priv_enc`, `tst_rsa_pub_enc`, `tst_dsa_sign`, `tst_ec_sign`, `tst_dh_compute_key`.
- Compatibility tests gated by `#ifndef OPENSSL_NO_DEPRECATED_3_0` and algo-specific `OPENSSL_NO_*` guards.
- Context/provider options:
  - `OPT_CONTEXT` creates alternate `OSSL_LIB_CTX`, loads `null` in default ctx and `default`/`legacy` in test ctx.
  - `OPT_CONFIG_FILE` delegates libctx/provider config via `test_get_libctx(...)`.
  - `nullprov` short-circuits low-level-method tests (non-default context unsupported there).

**Dependencies**
- EVP high-level APIs (`EVP_PKEY_*`, digest sign/verify, cipher init/update/final, KEM encapsulate).
- Deprecated low-level key-method APIs (`RSA_METHOD`, `DSA_METHOD`, `EC_KEY_METHOD`, `DH_METHOD`).
- Provider framework (`OSSL_PROVIDER_load/unload`, `OSSL_LIB_CTX`).
- OpenSSL test harness macros/utilities (`TEST_*`, `ADD_TEST`, `ADD_ALL_TESTS`, `opt_next`, `OPTION_CHOICE`).

**Integration role**
- Registers a large matrix of EVP and key-management tests, including CVE regression cases and pipeline coverage.
- Acts as a bridge test ensuring legacy method overrides still fire under modern provider-backed flows.
- Verifies failure paths for RSA KEM encapsulation when low-level `pub_enc` misbehaves (`-1` or wrong return length).

**Risks / brittle areas**
- Heavy reliance on deprecated internals; behavior may diverge as legacy paths are phased out.
- Global counters/state (`*_hits`, `*_ex_idx`) can be fragile if tests are reordered/parallelized.
- Provider-context assumptions are explicit; low-level-method tests are skipped for non-default libctx.
- Memory/resource cleanup is manual across many branches; correctness depends on consistent `goto err` patterns.

**Study notes**
- Read this with two lenses: API-equivalence testing (pipeline vs standard EVP) and compatibility-contract testing (legacy hooks still honored).
- Trace `setup_tests()` to understand compile-time feature gating and exact test surface.
- For future changes, validate both success-path parity and failure-path hit counters; these tests encode subtle contract expectations.
