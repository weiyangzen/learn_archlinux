# Research: sources/security/openssl/providers/implementations/include/prov/__DECC_INCLUDE_PROLOGUE.H

Source group: `group-027048-377b79230402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/implementations/include/prov/__DECC_INCLUDE_EPILOGUE.H`
- **Purpose:** VMS/HP C include epilogue that restores compiler symbol-handling state after provider headers.
- **Important symbols/config:** `#pragma names restore`, guarded by `#ifndef __cplusplus`.
- **Dependencies:** Relies on matching prologue (`__DECC_INCLUDE_PROLOGUE.H`) save point.
- **Integration role:** Auto-included on that toolchain to prevent pragma leakage across unrelated headers.
- **Risks / study notes:** Mispaired include order can leave altered symbol rules active; intentionally no-op for C++.

### `sources/security/openssl/providers/implementations/include/prov/__DECC_INCLUDE_PROLOGUE.H`
- **Purpose:** VMS/HP C include prologue that saves naming state and enables symbol shortening.
- **Important symbols/config:** `#pragma names save` and `#pragma names as_is,shortened` (31+ chars condensed with CRC suffix).
- **Dependencies:** Paired with epilogue restore; disabled for `__cplusplus`.
- **Integration role:** Keeps long provider symbol names workable on legacy VMS toolchains.
- **Risks / study notes:** If epilogue is skipped, build-wide symbol mapping side effects are possible.

### `sources/security/openssl/providers/implementations/include/prov/blake2.h`
- **Purpose:** Core provider-local BLAKE2s/BLAKE2b constants, parameter structs, contexts, and API declarations.
- **Important symbols/config:** `BLAKE2{S,B}_*BYTES`, `BLAKE2{S,B}_PARAM`, `BLAKE2{S,B}_CTX`, init/update/final APIs, ctx param getters/setters.
- **Dependencies:** `openssl/e_os2.h`, `crypto/evp.h`, provider digest function typedefs.
- **Integration role:** Shared contract between BLAKE2 digest and BLAKE2 MAC implementations in provider code.
- **Risks / study notes:** Comment notes setters do not validate input; validation is delegated (e.g., MAC control path), so call-site discipline matters.

### `sources/security/openssl/providers/implementations/include/prov/blake2_params.inc.in`
- **Purpose:** Template-generated parameter decoder code for BLAKE2 MAC/digest context params.
- **Important symbols/config:** Uses `produce_param_decoder` to generate `blake2_get_ctx` and `blake2_mac_set_ctx` decoders for size/key/custom/salt.
- **Dependencies:** OpenSSL Perl build-time generation (`OpenSSL::paramnames`), runtime `internal/common.h`.
- **Integration role:** Centralizes OSSL_PARAM decode boilerplate and keeps param handling consistent.
- **Risks / study notes:** Generated output must stay synced with supported params in C implementations.

### `sources/security/openssl/providers/implementations/include/prov/ciphercommon.h`
- **Purpose:** Main shared framework for provider symmetric cipher contexts, dispatch wiring, and generic mode helpers.
- **Important symbols/config:** `PROV_CIPHER_CTX`, `PROV_CIPHER_HW`, internal flags (`PROV_CIPHER_FLAG_*`), IV state constants, large macro suite (`IMPLEMENT_generic_cipher*`, hardware-mode helper macros).
- **Dependencies:** Core provider APIs (`core_dispatch`, `params`), EVP mode constants, `crypto/modes.h`, FIPS self-test hooks when `FIPS_MODULE`.
- **Integration role:** Backbone for most block/stream cipher implementations (AES/ARIA/Camellia/etc.) and parameter plumbing.
- **Risks / study notes:** Heavy macro expansion can hide control flow/ownership details; IV/key state bits and mode-specific `num/bufsz` handling are common bug surfaces.

