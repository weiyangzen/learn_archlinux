# Research: sources/security/gnutls/tests/cert-tests/templates/template-too-many-othernames.tmpl

Source group: `group-026717-938ec3e754ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `arb-extensions.tmpl`
- **Purpose:** Exercise arbitrary X.509 extension injection paths (normal + critical), including unusual OIDs and value encodings.
- **Important symbols/config:** `add_extension`, `add_critical_extension`, `email_protection_key`, mixed value formats (`hex`, `0xhex`, `octet_string(...)`), large OID arcs (`4294967295`, `6710656`).
- **Dependencies:** GnuTLS cert template parser and extension encoder; test harness that validates generated DER/criticality behavior.
- **Integration role:** Negative/robustness coverage for custom extension parsing and ASN.1 value handling.
- **Risks/study notes:** High parser/encoder edge-case density; check OID arc bounds, hex decoding rules, and whether duplicate OIDs are merged/replaced/repeated.

### `crit-extensions.tmpl`
- **Purpose:** Validate generation of explicitly critical custom extensions.
- **Important symbols/config:** Two `add_critical_extension` entries, including `octet_string(...)`.
- **Dependencies:** Critical extension flag handling in cert generation and validation tests.
- **Integration role:** Focused check that critical bit is preserved and parsed.
- **Risks/study notes:** If criticality is dropped or misencoded, chain validation behavior changes significantly.

### `inhibit-anypolicy.tmpl`
- **Purpose:** Test issuance of `InhibitAnyPolicy` in a CA-style certificate.
- **Important symbols/config:** `inhibit_anypolicy_skip_certs = 3`, `ca`, `cert_signing_key`, SAN/email/CRL fields.
- **Dependencies:** Policy extension encoding and path validation logic.
- **Integration role:** Policy-processing interoperability case for certificate path building.
- **Risks/study notes:** Subtle interaction with policy mapping/inheritance; verify expected behavior at depth boundaries.

### `simple-policy.tmpl`
- **Purpose:** Minimal certificate policy test, especially policy without CPS/user-notice text.
- **Important symbols/config:** `policy1` only; comment references regression `#1238`.
- **Dependencies:** Policy extension encoder/parser.
- **Integration role:** Regression guard for optional policy qualifiers being absent.
- **Risks/study notes:** Consumers may incorrectly require `policy1_txt`/`policy1_url`.

### `template-crq.tmpl`
- **Purpose:** Test selective honoring of CSR-requested extensions.
- **Important symbols/config:** `honor_crq_ext 2.5.29.15` (KeyUsage), `honor_crq_ext 2.5.29.37` (EKU), `serial = 567`.
- **Dependencies:** CSR extension-copy logic.
- **Integration role:** Ensures only allowlisted CSR extensions are propagated.
- **Risks/study notes:** Wrong allowlist behavior can create over-privileged certificates.

### `template-date.tmpl`
- **Purpose:** Date validation edge case with explicitly inconsistent validity window.
- **Important symbols/config:** `expiration_date = 2015-05-24 14:29:12`, `activation_date = 2029-01-12 11:36:11`.
- **Dependencies:** Date parsing/validation (`notBefore`/`notAfter`) and error handling.
- **Integration role:** Negative test for invalid chronological ordering.
- **Risks/study notes:** Must reject or explicitly handle activation-after-expiration.

### `template-dates-after2038.tmpl`
- **Purpose:** Validate date handling beyond 2038 boundary.
- **Important symbols/config:** `activation_date = 2039-01-12 11:36:11`, `expiration_date = 2043-05-24 14:29:12`.
- **Dependencies:** 64-bit-safe time conversion and ASN.1 time encoding.
- **Integration role:** Y2038 safety coverage.
- **Risks/study notes:** Failures likely on 32-bit `time_t` assumptions.

### `template-dn-err.tmpl`
- **Purpose:** Negative test for malformed DN string parsing.
- **Important symbols/config:** `dn = "acn=...,surNameO=...,2.5.4.9=..."` (invalid/typo attributes).
- **Dependencies:** DN parser and attribute OID/name mapping.
- **Integration role:** Ensures invalid DN tokens are rejected deterministically.
- **Risks/study notes:** Parser leniency could silently mint unintended subject names.

### `template-dn.tmpl`
- **Purpose:** Positive test for explicit DN string input with mixed named/OID attributes.
- **Important symbols/config:** `dn = "2.5.4.9=...,surName=...,C=GR,st=Attiki,cn=Nik"`.
- **Dependencies:** DN parsing and canonicalization.
- **Integration role:** Baseline for DN parsing success path.
- **Risks/study notes:** Attribute ordering/canonical form differences can affect comparisons.

