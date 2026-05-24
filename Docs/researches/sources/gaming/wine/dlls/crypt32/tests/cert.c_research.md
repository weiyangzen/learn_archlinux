# Research: sources/gaming/wine/dlls/crypt32/tests/cert.c

Source group: `group-018572-3e7a3bc80df1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/crypt32/tests/cert.c`

**Purpose**
- Large Wine `crypt32` conformance test suite for certificate APIs, focused on matching Windows behavior (including quirks, legacy behavior, and error codes).
- Uses many embedded DER blobs to test add/find/compare/hash/sign/verify/revocation/key-provider behavior end-to-end.

**Important symbols / configuration**
- Test entrypoint: `START_TEST(cert)` calling ~30 focused test functions.
- Core helpers:
  - `checkHash()` validates computed hash vs certificate properties.
  - `verifySig()` validates generated signatures with CSP.
- Key test groups:
  - Store/context lifecycle: `testAddCert`, `testCreateCert`, `testDupCert`, `testLinkCert`.
  - Lookup/identity semantics: `testFindCert`, `testGetSubjectCert`, `testGetIssuerCert`, `testCompareCert`, `testCompareCertName`, `testIsRDNAttrsInCertificateName`, `testCompareIntegerBlob`, `testComparePublicKeyInfo`.
  - Properties/usages: `testCertProperties`, `testIntendedKeyUsage`, `testKeyUsage`, `testGetValidUsages`, `testKeyProvInfo`.
  - Hash/signature APIs: `testCryptHashCert`, `testCryptHashCert2`, `testHashPublicKeyInfo`, `testHashToBeSigned`, `testSignAndEncodeCert`, `testCertSigs`, `test_VerifySignature`.
  - Private-key acquisition/self-signing: `testCreateSelfSignCert`, `testAcquireCertPrivateKey`, `testGetPublicKeyLength`.
  - Revocation: `testVerifyRevocation`.
- Uses compatibility guards (`broken(...)`) and accepts multiple expected errors for cross-version differences.

**Dependencies**
- Windows Crypto headers/APIs: `wincrypt.h`, `bcrypt.h`, plus CryptoAPI+CNG (`Crypt*`, `Cert*`, `BCrypt*`).
- Wine test framework: `wine/test.h` (`ok`, `broken`).
- Uses system stores (`CERT_SYSTEM_STORE_CURRENT_USER`, `"My"`, `"ROOT"`), memory stores, and temporary CSP container `"WineCryptTemp"`.

**Integration role**
- Regression net for Wine `crypt32`/CryptoAPI compatibility.
- Documents Windows edge-case semantics (including “crashes on Windows” cases left as commented-out calls), helping prevent behavioral drift.

**Risks / fragility**
- Environment-sensitive tests:
  - Access to user/system cert stores, existing ROOT contents, and key container state.
  - Revocation/OCSP outcomes may vary (offline/online behavior is partially tolerated).
- Side-effect risk if cleanup fails (temporary keyset/container, cert store insertions/deletions).
- Many tests encode undefined/legacy behavior and OS-version variance, so tightening expectations can break portability.

**Study notes**
- Treat this file as a behavior-spec corpus, not just unit tests.
- The embedded cert blobs are crafted to isolate single dimensions (issuer/subject/serial/signature/usage).
- When modifying `crypt32`, run this file first for API contract regressions, especially around:
  - property IDs (`CERT_*_PROP_ID`),  
  - add/find semantics (`CERT_STORE_ADD_*`, `CERT_FIND_*`),  
  - and key-handle interop (`CERT_KEY_CONTEXT_PROP_ID` vs `CERT_NCRYPT_KEY_HANDLE_PROP_ID`).

