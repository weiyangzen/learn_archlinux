# Research: sources/security/openssl/include/openssl/encodererr.h

Source group: `group-027025-c3d0bdecbac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/include/openssl/ec.h`
- **Purpose:** Primary public API for Elliptic Curve operations (groups, points, keys, ECDSA/ECDH, ASN.1 encoding) in OpenSSL.
- **Important symbols/config:** `OPENSSL_EC_{EXPLICIT_CURVE,NAMED_CURVE}`, `EVP_PKEY_CTRL_EC_*`, `EVP_PKEY_ECDH_KDF_*`, `point_conversion_form_t`, `EC_FLAG_*`, `OPENSSL_ECC_MAX_FIELD_BITS`; extensive `OPENSSL_NO_*` and `OSSL_DEPRECATEDIN_*` gating.
- **Dependencies:** Pulls in `evp`-side control types, `bn`, `asn1`, `params`, `ecerr.h`, and provider/libctx-aware types.
- **Integration role:** Bridge layer between legacy EC object model (`EC_KEY`, `EC_GROUP`, `EC_POINT`) and modern EVP/provider paths (`EVP_PKEY_CTX` controls, param conversion APIs).
- **Risks:** Very large mixed-era surface; heavy deprecated API footprint; easy misuse of ownership (`get0`/`set0`) and point/curve validation; compile-time feature flags can silently remove behavior.
- **Study notes:** Separate learning by families: `EC_GROUP_*`, `EC_POINT_*`, `EC_KEY_*`, ECDSA helpers, and EVP control macros; treat deprecated and provider-era APIs as distinct tracks.

## `sources/security/openssl/include/openssl/ecdh.h`
- **Purpose:** Legacy header alias for ECDH API inclusion.
- **Important symbols/config:** No standalone symbols; simply includes `ec.h`.
- **Dependencies:** Depends entirely on `ec.h`.
- **Integration role:** Backward compatibility include path for code expecting `<openssl/ecdh.h>`.
- **Risks:** Assumption that ECDH has separate API surface can mislead maintainers.
- **Study notes:** Treat as compatibility shim; real API lives in `ec.h`/EVP.

## `sources/security/openssl/include/openssl/ecdsa.h`
- **Purpose:** Legacy header alias for ECDSA API inclusion.
- **Important symbols/config:** No own declarations; includes `ec.h`.
- **Dependencies:** `ec.h`.
- **Integration role:** Compatibility include for older codebases.
- **Risks:** Same as `ecdh.h`: false sense of module separation.
- **Study notes:** ECDSA structs/functions are declared in `ec.h`.

## `sources/security/openssl/include/openssl/ecerr.h`
- **Purpose:** Generated EC-specific reason-code constants for OpenSSL error stack.
- **Important symbols/config:** `EC_R_*` values (validation, curve mismatch, KDF, ladder failures, etc.); gated by `OPENSSL_NO_EC`.
- **Dependencies:** `cryptoerr_legacy.h` and legacy error machinery.
- **Integration role:** Numeric reasons raised by EC code and surfaced via `ERR_*` APIs.
- **Risks:** Numeric constants are ABI/signaling artifacts; not control flow APIs.
- **Study notes:** Use for diagnostics mapping and test assertions on expected failure classes.

## `sources/security/openssl/include/openssl/ech.h`
- **Purpose:** Public API for shared-mode Encrypted ClientHello (ECH) support.
- **Important symbols/config:** ECH limits (`OSSL_ECH_MAX_*`), version IDs (`OSSL_ECH_RFC9849_VERSION`), status codes (`SSL_ECH_STATUS_*`), retry/store constants, `OSSL_ECHSTORE_*` and `SSL/SSL_CTX` ECH functions.
- **Dependencies:** `ssl.h`, `hpke.h`; disabled by `OPENSSL_NO_ECH`.
- **Integration role:** Connects TLS client/server behavior with ECH config/key store management and HPKE suite handling.
- **Risks:** API return conventions vary (some contrast explicitly with existing SSL APIs); sensitive configuration path with name/ALPN/privacy implications.
- **Study notes:** Track call flow: load/store configs -> attach to `SSL_CTX`/`SSL` -> set names/ALPN/grease -> inspect status/retry config.

