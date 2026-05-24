# Research: sources/security/openssl/crypto/dh/dh_group_params.c

Source group: `group-026853-955741d52ecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/dh/build.info`
- **Purpose:** Declares DH compilation units and how they are linked into `libcrypto` and FIPS provider archive.
- **Important symbols/configuration:**  
  - `LIBS=../../libcrypto`  
  - `$COMMON` shared list (`dh_lib.c`, `dh_key.c`, `dh_group_params.c`, `dh_check.c`, `dh_backend.c`, `dh_gen.c`, `dh_kdf.c`)  
  - `dh_depr.c` included only when `deprecated-0.9.8` is not disabled.
- **Dependencies:** OpenSSL build system conditionals (`IF[{- ... -}]`), provider split (`../../providers/libfips.a`).
- **Integration role:** Central wiring for legacy EVP ASN.1 path + provider/FIPS-shared DH core.
- **Risks:** Build-time feature toggles can silently remove deprecated wrapper behavior.
- **Study notes:** Track which files are in `$COMMON`; those are the cross-boundary “source of truth” for both libcrypto and FIPS provider static archive.

## `sources/security/openssl/crypto/dh/dh_ameth.c`
- **Purpose:** EVP_PKEY ASN.1 method glue for DH/DHX: decode/encode keys/params, print, compare, checks, export/import bridge to provider keymgmt.
- **Important symbols/configuration:**  
  - `ossl_dh_asn1_meth`, `ossl_dhx_asn1_meth`  
  - `d2i_dhp()`/`i2d_dhp()` choose PKCS#3 vs X9.42 format via `pkey->ameth`  
  - `dh_pkey_export_to()`, `dh_pkey_import_from[_type]()` for provider transition  
  - `dirty_cnt` surfaced via `dh_pkey_dirty_cnt`.
- **Dependencies:** X509/PKCS8 ASN.1 APIs, BN conversion, FFC helpers, DH backend import/export helpers, EVP internals.
- **Integration role:** Legacy `EVP_PKEY_ASN1_METHOD` path for serialization and interop with newer provider keymgmt.
- **Risks:**  
  - Format choice depends on `ameth` identity; misbinding could encode/decode wrong structure.  
  - Legacy direct struct field access (`dh->pub_key`) remains sensitive.  
  - TLS ctrl paths only for legacy keys.
- **Study notes:** This file is the key “bridge seam” between old ASN.1 method stack and provider parameterized key objects.

