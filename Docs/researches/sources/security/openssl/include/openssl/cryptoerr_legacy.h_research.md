# Research: sources/security/openssl/include/openssl/cryptoerr_legacy.h

Source group: `group-027024-1169a607703d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/include/openssl/core_dispatch.h`
- **Purpose:** Defines the provider/core ABI dispatch contract: numeric function IDs, operation IDs, and typed accessors for `OSSL_DISPATCH` entries.
- **Important symbols/configuration:** `OSSL_CORE_MAKE_FUNC`, `OSSL_FUNC_*` ID ranges (core->provider `1-1023`, provider->core `1024-1535`), operation IDs (`OSSL_OP_*`), and per-operation function IDs (digest/cipher/mac/kdf/rand/keymgmt/etc.).
- **Dependencies:** `openssl/core.h`, `openssl/indicator.h`, `stdarg.h`; relies on `OSSL_DISPATCH`, `OSSL_PARAM`, provider/core handle types.
- **Integration role:** Central handshake surface used by `OSSL_provider_init`, algorithm fetch/query paths, keymgmt/signature/kem/encoder/decoder/store frameworks, and libssl QUIC hooks.
- **Risks & study notes:** Numeric IDs are ABI-sensitive; collisions or reordering break provider compatibility. `OSSL_FUNC_##name(opf)` casts raw function pointers, so mismatched signatures are high-risk UB. Track reserved ranges and newer additions (`SKEYMGMT`, message-sign APIs, QUIC callbacks).

### `sources/security/openssl/include/openssl/core_names.h.in`
- **Purpose:** Template for public string constants used as canonical names/parameter values across providers and EVP APIs.
- **Important symbols/configuration:** Known names for ciphers/digests/MAC/KDF, RSA/EC/KEM mode strings, plus generated parameter-name macros via `generate_public_macros()`.
- **Dependencies:** Build-time Perl generator `OpenSSL::paramnames`; runtime consumers include provider parameter negotiation.
- **Integration role:** Prevents string drift between libcrypto and providers for algorithm names and `OSSL_PARAM` keys/values.
- **Risks & study notes:** It is a `.in` generated header; edits should happen in generation sources, not the built output. String literal changes can silently break interop.

### `sources/security/openssl/include/openssl/core_object.h`
- **Purpose:** Defines object type codes used in generic object-passing APIs.
- **Important symbols/configuration:** `OSSL_OBJECT_*` (`UNKNOWN`, `NAME`, `PKEY`, `CERT`, `CRL`, `SKEY`), used as values for `OSSL_OBJECT_PARAM_TYPE`.
- **Dependencies:** Conceptually tied to `core_names.h` object parameter keys.
- **Integration role:** Enables decoder/store/provider callbacks to label abstract objects passed through `OSSL_PARAM`.
- **Risks & study notes:** Type/value mismatch between `OSSL_OBJECT_PARAM_TYPE` and payload params is a common integration bug.

### `sources/security/openssl/include/openssl/crmf.h.in`
- **Purpose:** Public CRMF (RFC 4211) API: ASN.1 object types, PoP handling, registration controls, encrypted key/cert helpers.
- **Important symbols/configuration:** `OSSL_CRMF_MSG`, `OSSL_CRMF_CERTTEMPLATE`, PoP constants (`OSSL_CRMF_POPO_*`), publication methods/actions, PBM helpers, numerous set/get APIs, stack macro generation.
- **Dependencies:** `x509v3`, `cms`, `types`, `x509`, `crmferr`; gated by `OPENSSL_NO_CRMF`.
- **Integration role:** Supports CMP/CRMF enrollment workflows, proof-of-possession validation, and encrypted cert/key transport in PKI stacks.
- **Risks & study notes:** Ownership semantics vary (`set0` transfer vs `set1` copy). Many APIs return internal pointers (`get0`) that must not be freed. Feature gating (`OPENSSL_NO_CMS`) changes available paths.