## `sources/security/openssl/include/openssl/encoder.h`
- **Purpose:** Provider-based generic object encoder framework (PEM/DER/text/etc).
- **Important symbols/config:** `OSSL_ENCODER_fetch`, `OSSL_ENCODER_CTX_*`, construct/cleanup callbacks, output methods (`to_bio`, `to_fp`, `to_data`), `new_for_pkey`.
- **Dependencies:** Provider core types (`core.h`), params, BIO/stdio, encoder error header.
- **Integration role:** Serialization front-end in OpenSSL 3+ provider architecture; pairs with keymgmt/decoder ecosystems.
- **Risks:** Property query mismatches and incomplete encoder chains can fail late; callback lifecycle misuse can leak resources.
- **Study notes:** Understand three layers: algorithm fetch, context configuration (selection/output/cipher/passphrase), then sink emission.

## `sources/security/openssl/include/openssl/encodererr.h`
- **Purpose:** Generated reason codes for encoder subsystem.
- **Important symbols/config:** `OSSL_ENCODER_R_*` (not found, bad params, missing get_params).
- **Dependencies:** Legacy error compatibility headers.
- **Integration role:** Failure taxonomy for encoder fetch/config operations.
- **Risks:** Sparse code set; callers still need high-level context to debug.
- **Study notes:** Pair with provider/property debugging when fetch fails.

## `sources/security/openssl/include/openssl/engine.h`
- **Purpose:** Legacy ENGINE API compatibility facade; real engine support removed.
- **Important symbols/config:** `ENGINE_FUNC*` macro machinery, optional `OPENSSL_ENGINE_STUBS`, many deprecated `ENGINE_*` declarations/stubs, legacy method flags/ctrl command IDs.
- **Dependencies:** Wide legacy crypto headers, `engineerr.h`, type system.
- **Integration role:** Lets legacy source compile while nudging migration to provider/EVP model.
- **Risks:** Stub mode can hide runtime capability loss (compile succeeds, behavior is inert/default); huge deprecated surface invites accidental continued use.
- **Study notes:** Treat as migration boundary: preserve build compatibility only, avoid new ENGINE usage.

## `sources/security/openssl/include/openssl/engineerr.h`
- **Purpose:** Placeholder generated ENGINE error header.
- **Important symbols/config:** No reason codes defined here.
- **Dependencies:** Legacy error headers.
- **Integration role:** Keeps include/API compatibility for ENGINE error paths.
- **Risks:** Can mislead users into expecting active ENGINE error taxonomy.
- **Study notes:** Engine is effectively retired; focus on provider error paths.

## `sources/security/openssl/include/openssl/err.h.in`
- **Purpose:** Template for core OpenSSL error subsystem public header.
- **Important symbols/config:** library IDs `ERR_LIB_*`, packing/decoding macros (`ERR_PACK`, `ERR_GET_LIB`, flags), common reasons `ERR_R_*`, raise/get/peek/print/state APIs, legacy compat macros.
- **Dependencies:** templating hooks (`stackhash` generator), BIO/lhash/types/legacy error integration.
- **Integration role:** Central error ABI across all libraries/providers; canonical way to push/pop diagnostic context.
- **Risks:** Mixed legacy/modern APIs and macro indirection can confuse; packed-code semantics must be interpreted correctly.
- **Study notes:** Learn modern flow first: `ERR_raise_data` + `ERR_get_error_all`; legacy `ERR_put_error` is compatibility only.

## `sources/security/openssl/include/openssl/ess.h.in`
- **Purpose:** Template header for ESS (Enhanced Security Services) signing-certificate ASN.1 structures and checks (CMS-related).
- **Important symbols/config:** `ESS_*` types, ASN.1 alloc/encode/dup macros, stack macros, `OSSL_ESS_signing_cert*_new_init`, `OSSL_ESS_check_signing_certs*_ex`.
- **Dependencies:** `x509.h`, safestack, generated stack macros, `esserr.h`.
- **Integration role:** Builds/verifies SigningCertificate/SigningCertificateV2 attributes in signed message validation workflows.
- **Risks:** Certificate order/attribute presence requirements are strict; hashing algorithm selection matters in v2 path.
- **Study notes:** Focus on how signer cert and chain are encoded and later validated against ESS attributes.

## `sources/security/openssl/include/openssl/esserr.h`
- **Purpose:** Generated ESS reason codes.
- **Important symbols/config:** `ESS_R_*` (digest errors, wrong order, missing signing certificate attr).
- **Dependencies:** Legacy error compatibility.
- **Integration role:** Diagnostics for ESS attribute creation/validation failures.
- **Risks:** Numeric-only reasons require surrounding CMS context to be actionable.
- **Study notes:** Useful when triaging CMS signature validation mismatches.

