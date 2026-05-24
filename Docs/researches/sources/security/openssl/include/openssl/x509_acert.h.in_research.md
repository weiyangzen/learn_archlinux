# Research: sources/security/openssl/include/openssl/x509_acert.h.in

Source group: `group-027028-0356c5cfc009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/include/openssl/ts.h`
- Purpose: Public API for RFC 3161 Time-Stamp Protocol (TSP): request/response ASN.1 objects, TSA response generation, and response verification.
- Important symbols/configuration: `TS_REQ`, `TS_RESP`, `TS_TST_INFO`, `TS_RESP_CTX`, `TS_VERIFY_CTX`; status/failure codes (`TS_STATUS_*`, `TS_INFO_*`); verification flags (`TS_VFY_*`); response flags (`TS_TSA_NAME`, `TS_ORDERING`, `TS_ESS_CERT_ID_CHAIN`); deprecation gates (`OPENSSL_NO_DEPRECATED_3_4`).
- Dependencies: ASN.1, BIO/FILE I/O, PKCS7, EVP, X509/X509V3, ESS, CONF parsing.
- Integration role: Central glue between ASN.1 token structures, TSA signing policy/config, and token verification policy in callers.
- Risks: Ownership semantics are subtle (`set0` APIs, token/tst transfer); callback correctness is security-critical (serial/time/extension); incorrect verify flag combinations (`TS_VFY_IMPRINT` vs `TS_VFY_DATA`) can invalidate checks.
- Study notes: Track object lifecycle across `*_set0`, `*_get0`, and context callbacks; map config helpers (`TS_CONF_*`) to runtime `TS_RESP_CTX` fields.

### `sources/security/openssl/include/openssl/tserr.h`
- Purpose: Generated legacy reason-code constants for TS subsystem errors.
- Important symbols/configuration: `TS_R_*` codes (e.g., nonce mismatch, policy mismatch, signature failure).
- Dependencies: `cryptoerr_legacy.h`, `opensslconf.h`, `symhacks.h`, and `OPENSSL_NO_TS`.
- Integration role: Stable numeric error IDs used by TS implementation and error reporting stack.
- Risks: Legacy code tables can drift from modern provider-era behavior if callers assume exhaustive mapping.
- Study notes: Cross-reference frequent codes with `ts_resp_verify.c` and `ts_resp_sign.c` paths.

### `sources/security/openssl/include/openssl/txt_db.h`
- Purpose: Simple in-memory text-table DB abstraction used by older OpenSSL tooling flows.
- Important symbols/configuration: `TXT_DB` struct (`num_fields`, `data`, `index`, `qual`, error fields), `DB_ERROR_*`, `TXT_DB_create_index`, `TXT_DB_insert`.
- Dependencies: BIO, stack macros, lhash.
- Integration role: Provides indexed row lookup and duplicate checking for flat-record databases (historically CA/index-style usage).
- Risks: Manual field/row memory handling and weak typing (`OPENSSL_STRING*`) increase misuse risk; error reporting relies on side-channel fields (`arg1/arg2/arg_row`).
- Study notes: Understand index function contracts (`hash`, `cmp`, `qual`) before trusting uniqueness guarantees.

### `sources/security/openssl/include/openssl/types.h`
- Purpose: Core forward-declaration/type hub across libcrypto/libssl.
- Important symbols/configuration: ASN.1 typedef block (`NO_ASN1_TYPEDEFS`), opaque handles (`EVP_*`, `X509*`, `OSSL_LIB_CTX`, provider types), Windows symbol conflict workaround (`WINCRYPT_USE_SYMBOL_PREFIX`).
- Dependencies: minimal base headers (`e_os2.h`, `safestack.h`, `macros.h`).
- Integration role: Breaks cyclic includes and enforces API opacity boundaries.
- Risks: Build-time macros change ABI-visible typedef behavior; deprecated types gated by `OPENSSL_NO_DEPRECATED_3_0`.
- Study notes: Use this file to understand which structs are intentionally opaque vs publicly defined elsewhere.

### `sources/security/openssl/include/openssl/ui.h.in`
- Purpose: Template for OpenSSL UI framework API (prompting/input abstraction for passwords and interactive flows).
- Important symbols/configuration: `UI`, `UI_METHOD`, `UI_STRING`; add/dup input/info/error APIs; processing (`UI_process`); method hooks (`opener/writer/flusher/reader/closer`); flags (`UI_INPUT_FLAG_*`).
- Dependencies: PEM callback types, crypto ex_data, `uierr.h`; generated stack macros.
- Integration role: Decouples high-level credential prompting from terminal/dialog implementation specifics.
- Risks: Buffer-size and min/max constraints are caller-managed; result buffers for boolean prompts are not NUL-terminated strings; cancellation/error paths return negative values.
- Study notes: Prefer `UI_set_result_ex` and explicit bounds; audit custom `UI_METHOD` implementations for secure input handling.

### `sources/security/openssl/include/openssl/uierr.h`
- Purpose: Generated legacy reason codes for UI subsystem.
- Important symbols/configuration: `UI_R_*` constants (buffer sizing, control command errors, platform syscall assignment errors).
- Dependencies: `cryptoerr_legacy.h`, `symhacks.h`.
- Integration role: Numeric mapping for UI error-stack diagnostics.
- Risks: Platform-specific codes can be opaque without corresponding UI method context.
- Study notes: Pair with `UI_ctrl`/`UI_process` call sites when debugging failures.

