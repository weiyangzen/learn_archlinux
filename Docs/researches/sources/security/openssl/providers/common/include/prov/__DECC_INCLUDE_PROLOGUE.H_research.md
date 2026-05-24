# Research: sources/security/openssl/providers/common/include/prov/__DECC_INCLUDE_PROLOGUE.H

Source group: `group-027035-fcb7bad9562c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/common/include/prov/__DECC_INCLUDE_EPILOGUE.H`
- **Purpose:** VMS/HP C include epilogue that restores compiler symbol-name pragma state after headers in this directory.
- **Important symbols/config:** `#pragma names restore`, guarded by `#ifndef __cplusplus` because HP C++ reportedly rejects these pragmas.
- **Dependencies:** Paired with `__DECC_INCLUDE_PROLOGUE.H`; relies on compiler auto-include behavior on VMS.
- **Integration role:** Ensures temporary symbol-shortening behavior does not leak outside provider headers.
- **Risks:** If prologue/epilogue pairing breaks, symbol naming rules may persist unexpectedly and affect linkage.
- **Study notes:** Treat as platform-compatibility scaffolding, not runtime crypto logic.

### `sources/security/openssl/providers/common/include/prov/__DECC_INCLUDE_PROLOGUE.H`
- **Purpose:** VMS/HP C include prologue that saves naming state and enables shortened external symbol handling.
- **Important symbols/config:** `#pragma names save` and `#pragma names as_is,shortened` (31+ char names shortened to 23 + 8-hex CRC per comment), gated by `#ifndef __cplusplus`.
- **Dependencies:** Compiler-specific pragma support; must be matched by epilogue restore.
- **Integration role:** Prevents long-symbol issues on legacy VMS toolchains for provider headers.
- **Risks:** Toolchain mismatch or missing epilogue can produce ABI/link instability.
- **Study notes:** This is build portability infrastructure for a niche target.

### `sources/security/openssl/providers/common/include/prov/bio.h`
- **Purpose:** Declares provider-side BIO bridge APIs between OpenSSL core BIO callbacks and provider BIO use.
- **Important symbols/config:** `ossl_prov_bio_from_dispatch`, core BIO wrappers (`new/read/write/ctrl/free/printf`), `ossl_bio_prov_init_bio_method`, `ossl_bio_new_from_core_bio`.
- **Dependencies:** `<openssl/bio.h>`, `<openssl/core.h>`, provider context (`prov/provider_ctx.h`), varargs.
- **Integration role:** Central adapter layer so provider code can do I/O through core-dispatched BIO operations.
- **Risks:** Dispatch table mis-init or refcount misuse (`up_ref`/`free`) can cause leaks/UAF; formatting APIs imply variadic safety concerns.
- **Study notes:** Follow call flow: dispatch import -> BIO method init -> wrapper use by provider components.

### `sources/security/openssl/providers/common/include/prov/der_digests.h.in`
- **Purpose:** Template for generated DER/OID constants related to digest identifiers.
- **Important symbols/config:** Uses `oids_to_c::process_leaves` on `NIST.asn1` + `DIGESTS.asn1` with `filter_to_H`.
- **Dependencies:** `internal/der.h`; build-time Perl generator/template system.
- **Integration role:** Supplies precompiled OIDs used in DER encoding/decoding paths.
- **Risks:** ASN.1 source drift or generation errors can desync OID tables from algorithm support.
- **Study notes:** Inspect generated header in build output when debugging concrete symbol names.

### `sources/security/openssl/providers/common/include/prov/der_dsa.h.in`
- **Purpose:** Template for DSA DER OID constants and algorithmIdentifier writer declarations.
- **Important symbols/config:** Generated OIDs from `DSA.asn1`; APIs `ossl_DER_w_algorithmIdentifier_DSA` and `_DSA_with_MD`.
- **Dependencies:** `internal/der.h`, `WPACKET`, `DSA`, NID-style digest selector (`mdnid`).
- **Integration role:** Used by provider key/signature encoders for DSA SPKI/signature AlgorithmIdentifier fields.
- **Risks:** Wrong `mdnid` or DSA parameter handling can produce non-compliant encodings.
- **Study notes:** Track where these writers are called in signature/encoder implementations.

### `sources/security/openssl/providers/common/include/prov/der_ec.h.in`
- **Purpose:** Template for EC/ECDSA DER OID constants and algorithmIdentifier writer APIs.
- **Important symbols/config:** Generated from `EC.asn1`; functions for EC SPKI and ECDSA-with-digest identifiers.
- **Dependencies:** `crypto/ec.h`, `internal/der.h`, `EC_KEY`, `WPACKET`.
- **Integration role:** Encodes EC algorithm metadata for keys/signatures in provider serialization paths.
- **Risks:** Curve/parameter encoding mismatches can break interoperability.
- **Study notes:** Compare `cont`/tag usage patterns with other DER writer headers for consistency.

