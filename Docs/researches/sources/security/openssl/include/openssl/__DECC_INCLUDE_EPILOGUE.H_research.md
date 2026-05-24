# Research: sources/security/openssl/include/openssl/__DECC_INCLUDE_EPILOGUE.H

Source group: `group-027023-22235ec55cc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/include/openssl/__DECC_INCLUDE_EPILOGUE.H`
- **Purpose:** VMS/HP C compiler epilogue that restores symbol-name pragma state after OpenSSL headers.
- **Important symbols/config:** `#pragma names restore` guarded by `#ifndef __cplusplus`.
- **Dependencies/integration:** Paired with `__DECC_INCLUDE_PROLOGUE.H`; auto-included by VMS toolchain hooks.
- **Risks/study notes:** Mismatch with prologue can leak pragma state across headers; C++ intentionally bypasses pragma due to compiler limitations.

### `sources/security/openssl/include/openssl/__DECC_INCLUDE_PROLOGUE.H`
- **Purpose:** VMS/HP C compiler prologue that saves and sets symbol-name handling for legacy identifier limits.
- **Important symbols/config:** `#pragma names save`, `#pragma names as_is,shortened`; non-C++ only.
- **Dependencies/integration:** Must be balanced by epilogue restore in every include cycle.
- **Risks/study notes:** Critical for platforms with 31-char external symbol constraints; accidental use outside VMS would be non-portable.

### `sources/security/openssl/include/openssl/aes.h`
- **Purpose:** Public low-level AES API (mostly legacy) and key schedule layout.
- **Important symbols/config:** `AES_BLOCK_SIZE`, `AES_KEY`, mode functions (`AES_cbc_encrypt`, `AES_cfb*`, `AES_wrap_key`), deprecation gates `OPENSSL_NO_DEPRECATED_3_0`.
- **Dependencies/integration:** Includes `macros.h`, `opensslconf.h`; consumed by legacy callers while EVP/provider APIs are preferred.
- **Risks/study notes:** Many APIs deprecated in 3.0; caller must manage IV/num state correctly; low-level ECB/CBC APIs are easy to misuse cryptographically.

### `sources/security/openssl/include/openssl/asn1.h.in`
- **Purpose:** Core ASN.1 public API/template declarations, type tags, string/time handling, DER encode/decode interfaces.
- **Important symbols/config:** Extensive `V_ASN1_*`, `B_ASN1_*`, `ASN1_STRFLGS_*`, `DECLARE_ASN1_*` macro families, `ASN1_TYPE`, `ASN1_STRING`, `ASN1_ITEM` interaction points.
- **Dependencies/integration:** Depends on BIO, BN, safestack, generated stack macros (`generate_stack_macros`), and ties into X.509/CMS/CMP.
- **Risks/study notes:** Huge macro surface with ownership-sensitive APIs (`set0` vs copy); template misuse can cause parser/encoding bugs; `.in` means generated output may differ by build config.

### `sources/security/openssl/include/openssl/asn1err.h`
- **Purpose:** Generated ASN.1 reason-code constants for OpenSSL error queue.
- **Important symbols/config:** `ASN1_R_*` integer codes.
- **Dependencies/integration:** Used by ASN.1 implementation with `cryptoerr_legacy.h` error framework.
- **Risks/study notes:** Generated file; do not edit manually. Numeric stability matters for diagnostics compatibility.

### `sources/security/openssl/include/openssl/asn1t.h.in`
- **Purpose:** ASN.1 template engine definitions/macros for declaring and implementing structured ASN.1 types.
- **Important symbols/config:** `ASN1_SEQUENCE/CHOICE/...` macros, template flags `ASN1_TFLG_*`, item kinds `ASN1_ITYPE_*`, `ASN1_AUX`, callback operation enums.
- **Dependencies/integration:** Builds on `asn1.h`; central for internal/public ASN.1 schema declarations across subsystems.
- **Risks/study notes:** Macro-heavy metaprogramming is error-prone; wrong offsets/flags can break DER interoperability or memory safety.

