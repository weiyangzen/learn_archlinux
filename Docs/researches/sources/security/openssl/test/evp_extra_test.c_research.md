# Research: sources/security/openssl/test/evp_extra_test.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/evp_extra_test.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/evp_extra_test.c/chunk-daab0922a7fd-00001-of-00002_research.md` |
| 2 | 262144-286920 | `Docs/researches/chunks/sources/security/openssl/test/evp_extra_test.c/chunk-daab0922a7fd-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-daab0922a7fd-00001-of-00002`

## `sources/security/openssl/test/evp_extra_test.c` (chunk 1 of 2)  

### Purpose
Large EVP regression/behavior test file covering key import/export, signing/verification, KDF/MAC APIs, provider/property behavior, cipher init/reinit semantics, and known edge/security edge cases.  
This chunk is mostly test vectors, helper utilities, and many test bodies; registration/`main` wiring is not visible yet.

### Important symbols and configuration
- Global test context/state:
  - `testctx`, `testpropq`
  - provider handles: `nullprov`, `deflprov`, `lgcyprov`
- Compile-time feature gates heavily shape coverage:
  - `OPENSSL_SUPPRESS_DEPRECATED`
  - `OPENSSL_NO_*` (`EC`, `DSA`, `DH`, `SM2`, `ECX`, `ML_KEM`, `ML_DSA`, etc.)
  - `STATIC_LEGACY`
- Core fixture structs:
  - `APK_DATA` and arrays `keydata`, `keydata_v2`, `keycheckdata`
  - `EVP_INIT_TEST_st`, `EVP_RESET_TEST_st`, cipher test tables
- Notable helpers:
  - `load_example_key()`, algorithm-specific key loaders
  - `make_key_fromdata()`, `test_selection()`
  - ML helpers: `load_ml_key()`, `store_ml_key()`, `ml_kem_seed_to_priv()`
  - Cipher test scaffolding for init order/reinit/tag/IV behavior

### Dependencies
- Public OpenSSL EVP/provider stack: `evp.h`, `kdf.h`, `encoder/decoder`, `provider`, `core_names`, `params`, etc.
- Legacy/low-level APIs (intentionally): `RSA_METHOD`, `DSA_METHOD`, `EC_KEY`, `EVP_PKEY_assign_*`.
- OpenSSL internal/test infra:
  - `testutil.h`, `internal/nelem.h`, `internal/sizes.h`
  - fake providers: `fake_rsaprov.h`, `fake_pipelineprov.h`
  - optional predefined param helpers for DH/DSA.

### Integration role
- Acts as an expansive conformance + regression suite for EVP behavior across:
  - provider-backed and legacy code paths,
  - property queries / default properties,
  - keymgmt selection semantics,
  - streaming and one-shot sign/verify/encrypt/decrypt APIs,
  - AEAD state transitions and IV/key update safety.
- Includes explicit checks for prior bug classes (e.g., CVE-2023-5363-related IV/key length transition behavior).

### Key risk areas surfaced by this chunk
- **High brittleness from hardcoded expected lengths/bytes** (especially ML-* and AEAD vectors): upstream algorithm/provider output-format shifts can break tests.
- **Behavior split by provider/legacy and compile flags** can hide regressions when CI matrix lacks variants.
- **Deprecated API dependence** is intentional but increases maintenance burden as legacy paths evolve.
- **Very broad monolithic file**: difficult locality for failures; regression triage cost is high.
- **Partial chunk ends mid-function** (`test_evp_cipher_pipeline`), so full control flow/registration and cleanup guarantees aren’t fully visible yet.

### Study notes for next chunk
- Confirm how tests are registered (`ADD_TEST`/`ADD_ALL_TESTS`) and which are skipped by provider/context conditions.
- Trace remaining half for:
  - completion of pipeline cipher tests,
  - setup/teardown of providers and `testctx`,
  - any additional negative tests/security regressions.
- Map tests into categories (keymgmt, digest/sign, asymmetric cipher, symmetric cipher, KDF/MAC) to make failures easier to route.

### Chunk 2: `chunk-daab0922a7fd-00002-of-00002`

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
