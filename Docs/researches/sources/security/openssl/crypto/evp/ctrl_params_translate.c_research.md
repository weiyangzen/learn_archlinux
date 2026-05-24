# Research: sources/security/openssl/crypto/evp/ctrl_params_translate.c

Source group: `group-026870-1f62a5886a34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/evp/asymcipher.c`
- **Purpose:** EVP asymmetric cipher glue for provider-backed `EVP_PKEY_encrypt/decrypt` and `EVP_ASYM_CIPHER` fetch/lifecycle.
- **Important symbols/config:** `evp_pkey_asym_cipher_init()`, `EVP_PKEY_encrypt[_init_ex]`, `EVP_PKEY_decrypt[_init_ex]`, `evp_asym_cipher_from_algorithm()`, function-count validation of provider dispatch table.
- **Dependencies:** `EVP_KEYMGMT`, provider fetch (`evp_generic_fetch*`), `evp_pkey_export_to_provider()`, error stack mark/pop APIs.
- **Integration role:** Bridges keymgmt/provider key material with provider asym-cipher ops, including 2-pass fetch (generic then same-provider as keymgmt).
- **Risks:** Provider mismatch/export failure paths are subtle; return codes mix `-2/-1/0`; init failures must fully reset `ctx->operation`.
- **Study notes:** Track the two-iteration fetch/export loop and why `supported_ciph` is derived from keymgmt operation name.

## `sources/security/openssl/crypto/evp/bio_b64.c`
- **Purpose:** Base64 filter BIO implementation for stream encode/decode.
- **Important symbols/config:** `BIO_B64_CTX`, `B64_BLOCK_SIZE`, `BIO_FLAGS_BASE64_NO_NL`, `b64_read()`, `b64_write()`, flush/finalization in `b64_ctrl(BIO_CTRL_FLUSH)`.
- **Dependencies:** `EVP_ENCODE_CTX` (`EVP_Encode*`, `EVP_Decode*`), BIO chaining (`BIO_next`, retry flags).
- **Integration role:** Used in BIO chains for PEM-like text encoding and generic base64 stream handling.
- **Risks:** Start-of-stream decode heuristics (skip non-base64 lines), soft-EOF `'-'` behavior, partial-line buffering can be edge-case heavy.
- **Study notes:** The `ctx->cont` handling was explicitly restored after a historical regression; good target for regression tests.

## `sources/security/openssl/crypto/evp/bio_enc.c`
- **Purpose:** Cipher filter BIO for on-the-fly encrypt/decrypt through BIO chains.
- **Important symbols/config:** `BIO_ENC_CTX`, `ENC_BLOCK_SIZE` (8 KiB), `ENC_MIN_CHUNK`, `BIO_set_cipher()`, `enc_ctrl(BIO_CTRL_FLUSH)` finalization.
- **Dependencies:** `EVP_CIPHER_CTX` (`EVP_CipherUpdate/Final_ex`), BIO callbacks/retry propagation.
- **Integration role:** Generic streaming symmetric transform layer used by legacy/OpenSSL BIO workflows.
- **Risks:** Finalization timing and retry interactions; blocksize-dependent buffering; `BIO_CTRL_DUP` context copy correctness.
- **Study notes:** Read/write paths intentionally separate direct-to-user-buffer fast path vs internal buffered path.

## `sources/security/openssl/crypto/evp/bio_md.c`
- **Purpose:** Digest BIO filter that hashes bytes passing through reads/writes.
- **Important symbols/config:** `BIO_f_md()`, `md_read()`, `md_write()`, `md_gets()` (returns digest), `BIO_C_SET_MD`/`BIO_C_GET_MD_CTX`.
- **Dependencies:** `EVP_MD_CTX`, digest init/update/final APIs, BIO chaining.
- **Integration role:** Lightweight instrumentation/hashing filter in BIO pipelines.
- **Risks:** `md_gets()` finalizes context state; duplication/reset semantics can surprise callers.
- **Study notes:** `BIO_put` and `BIO_get` both contribute to hash state, which is unusual vs pure read-only hash wrappers.

## `sources/security/openssl/crypto/evp/build.info`
- **Purpose:** Build manifest for EVP objects into `libcrypto` and provider/FIPS archives.
- **Important symbols/config:** `$COMMON` object set, conditional `IF[{- !$disabled{...} -}]` inclusion, shared inclusion into `../../providers/libfips.a`.
- **Dependencies:** OpenSSL build system perl templates, feature toggles (`OPENSSL_NO_*`, deprecated gates).
- **Integration role:** Defines which EVP files ship in non-FIPS and FIPS builds, including legacy controls.
- **Risks:** Misconfigured feature gates can silently drop APIs or create legacy/provider mismatch.
- **Study notes:** `asymcipher.c`, `digest.c`, translation/control files are in `$COMMON` and therefore in both libcrypto and FIPS provider archive contexts.