### `sources/security/openssl/include/openssl/async.h`
- **Purpose:** Asynchronous job framework API for offloading/pause-resume flows.
- **Important symbols/config:** `ASYNC_JOB`, `ASYNC_WAIT_CTX`, status codes (`ASYNC_PAUSE`, `ASYNC_FINISH`), FD abstraction `OSSL_ASYNC_FD`.
- **Dependencies/integration:** Integrates with platform FD/handle model and `asyncerr.h`; used by components needing cooperative async execution.
- **Risks/study notes:** Platform-conditional FD support; lifecycle (`ASYNC_init_thread`/cleanup) and wait-FD bookkeeping are easy to get wrong.

### `sources/security/openssl/include/openssl/asyncerr.h`
- **Purpose:** Generated reason codes for ASYNC subsystem.
- **Important symbols/config:** `ASYNC_R_*`.
- **Dependencies/integration:** Plugs into OpenSSL legacy error reporting.
- **Risks/study notes:** Minimal surface; mainly diagnostic mapping.

### `sources/security/openssl/include/openssl/bio.h.in`
- **Purpose:** Core BIO I/O abstraction API (memory, file, socket, filters, datagram, callbacks, custom BIO methods).
- **Important symbols/config:** BIO type classes, `BIO_ctrl` command matrix (`BIO_CTRL_*`, `BIO_C_*`), retry flags, callback APIs, custom method setters `BIO_meth_set_*`.
- **Dependencies/integration:** Depends on `crypto.h`, `core.h`, `bioerr.h`; foundational for PEM/ASN.1/CMS/TLS transports.
- **Risks/study notes:** Very broad API with many legacy macros and type casts; incorrect control codes/ownership can cause leaks or protocol bugs; `.in` indicates generated stack macro portions.

### `sources/security/openssl/include/openssl/bioerr.h`
- **Purpose:** Generated BIO reason codes.
- **Important symbols/config:** `BIO_R_*` constants (connect/listen/host parsing/timeout/etc.).
- **Dependencies/integration:** Used by BIO implementations for ERR queue reporting.
- **Risks/study notes:** Key for triaging network and transport failures.

### `sources/security/openssl/include/openssl/blowfish.h`
- **Purpose:** Legacy Blowfish cipher low-level API.
- **Important symbols/config:** `BF_KEY`, `BF_BLOCK`, mode functions, deprecated guards.
- **Dependencies/integration:** Exposed when `OPENSSL_NO_BF` is not set; superseded by EVP abstractions.
- **Risks/study notes:** Deprecated and legacy cipher; security/policy concerns in modern deployments.

### `sources/security/openssl/include/openssl/bn.h`
- **Purpose:** Big number arithmetic API for core cryptographic math.
- **Important symbols/config:** `BIGNUM` ops, `BN_CTX`, modular exponentiation, prime generation/checks, Montgomery/blinding/GF2m helpers, constant-time flags `BN_FLG_CONSTTIME`.
- **Dependencies/integration:** Used pervasively by RSA/DSA/DH/EC and ASN.1 conversions.
- **Risks/study notes:** Correctness and side-channel safety depend on flag/algorithm choices; many APIs require strict memory/context discipline.

### `sources/security/openssl/include/openssl/bnerr.h`
- **Purpose:** Generated BN reason codes.
- **Important symbols/config:** `BN_R_*` (range, inverse, divisibility, iteration, etc.).
- **Dependencies/integration:** Error diagnostics for BN routines.
- **Risks/study notes:** Useful when validating arithmetic edge cases and parameter checks.

### `sources/security/openssl/include/openssl/buffer.h`
- **Purpose:** Buffer utility API (`BUF_MEM`) plus deprecated string/memory aliases.
- **Important symbols/config:** `BUF_MEM` struct, `BUF_MEM_grow(_clean)`, `BUF_MEM_FLAG_SECURE`.
- **Dependencies/integration:** Wraps crypto memory APIs; used by higher-level parsers and serializers.
- **Risks/study notes:** `grow` vs `grow_clean` affects data remanence; deprecated aliases should be replaced with `OPENSSL_*` forms.

### `sources/security/openssl/include/openssl/buffererr.h`
- **Purpose:** Generated BUF error header placeholder.
- **Important symbols/config:** No reason codes currently defined.
- **Dependencies/integration:** Keeps consistent error-header structure.
- **Risks/study notes:** Empty now; still part of include contract.

