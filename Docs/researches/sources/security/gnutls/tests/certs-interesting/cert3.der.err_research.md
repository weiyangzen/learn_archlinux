# Research: sources/security/gnutls/tests/certs-interesting/cert3.der.err

Source group: `group-026719-8db3afc92b31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/tests/certs-interesting/README.md`
- **Purpose:** Defines the contract for this corpus: certificates that historically triggered crashes or bad behavior in `tests/cert.c`.
- **Important symbols/config:** `gnutls_x509_crt_import()` is the check point; expected result is `0` unless a sibling `*.err` file exists.
- **Dependencies:** Test harness logic in `tests/cert.c`; GnuTLS X.509 import/parser stack.
- **Integration role:** This README is the oracle spec for interpreting each test vector’s pass/fail expectation.
- **Risks:** If error codes change across versions, stale `*.err` values can create false failures.
- **Study notes:** Treat this directory as regression/fuzz-style fixtures, not trust anchors or normal cert samples.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert1.der`
- **Purpose:** Malformed DER certificate regression vector.
- **Important symbols/config:** Paired with `cert1.der.err` expecting `-69` (`GNUTLS_E_ASN1_DER_ERROR`).
- **Dependencies:** ASN.1 DER decoder path in X.509 import.
- **Integration role:** Ensures parser rejects this structure cleanly without crash.
- **Risks:** Binary fixture is opaque; accidental re-encoding would invalidate historical bug coverage.
- **Study notes:** Similar subject/issuer shape to localhost test certs, but corrupted encoding fields trigger DER failure.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert1.der.err`
- **Purpose:** Expected error oracle for `cert1.der`.
- **Important symbols/config:** `-69` maps to `GNUTLS_E_ASN1_DER_ERROR`.
- **Dependencies:** Error-code stability in `gnutls.h` and test comparator logic.
- **Integration role:** Converts this vector from “any failure” to “specific failure class” regression.
- **Risks:** Overly strict code matching can fail when internal mapping changes but behavior remains safe.
- **Study notes:** Confirms DER-level parse error, not higher-level policy validation.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert10.der`
- **Purpose:** “Interesting but accepted” ECDSA certificate vector.
- **Important symbols/config:** No `.err` file, so expected import result is success (`0`).
- **Dependencies:** EC key/cert parsing, SAN handling (contains registered OID SAN), policies, CRL DP parsing.
- **Integration role:** Guards against regressions where strictness changes break previously accepted edge certs.
- **Risks:** Time validity is expired (2017–2020), but import tests should remain parse-focused.
- **Study notes:** Useful for extension parsing paths beyond basic RSA certs.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert2.der`
- **Purpose:** Truncated/corrupted DER certificate fixture.
- **Important symbols/config:** Paired with `cert2.der.err` expecting `-69` (`GNUTLS_E_ASN1_DER_ERROR`).
- **Dependencies:** ASN.1 length/tag consistency checks.
- **Integration role:** Regression for short/incomplete input handling.
- **Risks:** Very short/truncated payload may overlap with other malformed cases; coverage can be redundant unless bug-linked.
- **Study notes:** Good candidate for boundary-condition parser tests (early EOF-like behavior).