### `sources/security/openssl/include/openssl/crmferr.h`
- **Purpose:** Generated CRMF reason-code constants.
- **Important symbols/configuration:** `CRMF_R_*` codes for PBM, PoP, decrypt/verify failures, unsupported methods.
- **Dependencies:** `cryptoerr_legacy.h`, `opensslconf.h`; active only when CRMF enabled.
- **Integration role:** Stable error taxonomy for diagnostics and tests around CRMF flows.
- **Risks & study notes:** Generated file (`mkerr.pl`); manual edits are not durable.

### `sources/security/openssl/include/openssl/crypto.h.in`
- **Purpose:** Core libcrypto public umbrella: memory, threading/atomics, init/shutdown, ex_data, secure heap, version/info, libctx.
- **Important symbols/configuration:** `OPENSSL_malloc` macros to `CRYPTO_*`, thread lock/TLS APIs, `OPENSSL_init_crypto` flags, `CRYPTO_EX_*` indices, `OSSL_LIB_CTX_*`, deprecation compatibility macros.
- **Dependencies:** foundational headers (`types`, `core`, `e_os2`, `cryptoerr`, `safestack`, etc.); generated stack macros for `STACK_OF(void)`.
- **Integration role:** Base runtime contract used by essentially all OpenSSL subsystems and external consumers.
- **Risks & study notes:** Heavy conditional/deprecated surface; behavior differs by build flags and platform. Memory hooks and secure-heap usage need strict lifecycle handling. Legacy no-op compatibility macros can hide outdated app assumptions.

### `sources/security/openssl/include/openssl/cryptoerr.h`
- **Purpose:** Generated reason codes for generic CRYPTO module errors.
- **Important symbols/configuration:** `CRYPTO_R_*` for params, parsing, provider/config sections, secure malloc, size/overflow errors.
- **Dependencies:** `cryptoerr_legacy.h`.
- **Integration role:** Shared error reasons for low-level utility failures used across modules.
- **Risks & study notes:** Numeric stability matters for tests/log parsers; generation source is authoritative.

### `sources/security/openssl/include/openssl/cryptoerr_legacy.h`
- **Purpose:** Backward-compatibility layer preserving pre-3.0 ERR symbols and many old function-code macros.
- **Important symbols/configuration:** Deprecated `ERR_load_*_strings()` declarations and huge compatibility `_F_`/reason macro sets (mostly `0` placeholders).
- **Dependencies:** `macros.h`, deprecation gates (`OPENSSL_NO_DEPRECATED_3_0`).
- **Integration role:** Lets legacy code compile against 3.x while discouraging direct dependence.
- **Risks & study notes:** Most codes are placeholders, not useful for modern error semantics. Header is transitional and explicitly slated for eventual removal.

### `sources/security/openssl/include/openssl/ct.h.in`
- **Purpose:** Certificate Transparency public API: SCT objects, validation, log/log-store management, policy evaluation context.
- **Important symbols/configuration:** enums (`sct_version_t`, `sct_source_t`, validation status), `CT_POLICY_EVAL_CTX_*`, `SCT_*`, `CTLOG_*`, `CTLOG_STORE_*`, `SCT_MIN_RSA_BITS`, `CT_V1_HASHLEN`.
- **Dependencies:** `x509`, `cterr`, `types`, `safestack`; gated by `OPENSSL_NO_CT`.
- **Integration role:** Used in TLS/X.509 verification paths and tooling that parse/validate SCTs from certs, TLS extensions, or OCSP stapling.
- **Risks & study notes:** Many APIs have ownership-transfer variants (`set0`/`set1`); timestamp semantics are strict (future timestamps invalid per RFC6962). `.in` means generated output should not be hand-edited.