### `sources/security/openssl/providers/implementations/include/prov/ciphercommon_aead.h`
- **Purpose:** AEAD-specific glue macros layered on top of `ciphercommon.h`.
- **Important symbols/config:** `AEAD_FLAGS`, `UNINITIALISED_SIZET`, `IMPLEMENT_aead_cipher(...)` dispatch constructor macro.
- **Dependencies:** Expects generic cipher param helpers and algorithm-specific `ossl_<mode>_*` functions.
- **Integration role:** Standardizes provider dispatch tables for GCM/CCM/other AEAD stream-style ciphers.
- **Risks / study notes:** Macro requires strict naming conventions; mismatch in symbol names breaks registration silently at compile/link time.

### `sources/security/openssl/providers/implementations/include/prov/ciphercommon_ccm.h`
- **Purpose:** Shared CCM mode context and hardware abstraction for provider ciphers (AES/ARIA).
- **Important symbols/config:** `PROV_CCM_CTX` state bits (`key_set`, `iv_set`, `tag_set`, `len_set`), RFC3610 `l/m`, TLS AAD fields, `PROV_CCM_HW` vtable.
- **Dependencies:** `prov/ciphercommon.h`, `ciphercommon_aead.h`, `CCM128_CONTEXT`; optional s390x KMAC param struct.
- **Integration role:** Unified CCM lifecycle (`einit/dinit/update/final`, setiv/setaad/gettag, auth enc/dec) across algorithms/hw backends.
- **Risks / study notes:** CCM requires strict message-length/tag/AAD ordering; state-flag misuse is a typical correctness and interop risk.

### `sources/security/openssl/providers/implementations/include/prov/ciphercommon_gcm.h`
- **Purpose:** Shared GCM mode context and hardware abstraction for provider ciphers.
- **Important symbols/config:** `PROV_GCM_CTX`, IV/tag constants (`GCM_IV_DEFAULT_SIZE`, `GCM_TAG_MAX_SIZE`), IV state machine, `GCM_HW_SET_KEY_CTR_FN`.
- **Dependencies:** `openssl/aes.h`, `prov/ciphercommon.h`, `ciphercommon_aead.h`; optional s390x KMA param struct.
- **Integration role:** Common API surface for GCM init/AAD/update/final/oneshot and TLS record bookkeeping.
- **Risks / study notes:** Nonce management (`iv_gen_rand`, `iv_state`) and tag length handling are high-impact security-sensitive paths.

### `sources/security/openssl/providers/implementations/include/prov/decoders.h`
- **Purpose:** Internal decoder entry points for specific DER transformations.
- **Important symbols/config:** `ossl_epki2pki_der_decode`, `ossl_spki2typespki_der_decode`.
- **Dependencies:** `openssl/core.h` callbacks, passphrase callbacks, `OSSL_LIB_CTX`.
- **Integration role:** Adapter functions used by provider decoder pipelines.
- **Risks / study notes:** Callback-driven decode paths must preserve selection semantics and passphrase handling correctness.

### `sources/security/openssl/providers/implementations/include/prov/digestcommon.h`
- **Purpose:** Shared digest-provider scaffolding macros for context lifecycle and dispatch table construction.
- **Important symbols/config:** digest flags (`PROV_DIGEST_FLAG_XOF`, `...ALGID_ABSENT`), constructor macros (`IMPLEMENT_digest_functions*`), FIPS `DIGEST_PROV_CHECK`.
- **Dependencies:** provider-common runtime checks, core dispatch/types, params.
- **Integration role:** Standard pattern for digest implementations to expose OSSL dispatch methods with minimal boilerplate.
- **Risks / study notes:** Macro-generated code can obscure allocation/cleanup paths; verify `final` output size checks and settable ctx param behavior per digest.

### `sources/security/openssl/providers/implementations/include/prov/drbg.h`
- **Purpose:** Central provider DRBG state definition and API for instantiate/reseed/generate/locking/param IO.
- **Important symbols/config:** `PROV_DRBG` struct (callbacks, parent RNG hooks, reseed counters/timers, entropy limits), defaults (`RESEED_INTERVAL`, `TIME_INTERVAL`), `DRBG_DEFAULT_PERS_STRING`.
- **Dependencies:** EVP/core params, provider context, seeding/security checks, TSAN qualifiers.
- **Integration role:** Common engine for CTR/HASH/HMAC DRBG providers and parent-child reseed propagation.
- **Risks / study notes:** Concurrency and fork-safety are explicit concerns (`lock`, `fork_id`); reseed policy and entropy length bounds are critical security controls.

