# Research: sources/security/openssl/include/crypto/__DECC_INCLUDE_EPILOGUE.H

Source group: `group-027019-0ee7e33e5e49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/include/crypto/__DECC_INCLUDE_EPILOGUE.H`
- **Purpose:** VMS/HP C include epilogue that restores compiler symbol-name handling state after OpenSSL internal headers.
- **Important symbols/config:** `#pragma names restore`; must pair with prologue save.
- **Dependencies:** HP C on VMS pragma semantics; relies on automatic include sequencing.
- **Integration role / risks / study notes:** Prevents leaked compiler naming mode into user code; risk is mismatch with prologue or non-VMS compiler behavior if included manually.

### `sources/security/openssl/include/crypto/__DECC_INCLUDE_PROLOGUE.H`
- **Purpose:** VMS/HP C include prologue that sets symbol-name shortening mode for OpenSSL headers.
- **Important symbols/config:** `#pragma names save`, `#pragma names as_is,shortened` (31-char names shortened with CRC suffix).
- **Dependencies:** HP C on VMS only.
- **Integration role / risks / study notes:** Protects builds on VMS with identifier-length constraints; must be balanced by epilogue restore.

### `sources/security/openssl/include/crypto/aes_platform.h`
- **Purpose:** Central internal AES platform-dispatch header for asm/hardware backends across many architectures.
- **Important symbols/config:** Capability macros (`AESNI_CAPABLE`, `HWAES_CAPABLE`, `VPAES_CAPABLE`, `BSAES_CAPABLE`, `AES_GCM_ASM(...)`), per-arch function aliases (`HWAES_*`), many asm entry-point prototypes.
- **Dependencies:** `openssl/aes.h`, arch capability headers (`arch/arm_arch.h`, `ppc_arch.h`, `riscv_arch.h`, etc.), CPUID globals (`OPENSSL_*cap_P`), compile flags (`AES_ASM`, `OPENSSL_CPUID_OBJ`).
- **Integration role / risks / study notes:** Core glue between generic EVP/cipher code and optimized implementations; major risk is wrong capability gating causing bad dispatch or undefined symbols. Study with `crypto/aes/*` + arch asm sources together.

### `sources/security/openssl/include/crypto/aria.h`
- **Purpose:** Internal ARIA block cipher key schedule/context declarations.
- **Important symbols/config:** `ARIA_KEY`, `ARIA_u128`, constants (`ARIA_BLOCK_SIZE`, `ARIA_MAX_KEYS`), `ossl_aria_set_{encrypt,decrypt}_key`, `ossl_aria_encrypt`.
- **Dependencies:** `openssl/opensslconf.h`; disabled by `OPENSSL_NO_ARIA`.
- **Integration role / risks / study notes:** Used by ARIA EVP/provider implementations; risk is endian/alignment assumptions in union usage and wrong key-size handling.

### `sources/security/openssl/include/crypto/asn1.h`
- **Purpose:** Internal ASN.1 core structures and internal EVP-PKEY ASN.1 method interface.
- **Important symbols/config:** Internal `struct asn1_string_st`, `struct evp_pkey_asn1_method_st`, ASN1 flag macros, many helper APIs (`ossl_x509_algor_*`, `asn1_item_embed_d2i`, UTF-8 helpers).
- **Dependencies:** Public ASN.1/X509/EVP types and provider core callbacks (`OSSL_FUNC_keymgmt_import_fn`).
- **Integration role / risks / study notes:** Bridge between legacy ASN.1 key encodings and provider keymgmt import/export; high-risk area for parsing correctness and compatibility regressions.

### `sources/security/openssl/include/crypto/asn1_dsa.h`
- **Purpose:** Internal DER encode/decode helpers for DSA signatures and integers.
- **Important symbols/config:** `ossl_encode_der_*`, `ossl_decode_der_*`, `ossl_decode_der_dsa_sig`.
- **Dependencies:** `internal/packet.h`, `WPACKET/PACKET`, `BIGNUM`.
- **Integration role / risks / study notes:** Used in strict DER signature processing paths; risks include malleability/acceptance bugs if length/integer normalization rules are mishandled.

### `sources/security/openssl/include/crypto/asn1err.h`
- **Purpose:** Generated ASN.1 error-string loader declaration.
- **Important symbols/config:** `ossl_err_load_ASN1_strings`.
- **Dependencies:** OpenSSL error framework headers.
- **Integration role / risks / study notes:** Enables human-readable ASN.1 errors; regenerated via `mkerr.pl`, so manual edits are lost.

### `sources/security/openssl/include/crypto/async.h`
- **Purpose:** Internal async subsystem lifecycle declarations.
- **Important symbols/config:** `async_init`, `async_deinit`.
- **Dependencies:** Public `<openssl/async.h>`.
- **Integration role / risks / study notes:** Called by global init/cleanup; incorrect sequencing can leak async resources.

