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
