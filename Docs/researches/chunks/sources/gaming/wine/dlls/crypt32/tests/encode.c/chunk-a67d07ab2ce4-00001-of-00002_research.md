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