### `sources/security/openssl/include/openssl/cterr.h`
- **Purpose:** Generated CT reason-code constants.
- **Important symbols/configuration:** `CT_R_*` for decode issues, invalid log IDs, unsupported versions/types, signature failures.
- **Dependencies:** `cryptoerr_legacy.h`; conditioned on `!OPENSSL_NO_CT`.
- **Integration role:** Error reporting for CT parsing/validation and log configuration loading.
- **Risks & study notes:** Generated artifact; keep synced with CT implementation changes.

### `sources/security/openssl/include/openssl/decoder.h`
- **Purpose:** Public OSSL_DECODER framework API for provider-based object decoding.
- **Important symbols/configuration:** `OSSL_DECODER_fetch/free`, `OSSL_DECODER_CTX_*` builder and parameter APIs, passphrase callback APIs, construct/cleanup callbacks, `OSSL_DECODER_from_*`, `OSSL_DECODER_CTX_new_for_pkey`.
- **Dependencies:** `decodererr.h`, `core.h`, `types.h`, optional `stdio.h`.
- **Integration role:** Front door for decoding keys/certs/other objects via provider decoders, bridging raw input to typed OpenSSL objects.
- **Risks & study notes:** Context composition is flexible but easy to misconfigure (selection/input type/structure). Callback lifecycle and ownership around construct/export hooks are key correctness areas.

### `sources/security/openssl/include/openssl/decodererr.h`
- **Purpose:** Generated decoder reason codes.
- **Important symbols/configuration:** `OSSL_DECODER_R_*` (`MISSING_GET_PARAMS`, `COULD_NOT_DECODE_OBJECT`, `DECODER_NOT_FOUND`).
- **Dependencies:** `cryptoerr_legacy.h`.
- **Integration role:** Minimal error taxonomy for decoder framework failures.
- **Risks & study notes:** Sparse set means caller often needs surrounding context for actionable diagnostics.

### `sources/security/openssl/include/openssl/des.h`
- **Purpose:** Legacy DES/3DES low-level API declarations.
- **Important symbols/configuration:** `DES_cblock`, `DES_key_schedule`, mode helpers/macros (`DES_ecb2_encrypt`, `DES_ede2_*`), many `OSSL_DEPRECATEDIN_3_0` functions.
- **Dependencies:** `e_os2.h`, `macros.h`, build guard `OPENSSL_NO_DES`.
- **Integration role:** Backward compatibility for applications still using direct DES APIs.
- **Risks & study notes:** Most surface is deprecated and cryptographically obsolete for new designs. Mixed IV/update semantics across functions (e.g., `DES_cbc_encrypt` note) are a migration hazard.

### `sources/security/openssl/include/openssl/dh.h`
- **Purpose:** DH public API, mainly EVP control surface plus large deprecated low-level DH API.
- **Important symbols/configuration:** `EVP_PKEY_CTX_set_dh_*` controls, KDF controls (`EVP_PKEY_DH_KDF_*`), parametergen types, legacy `DH_*` object/method/key APIs behind deprecation gates, check flags/codes.
- **Dependencies:** `types`, `asn1`, `bio`, `bn`, `dherr`; feature/deprecation guards.
- **Integration role:** Modern consumers should use EVP `PKEY_CTX`; low-level APIs remain for compatibility.
- **Risks & study notes:** Numerous deprecated paths and flags (`FIPS_METHOD`, `NON_FIPS_ALLOW`) can mislead compliance expectations. Parameter validation/check code handling is nuanced.

### `sources/security/openssl/include/openssl/dherr.h`
- **Purpose:** Generated DH reason codes.
- **Important symbols/configuration:** `DH_R_*` covering FFC parameter issues, pubkey validation, modulus bounds, KDF/shared info problems.
- **Dependencies:** `cryptoerr_legacy.h`; only when DH enabled.
- **Integration role:** Error classification for DH parameter/key exchange failures.
- **Risks & study notes:** Useful for mapping EVP/DH failures to specific validation causes in tests and diagnostics.

