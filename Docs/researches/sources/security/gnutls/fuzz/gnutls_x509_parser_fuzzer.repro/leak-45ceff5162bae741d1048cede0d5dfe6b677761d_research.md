# Research: sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.repro/leak-45ceff5162bae741d1048cede0d5dfe6b677761d

Source group: `group-026617-ae91ffd498d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.repro/04939b75417cc95b7372c6f208c4bda4579bdc34`
- **Purpose**: Binary DER-like X.509 certificate sample used as a parser stress/regression input for `gnutls_x509_parser_fuzzer`.
- **Important symbols/configuration**:
  - Looks like a real-world TLS cert chain element (issuer contains `Symantec Class 3 Secure Server CA - G4`).
  - Subject includes Chinese fields and SAN-like entry (`cnext.ntn.com.cn`), plus many X.509 extensions (AIA/CRL DP/EKU/policies/SCT-like blocks).
  - Contains suspicious/malformed URL text in extension area (e.g., `ss.;ymcb.com`) that is likely intentional fuzz-interest material.
- **Dependencies touched by this input**:
  - ASN.1 DER decoding and length handling.
  - GnuTLS X.509 extension parsers (SAN, policy, AIA, CRL distribution points, key usage/EKU, authority key id).
  - Signature/certificate structure validation code paths.
- **Integration role**: Reproducer corpus entry for fuzzing/regression; exercises deep extension parsing on a mostly realistic cert structure with targeted corruption.
- **Risks**:
  - Parser over-trust in extension string/URI handling.
  - Length/offset mistakes in nested extensions.
  - Incomplete error-path cleanup when malformed subfields are encountered.
- **Study notes**:
  - Good candidate for differential parse logging (`accepted vs rejected extension`) to map exact failure boundary.
  - If triaging, compare behavior with strict DER validators to isolate intentional corruption regions.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.repro/crash-c6a115727da400db85941e32cbaa1b65316744a9`
- **Purpose**: Crash reproducer input (explicit `crash-...` naming) for a historical parser fault.
- **Important symbols/configuration**:
  - Appears to be a compact self-signed/test-style cert (`Mu Security, Inc.`, `Test CA`, `mhall.musecurity.com`).
  - Classic RSA certificate layout with issuer/subject/email attributes, but with malformed binary segments/lengths.
- **Dependencies touched by this input**:
  - Core ASN.1 sequence/integer/bit-string parsing.
  - Distinguished Name (DN) attribute parsing.
  - RSA SubjectPublicKeyInfo decode path and cert signature field handling.
- **Integration role**: Regression guard to ensure the previously crashing parse path now fails safely.
- **Risks**:
  - Null dereference or OOB read/write when handling malformed length/value fields.
  - State inconsistency between TBSCertificate parse and signature parse stages.
- **Study notes**:
  - Re-run under ASan/UBSan with this exact input to confirm crash class is fully eliminated.
  - Useful baseline for testing hardened error returns (`GNUTLS_E_ASN1_*` consistency).

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.repro/leak-45ceff5162bae741d1048cede0d5dfe6b677761d`
- **Purpose**: Memory-leak reproducer input (explicit `leak-...` naming) targeting parser cleanup paths.
- **Important symbols/configuration**:
  - Heavily malformed DER-like data with many repeated/partial extension-like blocks and sparse printable OIDs.
  - Repetition pattern suggests stress on iterative extension allocation/deallocation logic.
- **Dependencies touched by this input**:
  - ASN.1 decoder error recovery.
  - Extension list construction/freeing and temporary object lifecycle management.
  - Any per-extension heap allocations in X.509 parsing.
- **Integration role**: Leak regression corpus sample to ensure all partial-parse allocations are freed on failure.
- **Risks**:
  - Leak-on-error in looped extension parsing.
  - Double-free/partial-free hazards if parser tracks ownership inconsistently after malformed segments.
- **Study notes**:
  - Best validated with LSAN/valgrind plus allocation backtraces.
  - Focus review on error labels and shared cleanup routines in X.509 extension parsing paths.

