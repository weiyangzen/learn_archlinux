# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_ian_dns_name_includes_null_char.go

Source group: `group-034080-107da2560cc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_ian_bare_wildcard.go`
- **Purpose:** Community lint `e_ian_bare_wildcard` rejects issuerAltName DNS entries ending in `*`.
- **Key symbols/config:** `brIANBareWildcard`, `CheckApplies` on `IssuerAlternateNameOID`, `Execute` checks `c.IANDNSNames` with `strings.HasSuffix`.
- **Dependencies:** `zcrypto/x509`, `zlint/lint`, `zlint/util`, stdlib `strings`.
- **Integration role:** Runs in zlint registry at init; contributes an **Error** finding for malformed IAN wildcard form.
- **Risks/study notes:** Suffix check is broad (`foo*` also fails), and only inspects parsed `IANDNSNames`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_ian_dns_name_includes_null_char.go`
- **Purpose:** `e_ian_dns_name_includes_null_char` enforces no NUL byte in IAN DNS names.
- **Key symbols/config:** `IANDNSNull`, byte-wise scan of each `dns[i] == 0`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** IAN-focused encoding hygiene check; returns **Error** on first hit.
- **Risks/study notes:** Byte-level check is straightforward and ASCII-safe; no normalization/canonicalization logic.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_ian_dns_name_starts_with_period.go`
- **Purpose:** `e_ian_dns_name_starts_with_period` rejects IAN DNS names starting with `.`.
- **Key symbols/config:** `IANDNSPeriod`, `strings.HasPrefix(dns, ".")`.
- **Dependencies:** `strings`, `x509`, `lint`, `util`.
- **Integration role:** Fast syntax sanity check for IAN DNS labels.
- **Risks/study notes:** Minimal rule; does not validate full DNS grammar.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_ian_iana_pub_suffix_empty.go`
- **Purpose:** `w_ian_iana_pub_suffix_empty` warns on likely bare public suffixes in IAN DNS names.
- **Key symbols/config:** `IANPubSuffix`, warns if `len(strings.Split(dns, ".")) < 3`.
- **Dependencies:** `strings`, `x509`, `lint`, `util`.
- **Integration role:** Heuristic policy signal (**Warn**) rather than strict RFC failure.
- **Risks/study notes:** Very coarse heuristic; can flag many normal 2-label domains (false positives).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_ian_wildcard_not_first.go`
- **Purpose:** `e_ian_wildcard_not_first` requires wildcard only in first position for IAN DNS names.
- **Key symbols/config:** `brIANWildcardFirst`; loop from index `1` and fail on any `'*'`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** Enforces wildcard placement convention with **Error** severity.
- **Risks/study notes:** Byte-index rule, not label-aware parsing; catches any later `*` regardless of context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_is_redacted_cert.go`
- **Purpose:** `n_contains_redacted_dnsname` detects CT-redaction style names like `?.example.com` (or `*.?.example.com`).
- **Key symbols/config:** `DNSNameRedacted`, helper `isRedactedCertificate` using `util.RemovePrependedWildcard` + `HasPrefix("?.")`, applies only to `util.IsSubscriberCert`.
- **Dependencies:** `strings`, `x509`, `lint`, `util`.
- **Integration role:** Emits **Notice** for informational classification, not policy failure.
- **Risks/study notes:** Only simple prefix pattern; draft citation is old and may not reflect current redaction practice.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_issuer_dn_leading_whitespace.go`
- **Purpose:** `w_issuer_dn_leading_whitespace` warns if issuer RDN attribute values have leading whitespace.
- **Key symbols/config:** `IssuerDNLeadingSpace`, `util.CheckRDNSequenceWhiteSpace(c.RawIssuer)` -> `leading`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** DN encoding quality lint across all certs.
- **Risks/study notes:** ASN.1 parse failures return **Fatal**, which can mask content-level findings.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_issuer_dn_trailing_whitespace.go`
- **Purpose:** `w_issuer_dn_trailing_whitespace` mirrors leading-space lint for trailing whitespace.
- **Key symbols/config:** `IssuerDNTrailingSpace`, uses `trailing` result from `CheckRDNSequenceWhiteSpace`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** Issuer DN normalization hygiene.
- **Risks/study notes:** Same fatal-on-parse-error behavior as leading variant.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_issuer_multiple_rdn.go`
- **Purpose:** `w_multiple_issuer_rdn` warns when an issuer RDN set contains multiple attributes.
- **Key symbols/config:** `IssuerRDNHasMultipleAttribute`, ASN.1 unmarshal of `c.RawIssuer` into `pkix.RDNSequence`, `len(rdn) > 1`.
- **Dependencies:** `zcrypto/encoding/asn1`, `zcrypto/x509/pkix`, `x509`, `lint`, `util`.
- **Integration role:** Structural DN style check (non-fatal preference).
- **Risks/study notes:** Multi-valued RDNs are legal; lint encodes ecosystem preference, not strict invalidity.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_rsa_exp_negative.go`
- **Purpose:** `e_rsa_exp_negative` asserts RSA public exponent is positive.
- **Key symbols/config:** `rsaExpNegative`, applies only when key asserts to `*rsa.PublicKey` and algorithm is RSA, checks `key.E < 0`.
- **Dependencies:** stdlib `crypto/rsa`, `x509`, `lint`, `util`.
- **Integration role:** Defensive RSA key sanity check.
- **Risks/study notes:** Likely rarely trigger in Go parsing pipeline; mostly guards malformed/internal states.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_rsa_fermat_factorization.go`
- **Purpose:** `e_rsa_fermat_factorization` detects RSA moduli with overly close primes (Fermat-factorable).
- **Key symbols/config:** `fermatFactorization{Rounds int}` default `100`; `Configure()` exposes tunable rounds; `checkPrimeFactorsTooClose`.
- **Dependencies:** `crypto/rsa`, `math/big`, `fmt`, `x509`, `lint`, `util`.
- **Integration role:** Cryptographic strength lint; emits **Error** with factor details when vulnerable.
- **Risks/study notes:** Runtime cost scales with `Rounds` and corpus size; details string includes recovered factors (public but verbose/sensitive in logs).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_rsa_no_public_key.go`
- **Purpose:** `e_rsa_no_public_key` ensures RSA algorithm certs have parseable `*rsa.PublicKey`.
- **Key symbols/config:** `rsaParsedPubKeyExist`, applies when `PublicKeyAlgorithm == x509.RSA`, type assertion in `Execute`.
- **Dependencies:** `crypto/rsa`, `x509`, `lint`, `util`.
- **Integration role:** Consistency check between declared algorithm and parsed key object.
- **Risks/study notes:** Important for parser mismatch/corrupt cert edge cases.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_san_bare_wildcard.go`
- **Purpose:** `e_san_bare_wildcard` rejects SAN DNS names ending in `*`.
- **Key symbols/config:** `brSANBareWildcard`, applies on `SubjectAlternateNameOID`, iterates `c.DNSNames`.
- **Dependencies:** `strings`, `x509`, `lint`, `util`.
- **Integration role:** SAN-side counterpart to IAN wildcard sanity rule.
- **Risks/study notes:** Suffix check may over-match malformed-but-non-wildcard strings.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_san_dns_name_duplicate.go`
- **Purpose:** `n_san_dns_name_duplicate` reports duplicate SAN DNS entries.
- **Key symbols/config:** `SANDNSDuplicate`, lowercase normalization via `strings.ToLower`, map-based dedupe.
- **Dependencies:** `strings`, `x509`, `lint`, `util`.
- **Integration role:** Quality/cleanup signal (**Notice**) for redundant SAN entries.
- **Risks/study notes:** Case-insensitive only; no punycode/IDNA canonical equivalence checks.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_san_dns_name_includes_null_char.go`
- **Purpose:** `e_san_dns_name_includes_null_char` blocks NUL bytes in SAN DNS names.
- **Key symbols/config:** `SANDNSNull`, byte loop with `dns[i] == 0`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** Basic unsafe-character hard fail on SAN names.
- **Risks/study notes:** Simple and deterministic; first offending entry short-circuits.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_san_dns_name_starts_with_period.go`
- **Purpose:** `e_san_dns_name_starts_with_period` rejects SAN DNS names starting with dot.
- **Key symbols/config:** `SANDNSPeriod`, `strings.HasPrefix`.
- **Dependencies:** `strings`, `x509`, `lint`, `util`.
- **Integration role:** SAN syntax hygiene error lint.
- **Risks/study notes:** Does not inspect other malformed label patterns.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_san_iana_pub_suffix_empty.go`
- **Purpose:** `n_san_iana_pub_suffix_empty` notices SAN names that are bare public suffixes.
- **Key symbols/config:** `pubSuffix`; uses `c.GetParsedDNSNames(false)` and detects parse errors ending with `"is a suffix"`; reports count and names.
- **Dependencies:** `fmt`, `strings`, `x509`, `lint`, `util`.
- **Integration role:** Higher-fidelity public-suffix check than simple label counting; informational severity.
- **Risks/study notes:** Relies on parse error string matching (fragile to upstream message changes).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_san_wildcard_not_first.go`
- **Purpose:** `e_san_wildcard_not_first` enforces wildcard appears only at first position in SAN DNS names.
- **Key symbols/config:** `SANWildCardFirst`, scans bytes from index `1` for `'*'`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** SAN wildcard placement hard-fail rule.
- **Risks/study notes:** Byte-position heuristic, not label-token parsing.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_subject_dn_leading_whitespace.go`
- **Purpose:** `w_subject_dn_leading_whitespace` warns on leading whitespace in subject RDN values.
- **Key symbols/config:** `SubjectDNLeadingSpace`, `CheckRDNSequenceWhiteSpace(c.RawSubject)` -> `leading`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** Subject DN formatting hygiene for all certs.
- **Risks/study notes:** Parse issues become **Fatal** instead of warning.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_subject_dn_trailing_whitespace.go`
- **Purpose:** `w_subject_dn_trailing_whitespace` warns on trailing whitespace in subject RDN values.
- **Key symbols/config:** `SubjectDNTrailingSpace`, `CheckRDNSequenceWhiteSpace` -> `trailing`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** Companion trailing-space subject DN lint.
- **Risks/study notes:** Same fatal parse dependency as leading variant.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_subject_multiple_rdn.go`
- **Purpose:** `n_multiple_subject_rdn` notices multi-attribute subject RDN sets.
- **Key symbols/config:** `SubjectRDNHasMultipleAttribute`, ASN.1 unmarshal `c.RawSubject` into `pkix.RDNSequence`, test `len(rdn) > 1`.
- **Dependencies:** `zcrypto/encoding/asn1`, `zcrypto/x509/pkix`, `x509`, `lint`, `util`.
- **Integration role:** Structural/profile conformance hint for subject naming.
- **Risks/study notes:** Multi-valued RDN is legal; this is ecosystem guidance, not strict invalid cert detection.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/community/lint_validity_time_not_positive.go`
- **Purpose:** `e_validity_time_not_positive` checks certificate validity interval direction.
- **Key symbols/config:** `validityNegative`, fails when `c.NotBefore.After(c.NotAfter)`.
- **Dependencies:** `x509`, `lint`, `util`.
- **Integration role:** Core temporal sanity check across all certs.
- **Risks/study notes:** Equal timestamps pass even though description says “positive” (strictly positive duration would require `>=` check).

