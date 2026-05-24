# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/apple/lint_e_server_cert_valid_time_longer_than_398_days.go

Source group: `group-034076-db3428d448d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/apple/lint_ct_sct_policy_count_unsatisfied.go`
- **Purpose**: Apple-policy lint (`w_ct_sct_policy_count_unsatisfied`) that checks whether a subscriber end-entity cert has enough **embedded** SCTs from distinct CT logs based on cert lifetime.
- **Important symbols/configuration**:
  - `type sctPolicyCount struct{}`
  - `init()` registers lint with:
    - `Source: lint.AppleRootStorePolicy`
    - `EffectiveDate: util.AppleCTPolicyDate`
    - `Citation: HT205280`
  - `CheckApplies`: only subscriber certs and excludes precerts (`!util.IsExtInCert(...CtPoisonOID)`).
  - `Execute`:
    - Computes required SCT count via `appleCTPolicyExpectedSCTs`.
    - Counts unique logs using `map[ct.SHA256Hash]*ct.SignedCertificateTimestamp`.
    - Returns `lint.Notice` (not Error/Warn) when insufficient.
  - `appleCTPolicyExpectedSCTs`: threshold table by `NotBefore + {15,27,39} months` -> `{2,3,4}`, else `5`.
- **Dependencies**:
  - `zcrypto/x509` certificate model and embedded SCT list.
  - `zcrypto/x509/ct` SCT/log ID types.
  - `zlint/v3/lint` registration + result statuses.
  - `zlint/v3/util` cert-type and extension helpers.
- **Integration role**: Policy-oriented, advisory CT coverage check within Apple lint set; contributes non-fatal signal during certificate audits.
- **Risks/limitations**:
  - Intentionally ignores OCSP-delivered SCTs.
  - Does not validate SCT signatures or Apple log trust set.
  - Uses month arithmetic from `NotBefore`; edge boundary interpretation depends on `time.AddDate`/`Before`.
- **Study notes**:
  - This lint is conservative and informational by design (`Notice`).
  - Useful companion to stricter CT/policy lints, not a standalone compliance verdict.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/apple/lint_e_server_cert_valid_time_longer_than_398_days.go`
- **Purpose**: Enforces Apple hard cap: TLS server certs issued on/after policy date must not exceed 398 days validity (`e_tls_server_cert_valid_time_longer_than_398_days`).
- **Important symbols/configuration**:
  - `type serverCertValidityTooLong struct{}`
  - Registration:
    - `EffectiveDate: util.AppleReducedLifetimeDate`
    - `Citation: HT211025`
    - `Source: lint.AppleRootStorePolicy`
  - `CheckApplies`: `util.IsServerAuthCert(c) && !c.IsCA`.
  - `Execute`:
    - `maxValidity := 398 * appleDayLength`
    - Inclusive RFC 5280 validity computed as `c.NotAfter.Add(1*time.Second).Sub(c.NotBefore)`.
    - Returns `lint.Error` if over limit.
- **Dependencies**:
  - `appleDayLength` from local `time.go`.
  - `zcrypto/x509`, `zlint/lint`, `zlint/util`.
- **Integration role**: Core compliance gate for Apple TLS lifetime policy; likely one of the decisive failure lints in scans.
- **Risks/limitations**:
  - Correctness depends on timestamp precision and timezone normalization in parsed cert fields.
  - Strict second-level inclusive math can surprise implementers expecting date-based comparisons.
- **Study notes**:
  - This is the “MUST NOT” enforcement counterpart to the 397-day recommendation lint.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/apple/lint_w_server_cert_valid_time_longer_than_397_days.go`
- **Purpose**: Warns when TLS server cert validity exceeds Apple’s recommended 397 days (`w_tls_server_cert_valid_time_longer_than_397_days`).
- **Important symbols/configuration**:
  - `type serverCertValidityAlmostTooLong struct{}`
  - Registration mirrors 398-day lint but warning semantics and different name/description.
  - `CheckApplies`: same as hard-cap lint (`serverAuth`, non-CA).
  - `Execute`:
    - `warnValidity := 397 * appleDayLength`
    - Same inclusive RFC 5280 calculation.
    - Returns `lint.Warn` with explicit recommendation detail text.
- **Dependencies**:
  - Same stack as 398-day lint; reuses `appleDayLength`.
- **Integration role**: Early-warning/policy-guidance signal for near-noncompliant issuance profiles; helps CA/operators stay below hard threshold.
- **Risks/limitations**:
  - Generates warnings for certs that are still technically under the 398-day error threshold, so downstream tooling must distinguish Warn vs Error handling.
- **Study notes**:
  - Encodes RFC 2119 interpretation (RECOMMENDED/SHOULD) explicitly in comments and status choice.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/apple/time.go`
- **Purpose**: Central Apple-specific time constant defining a day as exactly 86,400 seconds.
- **Important symbols/configuration**:
  - `var appleDayLength = 86400 * time.Second`
  - Comment ties definition to Apple policy text in HT211025.
- **Dependencies**:
  - Only Go `time` package.
- **Integration role**: Shared base unit for Apple validity-period lints; ensures consistent duration math across files.
- **Risks/limitations**:
  - Defined as `var` (mutable) rather than `const`; accidental reassignment in-package could alter lint behavior.
  - Ignores civil-time artifacts (DST/leap concepts), intentionally aligning with Apple’s fixed-second policy.
- **Study notes**:
  - This small utility is policy-critical: changing it would silently shift 397/398-day boundary outcomes.