### `sources/security/openssl/include/openssl/byteorder.h`
- **Purpose:** Inline endian conversion/load/store helpers for 16/32/64-bit integers.
- **Important symbols/config:** `OPENSSL_store_u*_le/be`, `OPENSSL_load_u*_le/be`, platform-specific `OSSL_HTO*`/`TOH` mappings.
- **Dependencies/integration:** Uses `e_os2.h` and conditional system intrinsics/headers; supports portable binary encoding.
- **Risks/study notes:** Heavy preprocessor branching; subtle typo-risk in macro guards; good target for platform-specific tests.

### `sources/security/openssl/include/openssl/camellia.h`
- **Purpose:** Legacy Camellia low-level cipher API.
- **Important symbols/config:** `CAMELLIA_KEY`, block size/constants, mode functions, deprecated gating.
- **Dependencies/integration:** Available when `OPENSSL_NO_CAMELLIA` is unset; EVP is modern path.
- **Risks/study notes:** Deprecated low-level use; caller-managed IV/counter state is error-prone.

### `sources/security/openssl/include/openssl/cast.h`
- **Purpose:** Legacy CAST cipher low-level API.
- **Important symbols/config:** `CAST_KEY`, `CAST_BLOCK`, mode APIs (`cbc/cfb/ofb`), deprecation guards.
- **Dependencies/integration:** Compiled when `OPENSSL_NO_CAST` disabled.
- **Risks/study notes:** Legacy cipher and deprecated interface; migrate to EVP/provider ciphers.

### `sources/security/openssl/include/openssl/cmac.h`
- **Purpose:** Legacy CMAC context API wrappers.
- **Important symbols/config:** `CMAC_CTX` opaque type and `CMAC_Init/Update/Final`, all deprecated in 3.0.
- **Dependencies/integration:** Built on EVP cipher context.
- **Risks/study notes:** Deprecation indicates migration to `EVP_MAC` APIs; ENGINE arg documented as must be `NULL`.

### `sources/security/openssl/include/openssl/cmp.h.in`
- **Purpose:** Public CMP (Certificate Management Protocol) API, types, constants, client/server/context operations.
- **Important symbols/config:** PKI status/failure enums (`OSSL_CMP_PKIFAILUREINFO_*`, `OSSL_CMP_PKISTATUS_*`), `OSSL_CMP_CTX` option constants, request execution helpers (`OSSL_CMP_exec_*`).
- **Dependencies/integration:** Depends on CRMF, HTTP, X509, ASN.1; central integration point for CMP workflows.
- **Risks/study notes:** Protocol-heavy API with many stateful callbacks; misconfiguration can break trust/protection semantics.

### `sources/security/openssl/include/openssl/cmp_util.h`
- **Purpose:** CMP logging and utility callback interfaces.
- **Important symbols/config:** log severities `OSSL_CMP_LOG_*`, `OSSL_CMP_log_cb_t`, error printing helpers.
- **Dependencies/integration:** Tied to CMP context logging and OpenSSL trace infrastructure.
- **Risks/study notes:** Callback quality affects diagnosability; avoid leaking sensitive message data in logs.

### `sources/security/openssl/include/openssl/cmperr.h`
- **Purpose:** Generated CMP reason codes.
- **Important symbols/config:** `CMP_R_*` covering protocol, transport, validation, and state errors.
- **Dependencies/integration:** Used throughout CMP client/server flows.
- **Risks/study notes:** Large code set helps pinpoint exact CMP failure stage.

### `sources/security/openssl/include/openssl/cms.h.in`
- **Purpose:** CMS/S/MIME API for signing, verification, encryption, recipients, attributes, and streaming.
- **Important symbols/config:** `CMS_ContentInfo`, `CMS_SignerInfo`, recipient types, behavior flags (`CMS_DETACHED`, `CMS_STREAM`, etc.), extensive `CMS_*` operation functions.
- **Dependencies/integration:** Integrates ASN.1/X509/EVP/BIO and error layer `cmserr.h`.
- **Risks/study notes:** Flag combinations materially change security behavior; recipient/signer handling and detached content paths require careful validation.

