# Research: sources/security/gnutls/tests/fixtures/templates/template-dates-after2038.tmpl.exp

Source group: `group-026722-7fe5949a195c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `arb-extensions.tmpl.exp`
- **Purpose:** Fixture for arbitrary X.509 extension parsing/encoding, including critical/non-critical and mixed value syntaxes.
- **Important symbols/config:** `add_extension`, `add_critical_extension`, OIDs with very large arcs (`4294967295`, `6710656`), raw hex (`0x...` and bare hex), `octet_string(...)`.
- **Dependencies:** Template parser, ASN.1/OID encoder, extension value decoder.
- **Integration role:** Regression coverage for custom extension handling and edge-case OID/value formats.
- **Risks:** Ambiguous hex parsing rules and oversized OID arc handling can diverge across parser changes.
- **Study notes:** Compare behavior with `template-no-ca-explicit.tmpl.exp` (same extension pattern without CA markers).

### `crit-extensions.tmpl.exp`
- **Purpose:** Minimal fixture focused on critical extension handling.
- **Important symbols/config:** Only `add_critical_extension` entries, one raw hex and one `octet_string(...)`.
- **Dependencies:** Criticality flag propagation into extension encoding.
- **Integration role:** Ensures critical-bit semantics are preserved for arbitrary OIDs.
- **Risks:** Parser may accept value but drop/set wrong critical flag.

### `inhibit-anypolicy.tmpl.exp`
- **Purpose:** Tests `inhibit_anypolicy_skip_certs` certificate policy constraint support.
- **Important symbols/config:** `inhibit_anypolicy_skip_certs: 3`, CA/key-usage style flags (`ca`, `cert_signing_key`, `ocsp_signing_key`), SAN and CRL DP multiplicity.
- **Dependencies:** Policy-constraints extension encoding and CA-profile template paths.
- **Integration role:** Verifies policy inhibition extension inclusion in broader CA-like cert templates.
- **Risks:** Off-by-one interpretation of skip-certs value; interactions with CA flags.

### `simple-policy.tmpl.exp`
- **Purpose:** Basic certificate policy OID fixture.
- **Important symbols/config:** Single `policy1` OID.
- **Dependencies:** Policy extension serializer.
- **Integration role:** Baseline policy inclusion test.
- **Risks:** Small fixture may miss multi-policy ordering/qualifier regressions.

### `template-crq.tmpl.exp`
- **Purpose:** CSR-extension honoring control fixture.
- **Important symbols/config:** `honor_crq_ext` for key usage (`2.5.29.15`) and EKU (`2.5.29.37`).
- **Dependencies:** CSR parsing and selective extension carry-over logic.
- **Integration role:** Ensures only listed CSR extensions are copied into issued cert.
- **Risks:** OID allowlist matching bugs can over/under-copy CSR extensions.

### `template-date.tmpl.exp`
- **Purpose:** Explicit activation/expiration date handling fixture.
- **Important symbols/config:** `expiration_date: 2015-05-24 ...`, `activation_date: 2029-01-12 ...` (activation after expiration).
- **Dependencies:** Date parser, validity interval validation.
- **Integration role:** Negative/edge validation around explicit date fields.
- **Risks:** Silent acceptance of invalid validity windows; timezone/parser inconsistencies.

### `template-dates-after2038.tmpl.exp`
- **Purpose:** Date handling beyond 2038 boundary.
- **Important symbols/config:** 2039 activation, 2043 expiration.
- **Dependencies:** 64-bit time support, generalized-time decision logic.
- **Integration role:** Guards against Y2038-related overflow/regression.
- **Risks:** Platform-dependent time_t behavior and UTCTime/GeneralizedTime switching bugs.

### `template-dn-err.tmpl.exp`
- **Purpose:** Malformed DN fixture for DN parser error paths.
- **Important symbols/config:** `dn: acn=...` and suspicious `surNameO=...` token.
- **Dependencies:** DN tokenizer/attribute-name validation.
- **Integration role:** Ensures invalid DN syntax is detected consistently.
- **Risks:** Parser leniency may normalize bad input instead of rejecting.

### `template-dn.tmpl.exp`
- **Purpose:** Valid explicit DN-string fixture.
- **Important symbols/config:** Ordered DN with numeric OID (`2.5.4.9`) and named attrs (`surName`, `C`, `st`, `cn`).
- **Dependencies:** DN string parser and attribute mapping.
- **Integration role:** Positive control against `template-dn-err`.
- **Risks:** Attribute alias/case handling regressions.

### `template-generalized.tmpl.exp`
- **Purpose:** Far-future date fixture likely forcing GeneralizedTime encoding.
- **Important symbols/config:** Activation 2051, expiration 2055.
- **Dependencies:** ASN.1 time-format selection logic.
- **Integration role:** Confirms post-2049 validity values encode/parse correctly.
- **Risks:** Wrong UTCTime vs GeneralizedTime choice breaks interoperability.

### `template-krb5name.tmpl.exp`
- **Purpose:** SAN otherName coverage for Kerberos principal representations.
- **Important symbols/config:** Multiple `krb5_principal` forms (user, service, multi-component).
- **Dependencies:** Kerberos principal SAN encoder (id-pkinit-san or equivalent mapping path).
- **Integration role:** Ensures principal string variants are accepted and encoded.
- **Risks:** Principal grammar parsing errors; realm/service splitting bugs.

### `template-long-dns.tmpl.exp`
- **Purpose:** Boundary testing for very long DN/SAN strings.
- **Important symbols/config:** Extremely long `cn`, `o`, `ou`, and `dns_name`.
- **Dependencies:** Length checks in DN/SAN encoding and buffer management.
- **Integration role:** Stress/regression coverage for truncation/overflow vulnerabilities.
- **Risks:** Buffer overflow, truncation, non-deterministic behavior across libraries.

### `template-long-serial.tmpl.exp`
- **Purpose:** Large serial number parsing fixture.
- **Important symbols/config:** Hex serial `0x1234...ef12` much larger than 32-bit/64-bit.
- **Dependencies:** Big-integer serial parsing and ASN.1 INTEGER encoding.
- **Integration role:** Verifies long serial support and canonicalization.
- **Risks:** Leading-zero/sign-bit handling bugs; accidental integer narrowing.

### `template-nc.tmpl.exp`
- **Purpose:** Name Constraints extension coverage.
- **Important symbols/config:** `nc_permit_*`/`nc_exclude_*` for DNS, email, IPv4, IPv6; includes blank `nc_exclude_dns:`.
- **Dependencies:** NameConstraints ASN.1 encoder and CIDR parser.
- **Integration role:** Broad constraint matrix test, including possibly-empty element behavior.
- **Risks:** Empty constraint item acceptance ambiguity; CIDR normalization mistakes.

### `template-no-ca-explicit.tmpl.exp`
- **Purpose:** Non-CA profile with explicit custom extensions.
- **Important symbols/config:** `cn: No CA`, serial with leading zero, extension set similar to `arb-extensions`.
- **Dependencies:** End-entity profile defaults plus arbitrary extension injection.
- **Integration role:** Confirms extensions can be added even without CA flags.
- **Risks:** Profile logic might inadvertently set CA semantics or reject valid custom extensions.

### `template-no-ca-honor.tmpl.exp`
- **Purpose:** Non-CA profile enabling CSR extension honoring globally.
- **Important symbols/config:** `honor_crq_extensions:` (flag-style key).
- **Dependencies:** CSR extension import path in end-entity issuance mode.
- **Integration role:** Tests default “honor all/requested” behavior toggle.
- **Risks:** Over-broad CSR extension acceptance may allow unsafe requested extensions.

### `template-no-ca.tmpl.exp`
- **Purpose:** Minimal non-CA baseline template fixture.
- **Important symbols/config:** Only `cn` and `serial`.
- **Dependencies:** Core template defaults.
- **Integration role:** Smoke test for smallest viable cert template.
- **Risks:** Hidden default-field changes can alter output unexpectedly.

### `template-othername-xmpp.tmpl.exp`
- **Purpose:** SAN otherName specialization for XMPP addresses.
- **Important symbols/config:** Two `xmpp_name` entries plus standard SANs.
- **Dependencies:** XMPP addr SAN mapping/encoding path.
- **Integration role:** Ensures protocol-specific otherName handling coexists with DNS/IP/email SANs.
- **Risks:** Wrong OID/type encoding for XMPP otherName.

### `template-othername.tmpl.exp`
- **Purpose:** Generic otherName extension coverage using raw, UTF-8, and octet inputs.
- **Important symbols/config:** `other_name`, `other_name_utf8`, `other_name_octet` with multiple OIDs.
- **Dependencies:** ASN.1 wrapper generation for different payload types.
- **Integration role:** Exercises custom SAN otherName APIs beyond built-in types.
- **Risks:** Type-tag confusion (UTF8String vs OCTET STRING) and malformed DER passthrough risks.

### `template-overflow.tmpl.exp`
- **Purpose:** Negative overflow/underflow-like validity test.
- **Important symbols/config:** `expiration_days: -1`.
- **Dependencies:** Numeric parsing and bounds checks for relative validity.
- **Integration role:** Confirms invalid negative validity is rejected/handled.
- **Risks:** Signed conversion bugs can transform `-1` into huge positive duration.

### `template-overflow2.tmpl.exp`
- **Purpose:** Upper-bound validity stress test.
- **Important symbols/config:** `expiration_days: 99999`.
- **Dependencies:** Range enforcement and date arithmetic.
- **Integration role:** Tests large-duration handling and overflow resistance.
- **Risks:** Integer/time overflow in expiration calculation.

### `template-test.tmpl.exp`
- **Purpose:** Canonical “full” template fixture for common fields.
- **Important symbols/config:** Subject basics, SAN list, multiple CRL DPs, CA/signing flags.
- **Dependencies:** Core template parser across DN, SAN, CRL, and key usage bits.
- **Integration role:** General regression baseline used as comparison target.
- **Risks:** Broad fixture can mask which subsystem caused failure unless tests isolate fields.

### `template-tlsfeature-crq.tmpl.exp`
- **Purpose:** CSR-driven TLS feature extension scenario setup.
- **Important symbols/config:** `honor_crq_extensions:` with minimal subject fields.
- **Dependencies:** CSR extension carry-over, especially TLS Feature (`status_request` etc.) when requested.
- **Integration role:** Validates TLS feature can be sourced from CSR path.
- **Risks:** Missing allowlist checks could propagate unintended CSR extensions.

### `template-tlsfeature.tmpl.exp`
- **Purpose:** Direct TLS Feature extension fixture.
- **Important symbols/config:** `tls_feature: 5` and `tls_feature: 17` (multiple features).
- **Dependencies:** TLS Feature extension encoder and integer list handling.
- **Integration role:** Ensures explicit multi-value TLS feature encoding.
- **Risks:** Ordering/duplication semantics and unsupported feature-id handling.

### `template-unique.tmpl.exp`
- **Purpose:** Subject/issuer unique identifier extension coverage.
- **Important symbols/config:** `subject_unique_id`, `issuer_unique_id`.
- **Dependencies:** Legacy X.509 unique ID field support.
- **Integration role:** Regression test for rarely-used v2/v3 certificate unique IDs.
- **Risks:** Interop issues (many stacks ignore/disallow); bitstring encoding mistakes.

### `template-utf8.tmpl.exp`
- **Purpose:** UTF-8 and internationalization fixture for DN/policy text fields.
- **Important symbols/config:** Greek strings, emoji CN, multiple policy OIDs with text/URL qualifiers.
- **Dependencies:** UTF-8 handling in template lexer and policy qualifier encoding.
- **Integration role:** Verifies non-ASCII subject/policy metadata survives parse+encode.
- **Risks:** Encoding normalization issues, locale-dependent parsing, policy text truncation.