### `sources/security/openssl/include/openssl/whrlpool.h`
- Purpose: Legacy public API for Whirlpool digest.
- Important symbols/configuration: `WHIRLPOOL_DIGEST_LENGTH`, deprecated `WHIRLPOOL_CTX`, and one-shot/stream APIs (`WHIRLPOOL_Init/Update/Final`).
- Dependencies: gated by `OPENSSL_NO_WHIRLPOOL` and deprecation macros.
- Integration role: Backward compatibility layer for applications still using Whirlpool-specific APIs.
- Risks: Deprecated since 3.0; migration to EVP digest API is expected; direct ctx use ties code to legacy interface.
- Study notes: Treat as compatibility surface only; new code should use EVP with algorithm fetch.

### `sources/security/openssl/include/openssl/x509.h.in`
- Purpose: Main X.509 certificate/CSR/CRL API surface and ASN.1 object declarations.
- Important symbols/configuration: core structs (`X509_ALGOR`, `X509_VAL`, `X509_PKEY`, `X509_INFO`), extensive encode/decode APIs (`d2i/i2d`, BIO/FILE), signing/verify, extension manipulation, name/attribute APIs, PKCS#8/PBE helpers, many deprecation/version gates.
- Dependencies: broad crypto stack (`EVP`, `ASN1`, `X509_VFY`, `PKCS7`, optional RSA/DSA/DH/EC/http).
- Integration role: Primary boundary for certificate parsing, creation, serialization, and metadata manipulation across OpenSSL.
- Risks: Very large API with mixed ownership models (`set0`, `set1`, returned internal pointers); deprecated entry points coexist with modern ones; misuse can cause verification gaps or memory bugs.
- Study notes: Focus on ownership conventions and the newer `_ex` APIs (`*_new_ex`, `d2i_*_ex`) for libctx/propq-aware usage.

### `sources/security/openssl/include/openssl/x509_acert.h.in`
- Purpose: Attribute Certificate (RFC 5755-style) API template.
- Important symbols/configuration: `X509_ACERT`, holder/issuer digest helpers, attribute/ext getters/setters, targeting information and IETF attribute syntax types.
- Dependencies: `x509v3.h`, `x509.h`, PEM/BIO/ASN.1 machinery.
- Integration role: Extends X.509 ecosystem to attribute certificates and related extension syntaxes.
- Risks: Newer/less commonly used surface may have lower ecosystem hardening; many complex set0/set1 APIs with ownership sensitivity.
- Study notes: Map AC holder identification variants (entityName/baseCertId/objectDigest) before implementing policy checks.

### `sources/security/openssl/include/openssl/x509_vfy.h.in`
- Purpose: Certificate/path verification and trust-store API template.
- Important symbols/configuration: `X509_STORE`, `X509_STORE_CTX`, `X509_VERIFY_PARAM`; verification errors (`X509_V_ERR_*`), flags (`X509_V_FLAG_*`), trust/purpose APIs, lookup method extensibility (`X509_LOOKUP_METHOD` callbacks).
- Dependencies: `x509.h`, lhash, BIO, crypto core; OCSP and DANE hooks.
- Integration role: Runtime engine for chain building, validation policy, revocation handling, and trust decisions.
- Risks: Misconfigured flags/purpose/trust leads to silent policy weakening; callback overrides can bypass defaults; many legacy macros and deprecated aliases can confuse behavior.
- Study notes: Treat `X509_VERIFY_PARAM` as policy source of truth; audit custom lookup and verify callbacks for strict error propagation.

### `sources/security/openssl/include/openssl/x509err.h`
- Purpose: Generated legacy reason codes for X.509 core subsystem.
- Important symbols/configuration: `X509_R_*` constants for parsing, trust, lookup, key mismatch, algorithm issues.
- Dependencies: `cryptoerr_legacy.h`.
- Integration role: Shared numeric diagnostics for x509/x509_vfy/x509v3 operations.
- Risks: Numeric-only diagnostics are insufficient without call-stack context.
- Study notes: Use alongside `X509_verify_cert_error_string` and function-level errors for triage.

### `sources/security/openssl/include/openssl/x509v3.h.in`
- Purpose: X.509v3 extension framework template: extension methods, config parsing, policy/purpose helpers, and many extension ASN.1 types.
- Important symbols/configuration: `X509V3_EXT_METHOD`, `X509V3_CTX`, extension add/parse APIs (`X509V3_EXT_*`, `X509V3_add1_i2d`), purpose flags (`EXFLAG_*`, `XKU_*`, `KU_*`), hostname/IP checking flags, RFC3779 resource extension APIs, extensive newer extension structs.
- Dependencies: `x509.h`, `conf.h`, ASN.1/BIO; `x509v3err.h`.
- Integration role: Converts between textual config and encoded extensions, and supplies extension semantics consumed by verification/purpose logic.
- Risks: Text-to-extension parsing is error-prone; many optional/legacy paths and compile-time feature guards; extension duplication/criticality handling can impact interoperability/security.
- Study notes: Start with `X509V3_CTX` lifecycle and `X509V3_EXT_nconf*` path; then study purpose checks and `X509_get_extension_flags` consumers.

### `sources/security/openssl/include/openssl/x509v3err.h`
- Purpose: Generated legacy reason codes for X509v3 extension subsystem.
- Important symbols/configuration: `X509V3_R_*` constants covering config syntax, extension creation, policy/resource parsing, and validation failures.
- Dependencies: `cryptoerr_legacy.h`.
- Integration role: Error diagnostics for extension parsing/building and policy helper routines.
- Risks: High-volume code table can hide root cause unless paired with offending config/value context.
- Study notes: Correlate with `X509V3_conf_err` usage and extension-specific parser functions for practical debugging.

