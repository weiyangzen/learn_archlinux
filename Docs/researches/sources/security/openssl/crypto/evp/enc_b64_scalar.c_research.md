# Research: sources/security/openssl/crypto/evp/enc_b64_scalar.c

Source group: `group-026871-c5da0423efed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/evp/ec_support.c`
- **Purpose:** EVP-side helpers for EC curve name/NID translation and affine-point-to-octet encoding.
- **Important symbols/config:** `curve_list[]`, `nist_curves[]`, `OSSL_EC_curve_nid2name`, `ossl_ec_curve_name2nid`, `ossl_ec_curve_nid2nist_int`, `ossl_ec_curve_nist2nid_int`, `EVP_EC_affine2oct`.
- **Dependencies:** `<openssl/ec.h>`, `<openssl/err.h>`, BN APIs (`BN_num_bytes`, `BN_bn2binpad`), `OPENSSL_malloc/free`, `OPENSSL_strcasecmp`, `ossl_ec_curve_nist2nid_int`.
- **Integration role:** Normalizes user/provider-facing curve identifiers and serializes affine coordinates into SEC1 uncompressed form (`0x04 || X || Y`) for EVP flows.
- **Risks/study notes:** Linear scans over static tables; strict NIST matching is case-sensitive while general names are case-insensitive; hard cap `field_len > 2048`; caller owns returned buffer; only uncompressed point encoding supported here.

## `sources/security/openssl/crypto/evp/enc_b64_avx2.c`
- **Purpose:** AVX2-accelerated Base64 encoder with support for standard and SRP alphabets plus configurable newline wrapping.
- **Important symbols/config:** `encode_base64_avx2`, `lookup_pshufb_std`, `lookup_pshufb_srp`, newline inserters (`insert_nl_*`, `ins_nl_gt32`), compiler target-region macros.
- **Dependencies:** AVX2 intrinsics (`immintrin.h`), `EVP_ENCODE_CTX` flags (`EVP_ENCODE_CTX_USE_SRP_ALPHABET`), scalar fallback tail `evp_encodeblock_int`.
- **Integration role:** Fast path used by `EVP_EncodeUpdate`/`EVP_EncodeBlock` on x86_64 when AVX2 is available; handles bulk blocks and delegates remainder to scalar path.
- **Risks/study notes:** Complex newline insertion logic (stride 4/8/12/16+/64) is correctness-sensitive; architecture/compiler gating is dense; wrap counter state must remain consistent with scalar tail behavior.

## `sources/security/openssl/crypto/evp/enc_b64_avx2.h`
- **Purpose:** Compile-time feature detection and declaration for AVX2 Base64 encoder.
- **Important symbols/config:** `HAVE_AVX2_INTRINSICS` checks (Clang, GCC>=8, MSVC>=2019), `encode_base64_avx2` prototype, x86_64 and non-ARM64EC guards.
- **Dependencies:** `<openssl/evp.h>`, `<stddef.h>`.
- **Integration role:** Shared contract between `encode.c` and AVX2 implementation; determines whether AVX2 path is compiled.
- **Risks/study notes:** Build-time feature detection may not perfectly align with runtime CPU capability, so runtime checks in callers remain critical.

## `sources/security/openssl/crypto/evp/enc_b64_scalar.c`
- **Purpose:** Scalar Base64 encoder core used universally and as fallback/tail for AVX2 path.
- **Important symbols/config:** Precomputed lookup tables for standard/SRP alphabets (`*_bin2ascii_{0,1,2}`), `evp_encodeblock_int`, `EVP_ENCODE_B64_LENGTH`-aware wrapping.
- **Dependencies:** EVP context flags, local header constants, low-level buffer writes.
- **Integration role:** Primary portable implementation for encoding blocks, including edge cases where line length is not divisible by 3 and final padding handling.
- **Risks/study notes:** Multiple code paths keyed by line length modulo 3 are subtle; writes NUL terminator as API convention; relies on caller-provided `wrap_cnt` continuity across chunked updates.

## `sources/security/openssl/crypto/evp/enc_b64_scalar.h`
- **Purpose:** Internal declaration of scalar encoding helper.
- **Important symbols/config:** `evp_encodeblock_int` prototype.
- **Dependencies:** EVP types and `size_t`.
- **Integration role:** Shared interface for `encode.c` and AVX2 tail-calls.
- **Risks/study notes:** Minimal file; behavior contracts are defined in `enc_b64_scalar.c` and consumers.

## `sources/security/openssl/crypto/evp/encode.c`
- **Purpose:** Public EVP Base64 encode/decode API implementation, including streaming context behavior.
- **Important symbols/config:** `EVP_EncodeInit/Update/Final`, `EVP_EncodeBlock`, `EVP_DecodeInit/Update/Final`, `evp_decodeblock_int`, ASCII decode tables (standard/SRP), `EVP_ENCODE_B64_LENGTH` path selection.
- **Dependencies:** AVX2 encoder (`encode_base64_avx2`), scalar encoder (`evp_encodeblock_int`), CPU capability (`OPENSSL_ia32cap_P`), context flags (`NO_NEWLINES`, `USE_SRP_ALPHABET`).
- **Integration role:** Main glue between external EVP Base64 APIs and internal optimized/scalar engines; handles buffering, wrapping, compatibility quirks, and error semantics.
- **Risks/study notes:** Decode semantics preserve legacy behavior (including partial-line processing and return codes); subtle EOF/padding validation; AVX2 is only used when `EVP_ENCODE_B64_LENGTH % 3 == 0`.

