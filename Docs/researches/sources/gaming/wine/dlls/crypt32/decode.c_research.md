# Research: sources/gaming/wine/dlls/crypt32/decode.c

Source group: `group-018566-ad855de41eba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/crypt32/decode.c`

### Purpose
Core Wine `crypt32` ASN.1/DER (plus some BER-indefinite-length handling) decode engine for `CryptDecodeObject[Ex]`.  
It implements many Windows crypto object decoders (X.509 cert/CRL/extensions, PKCS#7/CMS structures, RSA/ECC key blobs, OCSP, etc.) and OID-to-decoder dispatch.

### Important symbols and configuration
- `MAX_ENCODED_LEN` hard-limit guard in `CryptDecodeObjectEx` (`CRYPT_E_ASN1_LARGE`).
- Length parsing:
  - `CRYPT_GetLengthIndefinite()` (supports indefinite length)
  - `CRYPT_GetLen()` (rejects indefinite)
  - `GET_LEN_BYTES()`
- Generic decode framework:
  - `struct AsnDecodeSequenceItem`
  - `struct AsnArrayDescriptor`
  - `CRYPT_AsnDecodeSequenceItems()`
  - `CRYPT_AsnDecodeSequence()`
  - `CRYPT_AsnDecodeArray()`
- Memory/size helpers:
  - `CRYPT_DecodeEnsureSpace()`, `CRYPT_DecodeCheckSpace()`, `CRYPT_FreeSpace()`
  - pervasive two-pass pattern: size pass (`pvStructInfo == NULL`) then decode pass.
- Dispatch layer:
  - `CRYPT_GetBuiltinDecoder()` maps OIDs / integer IDs to built-ins.
  - `CRYPT_LoadDecoderExFunc()` / `CRYPT_LoadDecoderFunc()` fallback to registered OID DLL funcs.
  - Public API entry: `CryptDecodeObject()`, `CryptDecodeObjectEx()`.
- Validation helper:
  - `PFXIsPFXBlob()` quick ASN.1 shape/version check for PFX.

### Dependencies
- Windows crypto API types/constants (`wincrypt.h`, etc.), Wine internals (`crypt32_private.h`, debug channels).
- OID function registration APIs (`CryptInitOIDFunctionSet`, `CryptGetOIDFunctionAddress`).
- Cert validation helper path uses `CertCreateCertificateContext()` in `verify_and_copy_certificate`.
- Allocation via `LocalAlloc/LocalFree` or caller-provided `CRYPT_DECODE_PARA` alloc/free callbacks.

### Integration role
- This file is effectively the decode backbone for Wine’s CryptoAPI compatibility.
- Higher-level certificate/message parsing routes through `CryptDecodeObjectEx`, which first tries built-ins here, then external OID-registered decoders.
- Structure-specific decoders are composed from the generic sequence/array engine, giving consistent size/allocation/error semantics across object types.

### Risks / sharp edges
- Very pointer-arithmetic heavy; correctness depends on exact offsets, `hasPointer`, and `startingPointer` layout assumptions.
- Many dynamic-size accumulations (`bytesNeeded`, array growth) can be fragile; large/hostile inputs are partially bounded but still complex.
- Mixed DER/BER behavior (indefinite-length accepted in some paths) may differ from strict DER expectations.
- Several explicit `FIXME`/unimplemented branches (e.g., some alt-name forms, some OID handlers).
- Some “best-effort” behavior intentionally ignores bad sub-items (e.g., cert array filtering in CMS path) which can surprise callers.
- Repeated `__TRY/__EXCEPT_PAGE_FAULT` wrappers indicate defensive handling against invalid pointers, but also hide fault origins during debugging.

### Study notes
- Start by understanding the reusable engines (`Sequence`/`Array`) before object-specific decoders.
- Track flag behavior carefully: `CRYPT_DECODE_ALLOC_FLAG`, `CRYPT_DECODE_NOCOPY_FLAG`, signature byte reversal flags, etc.
- For any target object, read:
  1. its `AsnDecodeSequenceItem[]` / `AsnArrayDescriptor`,
  2. internal decoder,
  3. public wrapper with allocation/error handling.
- Use `CRYPT_GetBuiltinDecoder()` as the index to all supported decode types and OID string aliases.

