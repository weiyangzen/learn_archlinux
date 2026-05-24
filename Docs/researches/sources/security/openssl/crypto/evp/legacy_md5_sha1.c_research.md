# Research: sources/security/openssl/crypto/evp/legacy_md5_sha1.c

Source group: `group-026872-c50d85677e8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/evp/exchange.c`
- Purpose: Provider-backed EVP key exchange (`EVP_KEYEXCH`) object lifecycle plus `EVP_PKEY_derive*` init/peer/derive flow.
- Important symbols/config: `evp_keyexch_from_algorithm()` validates dispatch completeness (`newctx/init/derive-or-derive_skey/freectx` required; get/set ctx params must come in pairs). `EVP_PKEY_derive_init_ex()` does 2-pass fetch (generic then provider-pinned) and key export bridging.
- Dependencies: `EVP_KEYMGMT`, provider fetch (`evp_generic_fetch*`), key export cache (`evp_pkey_export_to_provider`), `OSSL_PARAM`, `EVP_SKEYMGMT`.
- Integration role: Core bridge between `EVP_PKEY_CTX` and provider KEX implementations; supports both raw output (`EVP_PKEY_derive`) and opaque secret output (`EVP_PKEY_derive_SKEY`).
- Risks: Subtle provider mismatch/cross-export failures return mixed `-2/0/-1`; derive_skey fallback enforces exact `keylen==tmplen`; refcount/provider lifetime correctness is critical.
- Study notes: Compare this pattern with `kem.c` and `m_sigver.c`—same fetch/export handshake motif.

## `sources/security/openssl/crypto/evp/kdf_lib.c`
- Purpose: Runtime KDF context API (`EVP_KDF_CTX_*`, derive, SKEY interop).
- Important symbols/config: `EVP_KDF_CTX_new/dup/free/reset`, `EVP_KDF_CTX_get_kdf_size()`, `EVP_KDF_CTX_set_SKEY()` conversion path via `OSSL_SKEY_PARAM_RAW_BYTES`, `EVP_KDF_derive_SKEY()` fallback/import logic.
- Dependencies: `EVP_KDF` method object, `EVP_SKEY/EVP_SKEYMGMT`, provider/libctx from `ctx->meth->prov`.
- Integration role: User-facing per-operation KDF execution layer above method table (`kdf_meth.c`).
- Risks: Fallback raw-key path briefly materializes secret bytes; strict provider equality gating for direct opaque-key paths.
- Study notes: Note the API semantic: missing get/set param callbacks are treated as success (no-op).

## `sources/security/openssl/crypto/evp/kdf_meth.c`
- Purpose: Build/fetch/refcount `EVP_KDF` method objects from provider dispatch tables.
- Important symbols/config: `evp_kdf_from_algorithm()` enforces required functions (`derive`, `newctx`, `freectx`) and optional set consistency.
- Dependencies: Core fetch framework `evp_generic_fetch`, provider refcounting, dispatch macros (`OSSL_FUNC_kdf_*`).
- Integration role: Method registry layer used by `EVP_KDF_fetch()` and consumed by `kdf_lib.c`.
- Risks: Invalid provider function sets rejected at fetch time; missing/incorrect dispatch wiring causes algorithm unavailability.
- Study notes: Good reference for method-table validation style used across EVP operation families.

## `sources/security/openssl/crypto/evp/kem.c`
- Purpose: Provider-backed KEM (`EVP_KEM`) method plumbing and `EVP_PKEY_{en,de}capsulate*` operations.
- Important symbols/config: `evp_kem_init()` does 2-pass KEM fetch + keymgmt export bridging; supports authenticated and unauthenticated init variants. `evp_kem_from_algorithm()` validates required ctx + encap/decap function combinations.
- Dependencies: `EVP_KEYMGMT`, provider fetch framework, `EVP_PKEY_CTX` operation slots (`op.encap`), `OSSL_PARAM`.
- Integration role: EVP high-level KEM API entrypoint for PQ/hybrid KEM providers.
- Risks: Complex function-count validation (`encfncnt/decfncnt` symmetry), auth-key type checks, provider export failures can degrade to generic init errors.
- Study notes: Mirrors `exchange.c` fetch/export loop but with dual key inputs (`provkey` + optional `provauthkey`).