## `sources/security/openssl/crypto/evp/c_allc.c`
- **Purpose:** Registers all built-in ciphers and aliases into legacy EVP method tables.
- **Important symbols/config:** `openssl_add_all_ciphers_int()`, many `EVP_add_cipher[_alias]` calls under `OPENSSL_NO_*` guards.
- **Dependencies:** Legacy global algorithm table machinery; cipher constructor functions from `e_*` files.
- **Integration role:** Compatibility path for apps expecting old “add all” behavior.
- **Risks:** Includes obsolete/weak algorithms (RC4, DES, RC2, etc.) when enabled; alias surface may affect policy enforcement.
- **Study notes:** This is legacy registry plumbing, not provider fetch logic.

## `sources/security/openssl/crypto/evp/c_alld.c`
- **Purpose:** Registers all built-in digests and aliases into legacy EVP method tables.
- **Important symbols/config:** `openssl_add_all_digests_int()`, `EVP_add_digest[_alias]`.
- **Dependencies:** Legacy digest registry.
- **Integration role:** Backward compatibility for pre-provider digest lookup patterns.
- **Risks:** Legacy digests may be exposed when compiled in; alias compatibility can preserve historical insecure defaults.
- **Study notes:** Similar role to `c_allc.c`, but for digests.

## `sources/security/openssl/crypto/evp/ctrl_params_translate.c`
- **Purpose:** Core translation layer between legacy `EVP_PKEY_CTX_ctrl[_str]` and provider-style `OSSL_PARAM` get/set.
- **Important symbols/config:** `translation_ctx_st`, `translation_st`, `enum state`, `enum action`, `default_fixup_args()`, large translation tables `evp_pkey_ctx_translations` and `evp_pkey_translations`.
- **Dependencies:** EVP_PKEY ctrl macros, `OSSL_PARAM` construction/parsing, legacy key accessors (DH/DSA/EC/RSA), provider strict param APIs.
- **Integration role:** Crucial compatibility bridge enabling old ctrl APIs to drive new provider implementations and legacy key payload export.
- **Risks:** Very high complexity and many special cases (`-2` semantics, GET-vs-SET multiplexed ctrls, type conversions, ownership/allocated buffers).
- **Study notes:** Focus first on lifecycle states (`PRE/POST/CLEANUP`) and how per-item `fixup_args` overrides default behavior (RSA padding/saltlen, KDF type, OID, EC cofactor).

## `sources/security/openssl/crypto/evp/dh_ctrl.c`
- **Purpose:** DH/DHX EVP_PKEY_CTX parameter APIs, mostly thin wrappers to strict params or legacy ctrl fallback.
- **Important symbols/config:** `dh_paramgen_check()`, `dh_param_derive_check()`, set/get functions for paramgen, KDF type/md/outlen/ukm, pad, NID/RFC5114 wrappers.
- **Dependencies:** `OSSL_PKEY_PARAM_*`, `OSSL_EXCHANGE_PARAM_*`, strict param helpers, some `EVP_PKEY_CTX_ctrl`.
- **Integration role:** Public-ish EVP control surface for DH mapped to provider params.
- **Risks:** Return-code compatibility hacks (`-2`), ownership transfer (`set0_*` frees on success), mixed legacy/provider path behavior.
- **Study notes:** Compare with `ctrl_params_translate.c` mappings for equivalent controls.

## `sources/security/openssl/crypto/evp/dh_support.c`
- **Purpose:** Map DH paramgen type IDs to/from string names with DH/DHX applicability checks.
- **Important symbols/config:** `dhtype2id[]`, `ossl_dh_gen_type_id2name()`, `ossl_dh_gen_type_name2id()`.
- **Dependencies:** DH flags/types from `crypto/dh.h`.
- **Integration role:** Used by translation/control code to normalize user-facing strings and numeric constants.
- **Risks:** Unknown name/id returns sentinel (`NULL`/`-1`); caller must validate.
- **Study notes:** Tiny but central for DH paramgen interoperability.