### `sources/security/openssl/include/crypto/asyncerr.h`
- **Purpose:** Generated ASYNC error-loader declaration.
- **Important symbols/config:** `ossl_err_load_ASYNC_strings`.
- **Dependencies:** OpenSSL error headers.
- **Integration role / risks / study notes:** Pure error-string plumbing; keep generated.

### `sources/security/openssl/include/crypto/bioerr.h`
- **Purpose:** Generated BIO error-loader declaration.
- **Important symbols/config:** `ossl_err_load_BIO_strings`.
- **Dependencies:** OpenSSL error headers.
- **Integration role / risks / study notes:** Error text registration only.

### `sources/security/openssl/include/crypto/bn.h`
- **Purpose:** Internal BIGNUM low-level API, constant-time “fixed_top” ops, and prime-generation helpers.
- **Important symbols/config:** limb management (`bn_wexpand`, `bn_set_words`), fixed-top arithmetic APIs, Miller-Rabin statuses, FIPS 186-5 RSA prime helpers, s390x accel hooks.
- **Dependencies:** `<openssl/bn.h>`, `BN_CTX`, `BN_MONT_CTX`, platform macros.
- **Integration role / risks / study notes:** Foundational arithmetic layer for RSA/DSA/DH/EC; high risk in constant-time preconditions and top-normalization invariants (`bn_correct_top` vs fixed-top calls).

### `sources/security/openssl/include/crypto/bn_dh.h`
- **Purpose:** Declares static DH/MODP/FFDHE parameter BIGNUM constants.
- **Important symbols/config:** `ossl_bignum_dh*_{p,q,g}`, `ossl_bignum_ffdhe*_{p,q}`, `ossl_bignum_modp*_{p,q}`, `ossl_bignum_const_2`.
- **Dependencies:** `<openssl/bn.h>`.
- **Integration role / risks / study notes:** Shared parameter sources for DH group creation/validation; risk is mismatch with RFC/FIPS values if constants drift.

### `sources/security/openssl/include/crypto/bn_srp.h`
- **Purpose:** Declares SRP group and generator BIGNUM constants.
- **Important symbols/config:** `ossl_bn_group_*`, `ossl_bn_generator_{2,5,19}`.
- **Dependencies:** `<openssl/bn.h>`, gated by `OPENSSL_NO_SRP`.
- **Integration role / risks / study notes:** Used by SRP support paths; low-level constant registry.

### `sources/security/openssl/include/crypto/bnerr.h`
- **Purpose:** Generated BN error-loader declaration.
- **Important symbols/config:** `ossl_err_load_BN_strings`.
- **Dependencies:** Error framework headers.
- **Integration role / risks / study notes:** Error-text initialization only.

### `sources/security/openssl/include/crypto/buffererr.h`
- **Purpose:** Generated BUF module error-loader declaration.
- **Important symbols/config:** `ossl_err_load_BUF_strings`.
- **Dependencies:** Error framework headers.
- **Integration role / risks / study notes:** Boilerplate generated header.

### `sources/security/openssl/include/crypto/chacha.h`
- **Purpose:** Internal ChaCha20 core API and constants.
- **Important symbols/config:** `ChaCha20_ctr32`, optional `ChaCha20_ctr32_c`, `CHACHA_U8TOU32`, key/counter/block-size macros.
- **Dependencies:** `<stddef.h>` only.
- **Integration role / risks / study notes:** Used by cipher mode wrappers (e.g., ChaCha20-Poly1305); key/counter are word arrays in host order, so caller-side packing correctness is critical.

### `sources/security/openssl/include/crypto/cmac.h`
- **Purpose:** Internal CMAC init variant supporting provider-style params.
- **Important symbols/config:** `ossl_cmac_init(..., const OSSL_PARAM param[])`.
- **Dependencies:** `<openssl/cmac.h>`, `<openssl/params.h>`, EVP types.
- **Integration role / risks / study notes:** Bridges legacy CMAC context setup with parameterized initialization.

### `sources/security/openssl/include/crypto/cmll_platform.h`
- **Purpose:** Camellia platform-acceleration declarations (SPARC T4 path).
- **Important symbols/config:** `SPARC_CMLL_CAPABLE`, `cmll_t4_*` functions.
- **Dependencies:** `CMLL_ASM`, SPARC arch header, `<openssl/camellia.h>`, `OPENSSL_NO_CAMELLIA`.
- **Integration role / risks / study notes:** Dispatch glue for Camellia asm routines; narrow architecture scope.

### `sources/security/openssl/include/crypto/cmperr.h`
- **Purpose:** Generated CMP error-loader declaration.
- **Important symbols/config:** `ossl_err_load_CMP_strings` under `!OPENSSL_NO_CMP`.
- **Dependencies:** Error headers and feature macro.
- **Integration role / risks / study notes:** Conditional error registration.

