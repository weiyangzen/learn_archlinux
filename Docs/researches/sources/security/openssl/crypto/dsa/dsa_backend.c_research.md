# Research: sources/security/openssl/crypto/dsa/dsa_backend.c

Source group: `group-026854-19cc9ef76cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/dsa/build.info`
- **Purpose:** Build manifest wiring DSA sources into `libcrypto` and FIPS provider archive.
- **Important config:**  
  - `LIBS=../../libcrypto` ties module to libcrypto target.  
  - `$COMMON` groups core runtime files shared by legacy and provider-facing paths.  
  - `SOURCE[../../libcrypto]` adds ASN.1, error strings, method, print helpers.  
  - `IF[{- !$disabled{'deprecated-0.9.8'} -}]` conditionally includes deprecated wrapper `dsa_depr.c`.  
  - `SOURCE[../../providers/libfips.a]=$COMMON` limits FIPS-side compilation set.
- **Dependencies/integration:** Controls which DSA code is reachable from legacy EVP/ASN.1 vs provider/FIPS code paths.
- **Risks:** Build-time feature flags can silently drop deprecated symbols; mismatched source sets between `libcrypto` and FIPS archive can cause behavior divergence.
- **Study notes:** This file is the quickest map of “what exists where” before reading implementation files.

### `sources/security/openssl/crypto/dsa/dsa_ameth.c`
- **Purpose:** Legacy `EVP_PKEY_ASN1_METHOD` bridge for DSA key encode/decode, print, compare, parameter handling, and provider import/export interop.
- **Important symbols:** `dsa_pub_decode/encode`, `dsa_priv_decode/encode`, `dsa_param_decode/encode`, `dsa_sig_print`, `dsa_pkey_export_to`, `dsa_pkey_import_from`, `ossl_dsa_asn1_meths`.
- **Dependencies:** X.509/PKCS#8 ASN.1 APIs, BIGNUM conversion, FFC helpers, OSSL_PARAM builder/importer, `ossl_dsa_key_from_pkcs8`, `ossl_dsa_dup`.
- **Integration role:** Central legacy EVP key plumbing; also converts legacy `DSA*` objects to provider-style param arrays for keymgmt import.
- **Risks:**  
  - Multiple manual ownership handoffs (`set0`, allocated ASN.1 blobs) are error-prone.  
  - Accepts `V_ASN1_NULL/UNDEF` parameter cases, so partial-key states are possible.  
  - Depends on `dirty_cnt` correctness for cache/invalidation semantics.
- **Study notes:** Read alongside `evp_pkey` ASN.1 dispatch and provider keymgmt import routines to understand legacy-provider boundary.

### `sources/security/openssl/crypto/dsa/dsa_asn1.c`
- **Purpose:** ASN.1 template definitions and encode/decode glue for DSA private key, public key, and parameter structures.
- **Important symbols:** `ASN1_SEQUENCE_cb(DSAPrivateKey|DSAparams|DSAPublicKey)`, `dsa_cb`, `IMPLEMENT_ASN1_ENCODE_FUNCTIONS_fname`, `DSAparams_dup`.
- **Dependencies:** OpenSSL ASN.1 template macros, `dsa_local.h` object layout.
- **Integration role:** Canonical DER serialization/deserialization backend used by higher-level key I/O code.
- **Risks:** Tight coupling to internal struct fields (`params.p/q/g`, `pub_key`, `priv_key`); struct layout changes require ASN.1 template updates.
- **Study notes:** `dsa_cb` overrides new/free to ensure `DSA_new/DSA_free` semantics are preserved during ASN.1 object lifecycle.

### `sources/security/openssl/crypto/dsa/dsa_backend.c`
- **Purpose:** Shared backend helpers used by both legacy ASN.1 methods and provider implementations.
- **Important symbols:** `ossl_dsa_key_fromdata`, `ossl_dsa_is_foreign`, `ossl_dsa_dup`, `ossl_dsa_key_from_pkcs8` (non-FIPS).
- **Dependencies:** OSSL_PARAM extraction, `DSA_set0_key`, FFC param copy, method detection (`DSA_OpenSSL`), ASN.1 PKCS#8/X509 decode, BN math.
- **Integration role:** Normalizes import/duplication behavior so legacy and provider paths can reuse core key material logic.
- **Risks:**  
  - Foreign method keys are intentionally non-duplicable (`ossl_dsa_is_foreign`), which can surprise callers.  
  - PKCS#8 path recomputes public key from private key and params; malformed inputs trigger decode failures with shared error bucket.
- **Study notes:** This file is the best place to understand “key material ingestion” independent of frontend API layer.

