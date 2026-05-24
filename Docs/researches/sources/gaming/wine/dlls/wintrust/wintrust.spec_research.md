# Research: sources/gaming/wine/dlls/wintrust/wintrust.spec

Source group: `group-019802-bb1f6d77d476`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wintrust/Makefile.in`
- **Purpose**: Build definition for `wintrust.dll` in Wine.
- **Important config/symbols**:
  - `MODULE = wintrust.dll`, `IMPORTLIB = wintrust`
  - Static imports: `crypt32 user32 advapi32`
  - Delay-load imports: `cryptui imagehlp`
  - `VER_PRODUCTVERSION = 6,1,7601,23769` (Windows compatibility/version metadata)
  - Sources compiled into module: `asn.c`, `crypt.c`, `register.c`, `softpub.c`, `wintrust_main.c`
- **Dependencies/integration role**: Positions this DLL as a trust/signature verification component with heavy dependence on CryptoAPI and PE/image helpers.
- **Risks**: Delay-imported modules (`cryptui`, `imagehlp`) can defer runtime failures to call sites.

## `sources/gaming/wine/dlls/wintrust/asn.c`
- **Purpose**: Implements ASN.1 encode/decode handlers for WinTrust/SPC/CAT structures and registers object-compatible behavior with Windows Crypto APIs.
- **Important symbols/config**:
  - Generic helpers: `CRYPT_EncodeLen`, `CRYPT_GetLen`, sequence helpers (`CRYPT_AsnEncodeSequence`, `CRYPT_AsnDecodeSequence*`)
  - SPC/CAT entry points: `WVTAsn1SpcLink*`, `WVTAsn1SpcPeImageData*`, `WVTAsn1SpcIndirectDataContent*`, `WVTAsn1SpcSpOpusInfo*`, `WVTAsn1CatMemberInfo*`, `WVTAsn1CatNameValue*`, `WVTAsn1SpcFinancialCriteriaInfo*`
  - Defensive wrappers with `__TRY/__EXCEPT_PAGE_FAULT` mapping faults to `STATUS_ACCESS_VIOLATION`
  - Byte-order handling for UTF-16/BMP and integer transforms (`hton16`/`n16toh`)
- **Dependencies/integration role**: Core serialization layer used by `CryptEncodeObject`/`CryptDecodeObject` OID registration (wired in `register.c`), and consumed by catalog/signature flows in `crypt.c`/`softpub.c`.
- **Risks**:
  - Complex manual buffer sizing/pointer math; high regression surface for malformed ASN.1.
  - Some behavior is intentionally permissive/quirky to match native (e.g., bit string unused bits handling), easy to break if “cleaned up.”
  - Indefinite-length encoding explicitly unsupported (`FIXME`) in `CRYPT_GetLen`.
- **Study notes**:
  - Understand the two-pass size-then-encode/decode pattern.
  - Track `hasPointer`/`pointerOffset` in `AsnDecodeSequenceItem`; this is key to contiguous struct + tail allocation layout.

## `sources/gaming/wine/dlls/wintrust/crypt.c`
- **Purpose**: Implements catalog admin APIs, catalog open/enumeration, file hash calculation, and SIP signed-message extraction/insertion.
- **Important symbols/config**:
  - Handle magic guards: `CATADMIN_MAGIC`, `CRYPTCAT_MAGIC`, `CATINFO_MAGIC`
  - Core structures: `catadmin`, `cryptcat`, `catinfo`
  - Hashing paths: `catadmin_calc_hash_from_filehandle`, `pe_image_hash`
  - Catalog operations: `CryptCATAdminAcquireContext2`, `CryptCATAdminEnumCatalogFromHash`, `CryptCATOpen`, `CryptCATEnumerateMember`
  - SIP message APIs: `CryptSIPGetSignedDataMsg`, `CryptSIPPutSignedDataMsg` with PE/CAB/CAT-specific handlers
- **Dependencies/integration role**:
  - Uses `crypt32` message/cert APIs, `imagehlp` cert APIs, `mssip` subject GUID resolution.
  - Bridges raw file formats (PE/CAB/CAT) into CryptoAPI message objects consumed by trust providers (`softpub.c`).
- **Risks**:
  - Many APIs are stubs (`FIXME`/`ERROR_CALL_NOT_IMPLEMENTED`), so behavior is partial.
  - `CryptCATAdminEnumCatalogFromHash` currently enforces `cbHash == 20` (SHA-1), inconsistent with SHA-256-capable context acquisition.
  - Potential resource-leak/error-path complexity in iterative catalog scanning and message decode branches.
- **Study notes**:
  - Compare `pe_image_hash` here with `SOFTPUB_HashPEFile` in `softpub.c`; both implement Authenticode-like hashing with different mechanics.
  - `CryptCATEnumerateMember` is the most complete member parser and a key interoperability surface.

## `sources/gaming/wine/dlls/wintrust/register.c`
- **Purpose**: Registration plumbing for WinTrust providers, OID encode/decode functions, and SIP providers (`DllRegisterServer` path).
- **Important symbols/config**:
  - Registry root: `HKLM\Software\Microsoft\Cryptography\Providers\Trust\...`
  - Provider action registration: `WintrustAddActionID`, `WintrustRemoveActionID`
  - Usage registration: `WintrustAddDefaultForUsage`
  - Function-pointer loading/cache: `WintrustLoadFunctionPointers`, `provider_cache`, `cache_cs`
  - Bulk registration entry points: `DllRegisterServer`, `SoftpubDllRegisterServer`, `mscat32DllRegisterServer`, `mssip32DllRegisterServer`
- **Dependencies/integration role**:
  - Wires OID strings to ASN handlers from `asn.c`.
  - Wires policy/action GUIDs to softpub/driver/https callbacks from `softpub.c`.
  - Registers SIP dispatch function names used by `crypt.c`/`softpub.c`.
- **Risks**:
  - Multiple unregister functions are stubs; registration cleanup parity is incomplete.
  - Dynamic loading from registry (`LoadLibraryW` + `GetProcAddress`) intentionally leaks module handles.
  - Uses fixed `MAX_PATH` buffers for constructed key/value paths.
- **Study notes**:
  - `WINTRUST_REGISTEROID` macro sequence in `DllRegisterServer` is the central map of supported ASN OIDs.
  - Provider cache avoids repeated registry lookups; check thread-safety boundaries around writes/reads.

## `sources/gaming/wine/dlls/wintrust/softpub.c`
- **Purpose**: Implements major trust-provider stages: init, message loading, signature extraction/verification, certificate chain building, final policy checks, cleanup.
- **Important symbols/config**:
  - Stage callbacks: `SoftpubInitialize`, `SoftpubLoadMessage`, `SoftpubLoadSignature`, `WintrustCertificateTrust`, `SoftpubAuthenticode`, `GenericChain*`, `SoftpubCleanup`
  - File/message flow helpers: `SOFTPUB_OpenFile`, `SOFTPUB_GetFileSubject`, `SOFTPUB_GetSIP`, `SOFTPUB_GetMessageFromFile`, `SOFTPUB_DecodeInnerContent`
  - Hash validation: `SOFTPUB_HashPEFile`, `SOFTPUB_VerifyImageHash`
  - Secondary signature support: `load_secondary_signatures`, `pSigState->fSupportMultiSig`
- **Dependencies/integration role**:
  - Consumes SIP functions (`mssip` layer) and message/cert chain APIs.
  - Uses trust provider function table from `register.c` to add stores/signers/certs into provider chains.
  - Executes policy via `CertVerifyCertificateChainPolicy` (Authenticode/base).
- **Risks**:
  - Several policy paths remain stubs (`Driver*`, `HTTPS*`), leaving behavior incomplete for those actions.
  - Counter-signer verification is incomplete (`FIXME`), including timestamp signer signature validation.
  - Some error codes are compatibility-driven and non-obvious; changes can break app expectations.
- **Study notes**:
  - Map function flow by union choice: `WTD_CHOICE_CERT` / `FILE` / `CATALOG`.
  - `padwTrustStepErrors[...]` is the canonical per-stage error propagation channel.

## `sources/gaming/wine/dlls/wintrust/wintrust.spec`
- **Purpose**: Export table for `wintrust.dll` (calling conventions, implemented vs stubbed symbols, private exports).
- **Important symbols/config**:
  - Declares `@ stdcall` exports for implemented APIs and `@ stub` for placeholders.
  - Includes private COM-style registration exports (`DllRegisterServer`, etc.).
  - Exposes ASN entry points (`WVTAsn1*`) and high-level WinTrust functions (`WinVerifyTrust`, provider APIs).
- **Dependencies/integration role**:
  - ABI contract layer tying Wine loader/export resolution to implementations in `asn.c`, `crypt.c`, `register.c`, `softpub.c`, and `wintrust_main.c`.
- **Risks**:
  - Many exported stubs mean API presence without functional parity; callers may get runtime `stub` behavior.
  - Spec/implementation drift is a compatibility risk if signatures change in C code but spec isn’t updated.
- **Study notes**:
  - Use this file as a quick completeness map before deep-diving code paths.
  - Cross-check each non-stub export against implementation and tests when assessing coverage.