## `sources/security/openssl/crypto/evp/evp_cnf.c`
- **Purpose:** OpenSSL config module hook for EVP algorithm/property defaults.
- **Important symbols/config:** `alg_module_init`, `EVP_add_alg_module`; recognized options: `fips_mode` (deprecated), `default_properties`.
- **Dependencies:** CONF APIs, X509V3 bool parsing, internal property setters (`evp_default_properties_enable_fips_int`, `evp_set_default_properties_int`), tracing.
- **Integration role:** Applies EVP-wide default property policy during config load (`alg_section` module).
- **Risks/study notes:** Unknown options are hard errors; `fips_mode` is deprecated but still functional; failures surface as EVP config init errors.

## `sources/security/openssl/crypto/evp/evp_enc.c`
- **Purpose:** Core EVP cipher context lifecycle and encrypt/decrypt operation dispatch for provider-based ciphers.
- **Important symbols/config:** `EVP_CipherInit*`, `EVP_Encrypt*`, `EVP_Decrypt*`, pipeline APIs, `EVP_CIPHER_CTX_ctrl`, provider fetch/dispatch, CVE-2023-5363 pre-init param handling.
- **Dependencies:** Provider framework, OSSL_PARAM system, error subsystem, runtime fetch (`EVP_CIPHER_fetch`), internal helpers (`evp_do_ciph_ctx_setparams/getparams`).
- **Integration role:** Central execution path for symmetric crypto in EVP; bridges legacy-style API calls to provider callbacks and parameterized controls.
- **Risks/study notes:** Many conditional branches for legacy/provider/pipeline modes; ctrl translation is extensive and easy to regress; buffer overlap utility exists but enforcement depends on higher-level call sites.

## `sources/security/openssl/crypto/evp/evp_err.c`
- **Purpose:** Generated EVP reason-string table registration for error reporting.
- **Important symbols/config:** `EVP_str_reasons[]`, `ossl_err_load_EVP_strings`.
- **Dependencies:** ERR subsystem, `evperr.h`.
- **Integration role:** Maps EVP reason codes to human-readable strings for diagnostics.
- **Risks/study notes:** Auto-generated file; manual edits are not intended and should be done via error-generation scripts.

## `sources/security/openssl/crypto/evp/evp_fetch.c`
- **Purpose:** Generic fetch/cache infrastructure for EVP methods (cipher, digest, rand, etc.) from providers with property queries.
- **Important symbols/config:** `evp_generic_fetch`, `evp_generic_fetch_from_prov`, `inner_evp_generic_fetch`, method-id packing (`name_id` + `operation_id`), default-property update helpers.
- **Dependencies:** method store, namemap, property parser/merger, provider core, decoder cache flushing.
- **Integration role:** Backbone of provider algorithm resolution and caching across EVP operation families.
- **Risks/study notes:** Composite method-id bit limits are strict internal assumptions; fetch errors distinguish unsupported vs construction failure; property changes flush caches and can affect performance/behavior globally in libctx.

## `sources/security/openssl/crypto/evp/evp_key.c`
- **Purpose:** Password prompt utilities and legacy `EVP_BytesToKey` key/IV derivation.
- **Important symbols/config:** `EVP_set_pw_prompt`, `EVP_read_pw_string[_min]`, static `prompt_string`, `EVP_BytesToKey`.
- **Dependencies:** UI subsystem, digest APIs, cipher key/IV length getters, `OPENSSL_cleanse`.
- **Integration role:** Supports passphrase-driven keying flows and CLI-like prompting; maintains backward-compatible KDF behavior.
- **Risks/study notes:** `EVP_BytesToKey` is legacy/non-modern KDF; prompt storage is global static state; DES-library historical note implies environment coupling.

## `sources/security/openssl/crypto/evp/evp_lib.c`
- **Purpose:** Large set of EVP utility/accessor APIs plus ASN.1 parameter conversion and provider constant caching.
- **Important symbols/config:** `evp_cipher_param_to_asn1_ex`, `evp_cipher_asn1_to_param_ex`, `evp_cipher_cache_constants`, cipher/digest getters, `EVP_PKEY_Q_keygen`, flag and IV/key length accessors.
- **Dependencies:** ASN.1/X509 helpers, provider param APIs, core names, fetch/name helpers (`evp_is_a`, `evp_names_do_all`).
- **Integration role:** Common library layer exposing stable EVP metadata/parameter behavior and bridging legacy and provider representations.
- **Risks/study notes:** Mixed legacy/provider branches increase complexity; cached `iv_len/key_len` can be stale if provider state mutates unexpectedly; ASN.1 conversion paths return nuanced error codes (`-2` unsupported mapped to EVP errors).