### `sources/security/openssl/providers/implementations/include/prov/eckem.h`
- **Purpose:** Minimal constants/API for EC KEM mode mapping.
- **Important symbols/config:** `KEM_MODE_UNDEFINED`, `KEM_MODE_DHKEM`, `ossl_eckem_modename2id`.
- **Dependencies:** None beyond standard headers in includers.
- **Integration role:** Provides shared mode-id normalization for EC KEM implementations.
- **Risks / study notes:** Unknown/alias mode names must be handled predictably by callers.

### `sources/security/openssl/providers/implementations/include/prov/ecx.h`
- **Purpose:** Internal ECX/EC DHKEM private-key derivation helpers and RFC9180 label constants.
- **Important symbols/config:** Label macros (`OSSL_DHKEM_LABEL_*`), APIs `ossl_ecx_dhkem_derive_private`, `ossl_ec_dhkem_derive_private`.
- **Dependencies:** EC/BN types, `crypto/types.h`; active only when EC is enabled.
- **Integration role:** Shared derivation primitives for DHKEM-style key schedule operations.
- **Risks / study notes:** Uses fixed label byte strings (EBCDIC-safe hex); interoperability depends on exact label bytes and KDF transcript adherence.

### `sources/security/openssl/providers/implementations/include/prov/endecoder_local.h`
- **Purpose:** Internal helpers used by provider encoders/decoders for keymgmt dispatch access and DER loading/conversion.
- **Important symbols/config:** `ossl_prov_get_keymgmt_*`, `ossl_prov_import_key/free_key`, `ossl_prov_der_from_p8`, `ossl_read_der`.
- **Dependencies:** core dispatch/type APIs, `prov/provider_ctx.h`.
- **Integration role:** Reduces duplication in encoder/decoder implementations when interacting with keymgmt operations.
- **Risks / study notes:** DER length/type handling and passphrase-assisted PKCS#8 conversion are sensitive to malformed input handling.

### `sources/security/openssl/providers/implementations/include/prov/file_store_local.h`
- **Purpose:** Declares provider file-store algorithm table symbol.
- **Important symbols/config:** `extern const OSSL_ALGORITHM ossl_any_to_obj_algorithm[]`.
- **Dependencies:** `openssl/types.h`.
- **Integration role:** Used by provider store/decoder paths to map “any input” to object decoding logic.
- **Risks / study notes:** Tiny surface; correctness depends on external table definition consistency.

### `sources/security/openssl/providers/implementations/include/prov/hmac_drbg.h`
- **Purpose:** HMAC-DRBG specific private state and operations.
- **Important symbols/config:** `PROV_DRBG_HMAC` (`EVP_MAC_CTX`, digest descriptor, `K`/`V` state), `ossl_drbg_hmac_init`, `ossl_drbg_hmac_generate`.
- **Dependencies:** EVP MAC/digest APIs, `prov/provider_util.h`.
- **Integration role:** Algorithm-specific backend used by generic DRBG framework.
- **Risks / study notes:** Proper update of K/V state and digest block length is essential for SP800-90A conformance.

### `sources/security/openssl/providers/implementations/include/prov/implementations.h`
- **Purpose:** Massive registry header declaring all provider implementation dispatch tables.
- **Important symbols/config:** `extern const OSSL_DISPATCH ..._functions[]` for digests, ciphers, MACs, KDFs, RNGs, keymgmt, keyexch, signatures, KEM, encoders/decoders, stores, skeymgmt.
- **Dependencies:** `openssl/core.h`, `openssl/types.h`, many compile-time feature guards (`OPENSSL_NO_*`, `FIPS_MODULE`).
- **Integration role:** Central linkage contract between algorithm registration tables and implementation units.
- **Risks / study notes:** High maintenance load; symbol/guard mismatches can cause build breaks or silent algorithm absence.

