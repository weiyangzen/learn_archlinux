# Research: sources/security/openssl/include/openssl/safestack.h.in

Source group: `group-027026-c20355ec40c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/include/openssl/lhash.h.in`
- **Purpose:** Templated public API for OpenSSL’s generic hash table (`OPENSSL_LHASH`) plus type-safe wrapper generation.
- **Important symbols/config:** `OPENSSL_LH_*` function prototypes; callback typedefs; `DEFINE_LHASH_OF*`, `DECLARE_/IMPLEMENT_LHASH_*` macros; `LH_LOAD_MULT`; deprecated aliases (`lh_*`) behind `OPENSSL_NO_DEPRECATED_*`.
- **Dependencies:** `macros.h`, `e_os2.h`, `bio.h`, optional `stdio.h`; Perl generator hook `generate_lhash_macros(...)`.
- **Integration/risk/study notes:** Central to legacy internal registries and typed lookup tables; heavy macro casting/thunking means misuse can compile but fail at runtime; deprecation guards and generated macros are key when tracing call sites.

### `sources/security/openssl/include/openssl/macros.h`
- **Purpose:** Global compile-time policy header for deprecation attributes, API compatibility level, and portability macros.
- **Important symbols/config:** `OSSL_DEPRECATED*`, `OPENSSL_API_COMPAT`→`OPENSSL_API_LEVEL`, `OPENSSL_NO_DEPRECATED_*` toggles, `OPENSSL_FILE/LINE/FUNC`, `OSSL_CRYPTO_ALLOC`.
- **Dependencies:** `configuration.h`, `opensslv.h`; compiler-specific branches (MSVC/GCC/SunPro).
- **Integration/risk/study notes:** Controls visibility of many APIs across headers; wrong `OPENSSL_API_COMPAT` causes hard compile errors or hidden symbols; this file explains most “missing declaration due to deprecation” behavior.

### `sources/security/openssl/include/openssl/md2.h`
- **Purpose:** Legacy MD2 digest API declaration.
- **Important symbols/config:** `MD2_DIGEST_LENGTH`, `MD2_CTX`, `MD2_Init/Update/Final`, one-shot `MD2`; all deprecated in 3.0.
- **Dependencies:** `macros.h`, `opensslconf.h`, `stddef.h`; gated by `OPENSSL_NO_MD2`.
- **Integration/risk/study notes:** Compatibility-only surface; cryptographically obsolete and commonly disabled in modern builds.

### `sources/security/openssl/include/openssl/md4.h`
- **Purpose:** Legacy MD4 digest API declaration.
- **Important symbols/config:** `MD4_CTX`, `MD4_DIGEST_LENGTH`, streaming and one-shot APIs, `MD4_Transform`; deprecated in 3.0.
- **Dependencies:** `macros.h`, `opensslconf.h`, `e_os2.h`; gated by `OPENSSL_NO_MD4`.
- **Integration/risk/study notes:** Legacy compatibility for old protocols/file formats; insecure hash and typically blocked in hardened configurations.

### `sources/security/openssl/include/openssl/md5.h`
- **Purpose:** MD5 digest API declaration (legacy low-level interface).
- **Important symbols/config:** `MD5_CTX`, `MD5_DIGEST_LENGTH`, `MD5_Init/Update/Final`, `MD5`, `MD5_Transform`; deprecated in 3.0.
- **Dependencies:** `macros.h`, `opensslconf.h`, `e_os2.h`; gated by `OPENSSL_NO_MD5`.
- **Integration/risk/study notes:** Still widely referenced for non-security checksum uses; security-sensitive use is risky and often policy-restricted.

