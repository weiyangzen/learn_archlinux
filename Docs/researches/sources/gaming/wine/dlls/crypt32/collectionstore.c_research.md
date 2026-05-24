# Research: sources/gaming/wine/dlls/crypt32/collectionstore.c

Source group: `group-018564-25b01baec790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/crypt32/chain.c`

- **Purpose:** Core certificate chain engine and policy verification implementation for Wine `crypt32` (`CertGetCertificateChain`, `CertVerifyCertificateChainPolicy`, chain engine lifecycle, alternate chain building, revocation/usage checks).
- **Important symbols/configuration:**  
  `CertificateChainEngine`, `CertificateChain`; `CRYPT_CreateChainEngine`; `get_chain_engine` with default CU/LM engines; `DEFAULT_CYCLE_MODULUS`; chain quality flags (`CHAIN_QUALITY_*`); policy handlers (`verify_base_policy`, `verify_ssl_policy`, `verify_authenticode_policy`, `verify_ms_root_policy`).
- **Validation logic highlights:**  
  Self-signed detection (`CRYPT_IsCertificateSelfSigned`), CA/basic constraints/path length, key usage, critical extension support, name constraints, cert policies, revocation (`CERT_CHAIN_REVOCATION_*` flags), EKU usage matching, SSL hostname matching (SAN then DN/CN with wildcard handling), alternate issuer discovery (store + AIA URL retrieval).
- **Dependencies:** Heavy Wincrypt API surface (`CertFind*`, `CryptDecodeObjectEx`, `CryptVerifyCertificateSignatureEx`, `CertVerifyRevocation`, `CryptRetrieveObjectByUrlW`), WinInet URL retrieval path, Wine debug channels, internal allocators.
- **Integration role:** Central decision engine used by apps calling chain/policy APIs; relies on store layer (`collectionstore`) and context lifetime rules (`context.c`).
- **Risks/limitations:**  
  Multiple `FIXME`s and partial feature support (exclusive flags, policy constraints/mappings, limited alternate issuer behavior, unsupported critical extensions). Potentially suspicious code path in `CRYPT_GetPolicies` (looks up `szOID_KEY_USAGE` before decoding `X509_CERT_POLICIES`). Large, stateful, pointer-heavy logic increases regression risk in trust/error mapping.
- **Study notes:** Start from exported entrypoints (`CertGetCertificateChain`, `CertVerifyCertificateChainPolicy`), then follow helper phases: build simple chain -> validate chain -> generate alternates -> choose quality -> apply revocation/usage/policy mapping.

---

## `sources/gaming/wine/dlls/crypt32/collectionstore.c`

- **Purpose:** Implements collection certificate store type that aggregates multiple child stores with priority and update flags.
- **Important symbols/configuration:**  
  `WINE_COLLECTIONSTORE`, `WINE_STORE_LIST_ENTRY`; `CollectionStoreVtbl`; `CertAddStoreToCollection`, `CertRemoveStoreFromCollection`; `CERT_PHYSICAL_STORE_ADD_ENABLE_FLAG` gating add target.
- **Behavior:**  
  Enumerates cert/CRL/CTL contexts across child stores in order, wraps child contexts into collection-linked contexts (`CRYPT_CollectionCreateContextFromChild`), forwards control ops to children, and routes add/delete to appropriate underlying store.
- **Dependencies:** Internal store virtual table (`store_vtbl_t`/`CONTEXT_FUNCS` from `crypt32_private.h`), Wine list API, critical sections, context cloning/release.
- **Integration role:** Used by chain engine world-store assembly (`chain.c` combines Root/CA/My/Trust/additional stores via collection store).
- **Risks/limitations:**  
  Complex refcount/link semantics during enumeration (“ref-counting funny business” comment) are fragile; add target depends on first writable child by flags; subtle ordering effects from priority insertion.
- **Study notes:** Trace one cert enumeration call end-to-end: `Collection_enumCert` -> `CRYPT_CollectionAdvanceEnum` -> child `enumContext` -> link clone and release behavior.

---

## `sources/gaming/wine/dlls/crypt32/context.c`

- **Purpose:** Shared context lifecycle primitives for cert/CRL/CTL objects (allocation, link contexts, property ownership, refcount release path).
- **Important symbols/configuration:**  
  `Context_CreateDataContext`, `Context_CreateLinkContext`, `Context_AddRef`, `Context_Release`, `Context_Free`, `Context_CopyProperties`.
- **Behavior:**  
  Distinguishes owning contexts vs link contexts (`linked` pointer); ties context lifetime to store refs; `releaseContext` callback lets store decide when to free.