## `sources/security/openssl/crypto/evp/keymgmt_lib.c`
- Purpose: Shared utilities for provider key management data import/export/caching/match/copy.
- Important symbols/config: `evp_keymgmt_util_export_to_provider()` operation cache logic with dirty counters + locks; `evp_keymgmt_util_match()` return contract (1/0/-1/-2); `evp_keymgmt_util_copy()` cross-provider copy.
- Dependencies: `EVP_PKEY` internal lock/cache fields, `EVP_KEYMGMT` import/export/match callbacks.
- Integration role: Central interoperability layer enabling cross-provider EVP operations and cache reuse.
- Risks: Concurrency correctness around cache + dirty counters; cross-export failures are common source of `-2 unsupported`.
- Study notes: This file is foundational for understanding provider/legacy coexistence behavior.

## `sources/security/openssl/crypto/evp/keymgmt_meth.c`
- Purpose: Construct/fetch `EVP_KEYMGMT` methods from provider dispatch.
- Important symbols/config: `keymgmt_from_algorithm()` validates mandatory constructor/free/has and function-pair consistency for get/set/import/export/gen param APIs.
- Dependencies: `OSSL_FUNC_keymgmt_*` dispatch, provider refs, generic fetch/do_all infra.
- Integration role: Supplies method objects used by key creation/import/export/generation across EVP.
- Risks: Strict validation can reject partially implemented providers; gen path requires `gen_init` + `gen_cleanup` when `gen` exists.
- Study notes: Internal wrappers (`evp_keymgmt_newdata`, `evp_keymgmt_gen`, `evp_keymgmt_import_types`, etc.) are the call surface for higher layers.

## `sources/security/openssl/crypto/evp/legacy_blake2.c`
- Purpose: Legacy global `EVP_MD` descriptors for BLAKE2b-512 and BLAKE2s-256.
- Important symbols/config: Static `EVP_MD` structs with NIDs, digest lengths, block sizes, `EVP_ORIG_GLOBAL`.
- Dependencies: `prov/blake2.h` constants.
- Integration role: Backward-compatible `EVP_blake2*()` accessors independent of provider fetch.
- Risks: Legacy/global method model can diverge from provider behavior/properties.
- Study notes: Pure descriptor file, no runtime logic.

## `sources/security/openssl/crypto/evp/legacy_md2.c`
- Purpose: Legacy global MD2 `EVP_MD` descriptor.
- Important symbols/config: `md2_md` static definition + `EVP_md2()`.
- Dependencies: `<openssl/md2.h>`.
- Integration role: Compatibility path for old digest lookup/use.
- Risks: MD2 is cryptographically obsolete.
- Study notes: Minimal pattern repeated in other legacy digest files.

## `sources/security/openssl/crypto/evp/legacy_md4.c`
- Purpose: Legacy MD4 descriptor.
- Important symbols/config: `internal/deprecated.h` inclusion acknowledges deprecated low-level API use.
- Dependencies: `<openssl/md4.h>`.
- Integration role: Legacy digest exposure.
- Risks: MD4 is broken for security-sensitive use.
- Study notes: Same static-struct accessor pattern.

## `sources/security/openssl/crypto/evp/legacy_md5.c`
- Purpose: Legacy MD5 descriptor.
- Important symbols/config: Static `md5_md`, `EVP_md5()`.
- Dependencies: `<openssl/md5.h>`, deprecated low-level allowance.
- Integration role: Old API compatibility.
- Risks: MD5 collision weakness.
- Study notes: No provider/property selection here.