## `sources/security/openssl/include/openssl/evp.h`
- **Purpose:** Main high-level cryptographic API surface (digests, ciphers, MAC/KDF/RAND, PKEY/signature/keymgmt/KEM, fetch/provider model, legacy compatibility).
- **Important symbols/config:** Massive constant set (`EVP_PKEY_*`, flags, ctrl codes), fetch APIs (`EVP_*_fetch`), context APIs, operation APIs (`sign/verify/encrypt/derive/encapsulate`), provider/property integration, many deprecations and legacy aliases.
- **Dependencies:** Broadly depends on core dispatch, params, BIO, ASN.1/X509 types, provider abstractions, legacy engine hooks.
- **Integration role:** Primary abstraction layer for almost all crypto operations; central adapter between application code and provider implementations.
- **Risks:** API breadth causes misuse risk (legacy + provider APIs mixed incorrectly); ctrl/param combinations are error-prone; compile-time feature options change available algorithms.
- **Study notes:** Study by domain (digest, cipher, pkey, mac/kdf/rand) and by lifecycle (fetch/init/update/final/free); prefer provider-era entry points.

## `sources/security/openssl/include/openssl/evperr.h`
- **Purpose:** Generated EVP reason codes.
- **Important symbols/config:** Extensive `EVP_R_*` list spanning algorithm lookup, key/type mismatch, provider failures, parameter issues, pipeline/XOF/state errors.
- **Dependencies:** Legacy error headers.
- **Integration role:** Diagnostic namespace for the largest OpenSSL API family.
- **Risks:** Similar-looking reasons can mask root cause without inspecting parameters/properties.
- **Study notes:** Map frequent failures (`UNKNOWN_*`, `INVALID_*`, `NOT_SUPPORTED`) to fetch/property and context-init mistakes first.

## `sources/security/openssl/include/openssl/fips_names.h`
- **Purpose:** Defines FIPS provider parameter-name strings (mostly install/self-test controls).
- **Important symbols/config:** `OSSL_PROV_FIPS_PARAM_*` names for module/install MAC/status, conditional errors, deferred tests; backward-compat aliases to generic provider params.
- **Dependencies:** Provider parameter naming conventions.
- **Integration role:** Stable string contract for configuring/querying FIPS provider behavior.
- **Risks:** These are names only; wrong value typing/semantics at call sites can still fail silently or at runtime.
- **Study notes:** Pair with provider `OSSL_PARAM` set/get flows and FIPS installation process docs.

## `sources/security/openssl/include/openssl/fipskey.h.in`
- **Purpose:** Build-time template injecting FIPS validation key/vendor constants.
- **Important symbols/config:** `FIPS_KEY_ELEMENTS`, `FIPS_KEY_STRING`, `FIPS_VENDOR` generated from config.
- **Dependencies:** Template substitution config (`$config{FIPSKEY}`, `$config{FIPS_VENDOR}`).
- **Integration role:** Compiled-in metadata used by FIPS module validation/install flows.
- **Risks:** Sensitive material handling and reproducibility concerns; template output differs by build config.
- **Study notes:** Treat as generated artifact, not hand-maintained source.

## `sources/security/openssl/include/openssl/hmac.h`
- **Purpose:** HMAC API header with mostly deprecated context-style functions plus one-shot `HMAC()`.
- **Important symbols/config:** `HMAC_CTX_*`, `HMAC_Init_ex/Update/Final`, `HMAC_MAX_MD_CBLOCK` (deprecated), engine arg explicitly must be `NULL`.
- **Dependencies:** `evp.h`; deprecation macros and feature gating.
- **Integration role:** Legacy MAC path retained for compatibility while EVP_MAC is the modern subsystem.
- **Risks:** Continued use of deprecated APIs delays migration and may reduce provider-era flexibility.
- **Study notes:** Prefer `EVP_MAC` for new code; use this header mainly for maintaining older call sites.

## `sources/security/openssl/include/openssl/hpke.h`
- **Purpose:** Public API for Hybrid Public Key Encryption (RFC 9180).
- **Important symbols/config:** mode IDs, suite IDs/strings (`KEM/KDF/AEAD`), `OSSL_HPKE_SUITE`, context lifecycle and operations (`encap/seal/decap/open/export`), PSK/auth/IKM setters, size helpers.
- **Dependencies:** `types.h` (notably `EVP_PKEY`, libctx/provider property usage in APIs).
- **Integration role:** Standalone HPKE primitive used directly and also by higher-level features (e.g., ECH).
- **Risks:** Nonce/sequence misuse and mode/suite mismatch can break security guarantees; parameter length constraints must be enforced.
- **Study notes:** Follow RFC roles strictly (`SENDER` vs `RECEIVER`) and validate suite via `OSSL_HPKE_suite_check`.