### `sources/security/openssl/include/crypto/cmserr.h`
- **Purpose:** Generated CMS error-loader declaration.
- **Important symbols/config:** `ossl_err_load_CMS_strings` under `!OPENSSL_NO_CMS`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate, feature-gated.

### `sources/security/openssl/include/crypto/comperr.h`
- **Purpose:** Generated COMP error-loader declaration.
- **Important symbols/config:** `ossl_err_load_COMP_strings` under `!OPENSSL_NO_COMP`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Error-string hook only.

### `sources/security/openssl/include/crypto/conferr.h`
- **Purpose:** Generated CONF error-loader declaration.
- **Important symbols/config:** `ossl_err_load_CONF_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Used by config subsystem init.

### `sources/security/openssl/include/crypto/context.h`
- **Purpose:** Internal `OSSL_LIB_CTX` component constructor/destructor registry.
- **Important symbols/config:** `ossl_*_new/free` pairs for provider store, property data, rand contexts, thread contexts, callbacks, etc.
- **Dependencies:** `<openssl/core.h>`, thread macro guards.
- **Integration role / risks / study notes:** Central lifecycle wiring for per-libctx subsystems; risks are init/free symmetry bugs and thread cleanup ordering.

### `sources/security/openssl/include/crypto/crmferr.h`
- **Purpose:** Generated CRMF error-loader declaration.
- **Important symbols/config:** `ossl_err_load_CRMF_strings` under `!OPENSSL_NO_CRMF`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Conditional loader only.

### `sources/security/openssl/include/crypto/cryptlib.h`
- **Purpose:** Internal crypto-library init/thread/error utility declarations.
- **Important symbols/config:** thread registration APIs, `OPENSSL_INIT_BASE_ONLY`, `ossl_malloc_setup_failures`, internal ex-data allocator helper.
- **Dependencies:** `<openssl/core.h>`, `internal/cryptlib.h`.
- **Integration role / risks / study notes:** Cross-cutting init/cleanup control; misuse can break global init semantics or thread-local cleanup.

### `sources/security/openssl/include/crypto/cryptoerr.h`
- **Purpose:** Generated CRYPTO core error-loader declaration.
- **Important symbols/config:** `ossl_err_load_CRYPTO_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Base error text registration.

### `sources/security/openssl/include/crypto/cterr.h`
- **Purpose:** Generated CT error-loader declaration.
- **Important symbols/config:** `ossl_err_load_CT_strings` under `!OPENSSL_NO_CT`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Feature-gated boilerplate.

### `sources/security/openssl/include/crypto/ctype.h`
- **Purpose:** OpenSSL-controlled ASCII/EBCDIC-safe ctype layer.
- **Important symbols/config:** `CTYPE_MASK_*`, `ossl_ctype_check`, `ossl_toascii/fromascii`, wrappers like `ossl_isdigit`, `ossl_isbase64`.
- **Dependencies:** `<openssl/e_os2.h>`, `CHARSET_EBCDIC`.
- **Integration role / risks / study notes:** Prevents locale/extended-char surprises in parser code; risk if callers pass signed `char` without cast.

### `sources/security/openssl/include/crypto/decoder.h`
- **Purpose:** Internal decoder object/instance/cache APIs (provider-backed decoding framework).
- **Important symbols/config:** `ossl_decoder_from_algorithm`, decoder-instance constructors, hard-error flags, cache flush/remove APIs.
- **Dependencies:** `<openssl/decoder.h>`, provider/libctx types.
- **Integration role / risks / study notes:** Supports dynamic algorithm loading and decode pipelines; cache invalidation correctness matters on provider load/unload.

### `sources/security/openssl/include/crypto/decodererr.h`
- **Purpose:** Generated OSSL_DECODER error-loader declaration.
- **Important symbols/config:** `ossl_err_load_OSSL_DECODER_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/des_platform.h`
- **Purpose:** DES/3DES SPARC hardware-accel declarations.
- **Important symbols/config:** `SPARC_DES_CAPABLE`, `des_t4_*` functions.
- **Dependencies:** `DES_ASM`, SPARC arch header, `<openssl/des.h>`, `OPENSSL_NO_DES`.
- **Integration role / risks / study notes:** Legacy cipher acceleration path; architecture-limited.

### `sources/security/openssl/include/crypto/dh.h`
- **Purpose:** Internal DH object, params/key import-export, generation, validation, and KDF helpers.
- **Important symbols/config:** `ossl_dh_new*_ex`, FFC parameter generation, named-group cache helpers, `ossl_dh_kdf_X9_42_asn1`, fromdata/todata APIs.
- **Dependencies:** `<openssl/dh.h>`, `<openssl/params.h>`, `internal/ffc.h`.
- **Integration role / risks / study notes:** Bridges legacy DH and provider keymgmt flows; correctness/security rely on strict public/private key checks.

### `sources/security/openssl/include/crypto/dherr.h`
- **Purpose:** Generated DH error-loader declaration.
- **Important symbols/config:** `ossl_err_load_DH_strings` under `!OPENSSL_NO_DH`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Feature-gated error strings.