## `sources/security/openssl/crypto/evp/legacy_md5_sha1.c`
- Purpose: Legacy combined MD5+SHA1 digest descriptor (historical TLS usage).
- Important symbols/config: `NID_md5_sha1`, `MD5_SHA1_DIGEST_LENGTH`, `EVP_md5_sha1()`.
- Dependencies: `prov/md5_sha1.h`.
- Integration role: Compatibility for algorithms expecting the combo digest identity.
- Risks: Both components are weak by modern standards.
- Study notes: Includes deprecated header first due provider header requirements.

## `sources/security/openssl/crypto/evp/legacy_mdc2.c`
- Purpose: Legacy MDC2 descriptor.
- Important symbols/config: `mdc2_md`, `EVP_mdc2()`.
- Dependencies: `<openssl/mdc2.h>`.
- Integration role: Backward compatibility only.
- Risks: Rare/legacy algorithm; audit usage carefully.
- Study notes: Static registration only.

## `sources/security/openssl/crypto/evp/legacy_ripemd.c`
- Purpose: Legacy RIPEMD160 descriptor.
- Important symbols/config: `ripemd160_md`, `EVP_ripemd160()`.
- Dependencies: `<openssl/ripemd.h>`.
- Integration role: Legacy digest API support.
- Risks: Weaker than SHA-2/3 for new designs.
- Study notes: Standard descriptor shim.

## `sources/security/openssl/crypto/evp/legacy_sha.c`
- Purpose: Legacy global SHA/SHA2/SHA3/SHAKE digest descriptors.
- Important symbols/config: Multiple static `EVP_MD`s; macros `EVP_MD_SHA3(bitlen)` and `EVP_MD_SHAKE(bitlen)` compute block size from `KECCAK1600_WIDTH`; SHAKE sets `EVP_MD_FLAG_XOF`.
- Dependencies: `<openssl/sha.h>`, `internal/sha3.h`.
- Integration role: Legacy digest getters (`EVP_sha*`, `EVP_shake*`) used by non-fetch code.
- Risks: Mixed legacy/provider digest resolution can confuse property-based selection.
- Study notes: Good map of digest NID↔size↔block relationships.

## `sources/security/openssl/crypto/evp/legacy_wp.c`
- Purpose: Legacy Whirlpool descriptor.
- Important symbols/config: `whirlpool_md`, `EVP_whirlpool()`.
- Dependencies: `<openssl/whrlpool.h>`.
- Integration role: Compatibility API surface.
- Risks: Legacy algorithm; policy/FIPS constraints may exclude it.
- Study notes: Minimal static metadata wrapper.

## `sources/security/openssl/crypto/evp/m_null.c`
- Purpose: Defines null digest method (`EVP_md_null`).
- Important symbols/config: `null_md` uses `NID_undef`, zero sizes.
- Dependencies: `crypto/evp.h`.
- Integration role: Sentinel/no-digest cases and API compatibility.
- Risks: Misuse could accidentally disable intended hashing.
- Study notes: Tiny but semantically important utility.

## `sources/security/openssl/crypto/evp/m_sigver.c`
- Purpose: Provider-backed digest-sign/verify orchestration (`EVP_DigestSign*`, `EVP_DigestVerify*`).
- Important symbols/config: `do_sigver_init()` performs fetch/export handshake, optional reinit reuse, default digest discovery (`evp_keymgmt_util_get_deflt_digest_name`), fallback to one-shot or update/final provider callbacks.
- Dependencies: `EVP_SIGNATURE`, `EVP_KEYMGMT`, `EVP_MD_fetch`, provider ctx ops, error mark/pop discipline.
- Integration role: Central high-level signature API path in OpenSSL 3 provider model.
- Risks: Complex state machine (`ctx` flags, reinit logic, fallback) can produce subtle behavior differences; digest naming (`UNDEF`→NULL) edge handling.
- Study notes: Compare with `exchange.c` for common 2-iteration provider pinning pattern.