## `sources/security/openssl/include/openssl/http.h`
- **Purpose:** OpenSSL HTTP/HTTPS utility API for request/response transfer (including ASN.1 payload workflows).
- **Important symbols/config:** URL/proxy constants, low-level `OSSL_HTTP_REQ_CTX_*`, high-level `OSSL_HTTP_{open,get,transfer}`, parse/adapt helpers, default length/header limits.
- **Dependencies:** BIO, ASN.1, CONF; partial availability even with `OPENSSL_NO_HTTP` (`OSSL_parse_url` remains).
- **Integration role:** Shared transport layer for features like OCSP/CRL/certificate-related HTTP fetches.
- **Risks:** Redirection, content-type, and size-limit handling are security-sensitive; proxy/env handling can alter trust boundary.
- **Study notes:** Distinguish low-level streaming API from high-level convenience calls; set explicit max response limits.

## `sources/security/openssl/include/openssl/httperr.h`
- **Purpose:** Generated reason codes for HTTP subsystem.
- **Important symbols/config:** `HTTP_R_*` (connect/send/receive, parse, redirect, content-type, limits, TLS-not-enabled).
- **Dependencies:** Legacy error compatibility.
- **Integration role:** Error classification for HTTP transfer/parser failures.
- **Risks:** Network and parsing failures are broad; reason code alone may not identify remote-side root cause.
- **Study notes:** Combine with transport logs and response metadata for triage.

## `sources/security/openssl/include/openssl/idea.h`
- **Purpose:** Legacy low-level IDEA cipher API, compiled only when IDEA is enabled.
- **Important symbols/config:** `IDEA_BLOCK`, `IDEA_KEY_LENGTH`, `IDEA_KEY_SCHEDULE`, encrypt/decrypt mode constants, deprecated function set and old alias macros.
- **Dependencies:** `OPENSSL_NO_IDEA` and deprecation gates.
- **Integration role:** Historical cipher support; EVP remains preferred interface.
- **Risks:** Obsolete/legacy algorithm usage and deprecated low-level primitives.
- **Study notes:** For maintenance only; avoid introducing new direct IDEA API usage.

## `sources/security/openssl/include/openssl/indicator.h`
- **Purpose:** Callback registration API for indicator events in a given `OSSL_LIB_CTX`.
- **Important symbols/config:** `OSSL_INDICATOR_CALLBACK(type, desc, params[])`, set/get callback functions.
- **Dependencies:** `params.h` and libctx plumbing.
- **Integration role:** Hook point for observability/policy reporting from cryptographic operations/providers.
- **Risks:** Callback side effects/thread-safety concerns in library-wide contexts.
- **Study notes:** Treat callback as lightweight and non-blocking; inspect `type/desc/params` contract in implementation sources.

## `sources/security/openssl/include/openssl/kdf.h`
- **Purpose:** KDF API: modern provider-based `EVP_KDF` plus legacy PKEY-control KDF interfaces.
- **Important symbols/config:** `EVP_KDF_{fetch,CTX_*,derive}`, set/gettable params, `EVP_KDF_CTX_set_SKEY`, mode constants (HKDF/IKEv2/SSHKDF), legacy `EVP_PKEY_CTRL_*` and helper setters for TLS PRF/HKDF/scrypt.
- **Dependencies:** core/provider types, params, EVP key context types.
- **Integration role:** Key derivation abstraction used across TLS, password-based schemes, and application KDF workflows.
- **Risks:** Dual API generations can be mixed incorrectly; wrong param names/types lead to runtime failures.
- **Study notes:** Prefer `EVP_KDF` path; use legacy `EVP_PKEY_CTX_set_*` only for compatibility with older code patterns.

## `sources/security/openssl/include/openssl/kdferr.h`
- **Purpose:** Minimal legacy KDF error-compatibility header.
- **Important symbols/config:** No explicit reason-code list here; includes `cryptoerr_legacy.h`.
- **Dependencies:** Legacy error compatibility layer.
- **Integration role:** Keeps include compatibility for code expecting `kdferr.h`.
- **Risks:** Lack of explicit local codes may surprise users expecting per-module constants.
- **Study notes:** Use generic EVP/KDF error reporting paths rather than this header for diagnostics.