## `sources/security/openssl/crypto/evp/digest.c`
- **Purpose:** Main EVP digest framework: context lifecycle, init/update/final, provider fetch/binding, param I/O, copy/dup, one-shot helpers.
- **Important symbols/config:** `EVP_DigestInit_ex2`, `EVP_DigestUpdate`, `EVP_DigestFinal_ex`, `EVP_DigestFinalXOF`, `EVP_MD_fetch`, `evp_md_from_algorithm()`, `evp_md_cache_constants()`.
- **Dependencies:** Provider dispatch (`OSSL_FUNC_DIGEST_*`), generic fetch layer, optional PKEY-signature integration via `ctx->pctx`.
- **Integration role:** Core digest abstraction used across libcrypto and higher-level protocols.
- **Risks:** Mixed legacy/provider assumptions, finalized-context misuse checks, function-dispatch consistency requirements, XOF param behavior compatibility.
- **Study notes:** Important to understand special redirection when digest ctx is tied to sign/verify operations.

## `sources/security/openssl/crypto/evp/dsa_ctrl.c`
- **Purpose:** DSA paramgen control helpers via `OSSL_PARAM`, plus legacy MD ctrl wrapper.
- **Important symbols/config:** `dsa_paramgen_check()`, setters for type/gindex/seed/pbits/qbits/md props.
- **Dependencies:** DSA key type checks, `EVP_PKEY_CTX_set_params`, `OSSL_PKEY_PARAM_FFC_*`.
- **Integration role:** API shim for DSA generation controls in EVP.
- **Risks:** Hard requirement on legacy keytype in checker; mismatch with provider-only contexts can alter behavior.
- **Study notes:** Mostly straightforward param construction wrappers.

## `sources/security/openssl/crypto/evp/e_aes.c`
- **Purpose:** Defines static global `EVP_CIPHER` descriptors for AES variants (CBC/ECB/OFB/CFB/CTR/GCM/CCM/XTS/WRAP/OCB).
- **Important symbols/config:** macros `BLOCK_CIPHER_generic[_pack]`, `BLOCK_CIPHER_custom`, flags like `CUSTOM_FLAGS`, `XTS_FLAGS`, `WRAP_FLAGS`.
- **Dependencies:** `crypto/evp.h` mode/flag constants and NIDs.
- **Integration role:** Legacy/global cipher descriptors returned by `EVP_aes_*()` APIs.
- **Risks:** Descriptor-only file; actual cipher implementation elsewhere. Flag correctness is critical for control-plane semantics.
- **Study notes:** Key length doubles for XTS/SIV-style modes handled in macro.

## `sources/security/openssl/crypto/evp/e_aes_cbc_hmac_sha1.c`
- **Purpose:** Exposes AES-CBC-HMAC-SHA1 composite cipher descriptors when AES-NI capable.
- **Important symbols/config:** runtime gate `OPENSSL_ia32cap_P` with `AESNI_CAPABLE`, returns `NULL` when unsupported.
- **Dependencies:** x86_64 ASM capability detection.
- **Integration role:** TLS-era specialized composite cipher availability hook.
- **Risks:** Platform/CPU specific and returns nullable cipher pointer; callers must handle absence.
- **Study notes:** Pure availability wrapper, not full implementation logic.

## `sources/security/openssl/crypto/evp/e_aes_cbc_hmac_sha256.c`
- **Purpose:** Same pattern as SHA1 variant, for AES-CBC-HMAC-SHA256.
- **Important symbols/config:** extra runtime self-check via `aesni_cbc_sha256_enc(NULL...)`.
- **Dependencies:** AES-NI + assembly helper symbol.
- **Integration role:** Conditional exposure of TLS composite cipher.
- **Risks:** Nullable API return and architecture gating.
- **Study notes:** Includes deprecated low-level AES/SHA internals for EVP implementation purposes.

## `sources/security/openssl/crypto/evp/e_aria.c`
- **Purpose:** ARIA cipher descriptors for block/CFB/CTR and AEAD (GCM/CCM) modes.
- **Important symbols/config:** `IMPLEMENT_BLOCK_CIPHER`, `IMPLEMENT_CFBR`, local `BLOCK_CIPHER_generic`, `ARIA_AUTH_FLAGS`.
- **Dependencies:** ARIA support compile guard `OPENSSL_NO_ARIA`.
- **Integration role:** Provides `EVP_aria_*` methods for legacy/global registry.
- **Risks:** Descriptor correctness only; disabled build produces non-empty translation unit stub.
- **Study notes:** Mixes macro families from `crypto/evp.h` and local constructors.

## `sources/security/openssl/crypto/evp/e_bf.c`
- **Purpose:** Blowfish EVP cipher method definitions.
- **Important symbols/config:** `IMPLEMENT_BLOCK_CIPHER(... EVP_CIPH_VARIABLE_LENGTH)`.
- **Dependencies:** `OPENSSL_NO_BF` guard.
- **Integration role:** Legacy Blowfish availability.
- **Risks:** Legacy/weak algorithm exposure.
- **Study notes:** Minimal wrapper file.