## `sources/security/openssl/crypto/evp/mac_lib.c`
- Purpose: Runtime MAC context API and one-shot helper `EVP_Q_mac`.
- Important symbols/config: `EVP_MAC_CTX_{new,dup,free}`, init/update/final(+XOF), size queries via context params, SKEY init path, `EVP_Q_mac` subalgorithm/property plumbing.
- Dependencies: `EVP_MAC` methods, provider params (`OSSL_MAC_PARAM_*`, `OSSL_ALG_PARAM_PROPERTIES`), `EVP_SKEY`.
- Integration role: Consumer-facing MAC execution layer above method tables.
- Risks: `EVP_MAC_init_SKEY` requires same provider; one-shot API key-null behavior uses dummy key pointer to satisfy init contract.
- Study notes: Useful reference for how compound algorithms pass property query into inner fetches.

## `sources/security/openssl/crypto/evp/mac_meth.c`
- Purpose: Build/fetch/refcount `EVP_MAC` methods from provider dispatch.
- Important symbols/config: `evp_mac_from_algorithm()` requires full ctx management + init/update/final set (init can be `init` or `init_skey`).
- Dependencies: generic fetch infra, provider refcounting, `OSSL_FUNC_mac_*` callbacks.
- Integration role: Method registry used by `EVP_MAC_fetch` and `mac_lib.c`.
- Risks: Invalid dispatch sets rejected at fetch; provider omission of required functions makes MAC unavailable.
- Study notes: Validation counters (`fnmaccnt`, `fnctxcnt`, `mac_init_found`) mirror other EVP method files.

## `sources/security/openssl/crypto/evp/names.c`
- Purpose: Legacy name database plumbing for ciphers/digests and alias resolution.
- Important symbols/config: `EVP_add_cipher`, `EVP_add_digest`, `evp_get_{cipher,digest}byname_ex` with namemap retry via temporary fetch, `EVP_*_do_all*`, `evp_cleanup_int`.
- Dependencies: OBJ_NAME table, objects NID APIs, EVP namemap (`ossl_namemap_*`), `OPENSSL_init_crypto`.
- Integration role: Bridge between historical name lookup APIs and provider-era naming/aliases.
- Risks: Global name tables + init order interactions; fetch side effects used to populate namemap.
- Study notes: Important for debugging why `EVP_get_*byname` resolves alias names.

## `sources/security/openssl/crypto/evp/p5_crpt.c`
- Purpose: PKCS#5 v1 PBE key/IV generation helper.
- Important symbols/config: `PKCS5_PBE_keyivgen_ex()` decodes `PBEPARAM`, uses `EVP_KDF` PBKDF1 with digest/salt/iter params, derives md buffer then slices key+IV.
- Dependencies: ASN.1 decoding, `EVP_KDF` (`OSSL_KDF_NAME_PBKDF1`), cipher init APIs.
- Integration role: Legacy PKCS#5 v1 decryption/encryption setup path.
- Risks: Legacy scheme limitations (IV length checks, old PBKDF1), careful cleansing required (done for key material).
- Study notes: Empty `PKCS5_PBE_add()` indicates static builtin table model.

## `sources/security/openssl/crypto/evp/p5_crpt2.c`
- Purpose: PKCS#5 v2 PBKDF2/PBE2 helpers.
- Important symbols/config: `ossl_pkcs5_pbkdf2_hmac_ex()` via `EVP_KDF` PBKDF2; `PKCS5_v2_PBE_keyivgen_ex()` decodes `PBE2PARAM`, fetches cipher and selected KDF; `PKCS5_v2_PBKDF2_keyivgen_ex()` decodes `PBKDF2PARAM` incl PRF selection.
- Dependencies: ASN.1 PBE structures, EVP_PBE registry lookups, `EVP_MD_fetch`, `EVP_KDF`.
- Integration role: Standard password-based encryption compatibility for CMS/PKCS processing.
- Risks: Parameter validation complexity (salt type, keylength match, PRF support); many failure modes map to decode/unsupported errors.
- Study notes: `OSSL_TRACE(PKCS5V2)` emits sensitive debug data; trace config must be controlled.