### `sources/security/openssl/providers/implementations/include/prov/kdfexchange.h`
- **Purpose:** Shared refcounted holder for provider-side KDF key-exchange data.
- **Important symbols/config:** `KDF_DATA` (`libctx`, `refcnt`), `ossl_kdf_data_new/free/up_ref`.
- **Dependencies:** `openssl/crypto.h`, `internal/refcount.h`.
- **Integration role:** Provides lifetime-managed shared state for KDF-backed key exchange implementations.
- **Risks / study notes:** Refcount correctness is key; leaks/double-frees possible if ownership contracts are violated.

### `sources/security/openssl/providers/implementations/include/prov/lms_codecs.h`
- **Purpose:** LMS public/private key codec helper declarations.
- **Important symbols/config:** `ossl_lms_d2i_PUBKEY`, `ossl_lms_i2d_pubkey`, `ossl_lms_key_to_text`.
- **Dependencies:** gated by `OPENSSL_NO_LMS`; includes `crypto/lms.h`, provider context.
- **Integration role:** Bridges LMS key objects with DER/text encoder/decoder flows.
- **Risks / study notes:** Public key parse/serialize length handling should be audited with malformed LMS blobs.

### `sources/security/openssl/providers/implementations/include/prov/macsignature.h`
- **Purpose:** Shared key container for “MAC-as-signature” provider adapters (HMAC/CMAC/etc.).
- **Important symbols/config:** `MAC_KEY` (raw private key bytes, cipher params, properties, `cmac` selector), new/free/up_ref APIs.
- **Dependencies:** refcount utilities, provider util types (`PROV_CIPHER`).
- **Integration role:** Common ownership/data model for MAC legacy signature keymgmt/signature paths.
- **Risks / study notes:** Sensitive key bytes live in heap fields; cleanup and duplication behavior should be verified in implementations.

### `sources/security/openssl/providers/implementations/include/prov/md5_sha1.h`
- **Purpose:** Combined MD5+SHA1 digest context/API declarations.
- **Important symbols/config:** `MD5_SHA1_CTX`, `MD5_SHA1_DIGEST_LENGTH`, init/update/final/ctrl APIs.
- **Dependencies:** only when MD5 enabled; uses `openssl/md5.h` and `openssl/sha.h`.
- **Integration role:** Supports legacy TLS and compatibility use cases needing concatenated MD5/SHA1.
- **Risks / study notes:** Legacy algorithm combination with known cryptographic weaknesses; should remain compatibility-scoped.

### `sources/security/openssl/providers/implementations/include/prov/ml_common_codecs.h`
- **Purpose:** Shared ASN.1/PKCS#8 format metadata for ML-DSA and ML-KEM codecs.
- **Important symbols/config:** `ML_COMMON_SPKI_OVERHEAD`, `ML_COMMON_SPKI_FMT`, `ML_COMMON_PKCS8_FMT`, `NUM_PKCS8_FORMATS`, format ordering API.
- **Dependencies:** `crypto/ml_dsa.h` type dependencies and provider context.
- **Integration role:** Central schema/offset definitions to parse/emit multiple private key encodings consistently.
- **Risks / study notes:** Offset/magic constants are brittle; any ASN.1 encoding change requires synchronized table updates.

### `sources/security/openssl/providers/implementations/include/prov/ml_dsa.h`
- **Purpose:** Constructor helper declaration for provider ML-DSA key objects.
- **Important symbols/config:** `ossl_prov_ml_dsa_new(PROV_CTX*, propq, evp_type)`.
- **Dependencies:** `crypto/ml_dsa.h`, provider context.
- **Integration role:** Standard creation entry point for ML-DSA keymgmt/codec code paths.
- **Risks / study notes:** Property query (`propq`) and EVP type selection drive backend selection; errors propagate widely.