### `sources/security/openssl/include/crypto/dsa.h`
- **Purpose:** Internal DSA object, parameter generation, signing, validation, and provider-data conversion API.
- **Important symbols/config:** paramgen type constants, `ossl_dsa_sign_int`, `ossl_dsa_generate_ffc_parameters`, key checks/dup/fromdata.
- **Dependencies:** `<openssl/dsa.h>`, `internal/ffc.h`, libctx/propq.
- **Integration role / risks / study notes:** Core DSA math/validation boundary; nonce handling (`nonce_type`, deterministic options) is security-sensitive.

### `sources/security/openssl/include/crypto/dsaerr.h`
- **Purpose:** Generated DSA error-loader declaration.
- **Important symbols/config:** `ossl_err_load_DSA_strings` under `!OPENSSL_NO_DSA`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/dso_conf.h.in`
- **Purpose:** Template for generated DSO configuration header per build target.
- **Important symbols/config:** emits `DSO_*` macros based on `dso_scheme`; sets `DSO_EXTENSION`.
- **Dependencies:** OpenSSL Configure/perl template engine; target metadata.
- **Integration role / risks / study notes:** Build-time portability switchboard for dynamic loading; manual edits meaningless after regeneration.

### `sources/security/openssl/include/crypto/ec.h`
- **Purpose:** Internal classic-EC helpers for key checks, encoding conversions, backend/provider interop, and ECDSA/ECDH extras.
- **Important symbols/config:** curve-name mapping funcs, `ossl_ec_group_do_inverse_ord`, `ossl_ecdh_kdf_X9_63`, fromdata/todata, deterministic ECDSA, DHKEM keygen.
- **Dependencies:** `<openssl/ec.h>`, `<openssl/core.h>`, `crypto/types.h`, `OPENSSL_NO_EC`.
- **Integration role / risks / study notes:** Interface between EC math/backend and EVP/provider APIs; critical risk zone for key validation and parameter-encoding correctness.

### `sources/security/openssl/include/crypto/ecerr.h`
- **Purpose:** Generated EC error-loader declaration.
- **Important symbols/config:** `ossl_err_load_EC_strings` under `!OPENSSL_NO_EC`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/ecx.h`
- **Purpose:** Internal X25519/X448/Ed25519/Ed448 key model and primitive API.
- **Important symbols/config:** key sizes/security bits constants, `ECX_KEY` structure, raw primitive entry points, import/export helpers, PKCS#8 decoding helpers.
- **Dependencies:** provider/libctx types, refcount support, `OPENSSL_NO_ECX`.
- **Integration role / risks / study notes:** Core modern-curve implementation boundary; high sensitivity around key memory ownership, selection-based dup/copy, and context/domain flags in EdDSA.

### `sources/security/openssl/include/crypto/encoder.h`
- **Purpose:** Internal encoder metadata/cache control APIs.
- **Important symbols/config:** `ossl_encoder_get_number`, store cache flush/remove.
- **Dependencies:** `<openssl/types.h>`, provider/libctx framework.
- **Integration role / risks / study notes:** Mirrors decoder side for provider lifecycle hygiene.

### `sources/security/openssl/include/crypto/encodererr.h`
- **Purpose:** Generated OSSL_ENCODER error-loader declaration.
- **Important symbols/config:** `ossl_err_load_OSSL_ENCODER_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/err.h`
- **Purpose:** Internal ERR subsystem loader/state helpers.
- **Important symbols/config:** `ossl_err_load_ERR_strings`, `ossl_err_load_crypto_strings`, `err_shelve_state` / `err_unshelve_state`.
- **Dependencies:** ERR subsystem internals.
- **Integration role / risks / study notes:** Enables temporary error-stack preservation across layered operations; misuse can hide important errors.

### `sources/security/openssl/include/crypto/ess.h`
- **Purpose:** Internal ESS ASN.1 structure definitions (SigningCertificate / ESSCertID variants).
- **Important symbols/config:** `ESS_issuer_serial`, `ESS_cert_id`, `ESS_signing_cert`, V2 variants with hash algorithm fields.
- **Dependencies:** ASN.1/X509-related public headers and stacks.
- **Integration role / risks / study notes:** Supports CMS/TS signature attributes; careful handling needed for SHA-1 legacy vs v2 hash algorithm selection.

