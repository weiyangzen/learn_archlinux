# Research: sources/security/openssl/providers/common/securitycheck_default.c

Source group: `group-027033-79b45b61d70a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/providers/common/bio_prov.c`
- **Purpose:** Provider-side BIO bridge that captures BIO upcalls from core dispatch and exposes thin wrappers (`ossl_prov_bio_*`) plus a non-FIPS adapter from `OSSL_CORE_BIO*` to OpenSSL `BIO*`.
- **Important symbols/config:** Static function pointers (`c_bio_new_file`, `c_bio_read_ex`, etc.) initialized by `ossl_prov_bio_from_dispatch`; `#ifndef FIPS_MODULE` excludes direct BIO method wiring in FIPS builds.
- **Dependencies:** `openssl/core_dispatch.h`, internal provider BIO APIs (`prov/bio.h`), OpenSSL BIO method APIs (`BIO_meth_*`, `BIO_new`, `BIO_set_data`).
- **Integration role:** Core helper used by providers to perform I/O through core-owned BIO callbacks and to wrap core BIO handles for code paths expecting regular `BIO`.
- **Risks:** Global static callback storage implies process-global state and possible initialization ordering/thread-safety assumptions; wrappers return mixed sentinel values (`NULL`, `0`, `-1`) that callers must handle correctly.
- **Study notes:** `ossl_bio_new_from_core_bio()` up-refs `corebio` before attaching; `bio_core_free()` drops that ref via `ossl_prov_bio_free()`.

## `sources/security/openssl/providers/common/build.info`
- **Purpose:** Build manifest for `providers/common`, defining archive membership and FIPS/default/legacy variants.
- **Important symbols/config:** `$FIPSCOMMON` aggregate includes `provider_util.c`, `capabilities.c`, `bio_prov.c`, `digest_to_nid.c`, `securitycheck.c`, `provider_seeding.c`; conditional `IF[{- !$disabled{module} && !$disabled{shared} -}]` adds `provider_util.c` to `liblegacy.a`.
- **Dependencies:** OpenSSL build-system variables and conditionals.
- **Integration role:** Controls which common provider sources land in `libdefault.a`, `libfips.a`, and `liblegacy.a`, so it directly shapes feature availability per provider.
- **Risks:** Misclassification here can create provider feature drift (e.g., missing capability reporting or security checks in one archive).
- **Study notes:** `securitycheck_default.c` and `securitycheck_fips.c` are split by archive target, while shared logic stays in `securitycheck.c`.

## `sources/security/openssl/providers/common/capabilities.c`
- **Purpose:** Implements provider capability enumeration for `"TLS-GROUP"` and `"TLS-SIGALG"` via callback-delivered `OSSL_PARAM` sets.
- **Important symbols/config:** `group_list[]` (fixed index constants), `TLS_GROUP_ENTRY` macro, `param_group_list`; `sigalg_constants_list[]`, `TLS_SIGALG_ENTRY`, `param_sigalg_list`; heavy use of compile-time guards (`OPENSSL_NO_EC`, `OPENSSL_NO_DH`, `OPENSSL_NO_ML_KEM`, `FIPS_MODULE`, etc.).
- **Dependencies:** Core/provider headers (`core_dispatch`, `core_names`, `params`), TLS constants (`prov_ssl.h`, `tlsgroups`, `tlssigalgs`), ML-KEM security bits (`crypto/ml_kem.h`).
- **Integration role:** Responds to `get_capabilities` queries from libssl/core so TLS stack can discover provider-supported groups/signature algorithms (including aliases and PQ/hybrid entries).
- **Risks:** Index coupling between `param_group_list` and `group_list` is brittle; macro casts for `OSSL_PARAM_int` use `(unsigned int *)` pointers to `int` fields, which is type-fragile; conditional compilation can silently remove advertised items.
- **Study notes:** `ossl_prov_get_capabilities()` is string-dispatch based and returns `0` for unsupported capability names.

## `sources/security/openssl/providers/common/digest_to_nid.c`
- **Purpose:** Maps `EVP_MD` descriptors to legacy NIDs, including a curated “approved digest” set for FIPS-related checks.
- **Important symbols/config:** `ossl_digest_md_to_nid()`, `ossl_digest_get_approved_nid()`; approved table includes SHA-1/SHA-2/SHA-3 families and SHA-512 truncations.
- **Dependencies:** `EVP_MD_is_a`, `OSSL_ITEM`, digest name constants from `core_names.h`.
- **Integration role:** Shared conversion utility for security policy code that still reasons in NIDs.
- **Risks:** Name-based matching depends on alias consistency; TODO notes SHAKE-related policy gaps.
- **Study notes:** Returns `NID_undef` on null/unmatched digest, which downstream code interprets as unapproved/invalid.

## `sources/security/openssl/providers/common/provider_ctx.c`
- **Purpose:** Lifecycle and accessor layer for `PROV_CTX`, including retrieval of core string parameters and bool parsing.
- **Important symbols/config:** `ossl_prov_ctx_new/free`; setters/getters for `libctx`, `handle`, `corebiometh`, `core_get_params`; `ossl_prov_ctx_get_param()` and `ossl_prov_ctx_get_bool_param()`.
- **Dependencies:** `prov/provider_ctx.h`, `prov/bio.h`, `OSSL_PARAM`, `OPENSSL_strcasecmp`.
- **Integration role:** Central context plumbing used across provider-common modules (BIO bridging, seeding, config knobs).
- **Risks:** `get_param` returns core-owned UTF8 pointer; lifetime assumptions are external; errors are intentionally swallowed to default value, which can hide config issues.
- **Study notes:** Boolean parser accepts `1/0`, `yes/no`, `true/false`, `on/off` (case-insensitive for words).