### `sources/security/openssl/crypto/dsa/dsa_check.c`
- **Purpose:** DSA parameter/key validation and pairwise consistency checks using FFC validation primitives.
- **Important symbols:** `ossl_dsa_check_params`, `ossl_dsa_check_pub_key`, `ossl_dsa_check_pub_key_partial`, `ossl_dsa_check_priv_key`, `ossl_dsa_check_pairwise`, `dsa_precheck_params`.
- **Dependencies:** BN size checks, `OPENSSL_DSA_MAX_MODULUS_BITS`, FFC validate functions, public-key regeneration helper.
- **Integration role:** Used by key generation/import/verification flows to enforce DSA domain/key correctness and SP800-56A-style checks.
- **Risks:** Quick vs full validation has different assurance levels; full path may depend on seed availability in non-FIPS contexts.
- **Study notes:** Track `ret` bitfields (`FFC_CHECK_*`) to interpret why validation failed.

### `sources/security/openssl/crypto/dsa/dsa_depr.c`
- **Purpose:** Deprecated compatibility wrapper for old `DSA_generate_parameters` API.
- **Important symbols:** `DSA_generate_parameters` wraps `DSA_generate_parameters_ex` using `BN_GENCB_set_old`.
- **Dependencies:** Legacy callback model, `DSA_new/free`, BN callback allocation.
- **Integration role:** Preserves ABI/API behavior for old applications when deprecated support is enabled.
- **Risks:** Legacy callback semantics and old parameter-generation behavior can differ from modern expectations; only compiled under conditional build flag.
- **Study notes:** Minimal logic; mostly transition shim.

### `sources/security/openssl/crypto/dsa/dsa_err.c`
- **Purpose:** Generated DSA reason-code string table loader.
- **Important symbols:** `DSA_str_reasons[]`, `ossl_err_load_DSA_strings`.
- **Dependencies:** ERR subsystem, `openssl/dsaerr.h`, compile guards `OPENSSL_NO_DSA` and `OPENSSL_NO_ERR`.
- **Integration role:** Maps numeric DSA error reasons to readable diagnostics.
- **Risks:** Generated file; manual edits will be overwritten. Missing load path reduces debuggability.
- **Study notes:** Useful for interpreting `ERR_raise(ERR_LIB_DSA, ...)` calls in adjacent files.

### `sources/security/openssl/crypto/dsa/dsa_gen.c`
- **Purpose:** DSA domain parameter generation entry points (modern internal plus legacy public API).
- **Important symbols:** `ossl_dsa_generate_ffc_parameters`, `DSA_generate_parameters_ex` (non-FIPS).
- **Dependencies:** FFC parameter generators for FIPS 186-2 / 186-4, optional method override `dsa->meth->dsa_paramgen`.
- **Integration role:** Feeds valid `p,q,g` into later keygen/sign/verify operations.
- **Risks:** Algorithm selection depends on bit/seed heuristics for legacy path (`bits < 2048 && seed_len <= 20`), which may preserve old behavior rather than strongest default.
- **Study notes:** `dirty_cnt++` on successful generation is part of cross-layer mutation tracking.

### `sources/security/openssl/crypto/dsa/dsa_key.c`
- **Purpose:** DSA keypair generation and public-key derivation, with extra FIPS pairwise/KAT checks in module mode.
- **Important symbols:** `DSA_generate_key`, `ossl_dsa_generate_public_key`, internal `dsa_keygen`, FIPS-only `dsa_keygen_pairwise_test` and `dsa_keygen_knownanswer_test`.
- **Dependencies:** FFC private-key generation, BN const-time operations, self-test framework (`OSSL_SELF_TEST`), provider common error-state API.
- **Integration role:** Produces operational DSA keypairs and enforces FIPS post-generation assurances when required.
- **Risks:**  
  - Requires valid params; only partial param validation done before keygen.  
  - FIPS self-test failure wipes generated keys and sets module error state.
- **Study notes:** `MIN_STRENGTH` differs between FIPS and non-FIPS builds (112 vs 80).

### `sources/security/openssl/crypto/dsa/dsa_lib.c`
- **Purpose:** Core DSA object lifecycle, reference counting, method binding, getters/setters, and param/key mutators.
- **Important symbols:** `dsa_new_intern`, `DSA_new[_method]`, `ossl_dsa_new`, `DSA_free`, `DSA_up_ref`, `DSA_set0_pqg`, `DSA_set0_key`, `DSA_get0_*`, `ossl_dsa_ffc_params_fromdata`.
- **Dependencies:** Refcount/thread lock APIs, ex-data (non-FIPS), FFC parameter helpers, default method provider.
- **Integration role:** Foundational object model used by all DSA operations, including legacy method dispatch.
- **Risks:**  
  - Manual ownership transfers (`set0`) can leak/double-free if misused by callers.  
  - Behavior differs in FIPS vs non-FIPS (ex_data, some method mutability).
- **Study notes:** `dirty_cnt` increments on mutable operations; this is critical for provider cache coherence and export tracking.

