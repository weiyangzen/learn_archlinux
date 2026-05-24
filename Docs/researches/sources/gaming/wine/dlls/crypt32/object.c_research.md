# Research: sources/gaming/wine/dlls/crypt32/object.c

Source group: `group-018568-b857c2faaad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/crypt32/msg.c`

- **Purpose:** Core implementation of `CryptMsg*` message handling in Wine `crypt32`: open/update/get-param/control/close for PKCS#7 message types (`DATA`, `HASHED`, `SIGNED`, `ENVELOPED`) in both encode and decode paths.
- **Important symbols/config:**
  - `CryptMsgBase` + function pointers (`close/update/get_param/control`) implement per-message polymorphism.
  - State machine: `MsgStateInit`, `MsgStateUpdated`, `MsgStateDataFinalized`, `MsgStateFinalized`.
  - Main message structs: `CDataEncodeMsg`, `CHashEncodeMsg`, `CSignedEncodeMsg`, `CEnvelopedEncodeMsg`, `CDecodeMsg`.
  - Public entry points: `CryptMsgOpenToEncode`, `CryptMsgOpenToDecode`, `CryptMsgUpdate`, `CryptMsgGetParam`, `CryptMsgControl`, `CryptMsgDuplicate`, `CryptMsgClose`, `CryptMsgGetAndVerifySigner`.
  - Control operations implemented include signature/hash verification, enveloped decrypt, signer/cert mutation (`CMSG_CTRL_ADD_CERT`, `CMSG_CTRL_DEL_CERT`, `CMSG_CTRL_ADD_SIGNER_UNAUTH_ATTR`).
- **Dependencies:**
  - Wincrypt/CAPI and CNG (`CryptCreateHash`, `CryptSignHashW`, `CryptVerifySignatureW`, `CryptEncrypt/Decrypt`, `BCryptVerifySignature`, `CryptImportPublicKeyInfoEx2`).
  - Internal ASN.1 helpers (`CRYPT_AsnEncode*`, `CRYPT_AsnDecode*`) and context property list storage.
  - OID function dispatch sets for content-encryption key generation/export/import (`CryptInitOIDFunctionSet`, `CryptGetOIDFunctionAddress`).
- **Integration role:** This file is the message engine used by higher-level query/object APIs (e.g., `CryptQueryObject` in `object.c`) and by callers that build/inspect/verify PKCS#7 content.
- **Risks / gaps:**
  - Multiple `FIXME`/stub paths: streamed decode/encode partial behavior, CMS extensions not fully supported, countersignature verify stubs, key-id signer matching incomplete.
  - High manual memory management complexity (deep copies of blobs/attrs/signer info) increases leak/double-free regression risk.
  - CSP/CNG split behavior and signature byte-order reversal logic are subtle and compatibility-sensitive.
  - Detached/streamed state handling has many branch paths; edge-case sequencing bugs are plausible.
- **Study notes:**
  - Read by lifecycle: `Open -> Update -> GetParam/Control -> Close`.
  - Track behavior by message type separately; each type has different param/control support.
  - Focus on signer/auth-attribute flow (`CSignedMsgData_*`) and enveloped key transport flow (`CRYPT_ExportKeyTrans` / `CRYPT_ImportKeyTrans`).

## FILE: `sources/gaming/wine/dlls/crypt32/object.c`

- **Purpose:** Implements object discovery and formatting APIs:
  - `CryptQueryObject` (detect cert/CRL/CTL/serialized store or context/PKCS#7/PFX/embedded signed data),
  - `CryptFormatObject` (human-readable formatting of common X.509 extensions/structures).
- **Important symbols/config:**
  - Query pipeline helpers: `CRYPT_QueryContextObject`, `CRYPT_QuerySerializedStoreObject`, `CRYPT_QuerySerializedContextObject`, `CRYPT_QueryMessageObject`, `CRYPT_QueryEmbeddedMessageObject`, `CRYPT_QueryPFXObject`.
  - Message probing helpers: `CRYPT_QuerySignedMessage`, `CRYPT_QueryUnsignedMessage`.
  - Formatter dispatch: `CRYPT_GetBuiltinFormatFunction` + OID-based fallback via `CRYPT_OID_FORMAT_OBJECT_FUNC`.
  - Built-in formatters: key usage, alt name, basic constraints, authority key identifier, AIA, CRL distribution points, EKU, Netscape cert type, SPC financial criteria, unicode string, and generic hex.
- **Dependencies:**
  - File and blob ingestion (`CreateFileW`, `ReadFile`, `CryptStringToBinaryA/W`).
  - Store/context interfaces (`pCertInterface`, `pCRLInterface`, `pCTLInterface`, serialized-element readers).
  - Message decoding via `CryptMsgOpenToDecode`/`CryptMsgUpdate`/`CryptMsgGetParam`.
  - SIP/wintrust path for embedded signatures (`CryptSIPRetrieveSubjectGuid`, `CryptSIPLoad`, `SIP_DISPATCH_INFO`).
  - Resource string tables (`cryptres.h`, `LoadStringW`) for localized formatted output.
- **Integration role:** Front-door classifier and formatter for external certificate/message blobs/files; bridges raw inputs into cert stores, message handles, or display strings used by trust/UI tooling.
- **Risks / gaps:**
  - Heuristic probing order can affect which content type “wins” when input is ambiguous.
  - Several unsupported or partially implemented content types (warnings for PKCS10/cert-pair and other `FIXME` paths).
  - Base64 decode fallback logic (ANSI then UTF-16) may behave unexpectedly on malformed mixed encodings.
  - Large manual string sizing/concatenation paths are correct-by-construction but maintenance-sensitive.
- **Study notes:**
  - For `CryptQueryObject`, map the exact fallback order; it explains many caller-visible outcomes and errors.
  - For `CryptFormatObject`, understand built-in vs OID-plugin formatter resolution and final hex fallback behavior.
  - Embedded signature handling is file/SIP-centric; blob input is materialized to a temp file first.

