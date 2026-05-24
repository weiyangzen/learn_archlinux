# Research: sources/gaming/wine/dlls/crypt32/Makefile.in

Source group: `group-018563-51d288299ed1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/crypt32/Makefile.in`

- **Purpose**: Build definition for Wine’s `crypt32` module (`crypt32.dll` + Unix sidecar `crypt32.so`), including source list and linkage metadata.
- **Important symbols/config**:
  - `MODULE = crypt32.dll`, `UNIXLIB = crypt32.so`, `IMPORTLIB = crypt32`.
  - `EXTRADEFS = -D_CRYPT32_` gates internal compile paths.
  - `IMPORTS = user32 advapi32 bcrypt ncrypt`; `DELAYIMPORTS = cryptnet`.
  - `UNIX_LIBS = $(SECURITY_LIBS)`, `UNIX_CFLAGS = $(GNUTLS_CFLAGS)` ties Unix build to security/TLS stack.
  - `SOURCES` includes certificate, chain, store, message, OID, PFX, and `base64.c` conversion logic.
- **Dependencies/integration role**:
  - Sits at the module boundary between Win32 CryptoAPI surface and Wine Unix crypto backend.
  - Delay-load of `cryptnet` suggests optional/late network-related crypto features.
- **Risks**:
  - Build/runtime behavior depends on external security libs and GNUTLS flags consistency.
  - Import list changes can break ABI expectations across Wine DLLs.
- **Study notes**:
  - Start here to map feature ownership by source filename before deep-diving behavior.
  - Track which APIs are backed by legacy CryptoAPI vs CNG (`bcrypt`/`ncrypt`) from imports and source internals.

## FILE: `sources/gaming/wine/dlls/crypt32/base64.c`

- **Purpose**: Implements `CryptBinaryToString[A/W]` and `CryptStringToBinary[A/W]` conversions for binary/base64/hex formats, including PEM-style header/trailer variants.
- **Important symbols/config**:
  - PEM markers: `CERT_HEADER*`, `CERT_TRAILER*`, request and X509 CRL variants (A/W forms).
  - Core enc/dec paths: `encodeBase64A/W`, `Base64ToBinary`, `string_to_hex`, plus dispatchers via `dwFlags`.
  - Supported flags include base64 variants, `CRYPT_STRING_BINARY`, `CRYPT_STRING_HEXRAW`, and `CRYPT_STRING_HEX` (W encode + A/W decode paths differ).
  - Numerous `FIXME` paths for unimplemented types (`HEXASCII`, `HEXADDR`, `HEXASCIIADDR`).
- **Dependencies/integration role**:
  - Depends on Win32 crypto/error APIs (`wincrypt.h`, `SetLastError` contract) and is a utility layer used by higher-level certificate import/export workflows.
  - Handles size-probe conventions (`pszString == NULL` / `pbBinary == NULL`) expected by Windows callers.
- **Risks**:
  - A/W behavior is not fully symmetric (e.g., `CryptBinaryToStringA` lacks `CRYPT_STRING_HEX` support while W has `binary_to_hexW`).
  - Header parsing is permissive/simple (`strstr`/`wcsstr` on `"-----BEGIN "` / `"-----END "`), which may accept odd embeddings.
  - Buffer semantics are subtle (`ERROR_MORE_DATA` vs `ERROR_INSUFFICIENT_BUFFER`, returned character counts excluding NUL).
- **Study notes**:
  - Validate compatibility on edge inputs: whitespace-heavy base64, odd-length hex, mixed separators (`-`, `,`, spaces, CR/LF/TAB).
  - Compare against Windows for flag-specific output formatting (line wrapping at 64 chars, newline behavior with `NOCR`/`NOCRLF`).

## FILE: `sources/gaming/wine/dlls/crypt32/cert.c`

- **Purpose**: Major certificate-context implementation for Wine `crypt32`: context lifecycle, store insertion/find, property get/set, key-provider binding, signing/verification, key usage, and self-signed cert creation.
- **Important symbols/config**:
  - Context internals: `cert_t`, `context_vtbl_t cert_vtbl`, `Cert_clone`, `Cert_free`.
  - Store insertion policy: `add_cert_to_store()` handles `CERT_STORE_ADD_*` dispositions, hash-based dedup, optional property inheritance.
  - Property engine: `CertContext_GetProperty` / `CertContext_SetProperty` with implicit computed props (SHA1/MD5/signature hash, key identifier) and special handling for `CERT_KEY_CONTEXT_PROP_ID`, `CERT_KEY_PROV_INFO_PROP_ID`.
  - Find/compare matrix: `CertFindCertificateInStore` dispatches to compare/find helpers (`MD5`, `SHA1`, name, public key, issuer-of, cert-id, signature-hash, existing).
  - Key acquisition: `CryptAcquireCertificatePrivateKey`, `CRYPT_AcquirePrivateKeyFromProvInfo`, provider search via `CryptFindCertificateKeyProvInfo`.
  - Signature stack:
    - Legacy CSP path: `CRYPT_VerifySignature`.
    - CNG path: ECC/RSA import and verify (`CNG_Import*`, `CNG_VerifySignature`), selected by OID metadata.
  - Cert creation: `CertCreateSelfSignCertificate`, helper flows `CRYPT_MakeCertInfo`, `CRYPT_CreateSignedCert`, optional provider-info attachment.
  - Several explicit stubs: e.g., `CertVerifyCTLUsage`, `CryptSetKeyIdentifierProperty`, issuer-chain verify mode in `CryptVerifyCertificateSignatureEx`.
- **Dependencies/integration role**:
  - Heavy integration with CryptoAPI (`advapi32`-style CSP), CNG (`bcrypt`), ASN.1 encode/decode, store/property abstractions from `crypt32_private.h`.
  - Central coordinator between raw cert bytes, decoded `CERT_INFO`, key containers/providers, and store semantics.
- **Risks**:
  - Behavioral divergence risk due to many `FIXME`/semi-stub paths and selective flag handling.
  - Memory/layout-sensitive code for `CRYPT_KEY_PROV_INFO` packing/unpacking (`copy_`/`fix_` helpers); fragile if structure assumptions drift.
  - Mixed legacy+CNG verification paths increase algorithm/OID edge-case surface (unsupported curves/algorithms, endianness conversions).
  - Subtle semantics around cached key handles and release ownership (`pfCallerFreeProv`, `CERT_STORE_NO_CRYPT_RELEASE_FLAG`).
- **Study notes**:
  - Good anchor points for debugging: `CertSet/GetCertificateContextProperty`, `CertFindCertificateInStore`, `CryptVerifyCertificateSignatureEx`, `CertCreateSelfSignCertificate`.
  - For compatibility research, prioritize tests around add-disposition behavior, implicit property caching, and CNG-vs-CSP signature verification outcomes.

