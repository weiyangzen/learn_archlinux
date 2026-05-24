# Research: sources/gaming/wine/dlls/crypt32/tests/encode.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/crypt32/tests/encode.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/crypt32/tests/encode.c/chunk-a67d07ab2ce4-00001-of-00002_research.md` |
| 2 | 262144-423559 | `Docs/researches/chunks/sources/gaming/wine/dlls/crypt32/tests/encode.c/chunk-a67d07ab2ce4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a67d07ab2ce4-00001-of-00002`

## `sources/gaming/wine/dlls/crypt32/tests/encode.c` (chunk 1 of 2)

### Purpose
Large Wine unit-test suite for `crypt32` ASN.1 encode/decode behavior, centered on `CryptEncodeObjectEx` / `CryptDecodeObjectEx` compatibility with Windows (including edge cases and known quirks).

### Important symbols and configuration
- Core helper:
  - `CRYPT_CopyReversed`: endian conversion helper for CNG RSA blob tests.
- Test pattern:
  - `test_encode*` / `test_decode*` functions per structure/type.
  - Heavy use of golden DER/BER byte arrays (`bin*`, `v1Cert*`, `verisignCRL*`, etc.).
- Major covered types in this chunk:
  - Integer and multi-byte integer/uint, enumerated
  - Time (`X509_CHOICE_OF_TIME`, `PKCS_UTC_TIME`, signingTime OID)
  - Name / Unicode name / name value
  - Alternate names, CRL distribution points, issuing distribution point
  - Octet strings, bit strings
  - Basic constraints / extensions / enhanced key usage
  - RSA public key blobs (`RSA_CSP_PUBLICKEYBLOB`, `CNG_RSA_PUBLIC_KEY_BLOB`)
  - Public key info, cert-to-be-signed, signed cert
  - CRL-to-be-signed + real Verisign CRL fixtures
  - Authority Key Identifier v1/v2, Authority Info Access
  - CTL (`PKCS_CTL`) encode/decode scaffolding
- Frequently used flags/behaviors:
  - `CRYPT_ENCODE_ALLOC_FLAG`, `CRYPT_DECODE_ALLOC_FLAG`
  - `CRYPT_DECODE_SHARE_OID_STRING_FLAG`
  - Strict `GetLastError()` assertions (`CRYPT_E_ASN1_*`, `E_INVALIDARG`, etc.)
  - `todo_wine` for known Wine divergence.

### Dependencies
- Windows crypto/data structures from `wincrypt.h` and related Win32 headers.
- Wine test harness (`wine/test.h`) for `ok`, `todo_wine`.
- Runtime APIs: `LocalFree`, `SystemTimeToFileTime`, `FileTimeToSystemTime`, string/memory routines.
- Uses many OID constants (`szOID_*`) and X509/PKCS struct IDs.

### Integration role
- Acts as compatibility contract tests for Wine’s `crypt32` implementation.
- Encodes expected Windows behavior, including permissive/legacy BER handling and inconsistent cross-version results.
- Regression guard for parsing/serialization of certificate, CRL, CTL, name, and extension structures used elsewhere in the crypto stack.

### Risks and fragility
- Very large hardcoded vectors: hard to maintain/review; easy to break by small parser changes.
- Some tests intentionally accept multiple outcomes due Windows-version differences, which can mask subtle regressions.
- Uses sentinel-terminated binary fixtures with `strlen((char*)...)` in places; this is brittle if fixture layout changes.
- Contains crash-oriented/disabled cases and historical oddities; behavior expectations are partly compatibility-driven rather than standards-pure.
- Chunk ends mid-fixture (`signedCTLWithCTLInnerContent`), so CTL/signed-CTL coverage is incomplete in this partial view.

### Study notes
- Best read by domain: integers/time/names/alt-names/public keys/certs/CRLs/CTLs.
- Comparator helpers (`compare*`) are key to understanding expected decoded struct shape.
- Distinguish DER-conformance tests vs “Windows accepts this anyway” tests; both are intentional.

### Chunk 2: `chunk-a67d07ab2ce4-00002-of-00002`

## CHUNK: `sources/gaming/wine/dlls/crypt32/tests/encode.c` (bytes 262144–423559)

### Purpose
This chunk is the back half of Wine’s `crypt32` encode/decode test suite. It validates ASN.1/PKCS/X.509/CMS/OCSP behavior by round-tripping structures and comparing exact DER bytes, field-level decoded output, and expected error codes.

