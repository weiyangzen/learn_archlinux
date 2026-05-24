# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/cabf_ev/lint_onion_subject_validity_time_too_large.go

Source group: `group-034079-aafe00b4ce52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `lint_ev_business_category_missing.go`
- **Purpose:** Defines EV lint `e_ev_business_category_missing`; enforces that EV subscriber cert subjects include `businessCategory` (EVGs 9.2.3).
- **Important symbols/configuration:** `evNoBiz`; `CheckApplies` requires `util.IsEV(...)` and `util.IsSubscriberCert(c)`; `Execute` checks `util.TypeInName(&c.Subject, util.BusinessOID)`; `EffectiveDate: util.ZeroDate`.
- **Dependencies:** `zcrypto/x509` cert model; zlint `lint` framework; `util` EV/subscriber/OID helpers.
- **Integration role:** Registered in `init()` and auto-discovered by zlint’s CABF EV lint set.
- **Risks:** Binary pass/error only; no details in error path, so debugging missing attribute source is limited.
- **Study notes:** Pattern is shared by several “subject field missing” EV lints: narrow applicability + OID presence test.

### `lint_ev_country_name_missing.go`
- **Purpose:** Defines `e_ev_country_name_missing`; requires `countryName` in EV subscriber subject (EVGs 9.2.4).
- **Important symbols/configuration:** `evCountryMissing`; `Execute` uses `util.CountryNameOID`; `EffectiveDate: util.ZeroDate`.
- **Dependencies:** Same trio: `x509`, zlint `lint`, zlint `util`.
- **Integration role:** `init()` registration into CABF EV guideline source bucket.
- **Risks:** Same minimal diagnostics (error without details).
- **Study notes:** Directly parallel to business/organization-name lints; good reference for adding additional required-subject-attribute checks.

### `lint_ev_not_wildcard.go`
- **Purpose:** Defines `e_ev_not_wildcard`; forbids wildcard names in EV certs except `.onion` suffixes (EVG 1.7.8 §9.8.1).
- **Important symbols/configuration:** `EvNotWildCard`; `EffectiveDate: util.OnionOnlyEVDate`; scans SAN DNS + subject CN via `GetParsedDNSNames(false)` and `GetParsedSubjectCommonName(false)`; wildcard detection via `strings.Contains("*")`; exemption via `strings.HasSuffix(..., util.OnionTLD)`.
- **Dependencies:** `fmt`, `strings`, `x509`, zlint `lint`, zlint `util`.
- **Integration role:** Central EV name-policy check for wildcard constraints, with detailed error message including offending domain.
- **Risks:** Wildcard detection is simple substring-based; unusual strings containing `*` may be treated as wildcard even if structurally odd.
- **Study notes:** Unlike most files here, this lint does not require `IsSubscriberCert`; applicability is any EV cert.

### `lint_ev_organization_id_missing.go`
- **Purpose:** Defines `e_ev_organization_id_missing`; if `subject:organizationIdentifier` exists in EV cert, required CABF organizationIdentifier extension must also exist (EVG v1.7.0 §9.8.2).
- **Important symbols/configuration:** `evOrgIdExtMissing`; `EffectiveDate: util.CABFEV_9_8_2`; applies when `IsEV` and `len(c.Subject.OrganizationIDs) > 0`; checks `util.IsExtInCert(c, util.CabfExtensionOrganizationIdentifier)`.
- **Dependencies:** `x509`, zlint `lint`, zlint `util`.
- **Integration role:** Cross-field consistency enforcement between subject DN and dedicated CABF extension.
- **Risks:** Depends on parser populating `Subject.OrganizationIDs` correctly; false negatives possible if parsing behavior changes.
- **Study notes:** Good example of conditional requirement lint (requirement triggered only when another field is present).

### `lint_ev_organization_name_missing.go`
- **Purpose:** Defines `e_ev_organization_name_missing`; requires `organizationName` in EV subscriber subject (EVGs 9.2.1).
- **Important symbols/configuration:** `evOrgMissing`; uses `util.OrganizationNameOID`; `EffectiveDate: util.ZeroDate`.
- **Dependencies:** `x509`, zlint `lint`, zlint `util`.
- **Integration role:** Baseline EV subject-identity completeness check.
- **Risks:** No detail text on failure.
- **Study notes:** Same implementation template as country/businessCategory missing lints.

### `lint_ev_san_ip_address_present.go`
- **Purpose:** Defines `e_ev_san_ip_address_present`; enforces EV SAN contains only DNSName types (no IP SANs) per EVG 1.7.8 §9.8.1.
- **Important symbols/configuration:** `EvSanIpAddressPresent`; applies to EV via `util.IsEV`; fails when `len(c.IPAddresses) > 0`; `EffectiveDate: util.ZeroDate`.
- **Dependencies:** `x509`, zlint `lint`, zlint `util`.
- **Integration role:** EV SAN content-type restriction check.
- **Risks:** Only checks IP SAN presence; other non-DNS SAN types are not assessed in this specific lint.
- **Study notes:** Clean single-condition lint; useful for understanding SAN-type-specific enforcement scope.

### `lint_ev_serial_number_missing.go`
- **Purpose:** Defines `e_ev_serial_number_missing`; requires subject `serialNumber` in EV subscriber certs (EVGs 9.2.6).
- **Important symbols/configuration:** `evSNMissing`; applies to EV subscriber certs; checks `len(c.Subject.SerialNumber) == 0`; `EffectiveDate: util.ZeroDate`.
- **Dependencies:** `x509`, zlint `lint`, zlint `util`.
- **Integration role:** Another EV subject mandatory-attribute validator.
- **Risks:** String-length check only; does not validate format/content of serialNumber.
- **Study notes:** Distinct from `TypeInName` pattern because serialNumber is read from parsed subject field directly.

### `lint_ev_valid_time_too_long.go`
- **Purpose:** Defines `e_ev_valid_time_too_long`; enforces historic EV max validity of 27 months (pre-825-day transition context).
- **Important symbols/configuration:** `evValidTooLong`; applies only when `c.NotBefore.Before(util.SubCert825Days)` plus subscriber + EV; fails if `NotBefore + 27 months < NotAfter`; `EffectiveDate: util.ZeroDate`.
- **Dependencies:** `x509`, zlint `lint`, zlint `util`.
- **Integration role:** Time-bounded policy lint preserving historical rules before later CABF validity regime.
- **Risks:** Boundary logic relies on date constants and `AddDate` calendar arithmetic; edge cases around exact cutoff instants/timezones depend on cert time normalization upstream.
- **Study notes:** Important example of policy-era gating in `CheckApplies`, not just in registration `EffectiveDate`.

### `lint_onion_subject_validity_time_too_large.go`
- **Purpose:** Defines `e_onion_subject_validity_time_too_large`; certs with `.onion` subject names must not exceed 15 months validity (EVGs Appendix F / Ballot 144).
- **Important symbols/configuration:** `maxOnionValidityMonths = 15`; `torValidityTooLarge`; `EffectiveDate: util.OnionOnlyEVDate`; applies when subscriber cert and `util.CertificateSubjInTLD(c, util.OnionTLD)`; fails if `NotBefore + 15 months < NotAfter`.
- **Dependencies:** `fmt`, `x509`, zlint `lint`, zlint `util`.
- **Integration role:** Special-case `.onion` validity constraint complementing broader EV validity/wildcard checks.
- **Risks:** Subject-in-TLD detection is delegated to util helper; behavior depends on that helper’s treatment of SAN/CN parsing and malformed names.
- **Study notes:** Scope is subscriber + `.onion` subject, not explicitly EV-only in `CheckApplies`; EV guideline source plus onion effective date controls intended applicability context.