### `sources/security/openssl/providers/implementations/include/prov/ml_dsa_codecs.h`
- **Purpose:** ML-DSA encode/decode/text conversion API declarations.
- **Important symbols/config:** d2i for pubkey/PKCS8, i2d for pub/prv, `key_to_text`, uses `formats` option for private-key output.
- **Dependencies:** `OPENSSL_NO_ML_DSA` guard, `ml_common_codecs.h`, provider context.
- **Integration role:** Codec layer used by ML-DSA encoder/decoder/provider key utilities.
- **Risks / study notes:** Multiple PKCS#8 format support increases interop surface and parser complexity.

### `sources/security/openssl/providers/implementations/include/prov/ml_kem.h`
- **Purpose:** Constructor helper declaration for provider ML-KEM key objects.
- **Important symbols/config:** `ossl_prov_ml_kem_new(PROV_CTX*, propq, evp_type)`.
- **Dependencies:** `crypto/ml_kem.h`, provider context.
- **Integration role:** Shared key object factory for ML-KEM keymgmt/KEM operations.
- **Risks / study notes:** Same property-driven backend selection concerns as ML-DSA.

### `sources/security/openssl/providers/implementations/include/prov/ml_kem_codecs.h`
- **Purpose:** ML-KEM encode/decode/text conversion API declarations.
- **Important symbols/config:** d2i pub/PKCS8, i2d pub/prv, text export; `formats` for private key encoding.
- **Dependencies:** `OPENSSL_NO_ML_KEM` guard, `ml_common_codecs.h`, provider context.
- **Integration role:** Core codec API for ML-KEM provider encoder/decoder implementations.
- **Risks / study notes:** Private key format polymorphism and legacy format tolerance need robust validation tests.

### `sources/security/openssl/providers/implementations/include/prov/mlx_kem.h`
- **Purpose:** Data structures for hybrid ML-KEM + ECDH-style KEM keys (MLX variants).
- **Important symbols/config:** `ECDH_VINFO`, `MLX_KEY`, state flags `MLX_HAVE_*`, convenience macros `mlx_kem_have_{pubkey,prvkey}`.
- **Dependencies:** EVP, public/internal ML-KEM headers, `crypto/ecx.h`.
- **Integration role:** Container tying classical and PQ key parts for hybrid TLS KEM implementations.
- **Risks / study notes:** Composite-state consistency (`mkey/xkey/state`) is critical; partial key states must be handled defensively.

### `sources/security/openssl/providers/implementations/include/prov/names.h`
- **Purpose:** Canonical provider algorithm name/alias/OID string registry macros.
- **Important symbols/config:** `PROV_NAMES_*` and `PROV_DESCS_*` across ciphers, digests, KDFs, MACs, RANDs, asymmetric/PQ/hybrid algorithms.
- **Dependencies:** None beyond preprocessor; consumed by algorithm tables.
- **Integration role:** Single source for naming consistency in `OSSL_ALGORITHM` registration and fetch aliases.
- **Risks / study notes:** Name/OID mismatches can break fetch/interoperability; this file is high-impact for compatibility behavior.

### `sources/security/openssl/providers/implementations/include/prov/seeding.h`
- **Purpose:** Entropy/nonce acquisition interfaces for provider RNG seeding.
- **Important symbols/config:** hardware entropy (`*_from_tsc`, `*_from_cpu`), dispatch-based seeding setup, get/cleanup entropy/nonce APIs.
- **Dependencies:** provider context, `crypto/rand_pool.h`, core dispatch.
- **Integration role:** Seeding bridge used by DRBG and related RNG components.
- **Risks / study notes:** Entropy source quality/fallback behavior directly affects RNG security posture.

### `sources/security/openssl/providers/implementations/include/prov/skeymgmt_lcl.h`
- **Purpose:** Local declarations for generic secret-key management import/export/free parameter APIs.
- **Important symbols/config:** `generic_import`, `generic_export`, `generic_free`, `generic_imp_settable_params`.
- **Dependencies:** `openssl/core_dispatch.h`.
- **Integration role:** Common skeymgmt function surface for generic and AES secret-key mgmt providers.
- **Risks / study notes:** Small header, but behavior ties into new secret-key mgmt framework; verify param contracts in implementation files.

