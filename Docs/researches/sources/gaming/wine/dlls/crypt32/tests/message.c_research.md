# Research: sources/gaming/wine/dlls/crypt32/tests/message.c

Source group: `group-018573-c524d670bc1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/crypt32/tests/crl.c`

- **Purpose**
  - Regression/behavior-compat tests for `crypt32` CRL APIs: context creation/dup/free, store add/find/get, properties, issuer matching, certificate lookup in CRL, and revocation verdicts.
- **Important symbols/config**
  - Core tests: `testCreateCRL`, `testDupCRL`, `testAddCRL`, `testFindCRL`, `testGetCRLFromStore`, `testCRLProperties`, `testIsValidCRLForCert`, `testFindCertInCRL`, `testVerifyCRLRevocation`.
  - Uses many fixed DER fixtures (`CRL`, `signedCRL`, `newerCRL`, `v1CRLWithIssuerAndEntry`, `v2CRLWithIssuingDistPoint`, `verisignCRL`, `rootSignedCRL`, etc.) to force exact edge behavior.
  - Error-code assertions are central (`E_INVALIDARG`, `CRYPT_E_ASN1_EOD`, `CRYPT_E_EXISTS`, `CRYPT_E_NO_MATCH`, etc.).
- **Dependencies**
  - Win32 CryptoAPI (`wincrypt.h`) and Wine test framework (`wine/test.h`, `ok`, `todo_wine`, `if (0)` crash guards).
- **Integration role**
  - Defines expected Wine-vs-Windows semantics for CRL handling, including historical quirks (ignored flags/encodings, non-intuitive match rules, crash-prone parameter combos).
- **Risks**
  - Very strict expectations can become brittle across Windows versions.
  - Tests encode known crash cases in comments; future API hardening could alter assumptions.
  - Heavy fixture-based coverage may miss dynamic/pathological real-world inputs.
- **Study notes**
  - Key theme: issuer/revocation matching is not purely “issuer DN equals issuer DN”; extensions (AKI/issuing dist point) materially alter behavior.
  - Store-add disposition flags (`ADD_NEW`, `ADD_NEWER`, `ADD_ALWAYS`) are heavily exercised and worth understanding first.

---

## `sources/gaming/wine/dlls/crypt32/tests/ctl.c`

- **Purpose**
  - Tests Certificate Trust List (CTL) decoding, duplication, property behavior, and store uniqueness semantics.
- **Important symbols/config**
  - Main tests: `testCreateCTL`, `testDupCTL`, `testCTLProperties`, `testAddCTLToStore`.
  - Fixtures separate invalid/valid forms: empty CTL, signed CTLs with wrong inner OID, valid inner `szOID_CTL`, bad-signature variant, usage/list-ID variants.
  - `checkHash` validates implicit hash properties (`CERT_HASH_PROP_ID`, `CERT_MD5_HASH_PROP_ID`) via `CryptHashCertificate`.
- **Dependencies**
  - Wincrypt CTL APIs (`CertCreateCTLContext`, `CertAddEncodedCTLToStore`, `CertEnumCTLsInStore`, context property APIs).
  - Wine test macros and version-tolerant assertions.
- **Integration role**
  - Locks in CTL identity rules used by store deduplication: signature differences alone may not make CTLs distinct, while usage/list ID changes can.
- **Risks**
  - Equality semantics for CTLs are subtle; changes may break add-to-store tests.
  - Signature not checked at load-time is intentional here; maintainers can misread this as security validation.
- **Study notes**
  - Distinguish “decodable CTL” from “trusted/verified CTL”.
  - Good file for understanding how crypt32 chooses CTL uniqueness keys.

---

## `sources/gaming/wine/dlls/crypt32/tests/main.c`

- **Purpose**
  - Miscellaneous crypt32 behavioral tests for helper APIs and internal/exported utility functions.
- **Important symbols/config**
  - Attribute/extension/RDN lookup tests: `test_findAttribute`, `test_findExtension`, `test_findRDNAttr`.
  - Time/memory/TLS/provider/format tests: `test_verifyTimeValidity`, `test_cryptAllocate`, `test_cryptTls`, `test_getDefaultCryptProv`, `test_format_object`.
  - Dynamically resolved internal exports from `crypt32.dll`: `I_CryptAllocTls`, `I_CryptReadTrustedPublisherDWORDValueFromRegistry`, `I_CryptGetDefaultCryptProv`, `I_CryptInstallOssGlobal`.
- **Dependencies**
  - CryptoAPI + registry APIs (`RegOpenKeyW`, `RegQueryValueExW`) + `GetProcAddress`.
- **Integration role**
  - Captures low-level compatibility contracts (error preservation, invalid-arg behavior, provider selection, formatting fallback behavior).
- **Risks**
  - Internal `I_Crypt*` exports are less stable than public APIs.
  - Registry-dependent test (`TrustedPublisher\Safer\AuthenticodeFlags`) can vary by machine policy.
- **Study notes**
  - Many tests validate “last error unchanged” semantics, which are easy to regress.
  - `CryptFormatObject` behavior is version-sensitive; note explicit `broken(...)` allowances.

---

## `sources/gaming/wine/dlls/crypt32/tests/message.c`

- **Purpose**
  - Broad suite for `Crypt*Message` APIs: signer count, hash verify, signature verify (detached/embedded), message hashing, message signing, and encryption.
- **Important symbols/config**
  - Core tests: `test_msg_get_signer_count`, `test_verify_detached_message_hash`, `test_verify_message_hash`, `test_verify_detached_message_signature`, `test_verify_message_signature`, `test_hash_message`, `test_sign_message`, `test_encrypt_message`.
  - Uses many deterministic PKCS#7 DER blobs (`signedContent`, `detachedHashContent`, `signedHashWithCert`, `encryptedMessage`, etc.) for byte-for-byte output checks.
  - Custom signer lookup callback: `msg_get_signer_callback` for detached signature verification.
- **Dependencies**
  - CryptoAPI message functions + cert/CRL context APIs + key container operations (`CryptAcquireContext`, `CryptImportKey`, `CertSetCertificateContextProperty`).
- **Integration role**
  - Serves as a conformance map for Wine’s PKCS#7/CMS message behavior, including edge-case parameter handling and historical Windows quirks.
- **Risks**
  - Byte-exact expected blobs are sensitive to encoding/order/provider differences.
  - Several `todo_wine` sections mark known divergence; behavior changes may be intentional but will flip expected outcomes.
  - Some API paths are documented as crash-prone and guarded with `if (0)`.
- **Study notes**
  - This file is high value for understanding practical API contracts beyond docs: many “should fail” and “oddly succeeds” cases are explicit.
  - Separate concerns: decode/parsing validity, signer cert discovery, signature correctness, and detached-content matching.