## `sources/security/openssl/crypto/dh/dh_asn1.c`
- **Purpose:** ASN.1 templates and encode/decode logic for DH params (PKCS#3) and DHX params (X9.42).
- **Important symbols/configuration:**  
  - `ASN1_SEQUENCE_cb(DHparams, dh_cb)` with custom `dh_cb` for allocation/free/post-decode normalization  
  - `d2i_DHxparams()` / `i2d_DHxparams()` converting internal X9.42 struct <-> `DH`.
- **Dependencies:** ASN.1 template macros, `FFC_PARAMS`, named-group cache helper.
- **Integration role:** Canonical parsing/serialization layer consumed by `dh_ameth.c` and PKCS#8 decode in backend.
- **Risks:** Ownership transfer is delicate (`DH_set0_pqg`, freeing temporary fields); mistakes can become leaks or double-frees.
- **Study notes:** `dh_cb` is important: it enforces DH type flags and increments `dirty_cnt` after decode.

## `sources/security/openssl/crypto/dh/dh_backend.c`
- **Purpose:** Shared backend helpers used by legacy and provider implementations for DH param/key import/export/duplication.
- **Important symbols/configuration:**  
  - `ossl_dh_params_fromdata()`, `ossl_dh_key_fromdata()`  
  - `ossl_dh_params_todata()`, `ossl_dh_key_todata()`  
  - `ossl_dh_dup()` selection-driven clone  
  - non-FIPS `ossl_dh_key_from_pkcs8()`.
- **Dependencies:** `OSSL_PARAM` APIs, FFC conversion helpers, PKCS8/X509 ASN.1 in non-FIPS, `DH_OpenSSL()` method checks.
- **Integration role:** Normalizes param/key marshaling between legacy object model and provider keymgmt data model.
- **Risks:**  
  - Foreign DH method objects are intentionally non-duplicable (`ossl_dh_is_foreign`).  
  - `include_private` handling must stay strict to avoid accidental private-key export/import.
- **Study notes:** This is the reusable conversion layer; provider migration work should start here.

## `sources/security/openssl/crypto/dh/dh_check.c`
- **Purpose:** DH parameter/public/private/pairwise validation with separate FIPS vs non-FIPS behavior.
- **Important symbols/configuration:**  
  - `DH_check_params[_ex]`, `DH_check[_ex]`, `DH_check_pub_key[_ex]`  
  - `ossl_dh_check_pub_key_partial()`, `ossl_dh_check_priv_key()`, `ossl_dh_check_pairwise()`  
  - hard limits: `OPENSSL_DH_CHECK_MAX_MODULUS_BITS`.
- **Dependencies:** BN primality/modexp/division, FFC validators, self-test framework in pairwise check.
- **Integration role:** Security gate for key/parameter acceptance across API surfaces.
- **Risks:**  
  - Non-FIPS and FIPS paths differ materially; behavior divergence is expected.  
  - Large-modulus short-circuit intentionally returns specific error flags.
- **Study notes:** Public key validation uses full vs partial variants; partial is specifically for ephemeral/safe-prime contexts.

## `sources/security/openssl/crypto/dh/dh_depr.c`
- **Purpose:** Deprecated compatibility wrapper for legacy `DH_generate_parameters`.
- **Important symbols/configuration:** `DH_generate_parameters()` adapts old callback style via `BN_GENCB_set_old`.
- **Dependencies:** `DH_generate_parameters_ex`, BN callback wrapper.
- **Integration role:** Legacy API continuity only.
- **Risks:** Minimal logic, but old callback conventions can confuse modern callers.
- **Study notes:** Presence is controlled by build flag in `build.info`.

## `sources/security/openssl/crypto/dh/dh_err.c`
- **Purpose:** DH error reason string table and loader.
- **Important symbols/configuration:** `DH_str_reasons[]`, `ossl_err_load_DH_strings()`.
- **Dependencies:** OpenSSL ERR subsystem; generated by `util/mkerr.pl`.
- **Integration role:** Maps internal reason codes to human-readable diagnostics.
- **Risks:** Generated file; manual edits should be avoided.
- **Study notes:** Useful reference for all DH failure modes raised in other files.

## `sources/security/openssl/crypto/dh/dh_gen.c`
- **Purpose:** DH domain parameter generation (safe-prime/named-group/FIPS186 paths).
- **Important symbols/configuration:**  
  - `DH_generate_parameters_ex()` FIPS vs non-FIPS split  
  - `ossl_dh_generate_ffc_parameters()`  
  - `ossl_dh_get_named_group_uid_from_size()` mapping 2048..8192 to RFC7919 FFDHE groups  
  - non-FIPS `dh_builtin_genparams()` safe-prime generation rules.
- **Dependencies:** FFC generation helpers, BN prime generation, security-bit computation.
- **Integration role:** Supplies domain parameters for subsequent key generation and validation.
- **Risks:**  
  - Generator/size constraints are strict; wrong inputs fail hard.  
  - FIPS mode only allows named-group style via generator=2 path.
- **Study notes:** `ret->length` derivation aligns with RFC7919-style private length guidance.

## `sources/security/openssl/crypto/dh/dh_group_params.c`
- **Purpose:** Named DH group creation/cache/matching (RFC7919/RFC3526 style groups).
- **Important symbols/configuration:**  
  - `ossl_dh_new_by_nid_ex()`, `DH_new_by_nid()`  
  - `ossl_dh_cache_named_group()`  
  - `ossl_dh_is_named_safe_prime_group()`, `DH_get_nid()`.
- **Dependencies:** FFC named-group registry/mapping helpers.
- **Integration role:** Connects raw `(p,q,g)` parameters with stable group IDs and default keylength metadata.
- **Risks:** Cache mutation can update `q` pointer and `dirty_cnt`; callers must treat `DH` as mutable metadata-wise.
- **Study notes:** Group ID > 3 check excludes RFC5114 non-safe-prime groups by design.

## `sources/security/openssl/crypto/dh/dh_kdf.c`
- **Purpose:** DH shared-secret KDF helpers for X9.42 ASN.1 KDF.
- **Important symbols/configuration:**  
  - `ossl_dh_kdf_X9_42_asn1()` provider-based `EVP_KDF` flow with params (`digest`, `key`, optional `ukm`, `cek_alg`)  
  - non-FIPS wrapper `DH_KDF_X9_42()` translates `ASN1_OBJECT` -> algorithm name.
- **Dependencies:** EVP_KDF fetch/derive, provider/libctx lookup, OSSL_PARAM construction.
- **Integration role:** Post-DH keying material derivation for standards-based key wrapping/content-encryption contexts.
- **Risks:** Depends on KDF availability in provider/property query; unsupported digest/provider combos can fail at fetch/derive.
- **Study notes:** This is already provider-native, unlike many legacy DH entry points.

## `sources/security/openssl/crypto/dh/dh_key.c`
- **Purpose:** Core DH key generation and shared-secret computation; includes TLS formatting helpers.
- **Important symbols/configuration:**  
  - `ossl_dh_compute_key()` constant-time modular exponentiation path and invalid-secret checks  
  - `DH_compute_key()` legacy unpadded output (non-constant-time unpadding warning)  
  - `DH_compute_key_padded()` fixed-length output  
  - `generate_key()`, `ossl_dh_generate_public_key()`  
  - TLS helpers: `ossl_dh_buf2key()`, `ossl_dh_key2buf()`.
- **Dependencies:** BN/BN_MONT, FFC private-key generation/validation, method dispatch (`DH_METHOD`), RFC8446 public key formatting checks.
- **Integration role:** Cryptographic hot path for DH agreement and keypair material creation.
- **Risks:**  
  - Legacy `DH_compute_key()` leaks padding length patterns by design.  
  - Parameter-size and subgroup checks are critical; bypass would be dangerous.
- **Study notes:** Distinguish internal padded secret primitive (`ossl_dh_compute_key`) from legacy API compatibility wrappers.

## `sources/security/openssl/crypto/dh/dh_lib.c`
- **Purpose:** DH object lifecycle, refcounting, accessor/mutator APIs, default method plumbing.
- **Important symbols/configuration:**  
  - Constructors: `dh_new_intern`, `ossl_dh_new_ex`, `DH_new[_method]`  
  - Destruction/ref: `DH_free`, `DH_up_ref`  
  - setters/getters for `pqg`, keys, flags, length, libctx  
  - `DH_set0_pqg()` triggers named-group cache + `dirty_cnt`.
- **Dependencies:** OpenSSL thread/refcount/ex_data infra, FFC params init/cleanup, method hooks.
- **Integration role:** Base object model used by all other DH modules.
- **Risks:** Mutators increment `dirty_cnt`; missing this in future edits could break provider sync/cache invalidation behavior.
- **Study notes:** `DH_set0_key` clears/replaces existing values; ownership transfer semantics are central.

## `sources/security/openssl/crypto/dh/dh_local.h`
- **Purpose:** Internal DH struct and method definitions.
- **Important symbols/configuration:**  
  - `struct dh_st` fields: `FFC_PARAMS params`, `length`, `pub_key`, `priv_key`, method, lock, `dirty_cnt`  
  - `struct dh_method` callbacks: generate/compute/modexp/init/finish/generate_params  
  - `DH_MIN_MODULUS_BITS` set to `512`.
- **Dependencies:** public `openssl/dh.h`, internal refcount + FFC headers.
- **Integration role:** Internal contract across DH C modules.
- **Risks:** ABI-sensitive internal layout for intra-library code; direct field access appears in many files.
- **Study notes:** `dirty_cnt` is explicit provider-coherency signal whenever key material/params change.

## `sources/security/openssl/crypto/dh/dh_meth.c`
- **Purpose:** API for creating/duplicating/configuring custom `DH_METHOD` implementations.
- **Important symbols/configuration:** `DH_meth_new/free/dup`, getter/setter family for callbacks, flags, app_data, name.
- **Dependencies:** Memory allocation + `openssl/err.h` (minimal logic).
- **Integration role:** Extensibility point for legacy custom DH backends.
- **Risks:** Function-pointer misconfiguration can break security properties (e.g., non-constant-time compute).
- **Study notes:** Mostly thin boilerplate; real behavior is defined by supplied callbacks.

## `sources/security/openssl/crypto/dh/dh_prn.c`
- **Purpose:** stdio convenience wrapper for printing DH params.
- **Important symbols/configuration:** `DHparams_print_fp()` -> `BIO_s_file()` -> `DHparams_print()`.
- **Dependencies:** BIO and core print path from `dh_ameth.c`.
- **Integration role:** Legacy user-facing diagnostics helper.
- **Risks:** None significant beyond stdio availability (`OPENSSL_NO_STDIO` guard).
- **Study notes:** Formatting semantics live elsewhere (`do_dh_print`).

## `sources/security/openssl/crypto/dh/dh_rfc5114.c`
- **Purpose:** Constructors for RFC5114 fixed DH parameter sets.
- **Important symbols/configuration:** macro-generated `DH_get_1024_160`, `DH_get_2048_224`, `DH_get_2048_256`.
- **Dependencies:** Static BN constants from `crypto/bn_dh.h`, `DH_new`, `BN_dup`.
- **Integration role:** Legacy predefined groups (non-safe-prime category referenced elsewhere).
- **Risks:** Explicitly duplicates BNs to avoid freeing static constants; any deviation would cause memory safety issues.
- **Study notes:** `dh_group_params.c` logic intentionally treats these differently (`id=1..3` excluded from safe-prime test).