### `sources/security/openssl/include/openssl/mdc2.h`
- **Purpose:** Legacy MDC2 hash API (DES-based).
- **Important symbols/config:** `MDC2_CTX`, `MDC2_DIGEST_LENGTH`, `MDC2_Init/Update/Final`, `MDC2`; deprecated in 3.0.
- **Dependencies:** `des.h`, `opensslconf.h`; gated by `OPENSSL_NO_MDC2`.
- **Integration/risk/study notes:** Niche/legacy algorithm; usually unavailable unless explicitly enabled.

### `sources/security/openssl/include/openssl/ml_kem.h`
- **Purpose:** Constant definitions for ML-KEM parameter sets.
- **Important symbols/config:** shared secret size and per-level constants (`512/768/1024` bits, security bits, ciphertext/public-key sizes).
- **Dependencies:** None beyond standard preprocessor.
- **Integration/risk/study notes:** Used for sizing/buffer validation around PQ KEM flows; mismatched constants are high-risk for serialization bugs.

### `sources/security/openssl/include/openssl/modes.h`
- **Purpose:** Low-level block cipher mode primitives and AEAD context APIs.
- **Important symbols/config:** mode function typedefs (`block128_f`, `ctr128_f`, etc.), `CRYPTO_*` functions for CBC/CTR/CFB/OFB/CTS/GCM/CCM/XTS/OCB/wrap.
- **Dependencies:** `types.h`, `stddef.h`; optional `OPENSSL_NO_OCB` gating.
- **Integration/risk/study notes:** Core plumbing used by EVP/provider implementations; IV/length/tag misuse can silently break confidentiality/integrity.

### `sources/security/openssl/include/openssl/objects.h`
- **Purpose:** ASN.1 OID/object registry APIs and object-name table utilities.
- **Important symbols/config:** `OBJ_*` conversion/search/create APIs, `OBJ_NAME_*`, bsearch helper macros, type constants (`OBJ_NAME_TYPE_*`).
- **Dependencies:** `obj_mac.h`, `asn1.h`, `bio.h`, `objectserr.h`.
- **Integration/risk/study notes:** Foundation for NID↔OID mapping across X.509/PKCS; dynamic object creation can introduce ambiguous/duplicate identifiers if unmanaged.

### `sources/security/openssl/include/openssl/objectserr.h`
- **Purpose:** Legacy error reason code constants for OBJ subsystem.
- **Important symbols/config:** `OBJ_R_*` (`OID_EXISTS`, `UNKNOWN_NID`, etc.).
- **Dependencies:** `cryptoerr_legacy.h`, `symhacks.h`, `opensslconf.h`.
- **Integration/risk/study notes:** Supports numeric-to-reason diagnostics in legacy error paths.

### `sources/security/openssl/include/openssl/ocsp.h.in`
- **Purpose:** Full OCSP request/response API, data model, and encoding helpers.
- **Important symbols/config:** status/reason constants, verification flags (`OCSP_NOCERTS`, `OCSP_NOVERIFY`, etc.), ASN.1 declarations, HTTP helper macros, nonce/sign/verify APIs.
- **Dependencies:** `http.h`, `asn1.h`, `x509*.h`, `safestack.h`, `ocsperr.h`; templated stack macro generation.
- **Integration/risk/study notes:** Critical for revocation checking; risky flags can disable trust/time checks, so call-site flag review is essential.

### `sources/security/openssl/include/openssl/ocsperr.h`
- **Purpose:** Legacy OCSP error reason constants.
- **Important symbols/config:** `OCSP_R_*` (signature, time validity, signer issues, etc.).
- **Dependencies:** legacy error headers; gated by `OPENSSL_NO_OCSP`.
- **Integration/risk/study notes:** Useful when mapping OCSP verification failures to exact failure classes.

### `sources/security/openssl/include/openssl/opensslconf.h`
- **Purpose:** Compatibility shim including configured feature macros.
- **Important symbols/config:** no direct symbols; includes `configuration.h` and `macros.h`.
- **Dependencies:** generated configuration and global macro policy.
- **Integration/risk/study notes:** Include anchor for feature toggles (`OPENSSL_NO_*`) in many legacy headers.