## `sources/security/openssl/crypto/evp/p_dec.c`
- Purpose: Deprecated old-style public-key envelope-key decrypt helper.
- Important symbols/config: `EVP_PKEY_decrypt_old()` hardcodes RSA + `RSA_private_decrypt(..., RSA_PKCS1_PADDING)`.
- Dependencies: Legacy RSA low-level APIs.
- Integration role: Backward compatibility for historic EVP seal/open style.
- Risks: PKCS#1 v1.5 padding legacy concerns; non-RSA keys rejected.
- Study notes: Marked with `OPENSSL_SUPPRESS_DEPRECATED`.

## `sources/security/openssl/crypto/evp/p_enc.c`
- Purpose: Deprecated old-style envelope-key encrypt helper.
- Important symbols/config: `EVP_PKEY_encrypt_old()` hardcodes RSA public encrypt with PKCS1 padding.
- Dependencies: Legacy RSA low-level APIs.
- Integration role: Legacy compatibility for envelope encryption setup.
- Risks: Same v1.5 padding caveats and RSA-only behavior.
- Study notes: Superseded by generic `EVP_PKEY_encrypt*` APIs.

## `sources/security/openssl/crypto/evp/p_legacy.c`
- Purpose: Deprecated assign/get helpers for legacy key objects (RSA/EC).
- Important symbols/config: `EVP_PKEY_set1_RSA/EC_KEY`, `EVP_PKEY_get0/get1_*` with type checks and refcount handling.
- Dependencies: Legacy `RSA`/`EC_KEY` object APIs and internal legacy storage.
- Integration role: Compatibility surface for code not migrated to provider-native key handling.
- Risks: Type confusion guarded but still legacy-pointer centric; migration debt.
- Study notes: Good quick map of legacy accessor semantics.

## `sources/security/openssl/crypto/evp/p_lib.c`
- Purpose: Core `EVP_PKEY` object/type/lifecycle/compare/export/parameter utilities across legacy+provider models.
- Important symbols/config: `EVP_PKEY_new/free/dup`, type assignment (`pkey_set_type`, `EVP_PKEY_set_type_by_keymgmt`), compare (`EVP_PKEY_eq`, `EVP_PKEY_parameters_eq`), provider export bridge (`evp_pkey_export_to_provider`), raw key APIs, print APIs via encoders, parameter get/set wrappers.
- Dependencies: `EVP_KEYMGMT` utilities, operation cache/locks, legacy ASN1 methods, encoder framework, many algorithm modules.
- Integration role: Central EVP_PKEY backbone used by virtually all asymmetric operations.
- Risks: Very high complexity in legacy/provider coexistence, caching with locks, dirty-counter invalidation, cross-export assumptions.
- Study notes: Priority file for deep study; many “fallback to legacy” branches explain behavior differences between builds/providers.

## `sources/security/openssl/crypto/evp/p_open.c`
- Purpose: OpenSSL “envelope open” high-level API (`EVP_OpenInit/Final`).
- Important symbols/config: Uses `EVP_PKEY_CTX` decrypt to recover session key, then initializes symmetric decrypt ctx.
- Dependencies: `EVP_PKEY_decrypt*`, cipher ctx init/final APIs.
- Integration role: Compatibility wrapper around hybrid decrypt workflow.
- Risks: Caller must supply correct `ek/ekl/iv`; key buffer lifetime handled with clear-free.
- Study notes: Modernizes internals (generic PKEY decrypt) compared to `p_dec.c` RSA-only helper.