### `sources/security/openssl/include/crypto/esserr.h`
- **Purpose:** Generated ESS error-loader declaration.
- **Important symbols/config:** `ossl_err_load_ESS_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/evp.h`
- **Purpose:** Massive internal EVP core header: key/method object layouts, provider dispatch hooks, cache bridging, and utility APIs.
- **Important symbols/config:** internal structs (`EVP_PKEY_CTX`, `EVP_MD`, `EVP_CIPHER`, `EVP_PKEY`, `EVP_MAC`, `EVP_KDF`, `EVP_SKEY`), legacy/provider state macros, operation-cache APIs, ctrl/param translation helpers.
- **Dependencies:** `<openssl/evp.h>`, core dispatch headers, `crypto/ecx.h`, provider keymgmt ecosystem.
- **Integration role / risks / study notes:** Central compatibility layer between legacy EVP and provider model; highest risk is state-machine mismatch (legacy vs provider), cache invalidation, and ownership/refcount errors.

### `sources/security/openssl/include/crypto/evperr.h`
- **Purpose:** Generated EVP error-loader declaration.
- **Important symbols/config:** `ossl_err_load_EVP_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/httperr.h`
- **Purpose:** Generated HTTP error-loader declaration.
- **Important symbols/config:** `ossl_err_load_HTTP_strings` under `!OPENSSL_NO_HTTP`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Feature-gated.

### `sources/security/openssl/include/crypto/lhash.h`
- **Purpose:** Internal case-insensitive LHASH string hash helper declaration.
- **Important symbols/config:** `ossl_lh_strcasehash`.
- **Dependencies:** none beyond C ABI.
- **Integration role / risks / study notes:** Utility used by hash-table users needing case-insensitive keys; collision behavior impacts table performance only.

### `sources/security/openssl/include/crypto/lms.h`
- **Purpose:** Internal LMS/LM-OTS key and parameter model for hash-based signatures.
- **Important symbols/config:** IANA parameter IDs, `LM_OTS_PARAMS`, `LMS_PARAMS`, `LMS_KEY`, pubkey parse/decode helpers, key capability/equality helpers.
- **Dependencies:** `crypto/types.h`, `openssl/params.h`, `OPENSSL_NO_LMS`.
- **Integration role / risks / study notes:** Backbone for LMS provider implementation; constraints like digest-name/size compatibility are security/interop critical.

### `sources/security/openssl/include/crypto/lms_sig.h`
- **Purpose:** Internal LMS/LM-OTS signature representation, parsing, and verification API.
- **Important symbols/config:** domain-separation constants (`OSSL_LMS_D_*`), `LM_OTS_SIG`, `LMS_SIG`, decode-from-packet helpers, verify and pubkey-reconstruction functions.
- **Dependencies:** `lms.h`, `internal/packet.h`.
- **Integration role / risks / study notes:** Signature verification core; packet parsing and parameter matching are key attack surfaces.

### `sources/security/openssl/include/crypto/lms_util.h`
- **Purpose:** Inline LMS utility helpers for coefficient extraction and digest-context setup.
- **Important symbols/config:** `HASH_NOT_MATCHED`, `lms_ots_coef`, `lms_evp_md_ctx_init` (sets SHAKE XOF length).
- **Dependencies:** packet/params/core_names/evp headers.
- **Integration role / risks / study notes:** Small but security-relevant helpers; SHAKE output length setup is easy to get wrong and would break correctness.

### `sources/security/openssl/include/crypto/md32_common.inc`
- **Purpose:** Shared implementation template for classic 32-bit hash update/final/transform logic.
- **Important symbols/config:** required macro contract (`HASH_*`, `DATA_ORDER_IS_*`), byte-order helpers, optional inline asm rotations/bswap optimizations, generic `HASH_UPDATE/HASH_FINAL`.
- **Dependencies:** `openssl/crypto.h`, `internal/common.h`, algorithm-specific macro definitions.
- **Integration role / risks / study notes:** Reused by MD5/SHA1/SHA256-style code; macro misuse yields subtle digest bugs. Study with one concrete instantiation.

### `sources/security/openssl/include/crypto/ml_dsa.h`
- **Purpose:** Internal ML-DSA (post-quantum signature, FIPS 204) key/sign/verify API.
- **Important symbols/config:** parameter-size constants for 44/65/87 sets, `ML_DSA_PARAMS`, key lifecycle APIs, `mu` hashing helpers, sign/verify with context/randomness options.
- **Dependencies:** `crypto/types.h`, EVP digest usage, libctx/propq.
- **Integration role / risks / study notes:** PQ signature core; risks include strict length/context constraints, seed/private-key handling flags, and deterministic vs randomized behavior.

### `sources/security/openssl/include/crypto/ml_kem.h`
- **Purpose:** Internal ML-KEM (FIPS 203) key model, variant parameters, encode/decode, encapsulation/decapsulation API.
- **Important symbols/config:** variant constants (512/768/1024), `ML_KEM_VINFO`, `ML_KEM_KEY`, provider flags (PCT/seed preferences), parse/encode/encap/decap functions.
- **Dependencies:** EVP/core dispatch, OpenSSL PQ key framework.
- **Integration role / risks / study notes:** PQ KEM engine boundary; major risks are key immutability/ownership rules, seed parsing, and contributory KDF/hash consistency.