### `sources/security/openssl/include/openssl/opensslv.h.in`
- **Purpose:** Generated version metadata and compatibility macros.
- **Important symbols/config:** `OPENSSL_VERSION_{MAJOR,MINOR,PATCH}`, `OPENSSL_VERSION_STR`, `OPENSSL_RELEASE_DATE`, `OPENSSL_VERSION_NUMBER`, `OPENSSL_VERSION_PREREQ`.
- **Dependencies:** generated config values from build system.
- **Integration/risk/study notes:** Drives compile-time gating and runtime version text; template values differ per release/vendor build.

### `sources/security/openssl/include/openssl/ossl_typ.h`
- **Purpose:** Backward-compat include alias to `types.h`.
- **Important symbols/config:** no new symbols.
- **Dependencies:** `types.h`.
- **Integration/risk/study notes:** Helps older applications compile without code changes.

### `sources/security/openssl/include/openssl/param_build.h`
- **Purpose:** Builder API for creating `OSSL_PARAM` arrays safely.
- **Important symbols/config:** `OSSL_PARAM_BLD_new/free/to_param`, typed `push_*` helpers including BN/string/octet variants.
- **Dependencies:** `params.h`, `types.h`.
- **Integration/risk/study notes:** Preferred for assembling provider/EVP parameter sets; ownership/lifetime of pushed buffers must be tracked carefully.

### `sources/security/openssl/include/openssl/params.h`
- **Purpose:** Core typed parameter transport API (`OSSL_PARAM`) used across providers/EVP.
- **Important symbols/config:** construction macros (`OSSL_PARAM_*`), locate/get/set APIs, merge/dup/free, modified-tracking.
- **Dependencies:** `core.h`, `bn.h`.
- **Integration/risk/study notes:** Central ABI between libcrypto core and providers; type/size mismatches are a common interop failure point.

### `sources/security/openssl/include/openssl/pem.h`
- **Purpose:** PEM I/O framework and object-specific read/write declarations.
- **Important symbols/config:** PEM label strings, huge `DECLARE_/IMPLEMENT_PEM_*` macro family, generic PEM read/write routines, object-specific declarations (X509, PKCS7, keys, etc.).
- **Dependencies:** `bio.h`, `evp.h`, `x509.h`, `safestack.h`, `pemerr.h`, optional `stdio.h`.
- **Integration/risk/study notes:** Main serialization entrypoint; encryption/password callback handling and deprecated key-type APIs are common maintenance hotspots.

### `sources/security/openssl/include/openssl/pem2.h`
- **Purpose:** Minimal compatibility header forwarding PEM error declarations.
- **Important symbols/config:** deprecated header marker only.
- **Dependencies:** `macros.h`, `pemerr.h`.
- **Integration/risk/study notes:** Legacy include path support; no functional API surface.

### `sources/security/openssl/include/openssl/pemerr.h`
- **Purpose:** Legacy PEM error reason constants.
- **Important symbols/config:** `PEM_R_*` decode/encryption/password/keyblob failures.
- **Dependencies:** `cryptoerr_legacy.h`, `symhacks.h`.
- **Integration/risk/study notes:** Useful for diagnosing parse/decrypt failures at PEM boundary.

### `sources/security/openssl/include/openssl/pkcs12.h.in`
- **Purpose:** PKCS#12 container creation, parsing, bag manipulation, and PBE/MAC APIs.
- **Important symbols/config:** `PKCS12_*` structs/APIs, default iter/salt macros, keygen functions (`*_ex` with libctx/propq), safe bag helpers, parse/create utilities.
- **Dependencies:** `bio.h`, `core.h`, `x509.h`, `pkcs12err.h`; generated stack macros.
- **Integration/risk/study notes:** Complex ownership/encoding surface; password encoding (ASCII/UTF-8/Unicode) and iteration/salt settings are frequent compatibility pitfalls.