### `sources/security/openssl/providers/common/include/prov/der_ecx.h.in`
- **Purpose:** Template for EdDSA/X25519/X448 DER OID constants and algorithmIdentifier writers.
- **Important symbols/config:** Generated from `ECX.asn1`; per-algorithm APIs for ED25519/ED448/X25519/X448.
- **Dependencies:** `internal/der.h`, `crypto/ecx.h`, `ECX_KEY`, `WPACKET`.
- **Integration role:** Provides explicit algorithmIdentifier emitters for modern ECX key types.
- **Risks:** Confusing sign-vs-KEX algorithms at call sites could yield incorrect object identifiers.
- **Study notes:** Useful boundary: this header separates classic EC (`EC_KEY`) from ECX (`ECX_KEY`) handling.

### `sources/security/openssl/providers/common/include/prov/der_hkdf.h.in`
- **Purpose:** Template for generated HKDF-related DER/OID constants.
- **Important symbols/config:** OIDs generated from `HKDF.asn1` via `process_leaves`.
- **Dependencies:** `internal/der.h`, ASN.1 sources, generation toolchain.
- **Integration role:** Feeds encoded algorithm identifiers where HKDF OIDs are needed.
- **Risks:** New (2025) file suggests evolving coverage; consumers must tolerate absent/changed generated symbols across versions.
- **Study notes:** Check generated output to see exact HKDF OID symbol naming.

### `sources/security/openssl/providers/common/include/prov/der_ml_dsa.h.in`
- **Purpose:** Template for ML-DSA DER OIDs plus writer declaration.
- **Important symbols/config:** Generated from `ML_DSA.asn1`; `ossl_DER_w_algorithmIdentifier_ML_DSA`.
- **Dependencies:** `internal/der.h`, `crypto/ml_dsa.h`, `ML_DSA_KEY`, `WPACKET`.
- **Integration role:** Supports PQ signature algorithm identifier emission in provider encoders/signers.
- **Risks:** PQ algorithm evolution may change ASN.1/OID mappings; compatibility pressure is high.
- **Study notes:** Pair with PQ-specific helpers like `der_pq_dsa.h` for complete prehash/signature mapping.

### `sources/security/openssl/providers/common/include/prov/der_pq_dsa.h`
- **Purpose:** Declares helper to map prehash digest names to PQ-DSA OID metadata.
- **Important symbols/config:** `ossl_der_oid_pq_dsa_prehash_digest(const char *oid_digest_name, const uint8_t **oid, size_t *oidlen, size_t *sz)`.
- **Dependencies:** `<stdint.h>`, `<stddef.h>`.
- **Integration role:** Runtime lookup bridge for prehash-digest OID selection in PQ DSA encodings.
- **Risks:** Name-to-OID mapping errors cause invalid signatures/metadata; output pointer/length contracts must be respected.
- **Study notes:** Confirm expected `oid_digest_name` vocabulary at call sites.

### `sources/security/openssl/providers/common/include/prov/der_rsa.h.in`
- **Purpose:** Template for RSA DER OIDs and writer declarations (including PSS params).
- **Important symbols/config:** Generated from `NIST.asn1` + `RSA.asn1`; APIs for `RSASSA_PSS_params`, RSA/RSA-PSS algorithm identifiers, and `MDWithRSAEncryption`.
- **Dependencies:** `crypto/rsa.h`, `internal/der.h`, `RSA_PSS_PARAMS_30`, `WPACKET`.
- **Integration role:** Core encoding interface for RSA key/signature AlgorithmIdentifier generation.
- **Risks:** RSA-PSS parameter encoding mistakes are high-impact interoperability bugs.
- **Study notes:** Verify how `rsa_type` and `pss` are validated before serialization.

### `sources/security/openssl/providers/common/include/prov/der_slh_dsa.h.in`
- **Purpose:** Template for SLH-DSA DER OIDs and algorithmIdentifier writer.
- **Important symbols/config:** Generated from `SLH_DSA.asn1`; `ossl_DER_w_algorithmIdentifier_SLH_DSA`.
- **Dependencies:** `internal/der.h`, `crypto/slh_dsa.h`, `SLH_DSA_KEY`.
- **Integration role:** Adds PQ SLH-DSA support to provider DER metadata encoding.
- **Risks:** PQ standard/version churn can affect OIDs and encoded parameter expectations.
- **Study notes:** Newer 2025 addition; review with adjacent PQ headers for consistency.

### `sources/security/openssl/providers/common/include/prov/der_sm2.h.in`
- **Purpose:** Template for SM2 DER OIDs and algorithmIdentifier writers.
- **Important symbols/config:** OIDs from `SM2.asn1`; functions for SM2 SPKI and SM2-with-digest signature identifiers.
- **Dependencies:** `crypto/ec.h`, `internal/der.h`, `EC_KEY`, `WPACKET`.
- **Integration role:** Provider serialization support for SM2 key/signature algorithm metadata.
- **Risks:** Digest coupling (`mdnid`) with SM2 has interoperability/compliance sensitivity.
- **Study notes:** Compare structure to `der_ec.h.in`; similar pattern with algorithm-specific OIDs.