### `sources/security/openssl/crypto/dsa/dsa_local.h`
- **Purpose:** Internal DSA data structure and method vtable definitions.
- **Important symbols:** `struct dsa_st`, `struct DSA_SIG_st`, `struct dsa_method`, `ossl_dsa_do_sign_int` prototype.
- **Dependencies:** `openssl/dsa.h`, refcount, FFC internals.
- **Integration role:** Private contract shared by all `crypto/dsa/*.c` implementation units.
- **Risks:** Internal ABI is tightly coupled; field/order assumptions exist in ASN.1 and method code.
- **Study notes:** `dirty_cnt` and `libctx` fields explain how legacy objects interact with provider-era mechanisms.

### `sources/security/openssl/crypto/dsa/dsa_meth.c`
- **Purpose:** Deprecated 3.0-era APIs for creating/configuring custom `DSA_METHOD` objects.
- **Important symbols:** `DSA_meth_new/free/dup`, getter/setter family for sign/verify/mod-exp/init/finish/paramgen/keygen/app_data/flags/name.
- **Dependencies:** Memory allocators, `dsa_local.h`, guarded by `OPENSSL_NO_DEPRECATED_3_0`.
- **Integration role:** Legacy extensibility path for alternative DSA engines/methods.
- **Risks:** Custom method hooks can bypass modern provider controls and increase attack surface if misimplemented.
- **Study notes:** Pure boilerplate accessor layer; behavior quality depends entirely on supplied callbacks.

### `sources/security/openssl/crypto/dsa/dsa_ossl.c`
- **Purpose:** Default OpenSSL DSA method implementation for signing, verify, setup, init/finish, and default-method registration.
- **Important symbols:** `openssl_dsa_meth`, `DSA_get_default_method`, `DSA_OpenSSL`, `ossl_dsa_do_sign_int`, `dsa_sign_setup`, `dsa_do_verify`, `dsa_mod_inverse_fermat`.
- **Dependencies:** BN arithmetic, montgomery context caching, deterministic nonce helper (RFC6979 path when enabled), fixed-top nonce generation, method callbacks.
- **Integration role:** Main cryptographic engine behind DSA operations unless overridden by custom methods.
- **Risks:**  
  - Sensitive constant-time and blinding logic is complex; subtle regressions are high impact.  
  - Retry logic for zero `r/s` bounded by `MAX_DSA_SIGN_RETRIES`.  
  - Verify accepts only q sizes {160,224,256} and enforces DER-validated signature components via upstream path.
- **Study notes:** Includes explicit side-channel hardening strategies (blinding, constant-time flags, fixed-length exponent trick).

### `sources/security/openssl/crypto/dsa/dsa_prn.c`
- **Purpose:** Human-readable DSA/DSA-params print helpers (BIO/FILE variants).
- **Important symbols:** `DSA_print_fp`, `DSAparams_print_fp`, `DSA_print`, `DSAparams_print`.
- **Dependencies:** BIO file wrappers, EVP_PKEY print machinery.
- **Integration role:** Debugging/inspection utilities that route through EVP print functions rather than bespoke formatting.
- **Risks:** Output may expose private key material when using private-key print path; caller must control destination.
- **Study notes:** Lightweight wrappers; real formatting logic is in EVP/ASN.1 method print callbacks.

### `sources/security/openssl/crypto/dsa/dsa_sign.c`
- **Purpose:** Public DSA signing API wrappers, DSA signature object lifecycle, DER encode/decode, and high-level sign/verify entry points.
- **Important symbols:** `DSA_do_sign`, `DSA_sign_setup` (deprecated), `DSA_SIG_new/free/get0/set0`, `d2i_DSA_SIG`, `i2d_DSA_SIG`, `DSA_size`, `ossl_dsa_sign_int`, `DSA_sign`, `DSA_verify`.
- **Dependencies:** Method dispatch, DER codec helpers (`ossl_encode_der_dsa_sig` / `ossl_decode_der_dsa_sig`), packet writer, memory cleanse free.
- **Integration role:** Bridges application-facing API calls to method/provider-aware internals, including strict DER canonicalization check in verify.
- **Risks:**  
  - `DSA_verify` rejects non-canonical/trailing-garbage signatures by re-encoding and comparing.  
  - Sign path chooses legacy method or internal fast path based on `libctx` + default method identity.
- **Study notes:** Good file for understanding API compatibility behavior during provider transition.

### `sources/security/openssl/crypto/dsa/dsa_vrf.c`
- **Purpose:** Thin wrapper exposing `DSA_do_verify` via method table dispatch.
- **Important symbols:** `DSA_do_verify`.
- **Dependencies:** `dsa_local.h` method vtable (`dsa->meth->dsa_do_verify`).
- **Integration role:** Keeps verify dispatch parallel to sign dispatch architecture.
- **Risks:** Minimal local logic; correctness depends on active `DSA_METHOD` implementation.
- **Study notes:** Useful only as dispatch entry; real verify math is in `dsa_ossl.c` (or custom method).

