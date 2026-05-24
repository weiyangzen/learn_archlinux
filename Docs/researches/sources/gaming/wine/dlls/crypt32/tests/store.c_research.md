# Research: sources/gaming/wine/dlls/crypt32/tests/store.c

Source group: `group-018575-d870991fc18e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/crypt32/tests/store.c`

**Purpose**
- Large behavioral test suite for `crypt32` certificate store providers in Wine.
- Validates Win32-compatible semantics for opening, enumerating, adding/deleting, serializing, committing, syncing, and importing/exporting cert-related objects across store backends.

**Important symbols / configuration**
- Test vectors: many static DER/PFX blobs (`bigCert`, `signedBigCert`, `signedCRL`, `serializedStoreWithCert*`, `pfxdata`, `pfx_cert_only`, etc.) used as deterministic fixtures.
- Reserved property IDs locally defined because missing in headers: `CERT_CERT_PROP_ID`, `CERT_CRL_PROP_ID`, `CERT_CTL_PROP_ID`.
- Helpers:
  - `_test_store_is_empty`, `countCertsInStore`, `countCRLsInStore`
  - `compareStore` (checks serialized store bytes)
  - `findPropID` (parses serialized property blob records)
  - `initFileFromData`, `delete_test_key`
- Main test entrypoints cover providers/flows: memory, collection, registry/system-registry/system, file/filename, message/pkcs7/serialized, store property APIs, serialized element add, certificate links, close semantics, `I_CertUpdateStore`, PFX import/export, `CryptQueryObject`.

**Dependencies**
- Win32 CryptoAPI and store providers (`wincrypt.h`) plus registry/filesystem APIs (`winreg.h`, `CreateFileW`, `SHGetFolderPathW`, `PathAppendW`).
- Wine test harness (`wine/test.h`) with `ok`, `todo_wine`, `win_skip`, `skip`.

**Integration role**
- Acts as compatibility contract for Wine `crypt32` store implementation.
- Encodes many subtle/legacy Windows behaviors (including odd success/failure codes and ignored flags), preventing regressions in provider-specific logic and persistence behavior.

**Risks / fragile areas**
- Platform/privilege sensitivity (HKLM/HKCU writes, service/machine stores, AppData-backed system cert files).
- Behavior differs across Windows versions; many `todo_wine` and comments about crashes/undefined behavior on invalid inputs.
- Byte-exact serialized comparisons are brittle if serialization format/ordering changes.
- Heavy dependence on static binary fixtures makes tests hard to reason about without ASN.1 tooling.

**Study notes**
- Best read by provider family (`testMemStore`, `testCollectionStore`, `testRegStore*`, `testFile*`, `testMessageStore`, `test_PFX*`).
- Track expected `GetLastError()` values; those are key compatibility assertions.
- Distinguish in-memory mutation vs persisted commit (`CERT_STORE_CTRL_COMMIT`, `CERT_STORE_CTRL_RESYNC`).


## `sources/gaming/wine/dlls/crypt32/tests/str.c`

**Purpose**
- Tests string conversion/parsing APIs around certificate names and RDNs:
  - `CertRDNValueToStrA/W`
  - `CertNameToStrA/W`
  - `CertStrToNameA/W`
  - `CertGetNameStringA/W`
- Focuses on formatting, quoting/escaping, separators, OID name forms, Unicode handling, and edge-case parsing errors.

**Important symbols / configuration**
- Attribute test fixtures via `CertRDNAttrEncoding` / `CertRDNAttrEncodingW`.
- Static encoded cert blobs:
  - `cert` (with email in subject/issuer)
  - `cert_no_email`
  - `cert_v3` (SAN/IAN extensions; tests legacy vs v2 alt-name OIDs via in-place byte patching at `CERT_V3_SAN_OID_OFFSET`, `CERT_V3_IAN_OID_OFFSET`).
- Encoded expected name blobs (`encodedSimpleCN`, `encodedQuotedCN`, `encodedFields`, etc.) for round-trip tests.
- Reusable assertion helpers:
  - `test_NameToStrConversionA_/W_`
  - `test_CertGetNameString_value_`
  - `test_quoted_RDN` (systematic quoting behavior matrix).

**Dependencies**
- CryptoAPI encoding/name APIs from `wincrypt.h`, plus locale/wide-char support (`winnls.h`).
- Wine test framework (`wine/test.h`).

**Integration role**
- Defines expected text rendering/parsing semantics for DN/RDN handling in Wine’s `crypt32`.
- Guards interoperability-critical behavior: X.500 formatting, RFC-like quoting rules, multi-name DNS extraction, and A/W parity.

**Risks / fragile areas**
- String-size/termination semantics are subtle (`len`, truncation behavior, `NULL` output buffer queries).
- Quoting rules differ by flags (`CERT_NAME_STR_NO_QUOTING_FLAG`, `CERT_NAME_STR_NO_PLUS_FLAG`) and are easy to regress.
- Some API calls are documented here as crash-prone with invalid pointers, so tests intentionally avoid those paths.
- Multi-name search behavior (`CERT_NAME_SEARCH_ALL_NAMES_FLAG`) is version-dependent (explicit skip path).

**Study notes**
- Read `test_quoted_RDN` first for core escaping policy.
- Then follow API lifecycle: value conversion (`RDNValueToStr`) -> full DN formatting (`NameToStr`) -> parse back (`StrToName`) -> extraction (`GetNameString`).
- The SAN/IAN OID mutation in `cert_v3` is a key compatibility check for legacy vs modern alt-name identifiers.

