# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/cabf_br/lint_subject_public_key_info_improper_algorithm_object_identifier_encoding.go

Source group: `group-034078-5a1ae1c8c8a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `lint_subject_contains_reserved_ip.go`
- Purpose: Registers lint `e_subject_contains_reserved_ip` to enforce CABF BR 7.1.4.2.1 by rejecting certs whose Subject CN is a reserved IP address after the reserved-IP cutoff date.
- Important symbols/config:
  - `subjectReservedIP` implements `lint.LintInterface`.
  - `CheckApplies`: `c.NotAfter.After(util.NoReservedIP)` gates by expiry date.
  - `Execute`: `net.ParseIP(c.Subject.CommonName)` + `util.IsIANAReserved(ip)` => `lint.Error`, else `lint.Pass`.
  - Registered with `EffectiveDate: util.CABEffectiveDate`.
- Dependencies:
  - Go `net` for IP parsing.
  - `zcrypto/x509` certificate model.
  - `zlint/lint` framework and `zlint/util` policy helpers/dates.
- Integration role: One BR policy check in the CABF BR lint pack; run by zlint registry during cert evaluation.
- Risks:
  - Only checks `Subject.CommonName`, not SAN IP entries (handled elsewhere).
  - Behavior depends on `util.NoReservedIP` semantics/date naming consistency.
- Study notes:
  - Compare with SAN reserved-IP/internal-name lints to verify full BR coverage and no duplicate findings.

## `lint_subject_country_not_iso.go`
- Purpose: Registers `e_subject_country_not_iso`; validates each Subject country value is a 2-letter ISO 3166-1 code (or accepted special code per util logic).
- Important symbols/config:
  - `countryNotIso` lint type.
  - `CheckApplies` always `true`.
  - `Execute`: iterates `c.Subject.Country`, normalizes with `strings.ToUpper`, checks `util.IsISOCountryCode`, emits `lint.Error` on first invalid value.
- Dependencies:
  - Go `strings`.
  - `zcrypto/x509`, `zlint/lint`, `zlint/util`.
- Integration role: Subject DN normalization/compliance check in CABF BR subject-field validations.
- Risks:
  - If Subject has no country, this lint passes; required-field presence must be enforced by separate lint.
  - Validity is tightly coupled to `util.IsISOCountryCode` data set and handling of `XX`.
- Study notes:
  - Verify companion lint exists for “country field required” to cover BR requirement end-to-end.

## `lint_subject_public_key_info_improper_algorithm_object_identifier_encoding.go`
- Purpose: Registers `e_algorithm_identifier_improper_encoding`; enforces exact DER encoding bytes for SPKI AlgorithmIdentifier per BR 7.1.3.1 (RSA, P-256, P-384, P-521).
- Important symbols/config:
  - `allowedPublicKeyEncodings` hardcodes 4 accepted byte sequences.
  - `CheckApplies` always `true`.
  - `Execute`:
    - `util.GetPublicKeyAidEncoded(c)` extracts raw encoded AlgorithmIdentifier.
    - Exact `bytes.Equal` match required; else `lint.Error` with hex details.
    - Parse failure returns `lint.Fatal`.
  - Effective date `util.CABFBRs_1_7_1_Date`.
- Dependencies:
  - Go `bytes`, `encoding/hex`, `fmt`.
  - `zcrypto/x509`, `zlint/lint`, `zlint/util`.
- Integration role: Strict wire-encoding conformance lint, not just algorithm semantic correctness.
- Risks:
  - Intentional strictness may flag otherwise interoperable non-canonical encodings.
  - Future algorithm/key type expansion requires updating hardcoded allowlist.
- Study notes:
  - Cross-check with key-type/size lints; this one validates DER form, not cryptographic strength.

## `lint_underscore_not_permissible_in_dnsname.go`
- Purpose: Registers `e_underscore_not_permissible_in_dnsname`; forbids `_` in DNS SAN names after underscore sunset effective date.
- Important symbols/config:
  - `UnderscoreNotPermissibleInDNSName` lint type.
  - Applies only to subscriber certs with DNS SANs: `util.IsSubscriberCert(c) && util.DNSNamesExist(c)`.
  - `Execute`: scans `c.DNSNames`, errors on first name containing `_`, includes offending DNS label in details.
  - Effective date `util.CABFBRs_1_6_2_UnderscorePermissibilitySunsetDate`.
- Dependencies:
  - Go `strings`, `fmt`.
  - `zcrypto/x509`, `zlint/lint`, `zlint/util`.
- Integration role: SAN hostname syntax policy check aligned to CABF underscore deprecation.
- Risks:
  - Simple substring check does not distinguish SRV-like/internal conventions; this is policy-driven and intentionally strict.
  - Only SAN DNSNames checked, not CN hostname text.
- Study notes:
  - Confirm interaction with wildcard/IDN lints to understand aggregate hostname validation behavior.

## `lint_w_sub_ca_aia_missing.go`
- Purpose: Registers warning lint `w_sub_ca_aia_missing`; subordinate CA certificates should include AIA extension per BR 7.1.2.2 guidance.
- Important symbols/config:
  - `caAiaShouldNotBeMissing` lint type.
  - Applies to non-root CA certs: `util.IsCACert(c) && !util.IsRootCA(c)`.
  - `Execute`: `util.IsExtInCert(c, util.AiaOID)` => `Pass`; missing => `Warn` (not error, matching SHOULD requirement).
  - Effective date `util.CABFBRs_1_7_1_Date`.
- Dependencies:
  - `zcrypto/x509`, `zlint/lint`, `zlint/util`.
- Integration role: Advisory BR compliance signal for CA-chain metadata completeness.
- Risks:
  - Checks only extension presence; does not validate AIA criticality, URI scheme, or accessMethod contents.
  - Could under-report malformed-but-present AIA.
- Study notes:
  - Look for companion lints validating AIA structure/content to complete BR 7.1.2.2 coverage.