- **Dependencies:** `CONTEXT_PROPERTY_LIST`, store vtable callbacks, interlocked ops/assert/debug.
- **Integration role:** Foundation for `crl.c`, cert/ctl modules, and collection-store linked wrapper contexts.
- **Risks/limitations:**  
  Refcount protocol is strict; negative ref detection logs error but doesn’t recover. Misuse of linked/non-linked ownership can leak or double-release.
- **Study notes:** Understand invariant: context ref reaching zero calls store `releaseContext` then store `release`; actual memory free may be delayed by store semantics.

---

## `sources/gaming/wine/dlls/crypt32/crl.c`

- **Purpose:** CRL context creation/cloning, store add/find/enumeration, property handling, validity and revocation helpers.
- **Important symbols/configuration:**  
  `CertCreateCRLContext`, `CertAddEncodedCRLToStore`, `CertFindCRLInStore`, `CertGetCRLFromStore`, `CertIsValidCRLForCertificate`, `CertFindCertificateInCRL`, `CertVerifyCRLRevocation`, `CertVerifyCRLTimeValidity`.
- **Behavior:**  
  Decodes ASN.1 CRL (`X509_CERT_CRL_TO_BE_SIGNED`), deep-clones `CRL_INFO` (`clone_crl_info`), supports find modes (`CRL_FIND_*`), checks issuer/signature/AKI and issuing distribution point matching.
- **Dependencies:** Context framework (`context.c`), property-list APIs, Wincrypt decode/compare/signature APIs.
- **Integration role:** Supplies CRL operations used by broader trust/revocation workflows; complements chain revocation checks in `chain.c`.
- **Risks/limitations:**  
  Several unimplemented branches (`FIXME` for unsupported AKI/name types/dist-point types/props). Property setting supports selected IDs only. Matching semantics depend on extension parsing quality.
- **Study notes:** Focus on compare functions (`compare_crl_issued_by`, `compare_dist_point_name`) to understand practical CRL selection behavior.

---

## `sources/gaming/wine/dlls/crypt32/crypt32.rc`

- **Purpose:** Resource string table for certificate UI/text formatting (extension names, usage labels, localized store names, alt-name labels, reason strings).
- **Important symbols/configuration:** `IDS_*` string mappings used by formatting/UI paths (including contextual strings via `#msgctxt#` markers).
- **Dependencies:** ID constants from `cryptres.h`.
- **Integration role:** Human-readable output layer for crypt objects and certificate display/formatting APIs.
- **Risks/limitations:** Localization currently only English block in this file; incorrect/changed IDs would break lookup consistency.
- **Study notes:** Keep `cryptres.h` IDs synchronized with these string entries.

---

## `sources/gaming/wine/dlls/crypt32/crypt32.spec`

- **Purpose:** Export specification for `crypt32.dll` in Wine (stdcall exports, forwards, stubs).
- **Important symbols/configuration:** Large export surface including cert store/context APIs, chain APIs, OID APIs, message APIs, PFX APIs; several `@ stub` entries indicate not-yet-implemented functions.
- **Dependencies:** Links exported names to implementation files and, for some functions, forwards to other DLLs (`kernel32`, `advapi32`).
- **Integration role:** ABI contract layer; determines which Windows APIs are exposed and their calling conventions.
- **Risks/limitations:** Stubbed exports can cause runtime feature gaps; signature mismatches here are high-impact compatibility issues.
- **Study notes:** When adding/changing APIs, update `.spec` and implementation together; stubs are quick indicators of missing compatibility.

---

## `sources/gaming/wine/dlls/crypt32/crypt32_private.h`

- **Purpose:** Internal shared header defining crypt32 private types, vtables, helpers, constants, and internal function contracts.
- **Important symbols/configuration:**  
  ASN tag macros; `context_t` and `context_vtbl_t`; store polymorphism (`WINECRYPT_CERTSTORE`, `store_vtbl_t`, `CONTEXT_FUNCS`); interfaces for cert/CRL/CTL abstraction; chain helper declarations (`CRYPT_IsCertificateSelfSigned`, `CRYPT_CreateChainEngine`); Unix bridge structs and `CRYPT32_CALL`.
- **Dependencies:** Wine list/unixlib, Wincrypt types, cross-module declarations.
- **Integration role:** Architectural backbone connecting store modules, context modules, chain logic, serialization, and unix-side PFX/root operations.
- **Risks/limitations:** Central contract file; small ABI/field-layout changes can cascade widely. Mixed ownership/refcount rules are subtle and must stay consistent with implementations (`context.c`, `collectionstore.c`).
- **Study notes:** Read this first to map object model (context/store polymorphism), then inspect per-module implementations.