### `sources/security/openssl/include/openssl/dsa.h`
- **Purpose:** DSA public API with EVP controls plus broad deprecated low-level DSA interfaces.
- **Important symbols/configuration:** `EVP_PKEY_CTX_set_dsa_paramgen_*`, `DSA_SIG` APIs, deprecated `DSA_*` key/sign/param/method APIs, ASN.1 encode/decode helpers.
- **Dependencies:** `asn1`, `bio`, `crypto`, `bn`, `dsaerr`; optional `dh.h` for conversion helper.
- **Integration role:** EVP is current integration path; low-level DSA retained for legacy compatibility.
- **Risks & study notes:** Heavy deprecation and historical APIs increase misuse risk. Security/compliance expectations depend on parameter generation choices and digest compatibility.

### `sources/security/openssl/include/openssl/dsaerr.h`
- **Purpose:** Generated DSA reason-code constants.
- **Important symbols/configuration:** `DSA_R_*` for parameter validity, decode errors, missing keys, retry limits, digest/size issues.
- **Dependencies:** `cryptoerr_legacy.h`; active when DSA enabled.
- **Integration role:** Error reporting for DSA operations and parameter generation/validation.
- **Risks & study notes:** Pair with EVP error stack context for actionable debugging.

### `sources/security/openssl/include/openssl/dtls1.h`
- **Purpose:** DTLS protocol constants and compatibility macros.
- **Important symbols/configuration:** version aliases (`DTLS_MIN_VERSION`, `DTLS_MAX_VERSION` deprecated), `DTLS_ANY_VERSION`, record/handshake header lengths, cookie length, fragment retry/bad-fragment codes.
- **Dependencies:** `prov_ssl.h`, `opensslconf.h`.
- **Integration role:** Shared constants used by libssl DTLS implementation and external code needing wire-format sizes/version constants.
- **Risks & study notes:** Minimal API header; most logic lives elsewhere. Deprecation around min/max version macros suggests using newer version control APIs.

### `sources/security/openssl/include/openssl/e_os2.h`
- **Purpose:** Platform abstraction header: OS detection macros, symbol visibility/export macros, integer/ssize typedefs, portable attributes (`ossl_inline`, `ossl_noreturn`, `ossl_unused`).
- **Important symbols/configuration:** `OPENSSL_SYS_*` platform markers, `OPENSSL_EXPORT/OPENSSL_EXTERN`, `__owur`, `ossl_ssize_t`, inttype fallback logic.
- **Dependencies:** `macros.h`, `opensslconf.h`, system headers conditionally.
- **Integration role:** Foundational portability layer used by most public headers.
- **Risks & study notes:** Preprocessor-heavy; platform/compiler corner cases are easy breakpoints. Changes can have repo-wide ABI/build fallout.

### `sources/security/openssl/include/openssl/e_ostime.h`
- **Purpose:** Ensures `struct timeval` availability via minimal platform-appropriate includes.
- **Important symbols/configuration:** Windows path includes `winsock2.h` only when safe; otherwise `sys/time.h`.
- **Dependencies:** `e_os2.h`, `opensslconf.h`.
- **Integration role:** Normalizes time-structure availability for code using wall-clock/timeval APIs.
- **Risks & study notes:** Include-order sensitivity on Windows (`winsock.h` vs `winsock2.h`) is explicitly managed; violating that pattern can cause build conflicts.

### `sources/security/openssl/include/openssl/ebcdic.h`
- **Purpose:** EBCDIC/ASCII conversion interface and translation tables for niche EBCDIC platforms.
- **Important symbols/configuration:** global tables `os_toascii`, `os_toebcdic`; converters `ebcdic2ascii`, `ascii2ebcdic`; symbol-renaming macros to avoid clashes.
- **Dependencies:** `macros.h`, `stdlib.h`.
- **Integration role:** Optional charset bridge used when `CHARSET_EBCDIC` paths are enabled.
- **Risks & study notes:** Legacy/platform-specific surface; generally irrelevant on modern ASCII/UTF-8 targets but must remain stable for supported mainframe-style environments.