### `sources/security/openssl/include/openssl/cmserr.h`
- **Purpose:** Generated CMS reason codes.
- **Important symbols/config:** `CMS_R_*` for signing/encryption/recipient and content-type failures.
- **Dependencies/integration:** Diagnostic layer for CMS implementation.
- **Risks/study notes:** Important for distinguishing crypto failures vs format/usage mistakes.

### `sources/security/openssl/include/openssl/comp.h.in`
- **Purpose:** Compression abstraction API (zlib/brotli/zstd) and related BIO filters.
- **Important symbols/config:** `COMP_CTX`, `COMP_METHOD`, method factories (`COMP_zlib`, `COMP_brotli`, `COMP_zstd`), optional BIO filters.
- **Dependencies/integration:** Uses `comperr.h`; feature-gated by `OPENSSL_NO_COMP` and algorithm disables.
- **Risks/study notes:** Compression in security protocols can be risky contextually; availability is build-dependent.

### `sources/security/openssl/include/openssl/comperr.h`
- **Purpose:** Generated compression reason codes.
- **Important symbols/config:** `COMP_R_*` for zlib/brotli/zstd encode/decode support errors.
- **Dependencies/integration:** Used by COMP/BIO compression paths.
- **Risks/study notes:** Confirms whether failure is runtime codec error vs compiled-out feature.

### `sources/security/openssl/include/openssl/conf.h.in`
- **Purpose:** Configuration parsing and module-loading API (`CONF`/`NCONF`) for OpenSSL runtime config.
- **Important symbols/config:** `CONF_VALUE`, module flags (`CONF_MFLAGS_*`), load/get/dump APIs, module callbacks (`conf_init_func`).
- **Dependencies/integration:** Relies on BIO/LHASH/stack types; used by global/provider/SSL configuration flows.
- **Risks/study notes:** Parsing + module loading can impact startup security posture; distinction between legacy CONF and NCONF semantics matters.

### `sources/security/openssl/include/openssl/conf_api.h`
- **Purpose:** Low-level/legacy internal-style CONF manipulation helpers.
- **Important symbols/config:** `_CONF_*` functions for sections, strings, numeric access, and data allocation.
- **Dependencies/integration:** Wraps/extends `conf.h` structures.
- **Risks/study notes:** Deprecated-oriented interface surface; underscores indicate non-modern API usage.

### `sources/security/openssl/include/openssl/conferr.h`
- **Purpose:** Generated CONF reason codes.
- **Important symbols/config:** `CONF_R_*` for syntax, module init, missing sections/files, recursion, path constraints.
- **Dependencies/integration:** Used by config parser/module loader.
- **Risks/study notes:** Valuable for secure config troubleshooting (e.g., recursive include, missing module).

### `sources/security/openssl/include/openssl/configuration.h.in`
- **Purpose:** Build-generated configuration macro header describing compile-time options and architecture traits.
- **Important symbols/config:** generated `OPENSSL_*` defines, `SIXTY_FOUR_BIT*`/`THIRTY_TWO_BIT`, `RC4_INT`, `OPENSSL_NO_COMP_ALG`.
- **Dependencies/integration:** Produced from Configure metadata; consumed broadly by public/private headers.
- **Risks/study notes:** Not hand-edited; macro outputs directly shape ABI/feature set and must match built library.

### `sources/security/openssl/include/openssl/conftypes.h`
- **Purpose:** Deprecated exposure of concrete `CONF_METHOD` and `CONF` struct layouts.
- **Important symbols/config:** function-pointer table in `conf_method_st`, mutable fields in `conf_st`.
- **Dependencies/integration:** Included for backward compatibility with code needing internals.
- **Risks/study notes:** Marked as deprecated and intended to become opaque; direct field access is fragile across versions.

### `sources/security/openssl/include/openssl/core.h`
- **Purpose:** Core-provider boundary types and contracts for OpenSSL 3 provider architecture.
- **Important symbols/config:** `OSSL_DISPATCH`, `OSSL_ITEM`, `OSSL_ALGORITHM`, `OSSL_PARAM` and data-type IDs, provider init signature `OSSL_provider_init_fn`, callback typedefs.
- **Dependencies/integration:** Fundamental interface shared by libcrypto core and provider modules.
- **Risks/study notes:** ABI-sensitive contract header; incorrect dispatch/param typing breaks provider interoperability and can cause subtle runtime faults.