## `sources/security/openssl/providers/common/provider_err.c`
- **Purpose:** Generated provider error-string loader mapping `PROV_R_*` reason codes to human-readable text.
- **Important symbols/config:** `PROV_str_reasons[]`; `ossl_err_load_PROV_strings()`, guarded by `#ifndef OPENSSL_NO_ERR`.
- **Dependencies:** `openssl/err.h`, `openssl/proverr.h`, internal provider reason definitions.
- **Integration role:** Ensures provider-raised errors are diagnosable in error queues/logging.
- **Risks:** Generated file should not be hand-edited; stale generation could desync constants and messages.
- **Study notes:** Loader only calls `ERR_load_strings_const` if strings are not already registered.

## `sources/security/openssl/providers/common/provider_seeding.c`
- **Purpose:** Dispatch capture and wrappers for entropy/nonce acquisition and cleanup upcalls.
- **Important symbols/config:** Static callback pointers for user/default entropy and nonce functions; `ossl_prov_seeding_from_dispatch()` with pointer-consistency sanity check; `CORE_HANDLE(provctx)` differs for FIPS vs non-FIPS.
- **Dependencies:** `openssl/core_dispatch.h`, `prov/seeding.h`, `prov/providercommon.h`, FIPS helper `FIPS_get_core_handle`.
- **Integration role:** Connects provider DRBG seeding paths to core/application entropy sources.
- **Risks:** Global callback pointers are shared state; if dispatch supplies conflicting function pointers, init fails; fallback behavior depends on which user/non-user callbacks are present.
- **Study notes:** Preference order is user callbacks first (`get_user_entropy`/`get_user_nonce`), then legacy callbacks.

## `sources/security/openssl/providers/common/provider_util.c`
- **Purpose:** Common provider utilities for cipher/digest holder management, MAC context loading/configuration, algorithm export caching, and safe memory duplication.
- **Important symbols/config:** `ossl_prov_cipher_*`, `ossl_prov_digest_*`, `ossl_prov_set_macctx`, `ossl_prov_macctx_load`, `ossl_prov_cache_exported_algorithms`, `ossl_prov_memdup`.
- **Dependencies:** EVP fetch APIs (`EVP_CIPHER_fetch`, `EVP_MD_fetch`, `EVP_MAC_fetch`), `OSSL_PARAM` helpers/merge/free, provider common headers.
- **Integration role:** Reused by multiple provider operations to normalize parameter ingestion and dynamic algorithm object lifetime.
- **Risks:** Property query parameter must be UTF8 string or loads fail; MAC parameter merge logic must handle `param == NULL` explicitly (already done); refcount correctness is critical in copy/reset paths.
- **Study notes:** `ossl_prov_cache_exported_algorithms()` populates once (`out[0].algorithm_names == NULL`) and filters on optional capability callbacks.

## `sources/security/openssl/providers/common/securitycheck.c`
- **Purpose:** Shared security policy checks (key sizes/curve allowances/operation constraints) used by provider security enforcement.
- **Important symbols/config:** `OSSL_FIPS_MIN_SECURITY_STRENGTH_BITS` (112); RSA operation classifier `ossl_rsa_key_op_get_protect`; size checks for RSA/KDF/MAC/EC/DSA/DH.
- **Dependencies:** RSA/DSA/DH/EC APIs, provider error raising (`ERR_raise_data`, `ERR_raise`), `prov/securitycheck.h`.
- **Integration role:** Foundation policy predicates consumed by default and FIPS-specific wrappers.
- **Risks:** Policy is standards-driven but encoded with implementation choices (e.g., stricter DSA legacy bounds); operation-type handling must stay aligned with EVP op constants.
- **Study notes:** EC checks separate “curve approved” and “strength approved”; DH permits safe-prime groups by NID shortcut.

## `sources/security/openssl/providers/common/securitycheck_default.c`
- **Purpose:** Default-provider digest-to-NID policy for RSA signing, allowing broader legacy digest set than strict FIPS.
- **Important symbols/config:** `ossl_digest_rsa_sign_get_md_nid()` tries approved digest map first, then fallback list (`MD5`, `MD5_SHA1`, `MD2`, `MD4`, `MDC2`, `RIPEMD160`, `SM3`).
- **Dependencies:** `ossl_digest_get_approved_nid`, `ossl_digest_md_to_nid`, digest name constants.
- **Integration role:** Non-FIPS path for legacy interoperability in RSA signature handling.
- **Risks:** Legacy digest acceptance can be security-sensitive if policy boundaries are unclear at call sites.
- **Study notes:** Function behavior is intentionally permissive relative to FIPS variant.

## `sources/security/openssl/providers/common/securitycheck_fips.c`
- **Purpose:** FIPS-specific policy wrappers that gate operations and optionally route through FIPS indicator handling for unapproved usage.
- **Important symbols/config:** `ossl_digest_rsa_sign_get_md_nid()` (approved-only); `ossl_fips_ind_rsa_key_check`, `ossl_fips_ind_ec_key_check`, `ossl_fips_ind_digest_exch_check`, `ossl_fips_ind_digest_sign_check`; config IDs like `FIPS_CONFIG_SECURITY_CHECKS`.
- **Dependencies:** Shared checks from `securitycheck.c`, FIPS indicator API (`ossl_FIPS_IND_on_unapproved`), provider error codes.
- **Integration role:** Enforcement layer translating policy failures into either indicator events (if configured) or hard provider errors.
- **Risks:** Behavior depends on indicator/config policy switches (`sha1_allowed`, `sha512_trunc_allowed`, config IDs); incorrect settings can unintentionally permit weak choices.
- **Study notes:** Digest signing check distinguishes disallowed cases (`NID_undef`, SHA-1, SHA-512 truncated variants) and labels operation context for indicator reporting.