## `sources/security/openssl/crypto/evp/e_camellia.c`
- **Purpose:** Camellia EVP descriptors for common block modes.
- **Important symbols/config:** local `BLOCK_CIPHER_generic_pack` for 128/192/256.
- **Dependencies:** `crypto/evp.h`; build inclusion controlled in `build.info`.
- **Integration role:** Legacy/global Camellia method exports.
- **Risks:** Descriptor-only; no runtime checks.
- **Study notes:** AES-style pattern reused.

## `sources/security/openssl/crypto/evp/e_cast.c`
- **Purpose:** CAST5 EVP block cipher method definitions.
- **Important symbols/config:** `IMPLEMENT_BLOCK_CIPHER(cast5, ... EVP_CIPH_VARIABLE_LENGTH)`.
- **Dependencies:** `OPENSSL_NO_CAST`, `<openssl/cast.h>`.
- **Integration role:** Legacy CAST methods and aliases.
- **Risks:** Legacy algorithm exposure.
- **Study notes:** Short macro-based definition.

## `sources/security/openssl/crypto/evp/e_chacha20_poly1305.c`
- **Purpose:** Descriptor definitions for `EVP_chacha20` and `EVP_chacha20_poly1305`.
- **Important symbols/config:** key/IV lengths from `crypto/chacha.h`, AEAD flags for Poly1305 variant.
- **Dependencies:** `OPENSSL_NO_CHACHA` / `OPENSSL_NO_POLY1305`.
- **Integration role:** Global cipher descriptors used by EVP legacy lookup and APIs.
- **Risks:** Descriptor file only; behavior depends on shared cipher core elsewhere.
- **Study notes:** Clear separation between stream cipher and AEAD variant.

## `sources/security/openssl/crypto/evp/e_des.c`
- **Purpose:** DES EVP cipher definitions (including CFB widths).
- **Important symbols/config:** `BLOCK_CIPHER_defs`, `BLOCK_CIPHER_def_cfb`, `EVP_CIPH_RAND_KEY`.
- **Dependencies:** `OPENSSL_NO_DES`.
- **Integration role:** Legacy DES method exports.
- **Risks:** Insecure primitive if enabled.
- **Study notes:** Macro-generated methods, minimal logic.

## `sources/security/openssl/crypto/evp/e_des3.c`
- **Purpose:** 2-key/3-key 3DES EVP methods, including wrap mode descriptor.
- **Important symbols/config:** `des3_wrap` with `EVP_CIPH_WRAP_MODE`, explicit `EVP_des_ede()`/`EVP_des_ede3()` returning ECB descriptors.
- **Dependencies:** DES support.
- **Integration role:** Legacy 3DES and CMS wrap algorithm exposure.
- **Risks:** Legacy security concerns; mode/alias expectations from old APIs.
- **Study notes:** Wrap descriptor is manually declared, not macro-generated.

## `sources/security/openssl/crypto/evp/e_idea.c`
- **Purpose:** IDEA EVP block cipher definitions.
- **Important symbols/config:** `IMPLEMENT_BLOCK_CIPHER(idea, ...)`.
- **Dependencies:** `OPENSSL_NO_IDEA`.
- **Integration role:** Legacy IDEA method export.
- **Risks:** Obsolete algorithm if enabled.
- **Study notes:** Straight macro wrapper.

## `sources/security/openssl/crypto/evp/e_null.c`
- **Purpose:** Null cipher descriptor (`EVP_enc_null`).
- **Important symbols/config:** static `n_cipher` with zero key/iv lengths.
- **Dependencies:** none beyond EVP headers.
- **Integration role:** Placeholder/no-op cipher used by compatibility code.
- **Risks:** Misuse could imply “encryption” without confidentiality.
- **Study notes:** Very small, semantic utility is the main point.

## `sources/security/openssl/crypto/evp/e_old.c`
- **Purpose:** Deprecated compatibility aliases (`*_cfb` -> `*_cfb64` / `*_cfb128`).
- **Important symbols/config:** redefined symbols via `#undef` and wrapper functions.
- **Dependencies:** presence of underlying modernized function names.
- **Integration role:** ABI/API compatibility for old callers.
- **Risks:** Keeps obsolete naming alive; easy to overlook in deprecation cleanup.
- **Study notes:** Compatibility-only shim, no crypto logic.