### `sources/security/openssl/include/crypto/modes.h`
- **Purpose:** Internal block-mode primitives/types (GCM/CCM/XTS/OCB/SIV) and endian/alignment utilities.
- **Important symbols/config:** portable integer types, `GETU32/PUTU32`, `u128`, `gcm128_context`, `xts128_context`, `ocb128_context`, `siv128_context`, max XTS blocks constant.
- **Dependencies:** `<openssl/modes.h>`, asm/arch feature macros, optional OCB/SIV feature guards.
- **Integration role / risks / study notes:** Shared low-level mode substrate for many ciphers; risks include strict struct layout assumptions used by asm and alignment-sensitive macros.

### `sources/security/openssl/include/crypto/objects.h`
- **Purpose:** Internal object subsystem cleanup declaration.
- **Important symbols/config:** `ossl_obj_cleanup_int`.
- **Dependencies:** `<openssl/objects.h>`.
- **Integration role / risks / study notes:** Called during teardown for OBJ database internals.

### `sources/security/openssl/include/crypto/objectserr.h`
- **Purpose:** Generated OBJ error-loader declaration.
- **Important symbols/config:** `ossl_err_load_OBJ_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/ocsperr.h`
- **Purpose:** Generated OCSP error-loader declaration.
- **Important symbols/config:** `ossl_err_load_OCSP_strings` under `!OPENSSL_NO_OCSP`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Feature-gated boilerplate.

### `sources/security/openssl/include/crypto/pem.h`
- **Purpose:** Internal PEM/PVK/BLOB helper API for nonstandard key container parsing.
- **Important symbols/config:** `BLOB_MAX_LENGTH`, `ossl_do_blob_header`, `ossl_do_PVK_header`, `ossl_b2i*` conversion helpers.
- **Dependencies:** `<openssl/pem.h>`, `crypto/types.h`, optional deprecated RSA/DSA APIs.
- **Integration role / risks / study notes:** Interop path for legacy Microsoft-style key blobs; parser bounds and format checks are primary risk.

### `sources/security/openssl/include/crypto/pemerr.h`
- **Purpose:** Generated PEM error-loader declaration.
- **Important symbols/config:** `ossl_err_load_PEM_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/pkcs12err.h`
- **Purpose:** Generated PKCS12 error-loader declaration.
- **Important symbols/config:** `ossl_err_load_PKCS12_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/pkcs7.h`
- **Purpose:** Internal PKCS7 context/libctx/propq wiring helpers.
- **Important symbols/config:** `ossl_pkcs7_resolve_libctx`, `ossl_pkcs7_set0_libctx`, `ossl_pkcs7_set1_propq`.
- **Dependencies:** `<openssl/pkcs7.h>`.
- **Integration role / risks / study notes:** Ensures PKCS7 operations use correct fetch context; wrong propagation leads to unexpected provider selection.

### `sources/security/openssl/include/crypto/pkcs7err.h`
- **Purpose:** Generated PKCS7 error-loader declaration.
- **Important symbols/config:** `ossl_err_load_PKCS7_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/poly1305.h`
- **Purpose:** Internal Poly1305 MAC context API and function-pointer dispatch model.
- **Important symbols/config:** `POLY1305` struct (opaque buffer + backend funcs), `Poly1305_{Init,Update,Final}`, size constants.
- **Dependencies:** `<stddef.h>`.
- **Integration role / risks / study notes:** Used heavily by ChaCha20-Poly1305 and others; alignment/opaque-state assumptions must match backend implementations.

### `sources/security/openssl/include/crypto/punycode.h`
- **Purpose:** Internal Punycode and A-label conversion declarations.
- **Important symbols/config:** `ossl_punycode_decode`, `ossl_a2ulabel`.
- **Dependencies:** `<stddef.h>`.
- **Integration role / risks / study notes:** Used in name-processing/IDNA-related paths; bounds handling and Unicode mapping correctness are key.

### `sources/security/openssl/include/crypto/rand.h`
- **Purpose:** Internal RAND subsystem control, entropy/nonces acquisition, and provider-random integration.
- **Important symbols/config:** seed-source macros (`DEVRANDOM*`, `DEVRANDOM_EGD`), pool init/cleanup, entropy/nonce getters/cleaners, random provider load/unload checks, uniform/range uint32 helpers.
- **Dependencies:** `<openssl/rand.h>`, `crypto/rand_pool.h`, platform headers (Apple CommonCrypto optional), FIPS/non-FIPS guards.
- **Integration role / risks / study notes:** Central entropy plumbing; risks are platform seeding assumptions and cleanup/ownership of allocated entropy buffers.

### `sources/security/openssl/include/crypto/rand_pool.h`
- **Purpose:** Internal random-pool container API for collecting entropy inputs.
- **Important symbols/config:** `RAND_POOL` fields, sizing constants (`RAND_POOL_FACTOR`, min/max allocation), add/attach/detach/mix APIs.
- **Dependencies:** `<openssl/rand.h>`, stdio.
- **Integration role / risks / study notes:** Used by RAND seeding callbacks; entropy accounting (`entropy` bits vs byte length) is the critical correctness point.