### `sources/security/openssl/include/openssl/pkcs12err.h`
- **Purpose:** Legacy PKCS12 error reason constants.
- **Important symbols/config:** `PKCS12_R_*` pack/parse/mac/keygen/encoding failures.
- **Dependencies:** legacy error framework.
- **Integration/risk/study notes:** Maps many PKCS12 failure modes that otherwise look like generic decrypt errors.

### `sources/security/openssl/include/openssl/pkcs7.h.in`
- **Purpose:** PKCS#7/CMS-legacy structures and APIs for sign/encrypt/verify/SMIME.
- **Important symbols/config:** `PKCS7` and sub-struct definitions, flag set (`PKCS7_*`, `SMIME_*`), ASN.1 declarations, sign/verify/encrypt/decrypt APIs, stream helpers.
- **Dependencies:** `asn1.h`, `bio.h`, `types.h`, `pkcs7err.h`, stack macros.
- **Integration/risk/study notes:** Still used by S/MIME and compatibility layers; detached/content-type flag combinations can cause subtle validation failures.

### `sources/security/openssl/include/openssl/pkcs7err.h`
- **Purpose:** Legacy PKCS7 error reason constants.
- **Important symbols/config:** `PKCS7_R_*` for signer/cipher/content/verify failures.
- **Dependencies:** legacy error headers.
- **Integration/risk/study notes:** Important when tracing PKCS7 verify/decrypt failures in mail/signing workflows.

### `sources/security/openssl/include/openssl/posix_time.h`
- **Purpose:** Safe conversion helpers between POSIX timestamps and `struct tm`.
- **Important symbols/config:** `OPENSSL_posix_to_tm`, `OPENSSL_tm_to_posix`, `OPENSSL_timegm`; explicit year range 0000–9999.
- **Dependencies:** `<stdint.h>`, `<time.h>`.
- **Integration/risk/study notes:** Mitigates platform `timegm` variability/overflow; callers must handle conversion failure on out-of-range/time_t limits.

### `sources/security/openssl/include/openssl/prov_ssl.h`
- **Purpose:** Shared SSL/TLS/DTLS/QUIC constants for provider-side code.
- **Important symbols/config:** protocol version numbers, `SSL_MAX_MASTER_KEY_LENGTH`, `OSSL_QUIC1_VERSION`.
- **Dependencies:** none besides C linkage.
- **Integration/risk/study notes:** Keeps provider TLS KDF/MAC implementations aligned with protocol constants.

### `sources/security/openssl/include/openssl/proverr.h`
- **Purpose:** Legacy provider subsystem error reason constants.
- **Important symbols/config:** large `PROV_R_*` set covering DRBG, KDF, cipher, FIPS/self-test, ML-DSA/ML-KEM, parameter validation.
- **Dependencies:** legacy error headers.
- **Integration/risk/study notes:** High-value map for provider-side failures; indicates breadth of provider responsibilities.

### `sources/security/openssl/include/openssl/provider.h`
- **Purpose:** Public provider lifecycle/config/query API.
- **Important symbols/config:** load/unload (`OSSL_PROVIDER_load*_try_*`), query operation, params/capabilities, self-test, conf parameter APIs, builtin registration.
- **Dependencies:** `core.h` (`OSSL_PARAM`, dispatch, algorithm types).
- **Integration/risk/study notes:** Core of OpenSSL 3 provider model; provider search path and fallback retention choices affect algorithm availability.

### `sources/security/openssl/include/openssl/quic.h`
- **Purpose:** QUIC-specific SSL method entrypoints and transport error constants.
- **Important symbols/config:** `OSSL_QUIC_*_method()`, QUIC transport errors (`OSSL_QUIC_ERR_*`), crypto error range helpers.
- **Dependencies:** `macros.h`, `ssl.h`; gated by `OPENSSL_NO_QUIC`.
- **Integration/risk/study notes:** Entry surface for OpenSSL QUIC API; method choice (thread-assisted vs non-assisted) affects runtime integration model.