## `sources/security/openssl/crypto/evp/e_rc2.c`
- **Purpose:** RC2 EVP methods, including 64-bit and 40-bit CBC variants.
- **Important symbols/config:** `IMPLEMENT_BLOCK_CIPHER` + explicit `r2_64_cbc_cipher` and `r2_40_cbc_cipher`.
- **Dependencies:** `OPENSSL_NO_RC2`, `<openssl/rc2.h>`.
- **Integration role:** Legacy RC2 suite exposure.
- **Risks:** Weak algorithm, variable-length key handling complexity.
- **Study notes:** Explicit reduced-key descriptors are distinct from generic RC2 method.

## `sources/security/openssl/crypto/evp/e_rc4.c`
- **Purpose:** RC4 and RC4-40 EVP stream cipher descriptors.
- **Important symbols/config:** `r4_cipher`, `r4_40_cipher`, variable key length flag.
- **Dependencies:** `OPENSSL_NO_RC4`.
- **Integration role:** Legacy RC4 method exports.
- **Risks:** Cryptographically broken stream cipher.
- **Study notes:** Descriptor-only definitions.

## `sources/security/openssl/crypto/evp/e_rc4_hmac_md5.c`
- **Purpose:** RC4-HMAC-MD5 composite cipher descriptor.
- **Important symbols/config:** AEAD flag + stream + variable length; optional NID.
- **Dependencies:** both RC4 and MD5 enabled.
- **Integration role:** Legacy TLS composite cipher hook.
- **Risks:** Insecure primitive combo by modern standards.
- **Study notes:** Gated tightly by compile-time flags.

## `sources/security/openssl/crypto/evp/e_rc5.c`
- **Purpose:** RC5 EVP block cipher definitions.
- **Important symbols/config:** `IMPLEMENT_BLOCK_CIPHER(rc5_32_12_16, ... EVP_CIPH_VARIABLE_LENGTH | EVP_CIPH_CTRL_INIT)`.
- **Dependencies:** `OPENSSL_NO_RC5`.
- **Integration role:** Legacy RC5 support.
- **Risks:** Obsolete/disabled in many builds.
- **Study notes:** Minimal wrapper file.

## `sources/security/openssl/crypto/evp/e_seed.c`
- **Purpose:** SEED block cipher EVP definitions.
- **Important symbols/config:** `IMPLEMENT_BLOCK_CIPHER(seed, ... EVP_CIPH_FLAG_DEFAULT_ASN1)`.
- **Dependencies:** SEED implementation and build inclusion.
- **Integration role:** Adds `EVP_seed_*` methods for legacy/global table.
- **Risks:** None beyond legacy algorithm policy concerns.
- **Study notes:** Single macro instantiation.

## `sources/security/openssl/crypto/evp/e_sm4.c`
- **Purpose:** SM4 EVP descriptors for CBC/ECB/OFB/CFB/CTR.
- **Important symbols/config:** local `BLOCK_CIPHER_generic`, `DEFINE_BLOCK_CIPHERS`.
- **Dependencies:** `OPENSSL_NO_SM4`.
- **Integration role:** Provides SM4 methods and supports aliases from registry code.
- **Risks:** Descriptor accuracy for mode flags/IV lengths is critical.
- **Study notes:** Pattern parallels AES/Camellia descriptor files.

## `sources/security/openssl/crypto/evp/e_xcbc_d.c`
- **Purpose:** DESX-CBC (`desx_cbc`) EVP descriptor.
- **Important symbols/config:** static `d_xcbc_cipher` with `NID_desx_cbc`.
- **Dependencies:** DES enabled.
- **Integration role:** Legacy DESX method export.
- **Risks:** Legacy cipher exposure.
- **Study notes:** Single-method file.

## `sources/security/openssl/crypto/evp/ec_ctrl.c`
- **Purpose:** EC/SM2 ECDH and keygen parameter control helpers, primarily `OSSL_PARAM` based with some ctrl wrappers.
- **Important symbols/config:** `evp_pkey_ctx_getset_ecdh_param_checks()`, cofactor/kdf/md/outlen/ukm setters/getters, curve/param-encoding ctrl wrappers.
- **Dependencies:** `OSSL_EXCHANGE_PARAM_*`, `OSSL_PKEY_PARAM_*`, strict param helpers, legacy ctrl path.
- **Integration role:** User-facing EVP_PKEY EC control API compatibility layer across legacy/provider implementations.
- **Risks:** Return semantics include legacy `-2`; `set0_*` ownership transfer/free-on-success; provider validation for cofactor mode range.
- **Study notes:** Mirrors DH control style closely; good comparative reading with `dh_ctrl.c`.