### `sources/security/openssl/providers/common/include/prov/der_wrap.h.in`
- **Purpose:** Template for key-wrap related DER OID constants.
- **Important symbols/config:** OIDs generated from `wrap.asn1`.
- **Dependencies:** `internal/der.h`, build-time ASN.1-to-C generation.
- **Integration role:** Supplies identifier constants for wrapping-related encoders/decoders.
- **Risks:** Generated-only content can hide changes until build artifacts are inspected.
- **Study notes:** Locate generated header to enumerate actual wrap OIDs and usage sites.

### `sources/security/openssl/providers/common/include/prov/proverr.h`
- **Purpose:** Generated provider error-string loader declaration.
- **Important symbols/config:** `ossl_err_load_PROV_strings(void)`; `mkerr.pl` generated; C++ extern guards.
- **Dependencies:** `<openssl/opensslconf.h>`, `<openssl/symhacks.h>`.
- **Integration role:** Hooks provider-specific reason/function strings into OpenSSL error subsystem.
- **Risks:** Generated file can lag if error tables change without regen.
- **Study notes:** Track corresponding generated `.c` for actual reason-code mappings.

### `sources/security/openssl/providers/common/include/prov/provider_ctx.h`
- **Purpose:** Defines shared provider runtime context (`PROV_CTX`) and accessor/mutator APIs.
- **Important symbols/config:** Fields: `handle`, `libctx`, `corebiometh`, `core_get_params`; macro `PROV_LIBCTX_OF`.
- **Dependencies:** OpenSSL core/provider types and dispatch function typedefs.
- **Integration role:** Core plumbing object passed across provider subsystems for library context and core callbacks.
- **Risks:** Ownership/lifetime of embedded pointers is critical; setter naming (`set0_`) implies transfer/borrow semantics that must be followed.
- **Study notes:** Read implementations to confirm thread-safety and parameter-fetch behavior (`get_param`, `get_bool_param`).

### `sources/security/openssl/providers/common/include/prov/provider_util.h`
- **Purpose:** Utility API for provider-side algorithm fetch/caching/copy/reset and MAC context configuration.
- **Important symbols/config:** `PROV_CIPHER`, `PROV_DIGEST`, load/fetch/reset/copy/query functions, `ossl_prov_macctx_load`, `ossl_prov_set_macctx`, `OSSL_ALGORITHM_CAPABLE`, `ossl_prov_cache_exported_algorithms`, `ossl_prov_memdup`.
- **Dependencies:** `EVP_CIPHER`, `EVP_MD`, `EVP_MAC_CTX`, `OSSL_PARAM`, `OSSL_ALGORITHM`, `OSSL_LIB_CTX`.
- **Integration role:** Shared building block for many providers to resolve algorithms via names/props and expose capability-gated dispatch tables.
- **Risks:** Cache/reference duality (`const` cached vs fetched alloc) is a common leak/dangling pitfall; copy/reset correctness is security-relevant.
- **Study notes:** Pay attention to property query flow (`propq`) and when explicit fetches are required versus cached references.

### `sources/security/openssl/providers/common/include/prov/providercommon.h`
- **Purpose:** Common provider-wide declarations for capability checks, state checks, and utility helpers.
- **Important symbols/config:** `FIPS_get_core_handle`, AES-CBC-HMAC capability probes, `ossl_prov_get_capabilities`, `ossl_set_error_state`, `ossl_prov_is_running`, inline `ossl_param_is_empty`.
- **Dependencies:** `<openssl/provider.h>`, `<openssl/core_dispatch.h>`.
- **Integration role:** Shared façade between provider implementations and core capability/state management, especially around FIPS behavior.
- **Risks:** Incorrect capability gating may advertise unsupported algorithms; running-state misuse can bypass fail-safe behavior.
- **Study notes:** Map this header to provider entrypoints to see how exported algorithm lists are filtered.

### `sources/security/openssl/providers/common/include/prov/securitycheck.h`
- **Purpose:** Declares centralized security-policy checks for key sizes, curves, digests, and algorithm approval paths.
- **Important symbols/config:** RSA/KDF/MAC size checks; EC/DSA/DH checks behind `OPENSSL_NO_*` guards; digest-to-NID approval helpers; `ossl_digest_rsa_sign_get_md_nid` has FIPS-vs-non-FIPS variant behavior.
- **Dependencies:** `crypto/types.h`, `<openssl/ec.h>`, `fips/fipsindicator.h`, key-type structs (`RSA/DSA/DH/EC_GROUP`), `EVP_MD`, `OSSL_ITEM`.
- **Integration role:** Policy enforcement layer used by provider operations to maintain strength/compliance requirements.
- **Risks:** Divergent implementations between FIPS and non-FIPS paths can create subtle behavioral differences; compile-time feature guards can alter policy coverage.
- **Study notes:** High-value file for compliance audits; trace each check to caller paths in sign/derive/mac/kdf operations.

