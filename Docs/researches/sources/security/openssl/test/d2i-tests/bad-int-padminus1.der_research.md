# Research: sources/security/openssl/test/d2i-tests/bad-int-padminus1.der

Source group: `group-027113-892cf0922545`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/d2i-tests/bad-cms.der`
- Purpose: Negative CMS decoder fixture for `CMS_ContentInfo`.
- Important structure: Starts as `SEQUENCE` with OID `pkcs7-envelopedData`, then malformed nested content (`...31 02 30 01`) that truncates a constructed value.
- Integration role: Used by `25-test_d2i.t` as `d2i_test CMS_ContentInfo decode ...`; this case is gated by `disabled("cms")`.
- Dependencies: `test/d2i_test.c` (`ASN1_item_d2i` path, expected error `decode`) and CMS ASN.1 item tables.
- Risks/study notes: Regression guard for CVE-2016-7053-class CHOICE/structure decode robustness; ensures clean decode failure instead of crash/null-deref.

### FILE: `sources/security/openssl/test/d2i-tests/bad-int-pad0.der`
- Purpose: Reject non-canonical INTEGER with redundant zero padding.
- Important structure: `02 02 00 00` (`INTEGER` length 2, value `0x0000`).
- Integration role: Invoked as `d2i_test ASN1_INTEGER decode ...` (must fail decode).
- Dependencies: ASN.1 INTEGER canonicality checks in decoder.
- Risks/study notes: Prevents acceptance of ambiguous integer encodings that can cause normalization/sign bugs.

### FILE: `sources/security/openssl/test/d2i-tests/bad-int-padminus1.der`
- Purpose: Reject non-canonical INTEGER for `-1` with redundant `0xFF` padding.
- Important structure: `02 02 ff ff`.
- Integration role: Invoked as `d2i_test ASN1_INTEGER decode ...` (expected decode failure).
- Dependencies: INTEGER minimal-encoding/sign-extension validation.
- Risks/study notes: Guards negative-number canonicalization; blocks alternate encodings that may bypass strict parsers.

### FILE: `sources/security/openssl/test/d2i-tests/bad_bio.der`
- Purpose: Exercise `ASN1_item_d2i_bio()` input-sanity rejection path.
- Important structure: `30 84 60 00 00 00 00` (`SEQUENCE`, 4-byte length = very large, but no payload).
- Integration role: Invoked as `d2i_test ASN1_ANY BIO ...`; specifically expects BIO-layer failure (`expected_error == ASN1_BIO`), not normal decode path.
- Dependencies: `d2i_test.c` special branch that calls `ASN1_item_d2i_bio` only for this mode.
- Risks/study notes: Detects length-based truncation/overread issues early in BIO decoder prechecks.

### FILE: `sources/security/openssl/test/d2i-tests/bad_cert.der`
- Purpose: Malformed X.509 certificate fixture for decoder hardening.
- Important structure: Begins like a real cert, then contains invalid/mutated internals (e.g., odd OIDs, malformed/indefinite nested structures), causing parse failure.
- Integration role: Invoked as `d2i_test X509 decode ...`; expected decode error.
- Dependencies: X.509 ASN.1 templates, generic DER parser, certificate-name/extension decoding paths.
- Risks/study notes: High-value complex corpus case; stresses deep nested parsing and length/tag handling to prevent crash or mis-parse in cert ingestion.

### FILE: `sources/security/openssl/test/d2i-tests/bad_generalname.der`
- Purpose: Malformed `GENERAL_NAME` fixture targeting CHOICE/tag handling.
- Important structure: Starts with context-specific `[5]` + indefinite length (`a5 80 ...`) and broken content/termination.
- Integration role: Invoked as `d2i_test GENERAL_NAME decode ...`; must fail decode.
- Dependencies: `GENERAL_NAME` CHOICE decoder in X509v3 ASN.1 handling.
- Risks/study notes: Checks resilience to indefinite-length/tag confusion and malformed alt-name payloads.

### FILE: `sources/security/openssl/test/d2i-tests/high_tag.der`
- Purpose: High-tag-number regression case (CVE-2016-2108-related behavior).
- Important structure: `1f 82 02 02 00 00` = primitive universal high-tag form (`tag 258`) with content `00 00`.
- Integration role: Used twice:
  - `ASN1_ANY OK` (should succeed as generic ASN1_STRING-like object),
  - `ASN1_INTEGER decode` (should fail when forced to INTEGER item).
- Dependencies: Tag-number parsing, item-type dispatch, ANY-vs-concrete-type decode logic.
- Risks/study notes: Prevents incorrect reinterpretation of high-tag objects as INTEGER and subsequent padding-rule misuse.

### FILE: `sources/security/openssl/test/d2i-tests/int0.der`
- Purpose: Canonical valid INTEGER zero fixture.
- Important structure: `02 01 00`.
- Integration role: Expected `OK` for both `ASN1_INTEGER` and `ASN1_ANY`.
- Dependencies: Basic INTEGER decoder and re-encode/compare roundtrip in `d2i_test.c`.
- Risks/study notes: Baseline control to ensure strict negative tests don’t over-reject valid minimal encodings.

### FILE: `sources/security/openssl/test/d2i-tests/int1.der`
- Purpose: Canonical valid INTEGER one fixture.
- Important structure: `02 01 01`.
- Integration role: Expected `OK` for `ASN1_INTEGER` and `ASN1_ANY`.
- Dependencies: Same decode/encode/compare path.
- Risks/study notes: Positive control for small positive integer handling.

### FILE: `sources/security/openssl/test/d2i-tests/intminus1.der`
- Purpose: Canonical valid INTEGER minus one fixture.
- Important structure: `02 01 ff`.
- Integration role: Expected `OK` for `ASN1_INTEGER` and `ASN1_ANY`.
- Dependencies: Two’s-complement negative INTEGER decode and canonical roundtrip.
- Risks/study notes: Positive control for signed negative edge value; complements `bad-int-padminus1.der` canonicalization check.