### `sources/security/openssl/include/crypto/randerr.h`
- **Purpose:** Generated RAND error-loader declaration.
- **Important symbols/config:** `ossl_err_load_RAND_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/rsa.h`
- **Purpose:** Internal RSA core APIs: PSS parameter model, import/export, validation, padding, signing/verification helpers.
- **Important symbols/config:** `RSA_PSS_PARAMS_30`, many `ossl_rsa_pss_params_30_*` accessors, padding check/add routines, fromdata/todata, multiprime generation, ACVP hooks.
- **Dependencies:** `<openssl/rsa.h>`, `<openssl/core.h>`, `crypto/types.h`, feature/FIPS guards.
- **Integration role / risks / study notes:** Security-critical boundary for RSA behavior across legacy/provider APIs; padding and PSS param handling are high-risk areas.

### `sources/security/openssl/include/crypto/rsaerr.h`
- **Purpose:** Generated RSA error-loader declaration.
- **Important symbols/config:** `ossl_err_load_RSA_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/security_bits.h`
- **Purpose:** Utility declaration for security-bit estimation of IFC/FFC parameters.
- **Important symbols/config:** `ossl_ifc_ffc_compute_security_bits(int n)`.
- **Dependencies:** `<stdint.h>`.
- **Integration role / risks / study notes:** Shared policy helper for key-strength reporting and checks.

### `sources/security/openssl/include/crypto/sha.h`
- **Purpose:** Internal SHA helper declarations beyond public API.
- **Important symbols/config:** deprecated init helpers for SHA-512 variants / SHA-256-192, `ossl_sha1`, SP800-185 encoding helpers (`right_encode`, `encode_string`, `bytepad`).
- **Dependencies:** `<openssl/sha.h>`, deprecation guards.
- **Integration role / risks / study notes:** Used by SHAKE/cSHAKE/KMAC-style encoding logic and legacy digest setup paths.

