# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/mozilla/lint_mp_modulus_must_be_2048_bits_or_more.go

Source group: `group-034082-ee3782832ce2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `lint_e_prohibit_dsa_usage.go`
- **Purpose:** Registers Mozilla-policy lint `e_prohibit_dsa_usage` to forbid DSA public keys in certs.
- **Important symbols/config:** `prohibitDSAUsage`; `CheckApplies` always `true`; `Execute` errors when `c.PublicKeyAlgorithm == x509.DSA`; effective date `util.MozillaPolicy241Date`.
- **Dependencies:** `zcrypto/x509` for key algorithm enum; `lint` framework for registration/results; `util` for policy date.
- **Integration role:** Global guardrail lint in Mozilla profile; runs on all certs and enforces algorithm allowlist indirectly by rejecting DSA.
- **Risks/limitations:** Only checks public key algorithm, not signature algorithm; assumes parser sets `PublicKeyAlgorithm` correctly.
- **Study notes:** Simple pattern for hard-fail policy checks (`CheckApplies` broad + single predicate in `Execute`).

### `lint_mp_allowed_eku.go`
- **Purpose:** Mozilla Section 5.3 lint for SubCA EKU constraints (`n_mp_allowed_eku`).
- **Important symbols/config:** `allowedEKU`; applies via `util.IsSubCA(c)`; flags when no EKU, `ExtKeyUsageAny`, or both `EmailProtection` and `ServerAuth`; effective date fixed to `2019-01-01 UTC`; returns `lint.Notice`.
- **Dependencies:** `x509` EKU constants; `util.IsSubCA` and `util.HasEKU`; `lint` registration/statuses.
- **Integration role:** Intermediate-cert policy hygiene check; intentionally non-fatal to avoid false positives around cross-certs.
- **Risks/limitations:** Known scope gap (TODO + linked issue): cannot distinguish cross-certs sharing root private key; should be `Error` once scope is refined.
- **Study notes:** Good example of policy-vs-implementability tradeoff encoded as status downgrade (`Notice`).

### `lint_mp_authority_key_identifier_correct.go`
- **Purpose:** Enforces Mozilla prohibition on AKI containing both keyIdentifier and issuer/serial tuple.
- **Important symbols/config:** Local ASN.1 struct `keyIdentifier`; lint `e_mp_authority_key_identifier_correct`; applies only if AKI extension present (`util.AuthkeyOID`).
- **Dependencies:** `asn1.Unmarshal` from `zcrypto/encoding/asn1`; `util.GetExtFromCert`/`IsExtInCert`; `lint` statuses (`Fatal`, `Error`, `Pass`).
- **Integration role:** Extension-encoding correctness check in Mozilla lint set.
- **Risks/limitations:** Uses `AuthorityCertIssuer.Bytes` presence as proxy; does not separately validate serial-field consistency; malformed ASN.1 becomes `Fatal`.
- **Study notes:** Illustrates extension-level decoding flow: fetch OID extension -> unmarshal -> semantic validation.

### `lint_mp_ecdsa_pub_key_encoding_correct.go`
- **Purpose:** Enforces exact DER `AlgorithmIdentifier` encoding for ECDSA SPKI (P-256/P-384 only).
- **Important symbols/config:** `acceptedAlgIDEncodingsDER` hardcoded byte arrays; applies when `PublicKeyAlgorithm == x509.ECDSA`; uses `util.GetPublicKeyAidEncoded`.
- **Dependencies:** `bytes.Equal`, `hex`/`fmt` for diagnostics; `util` extraction helper; `lint`.
- **Integration role:** Strict byte-level conformance check for Mozilla Section 5.1.2 and RFC-style encoding requirements.
- **Risks/limitations:** Explicitly excludes other curves/encodings; any parser/normalization mismatch in helper may cause false failures.
- **Study notes:** Pattern is exact DER whitelist rather than semantic ASN.1 comparison.

### `lint_mp_ecdsa_signature_encoding_correct.go`
- **Purpose:** Validates ECDSA signature AlgorithmIdentifier encoding consistency with inferred signing key class (P-256 vs P-384).
- **Important symbols/config:** Applies to ECDSA signature algorithms including SHA224 OID; uses signature byte-length heuristic (`<=72` for P-256, `<=104` for P-384); reads TBS signatureAlgorithm via `util.GetSignatureAlgorithmInTBSEncoded`.
- **Dependencies:** `x509` signature enums/OID; `util` OID constant and extractor; `bytes`/`hex`/`fmt`; `lint`.
- **Integration role:** Mozilla Section 5.1.2 enforcement where issuer key is not directly available in this lint context.
- **Risks/limitations:** Heuristic inference by signature length can be brittle; assumes only P-256/P-384 ecosystem (as comment states); unsupported lengths always error.
- **Study notes:** Important cross-lint coupling: relies on other lints to constrain allowed curves.

### `lint_mp_exponent_cannot_be_one.go`
- **Purpose:** Rejects RSA public keys with exponent `1` per Mozilla forbidden practices.
- **Important symbols/config:** `CheckApplies` for RSA only; type assertion `c.PublicKey.(*rsa.PublicKey)`; `pubKey.E == 1` => `Error`; effective date `util.MozillaPolicy24Date`.
- **Dependencies:** Go `crypto/rsa`; `zcrypto/x509`; `lint`; `util`.
- **Integration role:** Basic RSA key sanity lint in Mozilla profile.
- **Risks/limitations:** Only checks exponent-equals-one case (policy example), not broader exponent policy (oddness/min/max).
- **Study notes:** Uses `Fatal` when cert metadata says RSA but concrete key type assertion fails.

### `lint_mp_modulus_must_be_2048_bits_or_more.go`
- **Purpose:** Enforces RSA modulus minimum size of 2048 bits.
- **Important symbols/config:** RSA-only apply; `pubKey.N.BitLen() < 2048` => `Error`; effective date `util.MozillaPolicy24Date`.
- **Dependencies:** `crypto/rsa`, `x509`, `lint`, `util`.
- **Integration role:** Core Mozilla algorithm-strength check for RSA keys.
- **Risks/limitations:** Checks lower bound only; divisibility-by-8 is intentionally split into another lint.
- **Study notes:** Designed as composable single-responsibility lint paired with modulus divisibility check.

### `lint_mp_modulus_must_be_divisible_by_8.go`
- **Purpose:** Enforces RSA modulus bit length divisibility by 8.
- **Important symbols/config:** RSA-only apply; `pubKey.N.BitLen() % 8 != 0` => `Error`; effective date `util.MozillaPolicy24Date`.
- **Dependencies:** `crypto/rsa`, `x509`, `lint`, `util`.
- **Integration role:** Complements minimum-size lint to fully model Mozilla Section 5.1 RSA modulus constraints.
- **Risks/limitations:** Independent lint means consumers must run full set to capture all RSA modulus rules.
- **Study notes:** Same implementation template as other RSA key-property lints, useful for adding future numeric constraints.

### `lint_mp_pss_parameters_encoding_correct.go`
- **Purpose:** Validates RSASSA-PSS signature AlgorithmIdentifier parameters against exact allowed DER encodings (SHA-256/384/512 profiles).
- **Important symbols/config:** Lint name `e_mp_rsassa-pss_parameters_encoding_in_signature_algorithm_correct`; `RSASSAPSSAlgorithmIDToDER` whitelist (3 encodings); applies when `SignatureAlgorithmOID == util.OidRSASSAPSS`.
- **Dependencies:** `util.GetSignatureAlgorithmInTBSEncoded`; `bytes` compare; `hex`/`fmt` diagnostics; `lint`.
- **Integration role:** Strict Mozilla Section 5.1.1 PSS parameter conformance enforcement.
- **Risks/limitations:** Byte-exact policy may reject semantically equivalent but differently encoded forms; only three parameter sets are accepted.
- **Study notes:** Encodes cryptographic profile policy as immutable DER fixtures, easy to audit but rigid.

### `lint_mp_rsassa-pss_in_spki.go`
- **Purpose:** Prohibits `id-RSASSA-PSS` OID in SubjectPublicKeyInfo algorithm field.
- **Important symbols/config:** `CheckApplies` always `true`; reads SPKI OID via `util.GetPublicKeyOID`; errors if equals `util.OidRSASSAPSS`; effective date `util.MozillaPolicy27Date`.
- **Dependencies:** `util` OID extraction/constants; `x509`; `lint`; `fmt`.
- **Integration role:** Mozilla Section 5.1.1 structural rule ensuring RSA keys in SPKI are not represented with PSS OID.
- **Risks/limitations:** Depends entirely on helper OID extraction correctness; parser errors reported as `Error` (not `Fatal`).
- **Study notes:** Another global “always-run” lint, but focused on SPKI algorithm identifier misuse rather than key material.

