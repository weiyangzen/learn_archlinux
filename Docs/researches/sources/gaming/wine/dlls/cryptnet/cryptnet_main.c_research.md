# Research: sources/gaming/wine/dlls/cryptnet/cryptnet_main.c

Source group: `group-018581-ae661920c13a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cryptnet/Makefile.in`

- **Purpose**: Build definition for Wine’s `cryptnet.dll` module.
- **Important configuration**:
  - `MODULE = cryptnet.dll`
  - `IMPORTLIB = cryptnet`
  - `IMPORTS = crypt32 shell32 ole32 advapi32`
  - `DELAYIMPORTS = wininet` (network stack loaded on demand)
  - `SOURCES = cryptnet_main.c`
- **Dependencies**:
  - Core crypto and certificate APIs from `crypt32`.
  - Shell/COM pieces (`shell32`, `ole32`) for folder resolution and COM memory semantics.
  - `wininet` only when URL/network retrieval paths are used.
- **Integration role**: Defines this DLL as a thin but central CryptoAPI networking/revocation provider in Wine.
- **Risks**:
  - Delay-loaded `wininet` means runtime failures can surface late if network functions are unavailable.
  - Single-source build file implies most behavior concentration/risk in one C unit.
- **Study notes**:
  - Cross-check import list against actual callsites in `cryptnet_main.c` to detect implicit/accidental dependencies.

## `sources/gaming/wine/dlls/cryptnet/cryptnet.spec`

- **Purpose**: Export table contract for `cryptnet.dll` (what Windows APIs this DLL exposes in Wine).
- **Important symbols**:
  - Implemented exports: `CertDllVerifyRevocation`, `CryptGetObjectUrl`, `CryptRetrieveObjectByUrlA/W`, `DllRegisterServer`, `DllUnregisterServer`.
  - Stubbed exports: `CertDllVerifyCTLUsage`, `LdapProvOpenStore`, cache/async helpers (`CryptCancelAsyncRetrieval`, `CryptFlushTimeValidObject`, etc.), `I_CryptNet*` internal helpers.
- **Dependencies/integration**:
  - OID/function registration via `DllRegisterServer` ties this DLL into CryptoAPI dispatch.
  - Mixed implemented+stubbed surface indicates partial Windows compatibility focused on common retrieval/revocation flows.
- **Risks**:
  - Callers hitting stubbed entries will get incomplete behavior; compatibility gaps likely for enterprise LDAP/store and async-retrieval paths.
  - Internal `I_CryptNet*` stubs may affect software relying on undocumented behavior.
- **Study notes**:
  - Map each stub to app/test failures to prioritize implementation work.
  - Validate calling conventions and signatures against native behavior for ABI safety.

## `sources/gaming/wine/dlls/cryptnet/cryptnet_main.c`

- **Purpose**: Main implementation of CryptoAPI network object retrieval and certificate revocation verification for Wine.
- **Core functional areas**:
  - OID registration/unregistration: `DllRegisterServer`, `DllUnregisterServer`.
  - URL extraction from cert extensions: `CryptGetObjectUrl`, `CRYPT_GetUrlFromCertificateIssuer`, `CRYPT_GetUrlFromCertificateCRLDistPoint`.
  - Object retrieval pipeline: `CryptRetrieveObjectByUrlA/W` with scheme dispatch (`HTTP`, `FTP` stub, `file`, extensible OID-based scheme handlers).
  - Caching:
    - WinINet URL cache for fetched blobs (`CRYPT_GetObjectFromCache`, `CRYPT_CacheURL`).
    - Separate on-disk revocation-result cache keyed by SHA-1(cert + issuer context).
  - Context materialization from blobs: cert/CRL/CTL/PKCS7/ANY creators (`CRYPT_Create*`).
  - Revocation verification:
    - OCSP path via AIA (`verify_cert_revocation_with_ocsp` and response parsing/signature checks).
    - CRL path via distribution points and optional offline CRL store fallback.
    - Entry point: `CertDllVerifyRevocation`.
- **Important symbols/configuration**:
  - `IS_INTOID` macro and LOWORD dispatch for integer OIDs.
  - OID function sets: `URL_OID_GET_OBJECT_URL_FUNC`, `SCHEME_OID_RETRIEVE_ENCODED_OBJECTW_FUNC`, `CONTEXT_OID_CREATE_OBJECT_CONTEXT_FUNC`.
  - Retrieval flags influence behavior heavily (`CRYPT_CACHE_ONLY_RETRIEVAL`, `CRYPT_WIRE_ONLY_RETRIEVAL`, `CRYPT_DONT_CACHE_RESULT`, sticky cache).
  - Revocation flags include timeout accumulation and cache-only semantics.
- **Dependencies**:
  - Crypto APIs: decoding, object query, cert/CRL/CTL store ops, hashing/signature verify.
  - WinINet for HTTP/file URL handling and cache integration.
  - Shell known-folder APIs for revocation cache location.
  - OID function registry for extensibility and provider dispatch.
- **Integration role**:
  - Acts as the bridge between certificate processing (`crypt32`) and network/cached retrieval for chain/revocation workflows.
  - Provides behavior expected by callers of `CryptRetrieveObjectByUrl*` and `CertDllVerifyRevocation`.
- **Key risks/limitations**:
  - Multiple explicit `FIXME` paths: FTP retrieval unimplemented, partial `CRYPT_URL_INFO`, incomplete OCSP responder-id/signature-chain validation scope.
  - OCSP implementation is pragmatic but limited; trust/signer validation depth may differ from Windows.
  - Uses SHA-1 for cache keying and OCSP CertID hashing (spec-aligned for CertID, but still noteworthy).
  - Potential compatibility differences in timeout/caching heuristics despite comments emulating Windows behavior.
  - Some parameter paths are ignored or minimally used (`pCredentials`, async handles in several flows).
- **Study notes**:
  - Prioritize testing around OCSP/CRL edge cases, timeout behavior, and cache invalidation (`nextUpdate` handling).
  - Compare stubbed/`FIXME` branches with Wine test coverage to identify highest-impact gaps.
  - Trace integer-OID vs string-OID paths separately; behavior differs via builtin switch vs dynamic OID lookup.

