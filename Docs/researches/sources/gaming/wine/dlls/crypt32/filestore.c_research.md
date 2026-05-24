# Research: sources/gaming/wine/dlls/crypt32/filestore.c

Source group: `group-018567-02658d6ef4cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/crypt32/encode.c`

- **Purpose**: Core ASN.1 DER encoder implementation for `crypt32`, covering X.509, PKCS#7/CMS, CTL/CRL, OCSP, key blobs, and public key import/export glue.
- **Important symbols/configuration**:
  - Buffer/length core: `CRYPT_EncodeEnsureSpace`, `CRYPT_FreeSpace`, `CRYPT_EncodeLen`.
  - Composition helpers: `CRYPT_AsnEncodeSequence`, `CRYPT_AsnEncodeConstructed`, `CRYPT_AsnEncodeSwapTag`, DER set sort (`CRYPT_DEREncodeSet`, `CRYPT_DEREncodeItemsAsSet`).
  - Type encoders: OID, integer/bit/octet/time/name/alt-name/policy/extensions, PKCS attributes/content/signer, CMS signer/signed/enveloped, OCSP request.
  - Dispatch: `CRYPT_GetBuiltinEncoder` maps numeric struct IDs and OID strings to encoder functions.
  - Public APIs: `CryptEncodeObject`, `CryptEncodeObjectEx`, `CryptExportPublicKeyInfo(Ex)`, `CryptImportPublicKeyInfo(Ex/Ex2)`.
- **Dependencies**:
  - Win32 crypto and store APIs (`CryptGetOIDFunctionAddress`, `CryptEncodeObject`, `CryptDecodeObject`, `CryptExportKey`, `CryptImportKey`, provider/key APIs).
  - Internal helpers from `crypt32_private.h` and Wine SEH wrappers (`__TRY`/`__EXCEPT_PAGE_FAULT`).
  - CAPI+CNG boundary (`BLOBHEADER`/`RSAPUBKEY` and `BCRYPT_RSAKEY_BLOB`).
- **Integration role**: This is the primary encode backend for higher-level cert/message/store flows; many other `crypt32` paths depend on these serializers being DER-correct and Windows-compatible.
- **Risks**:
  - Very large compatibility surface with many `FIXME`/unsupported branches (e.g., some alt-name/OCSP extension cases).
  - Several routines sort input blobs in-place for DER SET ordering (`qsort` on caller-provided arrays), which may mutate caller-visible order.
  - Mixed alloc/free domains (`LocalAlloc/LocalFree` vs `CryptMemAlloc/CryptMemFree`) increase ownership complexity.
  - Error channel overload via `*pcbEncoded` (size vs failing index) is subtle and easy to mishandle.
  - Suspicious OID mapping: `szOID_RSA_SMIMECapabilities` routes to `CRYPT_AsnEncodeUtcTime`, likely unintended.
- **Study notes**:
  - Trace `CRYPT_GetBuiltinEncoder` and compare with decode mappings for symmetry.
  - Focus regression tests on DER SET sorting, tag-swapped context-specific fields, and key import/export round trips across CAPI/CNG.

## FILE: `sources/gaming/wine/dlls/crypt32/filestore.c`

- **Purpose**: File-backed certificate store provider implementation that wraps an in-memory store and persists it to disk on commit/close.
- **Important symbols/configuration**:
  - State struct: `WINE_FILESTOREINFO` (`dwOpenFlags`, `memStore`, `file`, `type`, `dirty`).
  - Provider callbacks: close/write/delete for cert/CRL/CTL, and control op handler (`CRYPT_FileControl`).
  - Open paths: `CRYPT_FileOpenStore` (handle-based), `CRYPT_FileNameOpenStoreW/A` (path-based).
  - Save type handling: `CERT_STORE_SAVE_AS_STORE` vs `CERT_STORE_SAVE_AS_PKCS7`.
- **Dependencies**:
  - Cert store APIs (`CertOpenStore`, `CertSaveStore`, `I_CertUpdateStore`).
  - File and handle APIs (`CreateFileW`, `DuplicateHandle`, `ReadFile`, `GetFileSize`).
  - Content probing via `CryptQueryObject`.
