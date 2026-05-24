## CHUNK: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/...` (bytes `262144-377613`)

### Purpose
This chunk is raw DER-like ASN.1 payload data used as a fuzz input seed for the GnuTLS X.509 CRL parser. It is not source code; it is test corpus content.

### Important symbols / configuration visible in this chunk
- Repeated `YYMMDDHHMMSSZ`-style UTC time strings (for example many `1402...Z` / `1405...Z` values), consistent with X.509 `UTCTime` fields.
- Repeating small ASN.1 patterns around those timestamps (`0!`, `0"`, integer-like blobs) consistent with many CRL revoked-entry records: `serialNumber + revocationDate`.
- Tail section shows recognizable X.509 extension OID byte patterns:
  - `55 1d 23` (`2.5.29.35`, Authority Key Identifier)
  - `55 1d 14` (`2.5.29.20`, CRL Number)
- Also shows RSA/PKCS#1 algorithm/signature-looking bytes near the end (`...2a 86 48 86 f7 0d 01 01 05...` pattern family), consistent with signed CRL structure.

### Dependencies
- Consumed by the GnuTLS fuzz target for CRL parsing (`gnutls_x509_crl_parser_fuzzer` workflow).
- Depends on ASN.1/DER and X.509 CRL decoding paths in GnuTLS and its ASN.1 backend.
- No direct runtime config inside chunk; behavior depends on fuzzer harness and parser implementation.

### Integration role
- Acts as a high-entropy, structurally valid/near-valid corpus sample to drive deep parser paths.
- Large volume of revoked-entry-like records likely targets iteration logic, length handling, date parsing, and extension decoding in CRL code.

### Risks
- Large repetitive entry sets can expose:
  - O(n) / O(n²) parsing performance issues.
  - Integer/length boundary bugs in DER sequence handling.
  - Memory pressure or allocation growth in revoked-certificate list parsing.
- Mixed binary + partially structured data can trigger edge-case state transitions (valid prefix + malformed tail patterns).

### Study notes
- For follow-up review, focus parser code handling:
  - Revoked certificate sequence loops.
  - UTCTime validation and conversion.
  - Extension parsing for CRL Number / Authority Key Identifier.
  - SignatureAlgorithm/signatureValue decoding after TBSCertList.
- This is a partial chunk, so exact file-level semantics (how corpus is selected/mutated) are not visible here.