### `sources/security/openssl/include/openssl/rand.h`
- **Purpose:** Randomness API (legacy RAND + modern EVP_RAND integration points).
- **Important symbols/config:** `RAND_bytes/_ex`, `RAND_priv_bytes/_ex`, DRBG context getters/setters, seed source/type setters, legacy `RAND_METHOD` API (deprecated).
- **Dependencies:** `types.h`, `randerr.h`, `evp.h`, `e_os2.h`.
- **Integration/risk/study notes:** Security-critical; mixing deprecated RAND method overrides with provider-based RNG can create unexpected behavior.

### `sources/security/openssl/include/openssl/randerr.h`
- **Purpose:** Legacy RAND error reason constants.
- **Important symbols/config:** `RAND_R_*` for DRBG state, entropy retrieval, request sizing, provider fetch failures.
- **Dependencies:** legacy error headers.
- **Integration/risk/study notes:** Useful to distinguish seed/source failures from API misuse.

### `sources/security/openssl/include/openssl/rc2.h`
- **Purpose:** Legacy RC2 cipher API.
- **Important symbols/config:** `RC2_KEY`, block/key sizes, CBC/CFB/OFB/ECB APIs; deprecated in 3.0.
- **Dependencies:** `opensslconf.h`; gated by `OPENSSL_NO_RC2`.
- **Integration/risk/study notes:** Obsolete cipher retained for compatibility with old encrypted content.

### `sources/security/openssl/include/openssl/rc4.h`
- **Purpose:** Legacy RC4 stream cipher API.
- **Important symbols/config:** `RC4_KEY`, `RC4_set_key`, `RC4`, `RC4_options`; deprecated in 3.0.
- **Dependencies:** `opensslconf.h`, `stddef.h`; gated by `OPENSSL_NO_RC4`.
- **Integration/risk/study notes:** Cryptographically broken for modern security use; often disabled by policy.

### `sources/security/openssl/include/openssl/rc5.h`
- **Purpose:** Legacy RC5 block cipher API.
- **Important symbols/config:** round constants, `RC5_32_KEY`, mode APIs; deprecated in 3.0.
- **Dependencies:** `opensslconf.h`; gated by `OPENSSL_NO_RC5`.
- **Integration/risk/study notes:** Rarely enabled; compatibility-only and high deprecation pressure.

### `sources/security/openssl/include/openssl/ripemd.h`
- **Purpose:** RIPEMD-160 digest API (low-level legacy style).
- **Important symbols/config:** `RIPEMD160_CTX`, digest length and Init/Update/Final/Transform APIs; deprecated in 3.0.
- **Dependencies:** `opensslconf.h`, `e_os2.h`; gated by `OPENSSL_NO_RMD160`.
- **Integration/risk/study notes:** Still appears in some legacy ecosystems; not generally preferred for new cryptographic design.

### `sources/security/openssl/include/openssl/rsa.h`
- **Purpose:** RSA API surface spanning modern EVP controls and large deprecated low-level RSA interfaces.
- **Important symbols/config:** padding/mode constants, keygen/sign/encrypt controls via `EVP_PKEY_CTX_set_*`, PSS/OAEP params ASN.1 types, extensive deprecated `RSA_*` key/object/method APIs.
- **Dependencies:** `asn1.h`, `bio.h`, `crypto.h`, `types.h`, `rsaerr.h`, `safestack.h`, optional `bn.h`/`stdio.h`.
- **Integration/risk/study notes:** Transitional header with heavy deprecation; safest path is EVP-only usage. Low-level RSA APIs risk padding/oracle mistakes and migration debt.