- **Integration role**: Supplies persistent store behavior behind `CertOpenStore` file-style providers while delegating actual object storage to the memory store provider.
- **Risks**:
  - Dirty flag is coarse; callback writes/deletes only mark dirty, relying on memStore updates elsewhere.
  - Close-time save path ignores save failure handling beyond return from `CertSaveStore`.
  - Handle reopen during type detection introduces race window on external file changes.
  - Large file size handling uses `GetFileSize` (32-bit size semantics).
- **Study notes**:
  - Verify commit/resync behavior against Windows for read-only and commit-enabled flag combinations.
  - Check where memStore mutation is actually performed to ensure dirty flag semantics are correct.

## FILE: `sources/gaming/wine/dlls/crypt32/main.c`

- **Purpose**: `crypt32` module bootstrap and shared runtime utilities (default provider, memory/TLS wrappers, internal compatibility exports).
- **Important symbols/configuration**:
  - Lifecycle: `DllMain` initializes OID/store/sip/Unix call integration and cleanup.
  - Default provider: `CRYPT_GetDefaultProvider`, `I_CryptGetDefaultCryptProv`.
  - Thread safety: `prov_param_cs` protects provider algorithm enumeration.
  - Utility exports: `CryptMemAlloc/Realloc/Free`, `I_Crypt*Tls` helpers, policy registry reader.
  - Multiple undocumented/internal exports are stubbed (`I_CryptCreateLruCache`, ASN.1 module install/get, etc.).
- **Dependencies**:
  - Provider enumeration/acquisition APIs (`CryptAcquireContextW`, `CryptEnumProvidersW`, `CryptGetProvParam`).
  - Registry APIs and Win32 TLS APIs.
  - Internal crypt32 subsystems (`crypt_oid_init/free`, chain engine teardown, SIP teardown).
- **Integration role**: Central process-level glue; other files rely on allocator/TLS/provider helpers and on initialization side effects.
- **Risks**:
  - Security-significant stubs: `CryptProtectMemory`/`CryptUnprotectMemory` currently no-op and return success.
  - Several internal APIs are placeholder stubs returning fake success/failure; compatibility may be shallow for callers expecting native behavior.
  - Provider selection fallback can be expensive due full provider enumeration for specific ALG_ID requests.
- **Study notes**:
  - Prioritize auditing callers that assume real memory protection semantics.
  - Validate concurrency assumptions around default provider and provider parameter enumeration.

## FILE: `sources/gaming/wine/dlls/crypt32/message.c`

- **Purpose**: High-level convenience wrappers for PKCS#7/CMSG signing, verification, hashing, and encryption/decryption-adjacent message parsing tasks.
- **Important symbols/configuration**:
  - Cert/signer helpers: `CryptGetMessageCertificates`, `CryptGetMessageSignerCount`, `CRYPT_GetSignerCertInfoFromMsg`, signer cert callback path.
  - Verification APIs: `CryptVerifyMessageSignature`, `CryptVerifyDetachedMessageSignature`, hash verification variants.
  - Creation APIs: `CryptHashMessage`, `CryptSignMessage`, `CryptEncryptMessage`.
  - Strong validation of `cbSize` and `PKCS_7_ASN_ENCODING` in most entry points.
- **Dependencies**:
  - CMSG APIs (`CryptMsgOpenToEncode/Decode`, `CryptMsgUpdate`, `CryptMsgGetParam`, `CryptMsgControl`).
  - Cert store/message store APIs and certificate private-key acquisition.
  - `CryptMemAlloc/Free` for temporary blob arrays.
- **Integration role**: Presents one-call “message operation” APIs built on lower-level message handles; used by applications that avoid manual CMSG state machines.
- **Risks**:
  - Some behavior is permissive/surprising (e.g., `CryptSignMessage` returns success if no signing cert).
  - Feature gaps only `FIXME`-logged (`dwFlags`, `dwInnerContentType`, optional OCSP signature info).
  - Error reporting consistency differs by function; some outputs are zeroed on failure, others not uniformly.
- **Study notes**:
  - Add targeted tests for detached flows, empty content inputs, and signer-certificate selection callback overrides.
  - Check parity with native for edge-case return codes and output-buffer semantics.