## `sources/security/openssl/crypto/evp/p_seal.c`
- Purpose: OpenSSL “envelope seal” high-level API (`EVP_SealInit/Final`).
- Important symbols/config: Generates random content-encryption key+IV, encrypts CEK for each recipient via `EVP_PKEY_encrypt`.
- Dependencies: RAND (`RAND_priv_bytes_ex`), cipher ctx rand key, `EVP_PKEY_CTX_new_from_pkey`.
- Integration role: Multi-recipient hybrid encryption convenience API.
- Risks: Requires adequate recipient output buffers (`ek[i]` sized for `EVP_PKEY_get_size`); legacy API ergonomics are error-prone.
- Study notes: Pulls libctx from cipher provider for RNG/context consistency.

## `sources/security/openssl/crypto/evp/p_sign.c`
- Purpose: Legacy-style sign-final wrapper (`EVP_SignFinal_ex`) over digest+`EVP_PKEY_sign`.
- Important symbols/config: Finalizes digest (copy-or-finalize based on flags), sets signature MD in `EVP_PKEY_CTX`.
- Dependencies: `EVP_MD_CTX`, `EVP_PKEY_sign*`.
- Integration role: Compatibility API paralleling modern `EVP_DigestSign*`.
- Risks: Uses `unsigned int` siglen API surface; caller sizing expectations matter.
- Study notes: Helpful bridge for understanding old/new signing API mapping.

## `sources/security/openssl/crypto/evp/p_verify.c`
- Purpose: Legacy verify-final wrapper (`EVP_VerifyFinal_ex`) over digest+`EVP_PKEY_verify`.
- Important symbols/config: Digest finalize then `EVP_PKEY_verify_init`, sets signature MD.
- Dependencies: `EVP_MD_CTX`, `EVP_PKEY_verify*`.
- Integration role: Compatibility path for old verify workflow.
- Risks: Return conventions include `-1` for setup error vs provider verify result.
- Study notes: Symmetric with `p_sign.c`; compare for migration work.

## `sources/security/openssl/crypto/evp/pbe_scrypt.c`
- Purpose: High-level scrypt KDF wrapper via provider KDF API.
- Important symbols/config: `EVP_PBE_scrypt_ex()` builds params `N/r/p/maxmem/password/salt`; compile-time default `SCRYPT_MAX_MEM` (32MB unless overridden).
- Dependencies: `EVP_KDF` fetch (`OSSL_KDF_NAME_SCRYPT`), core names params.
- Integration role: User-facing convenience API for scrypt without manual `EVP_KDF_CTX`.
- Risks: Memory-cost parameter misuse can be expensive/DoS-prone; guards only `r/p <= UINT32_MAX`.
- Study notes: `maxmem==0` maps to configured default ceiling.

## `sources/security/openssl/crypto/evp/pmeth_check.c`
- Purpose: Key/public/private/param/pairwise check APIs based on provider `keymgmt->validate`.
- Important symbols/config: `try_provided_check()` exports key to provider then calls `evp_keymgmt_validate`; quick vs full checktype variants.
- Dependencies: `EVP_PKEY_CTX`, provider export bridge, keymgmt validate callback.
- Integration role: Validation front-end for EVP key correctness checks.
- Risks: Legacy path explicitly unsupported (`-2`) for these APIs; export failure returns initialization error.
- Study notes: Clear example of modern checks being provider-only.

## `sources/security/openssl/crypto/evp/pmeth_gn.c`
- Purpose: Key/param generation and fromdata/export utilities through `EVP_PKEY_CTX`.
- Important symbols/config: `gen_init()` sets provider genctx; `EVP_PKEY_generate()` invokes `evp_keymgmt_util_gen` with callback translation; `EVP_PKEY_fromdata*`, `EVP_PKEY_todata`, `EVP_PKEY_export`.
- Dependencies: `EVP_KEYMGMT` gen/import/export callbacks, `OSSL_PARAM`, context op state machine.
- Integration role: Main construction path for provider-side keys and parameters.
- Risks: Operation state checks (`-1/-2`) are strict; template export-to-provider may fail silently if types mismatch.
- Study notes: `ossl_callback_to_pkey_gencb` shows how provider progress params map onto legacy `EVP_PKEY_gen_cb` fields.

