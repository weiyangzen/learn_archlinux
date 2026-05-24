# Research: sources/gaming/wine/dlls/crypt32/ctl.c

Source group: `group-018565-561d53567e07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/crypt32/ctl.c`

### Purpose
Implements Wine `crypt32` Certificate Trust List (CTL) context lifecycle and store operations: create/decode, add/find/enumerate/delete in stores, duplicate/free, and CTL property get/set.

### Important symbols and configuration
- `CTL_free`, `CTL_clone`, `ctl_vtbl`
  - Context vtable for CTL objects (`context_t`-based refcounted objects).
  - `CTL_clone` currently supports only link contexts (`use_link`), not deep clone (`FIXME`).
- Store APIs:
  - `CertAddCTLContextToStore`, `CertAddEncodedCTLToStore`
  - `CertEnumCTLsInStore`, `CertFindCTLInStore`
  - `CertDeleteCTLFromStore`
- Context APIs:
  - `CertCreateCTLContext` decodes PKCS#7, validates inner OID is `szOID_CTL`, decodes `PKCS_CTL`, allocates `CTL_CONTEXT`.
  - `CertDuplicateCTLContext`, `CertFreeCTLContext`
- Property APIs:
  - `CertGetCTLContextProperty`, `CertSetCTLContextProperty`, `CertEnumCTLContextProperties`
  - Implicit hash properties computed on demand: `CERT_SHA1_HASH_PROP_ID`, `CERT_MD5_HASH_PROP_ID`.
- Add dispositions handled: `CERT_STORE_ADD_ALWAYS/NEW/NEWER/NEWER_INHERIT_PROPERTIES/REPLACE_*/USE_EXISTING`.
- Commits store changes via `CertControlStore(...CERT_STORE_CTRL_COMMIT...)` after add/delete success.

### Dependencies
- Windows crypto/message APIs: `CryptMsgOpenToDecode`, `CryptMsgUpdate`, `CryptMsgGetParam`, `CryptDecodeObjectEx`, `CryptHashCertificate`.
- Memory APIs: `CryptMemAlloc/Free`, `LocalFree`.
- Wine private store/context infra from `crypt32_private.h`:
  - `WINECRYPT_CERTSTORE`, `Context_CreateDataContext`, `Context_CreateLinkContext`, `Context_AddRef/Release`,
  - property list helpers and store vtable ops (`ctls.addContext/enumContext/delete`).
- Uses `CompareFileTime`, `SetLastError`, Wincrypt constants/types.

### Integration role
This file is the CTL-specific adapter between generic Wine cert-store infrastructure and Win32-style CTL APIs. It ensures CTL objects can be persisted/enumerated/searched uniformly with certs/CRLs through store vtables and common context/property mechanisms.

### Risks and edge cases
- `CERT_STORE_ADD_NEWER_INHERIT_PROPERTIES` path appears suspicious:
  - Calls `Context_CopyProperties(existing, pCtlContext)` after creating `toAdd`; likely intended direction may be `toAdd <- existing`.
- `dwFindFlags`/`dwCertEncodingType` are mostly ignored in find comparators.
- `CertSetCTLContextProperty` ignores `dwFlags`.
- `CTL_clone` non-link clone unsupported (`FIXME`), which may diverge from Windows behavior in some flows.
- Hash properties are computed lazily and cached by writing back property data; behavior depends on property-list availability.

### Study notes
- Good reference for Wine’s `context_t` ownership model: add/duplicate/free paths are consistent and refcount-based.
- Add-disposition behavior is the main semantic surface; compare with cert/crl implementations for consistency.
- Creation path is strict: rejects non-X509 encoding and non-CTL PKCS#7 inner content early with explicit `LastError` mapping.