## `sources/security/openssl/crypto/evp/evp_local.h`
- **Purpose:** Internal EVP header defining private structs, constants, and internal function contracts.
- **Important symbols/config:** `EVP_ENCODE_B64_LENGTH` (set to 48, must be divisible by 3 for AVX2 path), internal struct layouts (`EVP_CIPHER_CTX`, `EVP_MD_CTX`, `EVP_RAND_CTX`, etc.), `EVP_CTRL_RET_UNSUPPORTED`.
- **Dependencies:** public EVP/core headers plus internal provider/refcount plumbing.
- **Integration role:** Shared ABI-internal contract across EVP implementation units.
- **Risks/study notes:** Changing structure fields or constants impacts many translation units; comment explicitly ties Base64 line length to SIMD implementation constraints.

## `sources/security/openssl/crypto/evp/evp_pbe.c`
- **Purpose:** Password-based encryption algorithm registry and PBE cipher-context initialization.
- **Important symbols/config:** `builtin_pbe[]` (PKCS#5/PKCS#12, PBKDF2, scrypt, PRFs), `EVP_PBE_CipherInit_ex`, `EVP_PBE_find_ex`, dynamic add/cleanup functions.
- **Dependencies:** ASN.1 OIDs/NIDs, cipher/digest fetchers, PKCS#5/PKCS#12 keygen routines, stack macros.
- **Integration role:** Resolves PBE algorithm identifiers to keygen+cipher/digest selection and applies initialization for encryption/decryption.
- **Risks/study notes:** Runtime-added `pbe_algs` sorting/find is noted as ideally locked; unknown PBE object triggers explicit data-rich error; legacy and extended keygen coexist.

## `sources/security/openssl/crypto/evp/evp_pkey.c`
- **Purpose:** EVP_PKEY conversions between PKCS#8 and internal keys plus key attribute helpers.
- **Important symbols/config:** `EVP_PKCS82PKEY_ex`, legacy fallback `evp_pkcs82pkey_legacy`, `EVP_PKEY2PKCS8`, `EVP_PKEY_get0_type_name`, attribute add/get/delete wrappers.
- **Dependencies:** OSSL_DECODER/ENCODER, ASN.1 PKCS#8 helpers, provider detection (`evp_pkey_is_provided`), legacy ameth callbacks.
- **Integration role:** Critical interoperability bridge for private-key import/export across provider-native and legacy key paths.
- **Risks/study notes:** Decoder fallback logic handles OID-name aliasing gaps; clear-free on encoded private data is security-relevant; legacy decode/encode paths remain for compatibility.

## `sources/security/openssl/crypto/evp/evp_pkey_type.c`
- **Purpose:** Map EVP_PKEY type IDs to base IDs with behavior depending on deprecated ASN.1 support.
- **Important symbols/config:** `EVP_PKEY_type`; fallback hardcoded `base_id_conversion[]` when `OPENSSL_NO_DEPRECATED_3_6` is enabled.
- **Dependencies:** legacy ASN.1 method lookup or static conversion table.
- **Integration role:** Normalizes key type aliases (e.g., RSA variants, DSA variants) for callers expecting canonical IDs.
- **Risks/study notes:** Compile-time option changes behavior significantly; hardcoded mapping must stay aligned with supported key IDs when deprecated APIs are removed.

## `sources/security/openssl/crypto/evp/evp_rand.c`
- **Purpose:** Provider-backed EVP_RAND method construction, context lifecycle, locking, and RNG operations.
- **Important symbols/config:** `EVP_RAND_fetch`, `EVP_RAND_CTX_new/free`, `EVP_RAND_generate/reseed/instantiate`, lock wrappers, dispatch validation in `evp_rand_from_algorithm`.
- **Dependencies:** provider dispatch table (`OSSL_FUNC_rand_*`), generic fetch infra, OSSL_PARAM queries (e.g., `OSSL_RAND_PARAM_MAX_REQUEST`), refcounting.
- **Integration role:** Main EVP abstraction over DRBG/RAND provider implementations, including chunked generation and optional locking hooks.
- **Risks/study notes:** Strict function-set validation can reject incomplete providers; generation depends on provider-reported max request size; lock/unlock availability varies and affects thread-safety expectations.

## `sources/security/openssl/crypto/evp/evp_utils.c`
- **Purpose:** Macro-generated helper wrappers for EVP parameter get/set calls on ciphers and digests.
- **Important symbols/config:** `evp_do_ciph_getparams`, `evp_do_ciph_ctx_getparams`, `evp_do_ciph_ctx_setparams`, `evp_do_md_*`, `EVP_CTRL_RET_UNSUPPORTED` handling.
- **Dependencies:** provider function pointers in method objects, ERR raising (`CANNOT_GET_PARAMETERS` / `CANNOT_SET_PARAMETERS`).
- **Integration role:** Centralizes common provider-parameter call pattern and error policy, reducing duplicated boilerplate in EVP core.
- **Risks/study notes:** Return-value convention is subtle (`-1` unsupported vs `0` error vs provider return); many higher-level EVP APIs depend on this distinction for fallback behavior.