### `template-encryption-only.tmpl`
- **Purpose:** Minimal end-entity cert focused on encryption usage.
- **Important symbols/config:** `encryption_key`, `cn = test.gnutls.org`, `dns_name = test.gnutls.org`.
- **Dependencies:** KeyUsage generation without signing-related bits.
- **Integration role:** Validates reduced key-usage profile.
- **Risks/study notes:** Some clients expect signing usage even for TLS; interoperability can vary.

### `template-generalized.tmpl`
- **Purpose:** Force GeneralizedTime encoding with far-future dates.
- **Important symbols/config:** `activation_date = 2051-01-12 11:36:11`, `expiration_date = 2055-05-24 14:29:12`.
- **Dependencies:** ASN.1 UTCTime vs GeneralizedTime selection logic.
- **Integration role:** Standards-compliance test for time encoding cutover.
- **Risks/study notes:** Incorrect UTCTime use after 2049 is a spec violation.

### `template-krb5name.tmpl`
- **Purpose:** Test Kerberos principal SAN encoding variants.
- **Important symbols/config:** Multiple `krb5_principal` formats (`user@REALM`, service principals, multi-component).
- **Dependencies:** OtherName SAN encoding for Kerberos principal name.
- **Integration role:** Interop coverage for PKINIT/Kerberos identity forms.
- **Risks/study notes:** Principal parsing/escaping bugs can break auth mapping.

### `template-long-dns.tmpl`
- **Purpose:** Stress long-string handling in DN/SAN/organization fields.
- **Important symbols/config:** Very long `cn`, `o`, `ou`, long `dns_name`, `tls_www_server`.
- **Dependencies:** Length checks in parser, ASN.1 string encoders, SAN builders.
- **Integration role:** Buffer/limit robustness case.
- **Risks/study notes:** Prime candidate for truncation/overflow bugs and hostname-matching edge behavior.

### `template-long-serial.tmpl`
- **Purpose:** Validate support for oversized positive serial numbers.
- **Important symbols/config:** `serial = 0x1234567890abcdeffedcba0987654321abcdef12`.
- **Dependencies:** Big-integer serial parsing and DER INTEGER encoding.
- **Integration role:** Boundary coverage for non-small serials.
- **Risks/study notes:** Watch sign-bit/padding handling and RFC 5280 serial constraints.

### `template-nc.tmpl`
- **Purpose:** Exercise Name Constraints extension with rich permit/exclude sets.
- **Important symbols/config:** `nc_permit_dns`, `nc_exclude_dns`, empty exclude `''`, permit/exclude email, IPv4/IPv6 CIDRs.
- **Dependencies:** NameConstraints encoder and path validation evaluator.
- **Integration role:** Complex policy constraint scenario for CA cert behavior.
- **Risks/study notes:** CIDR matching, DNS subtree semantics, and empty-name edge handling are common bug sources.

### `template-negative-serial.tmpl`
- **Purpose:** Test behavior around serials that may encode as negative INTEGER.
- **Important symbols/config:** `serial = 0xf1234567890123456789` (high bit set).
- **Dependencies:** Serial DER encoding/sign normalization logic.
- **Integration role:** Negative test for standards compliance (serial should be positive).
- **Risks/study notes:** Tool may auto-prepend `00` or reject; both behaviors must be intentional/tested.

### `template-no-ca-explicit.tmpl`
- **Purpose:** Non-CA certificate with explicit custom extensions.
- **Important symbols/config:** No `ca` flag; multiple `add_extension`/`add_critical_extension`; `email_protection_key`.
- **Dependencies:** BasicConstraints defaulting and extension coexistence logic.
- **Integration role:** Confirms non-CA output while carrying arbitrary extensions.
- **Risks/study notes:** Mis-default to CA would be a severe issuance flaw.

### `template-no-ca-honor.tmpl`
- **Purpose:** Non-CA template that still honors CSR extensions.
- **Important symbols/config:** `honor_crq_extensions`, no `ca`.
- **Dependencies:** CSR extension copy path plus CA flag defaults.
- **Integration role:** Checks CSR-driven extension behavior does not imply CA privileges.
- **Risks/study notes:** Extension inheritance must not accidentally set CA capabilities.

### `template-no-ca.tmpl`
- **Purpose:** Smallest non-CA issuance baseline.
- **Important symbols/config:** `cn`, `serial` only.
- **Dependencies:** Template defaults for omitted fields/extensions.
- **Integration role:** Control case for default BasicConstraints/key-usage behavior.
- **Risks/study notes:** Good file to compare against richer templates when debugging defaults.