### FILE: `sources/security/gnutls/tests/certs-interesting/cert2.der.err`
- **Purpose:** Expected error oracle for `cert2.der`.
- **Important symbols/config:** `-69` (`GNUTLS_E_ASN1_DER_ERROR`).
- **Dependencies:** Same as other DER error fixtures.
- **Integration role:** Locks expected failure category.
- **Risks:** Same maintenance risk as other numeric error expectations.
- **Study notes:** Confirms parser should fail before semantic X.509 validation stage.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert3.der`
- **Purpose:** Corrupted DER certificate variant (different corruption pattern from `cert1`/`cert2`).
- **Important symbols/config:** Paired with `cert3.der.err` expecting `-69` (`GNUTLS_E_ASN1_DER_ERROR`).
- **Dependencies:** ASN.1 decoder robustness around algorithm/sequence encoding.
- **Integration role:** Expands malformed-input regression diversity.
- **Risks:** Similar-looking payload to `cert1` can hide whether it covers a distinct parser path.
- **Study notes:** Keep as separate corpus item unless proven duplicate by path-level coverage tooling.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert3.der.err`
- **Purpose:** Expected error oracle for `cert3.der`.
- **Important symbols/config:** `-69` (`GNUTLS_E_ASN1_DER_ERROR`).
- **Dependencies:** Error mapping stability.
- **Integration role:** Asserts deterministic failure class.
- **Risks:** Numeric matching brittleness across library evolution.
- **Study notes:** Grouped with other DER parser-failure vectors.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert4.der`
- **Purpose:** Complex legacy certificate accepted by import despite unusual/legacy constructs.
- **Important symbols/config:** No `.err` file; expected success (`0`).
- **Dependencies:** Broad extension parser coverage (many OIDs, policy text blobs, AIA/CDP-like data).
- **Integration role:** Regression guard for permissive compatibility path and extension decoding resilience.
- **Risks:** Contains odd/public-key decoding issues in OpenSSL output; GnuTLS behavior may diverge by parser strictness.
- **Study notes:** Valuable for “accept-but-don’t-crash” behavior with messy real-world cert encoding.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert5.der`
- **Purpose:** Certificate with malformed SAN content and unusual empty DN fields.
- **Important symbols/config:** Paired with `cert5.der.err` expecting `-62` (`GNUTLS_E_X509_UNKNOWN_SAN`).
- **Dependencies:** SAN extension parser/validator; URI/email SAN decoding.
- **Integration role:** Ensures malformed/unknown SAN forms return controlled X.509 error, not parser crash.
- **Risks:** Mixed anomalies (bad key material + SAN issues) can make root cause ambiguous.
- **Study notes:** SAN-focused negative test; useful for extension-specific hardening.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert5.der.err`
- **Purpose:** Expected error oracle for `cert5.der`.
- **Important symbols/config:** `-62` maps to `GNUTLS_E_X509_UNKNOWN_SAN`.
- **Dependencies:** X.509 extension error mapping.
- **Integration role:** Pins expected failure to SAN handling path.
- **Risks:** If parser starts failing earlier for a different reason, this exact-code assertion will fail.
- **Study notes:** Distinguishes semantic extension failure from raw DER parse failure.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert6.der`
- **Purpose:** Minimal malformed DER blob to trigger generic certificate parsing failure.
- **Important symbols/config:** Paired with `cert6.der.err` expecting `-43` (`GNUTLS_E_CERTIFICATE_ERROR`).
- **Dependencies:** Top-level certificate parse and structural validation logic.
- **Integration role:** Regression check for safe handling of very malformed tiny inputs.
- **Risks:** Tiny fixture may be sensitive to parser implementation details; can flip between generic and specific errors.
- **Study notes:** Useful “smoke” malformed cert case distinct from `ASN1_DER_ERROR` expectations.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert6.der.err`
- **Purpose:** Expected error oracle for `cert6.der`.
- **Important symbols/config:** `-43` (`GNUTLS_E_CERTIFICATE_ERROR`).
- **Dependencies:** Certificate-level error reporting.
- **Integration role:** Enforces stable classification for this malformed sample.
- **Risks:** Same numeric brittleness risk as other `.err` files.
- **Study notes:** Represents a broader certificate parse failure bucket.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert7.der`
- **Purpose:** Nontrivial ECDSA cert with non-ASCII subject/issuer data and unusual algorithm/OID presentation.
- **Important symbols/config:** No `.err`; expected success (`0`).
- **Dependencies:** UTF-8/ASN.1 string decoding, EC algorithm/OID handling, policy/AIA/CDP extension parsing.
- **Integration role:** Regression against crashes or rejects from complex localized metadata.
- **Risks:** Algorithm/OID oddities may parse differently across crypto backends.
- **Study notes:** Good fixture for internationalization plus extension-rich parsing.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert8.der`
- **Purpose:** RSA CA-like certificate with contradictory constraints (e.g., keyCertSign present but `CA:FALSE`).
- **Important symbols/config:** No `.err`; expected success (`0`) for import stage.
- **Dependencies:** BasicConstraints/KeyUsage decoding and tolerance at import time.
- **Integration role:** Confirms import path parses odd-but-encodable certs without crashing.
- **Risks:** Semantic inconsistency may later fail validation; import-only tests can mask that distinction.
- **Study notes:** Useful to separate parse robustness from trust/path-validation correctness.

### FILE: `sources/security/gnutls/tests/certs-interesting/cert9.der`
- **Purpose:** RSA-PSS-signed certificate with AD-style extensions and empty subject DN.
- **Important symbols/config:** No `.err`; expected success (`0`).
- **Dependencies:** RSASSA-PSS signature algorithm parameter parsing, Microsoft/LDAP extension OIDs.
- **Integration role:** Regression for compatibility with enterprise PKI encodings.
- **Risks:** Legacy/interoperability edge cases (PSS params, nonstandard extension payloads) can regress silently.
- **Study notes:** Strong corpus member for algorithm-parameter and extension interoperability paths.

