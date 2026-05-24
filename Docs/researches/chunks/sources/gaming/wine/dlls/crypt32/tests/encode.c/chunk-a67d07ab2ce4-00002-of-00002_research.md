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