### `template-othername-xmpp.tmpl`
- **Purpose:** SAN OtherName/XMPP identity coverage.
- **Important symbols/config:** `xmpp_name = juliet@im.example.com`, second `xmpp_name`.
- **Dependencies:** XMPP address SAN encoding support.
- **Integration role:** Protocol-specific identity extension interop test.
- **Risks/study notes:** String normalization and encoding type (IA5/UTF8) compatibility can differ across clients.

### `template-othername.tmpl`
- **Purpose:** General OtherName SAN encoding tests (binary, UTF-8, octet payload).
- **Important symbols/config:** `other_name` raw DER blob, `other_name_utf8` for OIDs `.8.7`/`.8.5`, `other_name_octet`.
- **Dependencies:** OtherName builder and ASN.1 wrapping.
- **Integration role:** Broad coverage for custom SAN identity forms.
- **Risks/study notes:** Raw DER input path is fragile; malformed payloads can cause parser divergence.

### `template-overflow.tmpl`
- **Purpose:** Negative validity period test for underflow-like input.
- **Important symbols/config:** `expiration_days = -1`.
- **Dependencies:** Integer parsing and bounds validation for validity duration.
- **Integration role:** Reject/handle invalid negative lifetimes.
- **Risks/study notes:** Signed/unsigned conversion bugs can create huge unintended validity windows.

### `template-overflow2.tmpl`
- **Purpose:** Large validity duration stress test.
- **Important symbols/config:** `expiration_days = 99999`.
- **Dependencies:** Date arithmetic and overflow-safe time computation.
- **Integration role:** Upper-bound validation for long-lived cert requests.
- **Risks/study notes:** Overly large duration may overflow internal date math on constrained platforms.

### `template-test.tmpl`
- **Purpose:** Canonical “full-featured” baseline CA template used across cert tests.
- **Important symbols/config:** Common DN fields, `ca`, `signing_key`, `cert_signing_key`, SAN/email/IP/CRL repeats.
- **Dependencies:** Nearly all standard template directives.
- **Integration role:** Reference fixture for expected successful generation path.
- **Risks/study notes:** Because many features are enabled, isolate diffs against this file when triaging regressions.

### `template-tlsfeature-crq.tmpl`
- **Purpose:** Validate TLS Feature extension transfer from CSR.
- **Important symbols/config:** `honor_crq_extensions` in minimal DN context.
- **Dependencies:** CSR extension-copy path; TLS Feature extension handling.
- **Integration role:** Checks CSR-driven Must-Staple-like workflows.
- **Risks/study notes:** Must ensure only requested/allowed features are copied.

### `template-tlsfeature.tmpl`
- **Purpose:** Direct TLS Feature extension encoding test.
- **Important symbols/config:** `tls_feature = 5`, `tls_feature = 17`.
- **Dependencies:** TLS Feature (status_request/status_request_v2) extension encoder.
- **Integration role:** Positive path for multiple TLS feature values.
- **Risks/study notes:** Verify ordering/duplication semantics and client interpretation.

### `template-too-many-othernames.tmpl`
- **Purpose:** Stress-test SAN OtherName cardinality limits and memory handling.
- **Important symbols/config:** `other_name_utf8` repeated from `testvalue0` through `testvalue1999` (2000 entries), same OID `1.2.3.4`.
- **Dependencies:** SAN list allocation, extension size limits, parser loop stability.
- **Integration role:** Capacity/DoS-resilience test for certificate construction.
- **Risks/study notes:** High risk of O(n²) behavior, allocation failure paths, and DER size limit breaches.

### `template-unique.tmpl`
- **Purpose:** Test deprecated/legacy unique identifier fields.
- **Important symbols/config:** `subject_unique_id`, `issuer_unique_id`.
- **Dependencies:** Legacy TBSCertificate field encoding support.
- **Integration role:** Compatibility coverage for rarely used X.509 v2/v3-era fields.
- **Risks/study notes:** Many toolchains ignore or mishandle unique IDs; useful interop edge case.

### `template-utf8.tmpl`
- **Purpose:** Internationalization and Unicode handling test in DN/policy qualifiers.
- **Important symbols/config:** Greek strings (`organization`, `state`, `policy1_txt`), emoji CN (`🐨`), multiple `policyN` with text/URL.
- **Dependencies:** UTF-8 string encoding, policy qualifier encoding, IDNA/client display behavior.
- **Integration role:** Verifies non-ASCII round-trip and policy text handling.
- **Risks/study notes:** Normalization and display differences can break equality checks or UI rendering in consumers.