### `sources/security/openssl/include/openssl/rsaerr.h`
- **Purpose:** Legacy RSA error reason constants.
- **Important symbols/config:** broad `RSA_R_*` set covering key validity, padding, digest, PSS/OAEP, size/range checks.
- **Dependencies:** legacy error framework.
- **Integration/risk/study notes:** Essential for interpreting RSA verification/decryption failures during hardening/migration.

### `sources/security/openssl/include/openssl/safestack.h.in`
- **Purpose:** Type-safe wrappers over generic OpenSSL stack API (`OPENSSL_STACK`).
- **Important symbols/config:** `STACK_OF(type)`, `DEFINE_STACK_OF*`, generated string/block stack macros, thunk/cast helpers.
- **Dependencies:** `stack.h`, `e_os2.h`, `macros.h`; Perl generators for string/const string/block special cases.
- **Integration/risk/study notes:** Widely used across OpenSSL headers for typed collections; macro expansion is large, so debugging often requires following generated wrappers to `OPENSSL_sk_*`.

### `sources/security/openssl/include/openssl/seed.h`
- **Purpose:** Legacy SEED block cipher API.
- **Important symbols/config:** `SEED_KEY_SCHEDULE`, key/block sizes, ECB/CBC/CFB/OFB/encrypt/decrypt APIs; deprecated in 3.0.
- **Dependencies:** `e_os2.h`, `crypto.h`, `sys/types.h`, `opensslconf.h`; gated by `OPENSSL_NO_SEED`.
- **Integration/risk/study notes:** Region-specific legacy cipher support; avoid for new deployments unless interoperability requires it.

### `sources/security/openssl/include/openssl/self_test.h`
- **Purpose:** Self-test callback/event API and canonical event strings (notably for FIPS/provider tests).
- **Important symbols/config:** phase/type/description string constants, callback registration (`OSSL_SELF_TEST_set_callback`), event lifecycle helpers.
- **Dependencies:** `core.h` (`OSSL_CALLBACK` and `OSSL_LIB_CTX` types).
- **Integration/risk/study notes:** Instrumentation hook for observing/inducing self-test behavior; useful in compliance and startup diagnostics.

### `sources/security/openssl/include/openssl/sha.h`
- **Purpose:** SHA family digest APIs (SHA-1/2) with both one-shot and deprecated low-level context routines.
- **Important symbols/config:** digest length constants, `SHA_CTX`/`SHA256_CTX`/`SHA512_CTX`, `SHA1/SHA224/SHA256/SHA384/SHA512` APIs.
- **Dependencies:** `macros.h`, `e_os2.h`, `stddef.h`.
- **Integration/risk/study notes:** One-shot APIs remain exposed; low-level init/update/final APIs deprecated in 3.0. SHA-1 exposure remains for legacy compatibility, not modern signature policy.

### `sources/security/openssl/include/openssl/srp.h.in`
- **Purpose:** Secure Remote Password (SRP) protocol support APIs (mostly deprecated).
- **Important symbols/config:** SRP user/verifier structs, verifier creation, client/server math helpers (`SRP_Calc_*`), known group handling, SRP DB field constants.
- **Dependencies:** `safestack.h`, `bn.h`, `crypto.h`, `opensslconf.h`; generated stack macros.
- **Integration/risk/study notes:** Legacy/authentication niche; most APIs deprecated in 3.0, indicating long-term migration away from direct SRP interfaces.

### `sources/security/openssl/include/openssl/srtp.h`
- **Purpose:** DTLS-SRTP profile constants and SSL extension APIs for SRTP negotiation.
- **Important symbols/config:** SRTP profile IDs (`SRTP_AES128_CM_SHA1_80`, AEAD/DOUBLE-AEAD/ARIA variants), `SSL*_set_tlsext_use_srtp`, selected profile getters.
- **Dependencies:** `ssl.h`; gated by `OPENSSL_NO_SRTP`.
- **Integration/risk/study notes:** Used in VoIP/WebRTC style integrations; profile string configuration must match peer support or handshake extension negotiation fails.