### `sources/security/openssl/include/crypto/siphash.h`
- **Purpose:** Internal SipHash context and API.
- **Important symbols/config:** `SIPHASH` struct, configurable `crounds/drounds`, default 2-4 constants, init/update/final APIs.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`.
- **Integration role / risks / study notes:** Typically for hash-table DoS-resistant hashing and keyed hashing utilities; output-size configuration must match callers’ expectations.

### `sources/security/openssl/include/crypto/siv.h`
- **Purpose:** Internal SIV mode API wrapper (if enabled).
- **Important symbols/config:** `SIV128_CONTEXT`, init/copy/AAD/encrypt/decrypt/tag APIs.
- **Dependencies:** `<openssl/evp.h>`, `OPENSSL_NO_SIV`.
- **Integration role / risks / study notes:** AEAD misuse-resistant mode internals; call-sequence correctness (AAD->crypt->finish/tag) is essential.

### `sources/security/openssl/include/crypto/slh_dsa.h`
- **Purpose:** Internal SLH-DSA (hash-based PQ signature) key/hash/sign APIs.
- **Important symbols/config:** key lifecycle functions, hash-context functions, sign/verify interfaces with context and encoding controls.
- **Dependencies:** `crypto/types.h`, libctx/propq and EVP dependencies.
- **Integration role / risks / study notes:** PQ signature core; state duplication/selection semantics and context-length constraints are important to audit.

### `sources/security/openssl/include/crypto/sm2.h`
- **Purpose:** Internal SM2 signature/encryption API (non-FIPS build path).
- **Important symbols/config:** Z-digest computation, internal sign/verify, ciphertext/plaintext size helpers, encrypt/decrypt, algorithmidentifier encoding helper.
- **Dependencies:** EC/EVP types, excluded when `OPENSSL_NO_SM2` or `FIPS_MODULE`.
- **Integration role / risks / study notes:** China-specific curve/signature workflow integration; correctness depends on ID handling and digest/curve compatibility.

### `sources/security/openssl/include/crypto/sm2err.h`
- **Purpose:** Generated SM2 error-loader plus reason-code constants.
- **Important symbols/config:** `ossl_err_load_SM2_strings`, explicit `SM2_R_*` reason codes.
- **Dependencies:** Error headers, `!OPENSSL_NO_SM2`.
- **Integration role / risks / study notes:** Useful for diagnostics since reasons are explicitly enumerated here.

### `sources/security/openssl/include/crypto/sm4.h`
- **Purpose:** Internal SM4 block cipher key schedule and primitive API.
- **Important symbols/config:** `SM4_KEY`, key schedule size, `ossl_sm4_set_key`, `ossl_sm4_encrypt/decrypt`.
- **Dependencies:** config headers, `OPENSSL_NO_SM4` hard error.
- **Integration role / risks / study notes:** Base primitive used by EVP/provider SM4 modes and platform dispatch headers.

### `sources/security/openssl/include/crypto/sm4_platform.h`
- **Purpose:** Internal SM4 hardware/vector dispatch definitions (ARM, RISC-V, x86_64).
- **Important symbols/config:** capability macros/functions (`HWSM4_CAPABLE`, `VPSM4_CAPABLE`, `VPSM4_EX_CAPABLE`, x86 caps), backend prototypes (`sm4_v8_*`, `vpsm4_*`, etc.).
- **Dependencies:** CPUID globals, arch headers, asm build flags.
- **Integration role / risks / study notes:** Dispatch glue for optimized SM4 implementations; capability detection correctness is key to avoid illegal instructions.

### `sources/security/openssl/include/crypto/sparse_array.h`
- **Purpose:** Internal generic sparse-array container API with type-safe macro wrappers.
- **Important symbols/config:** `DEFINE_SPARSE_ARRAY_OF(_CONST)` macro family, core `OPENSSL_SA` APIs (`ossl_sa_new/get/set/doall`).
- **Dependencies:** `<openssl/e_os2.h>`, inline/macro facilities.
- **Integration role / risks / study notes:** Utility data structure used by subsystems needing large sparse index spaces; macro expansion complexity is main maintainability risk.

### `sources/security/openssl/include/crypto/store.h`
- **Purpose:** Internal STORE loader cleanup/numbering/cache APIs.
- **Important symbols/config:** `ossl_store_cleanup_int`, loader-number getter, cache flush/remove functions.
- **Dependencies:** `<openssl/store.h>`, provider/libctx types.
- **Integration role / risks / study notes:** Provider loader lifecycle management similar to encoder/decoder caches.

### `sources/security/openssl/include/crypto/storeerr.h`
- **Purpose:** Generated OSSL_STORE error-loader declaration.
- **Important symbols/config:** `ossl_err_load_OSSL_STORE_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/tserr.h`
- **Purpose:** Generated TS (timestamp) error-loader declaration.
- **Important symbols/config:** `ossl_err_load_TS_strings` under `!OPENSSL_NO_TS`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Feature-gated boilerplate.

### `sources/security/openssl/include/crypto/types.h`
- **Purpose:** Internal compatibility type declarations across deprecated/feature-gated builds.
- **Important symbols/config:** conditional forward declarations for `RSA`, `DSA`, `EC_KEY`, `ECX_KEY`, plus `PROV_SKEY`.
- **Dependencies:** `OPENSSL_NO_DEPRECATED_3_0` and algorithm feature macros.
- **Integration role / risks / study notes:** Stabilizes internal compile-time typing across build profiles.

### `sources/security/openssl/include/crypto/uierr.h`
- **Purpose:** Generated UI error-loader declaration.
- **Important symbols/config:** `ossl_err_load_UI_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/x509.h`
- **Purpose:** Internal X.509/CRL/REQ/store-context struct definitions and helper APIs.
- **Important symbols/config:** full internal layouts (`X509`, `X509_CRL`, `X509_REQ`, `X509_STORE_CTX`, etc.), libctx setters, ASN.1 digest helpers, object conversion and validation helpers.
- **Dependencies:** ASN.1/X509 public headers, `crypto/types.h`, internal refcounting, optional RFC3779/EC/DH/DSA support.
- **Integration role / risks / study notes:** Core certificate-processing substrate; high-risk due to complex object lifetimes, cache fields, and verification callback surfaces.

### `sources/security/openssl/include/crypto/x509_acert.h`
- **Purpose:** Internal attribute-certificate ASN.1 structure definitions.
- **Important symbols/config:** ODI type constants, `OSSL_OBJECT_DIGEST_INFO`, holder/issuer v2 forms, `X509_ACERT_INFO` and `X509_ACERT`.
- **Dependencies:** `<openssl/x509_acert.h>`, ASN.1 internals.
- **Integration role / risks / study notes:** Enables ACERT parsing/handling paths; low-level structure correctness is essential for DER decode safety.

### `sources/security/openssl/include/crypto/x509err.h`
- **Purpose:** Generated X509 error-loader declaration.
- **Important symbols/config:** `ossl_err_load_X509_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

### `sources/security/openssl/include/crypto/x509v3err.h`
- **Purpose:** Generated X509V3 error-loader declaration.
- **Important symbols/config:** `ossl_err_load_X509V3_strings`.
- **Dependencies:** Error headers.
- **Integration role / risks / study notes:** Boilerplate.

**Cross-file study note:** This group is mostly internal OpenSSL “glue headers” between public APIs, provider dispatch, and architecture-specific acceleration. The highest-leverage deep dives are `evp.h`, `x509.h`, `aes_platform.h`, `bn.h`, `rsa.h`, `rand.h`, and the new PQ headers (`ml_dsa.h`, `ml_kem.h`, `slh_dsa.h`).