### Important Symbols and Configuration
- Test entrypoint:
  - `START_TEST(encode)` runs all encode/decode test functions for:
  - `X509_ASN_ENCODING`
  - `PKCS_7_ASN_ENCODING`
  - `X509_ASN_ENCODING | PKCS_7_ASN_ENCODING`
- Major test groups in this chunk:
  - `test_decodeCTL`
  - `test_encode/decodePKCSContentInfo`
  - `test_encode/decodePKCSAttribute`, `...PKCSAttributes`
  - `test_encode/decodePKCSSMimeCapabilities`
  - `test_encode/decodePKCSSignerInfo`
  - `test_encode/decodeCMSSignerInfo`
  - `test_encode/decodeNameConstraints`
  - `test_encode/decodePolicyQualifierUserNotice`
  - `test_encode/decodeCertPolicies`
  - `test_encode/decodeCertPolicyMappings`
  - `test_encode/decodeCertPolicyConstraints`
  - `test_decodeRsaPrivateKey`
  - `testPortPublicKeyInfo` (`testExportPublicKey` + `testImportPublicKey`)
  - `test_encodeOCSPRequestInfo`
  - `test_decodeOCSPResponseInfo`
  - `test_decodeOCSPBasicSignedResponseInfo`
  - `test_decodeOCSPBasicResponseInfo`
- Testing style:
  - Uses static DER fixtures (`BYTE[]`) and strict `memcmp`.
  - Uses `CRYPT_DECODE_ALLOC_FLAG` and manual-size decode variants.
  - Verifies exact Windows-like errors (`E_INVALIDARG`, `CRYPT_E_ASN1_*`, `NTE_NO_KEY`, etc.), with a few tolerated alternatives.

### Dependencies
- Crypto APIs:
  - `CryptEncodeObjectEx`, `CryptDecodeObjectEx`
  - `CryptExportPublicKeyInfoEx`, `CryptImportPublicKeyInfoEx`, `CryptImportPublicKeyInfoEx2`
  - `CryptAcquireContextA`, `CryptGenKey`, `CryptGetKeyParam`, `CryptDestroyKey`
  - `CertCreateCertificateContext`, `CertFreeCertificateContext`
  - `BCryptDestroyKey`
- Data structures/constants from CryptoAPI/CMS/OCSP:
  - `CTL_INFO`, `CRYPT_CONTENT_INFO`, `CRYPT_ATTRIBUTE(S)`, `CMSG_SIGNER_INFO`, `CMSG_CMS_SIGNER_INFO`
  - `CERT_NAME_CONSTRAINTS_INFO`, `CERT_POLICIES_INFO`, `CERT_POLICY_MAPPINGS_INFO`, `CERT_POLICY_CONSTRAINTS_INFO`
  - `OCSP_*` structures and OIDs
- Test framework:
  - `ok(...)`, `todo_wine`, Wine test harness macros.

### Integration Role
- Acts as compatibility guardrail for Wine’s `crypt32` implementation.
- Encodes expected Windows behavior at byte-level and error-code level for many certificate/message formats.
- Ensures parser/encoder behavior remains stable across both X.509 and PKCS#7 encoding modes.

### Risks and Fragility
- Byte-exact DER comparisons are highly brittle to implementation changes that are semantically valid but byte-different.
- Error-code assertions are strict; native/Wine differences are partially tolerated but still a frequent compatibility risk.
- Pointer-size sensitivity is already visible (`todo_wine` size check for 32-bit vs 64-bit in OCSP basic signed response decode).
- Some tests rely on permissive decode behavior (e.g., extra bytes, indefinite-length/constructed encodings), which can expose parser edge cases.
- This chunk references helper data/functions defined earlier in file (not in this chunk), so standalone interpretation is partial.

### Study Notes
- High-value areas for understanding `crypt32` behavior:
  - PKCS signer vs CMS signer ID constraints (`CERT_ID_*` handling).
  - Name constraints encoding of min/max subtree values.
  - OCSP decoding mapping into `FILETIME` and status/revocation structs.
  - RSA private-key decode path into legacy `PRIVATEKEYBLOB` layout.
- For regression triage, start with tests that assert exact error codes and exact binary blobs; those fail first when parser/encoder behavior shifts.
