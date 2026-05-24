# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_ext_cert_policy_disallowed_any_policy_qualifier.go

Source group: `group-034083-56f48a4b5940`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_basic_constraints_not_critical.go`
- **Purpose/Integration:** Registers `e_basic_constraints_not_critical`; enforces RFC 5280 CA certs with BasicConstraints must mark it critical; runs only when `c.IsCA` and BasicConstraints OID exists.
- **Symbols/Deps/Risks/Study:** `basicConstCrit`, `CheckApplies`, `Execute`; depends on `x509`, `lint`, `util.IsExtInCert/GetExtFromCert`; risk is intentional simplification (doesn’t model RFC carve-out for CA keys used only outside cert-signing).

### FILE: `.../lint_ca_subject_field_empty.go`
- **Purpose/Integration:** Registers `e_ca_subject_field_empty`; CA cert subject DN must be non-empty.
- **Symbols/Deps/Risks/Study:** `caSubjectEmpty`; uses `util.NotAllNameFieldsAreEmpty`; broad CA applicability (`c.IsCA`) means this is a core DN sanity gate.

### FILE: `.../lint_cert_contains_unique_identifier.go`
- **Purpose/Integration:** Registers `e_cert_contains_unique_identifier`; forbids issuer/subject unique identifiers in issued certs.
- **Symbols/Deps/Risks/Study:** `CertContainsUniqueIdentifier`; checks `IssuerUniqueId.Bytes` and `SubjectUniqueId.Bytes`; strict RFC-profile stance (errors on any UID presence).

### FILE: `.../lint_cert_extensions_version_not_3.go`
- **Purpose/Integration:** Registers `e_cert_extensions_version_not_3`; extensions must only appear in v3 certs.
- **Symbols/Deps/Risks/Study:** `CertExtensionsVersonNot3`; checks `cert.Version != 3 && len(cert.Extensions)!=0`; simple structural conformance guard.

### FILE: `.../lint_cert_unique_identifier_version_not_2_or_3.go`
- **Purpose/Integration:** Registers `e_cert_unique_identifier_version_not_2_or_3`; unique IDs only allowed in v2/v3.
- **Symbols/Deps/Risks/Study:** `certUniqueIdVersion`; straightforward boolean check on version plus UID presence.

### FILE: `.../lint_crl_has_next_update.go`
- **Purpose/Integration:** Registers revocation-list lint `e_crl_has_next_update`; CRLs must include `nextUpdate`.
- **Symbols/Deps/Risks/Study:** `crlHasNextUpdate`; depends on `x509.RevocationList`; typo in details (“Confoming”) is cosmetic only.

### FILE: `.../lint_distribution_point_incomplete.go`
- **Purpose/Integration:** Registers `e_distribution_point_incomplete`; CRL DP entries cannot contain only `reasons` without `distributionPoint` or `cRLIssuer`.
- **Symbols/Deps/Risks/Study:** ASN.1 structs `distributionPoint`, `distributionPointName`; parses raw CRL DP extension with `asn1.Unmarshal`; malformed ASN.1 yields `Fatal`.

### FILE: `.../lint_distribution_point_missing_ldap_or_uri.go`
- **Purpose/Integration:** Registers warning lint `w_distribution_point_missing_ldap_or_uri`; expects at least one HTTP/LDAP DP URI.
- **Symbols/Deps/Risks/Study:** `distribNoLDAPorURI`; scans parsed `c.CRLDistributionPoints`; warns if absent (SHOULD-level policy).

### FILE: `.../lint_dnsname_contains_empty_label.go`
- **Purpose/Integration:** Registers `e_rfc_dnsname_empty_label`; subscriber SAN DNS labels cannot be empty.
- **Symbols/Deps/Risks/Study:** `domainHasEmptyLabel` uses `strings.Split`; flags cases like `a..b` or trailing dot representations.

### FILE: `.../lint_dnsname_hyphen_in_sld.go`
- **Purpose/Integration:** Registers `e_rfc_dnsname_hyphen_in_sld`; SLD must not start/end with `-`.
- **Symbols/Deps/Risks/Study:** uses `GetParsedDNSNames(false)` and `ParsedDomain.SLD`; parse errors return `NA` (lint abstains).

### FILE: `.../lint_dnsname_label_too_long.go`
- **Purpose/Integration:** Registers `e_rfc_dnsname_label_too_long`; each DNS label max 63 chars.
- **Symbols/Deps/Risks/Study:** helper `labelLengthTooLong`; simple split/length check; no IDNA-decoding layer here.

### FILE: `.../lint_dnsname_underscore_in_sld.go`
- **Purpose/Integration:** Registers `e_rfc_dnsname_underscore_in_sld`; disallows underscore in SLD.
- **Symbols/Deps/Risks/Study:** parsed-domain approach; parse failures return `NA`; strict on SLD only.

### FILE: `.../lint_dnsname_underscore_in_trd.go`
- **Purpose/Integration:** Registers `w_rfc_dnsname_underscore_in_trd`; warns underscore in third-level domain.
- **Symbols/Deps/Risks/Study:** same parsed-domain flow as SLD lint; downgraded severity (`Warn`) for TRD use.

### FILE: `.../lint_ecdsa_allowed_ku.go`
- **Purpose/Integration:** Registers `e_ecdsa_allowed_ku` (RFC 8813); ECDSA certs with KU extension must not set `keyEncipherment`/`dataEncipherment`.
- **Symbols/Deps/Risks/Study:** `ecdsaAllowedKU`; uses `util.HasKeyUsage`, deterministic sorted detail messages for test stability.

### FILE: `.../lint_ecdsa_ee_invalid_ku.go`
- **Purpose/Integration:** Registers `n_ecdsa_ee_invalid_ku`; notices unexpected KU bits for ECDSA subscriber certs.
- **Symbols/Deps/Risks/Study:** `ecdsaInvalidKU`; allows DS/contentCommitment/keyAgreement; returns `Notice` not `Error`, reflecting MAY-language.

### FILE: `.../lint_eku_critical_improperly.go`
- **Purpose/Integration:** Registers `w_eku_critical_improperly`; warns if EKU is critical while containing `anyExtendedKeyUsage`.
- **Symbols/Deps/Risks/Study:** `ekuBadCritical`; depends on extension critical flag and `c.ExtKeyUsage`.

### FILE: `.../lint_ext_aia_access_location_missing.go`
- **Purpose/Integration:** Registers `w_ext_aia_access_location_missing`; AIA caIssuers should include HTTP/LDAP access location.
- **Symbols/Deps/Risks/Study:** `aiaNoHTTPorLDAP`; scans `IssuingCertificateURL`; applicability requires AIA extension and non-nil URL list.

### FILE: `.../lint_ext_aia_marked_critical.go`
- **Purpose/Integration:** Registers `e_ext_aia_marked_critical`; AIA must be non-critical.
- **Symbols/Deps/Risks/Study:** `ExtAiaMarkedCritical`; direct extension criticality check.

### FILE: `.../lint_ext_authority_key_identifier_critical.go`
- **Purpose/Integration:** Registers `e_ext_authority_key_identifier_critical`; AKI must be non-critical.
- **Symbols/Deps/Risks/Study:** `authorityKeyIdCritical`; minimal bool check on AKI extension.

### FILE: `.../lint_ext_authority_key_identifier_missing.go`
- **Purpose/Integration:** Registers `e_ext_authority_key_identifier_missing`; non-root, non-self-signed contexts should include AKI extension.
- **Symbols/Deps/Risks/Study:** `authorityKeyIdMissing`; uses `!util.IsRootCA(c)` and `!util.IsSelfSigned(c)` carve-outs.

### FILE: `.../lint_ext_authority_key_identifier_no_key_identifier.go`
- **Purpose/Integration:** Registers `e_ext_authority_key_identifier_no_key_identifier`; AKI keyIdentifier field required unless self-signed.
- **Symbols/Deps/Risks/Study:** checks parsed `c.AuthorityKeyId == nil`; broader than extension-presence lint and catches empty-keyIdentifier cases.

### FILE: `.../lint_ext_cert_policy_contains_noticeref.go`
- **Purpose/Integration:** Registers warning `w_ext_cert_policy_contains_noticeref`; discourages `noticeRef` policy qualifier usage.
- **Symbols/Deps/Risks/Study:** scans `NoticeRefNumbers` and `NoticeRefOrgnization`; warns on any populated value.

### FILE: `.../lint_ext_cert_policy_disallowed_any_policy_qualifier.go`
- **Purpose/Integration:** Registers `e_ext_cert_policy_disallowed_any_policy_qualifier`; qualifier OIDs must be CPS or UserNotice.
- **Symbols/Deps/Risks/Study:** iterates `c.QualifierId`; strict error on unknown qualifiers.

### FILE: `.../lint_ext_cert_policy_duplicate.go`
- **Purpose/Integration:** Registers `e_ext_cert_policy_duplicate`; policy OID cannot repeat.
- **Symbols/Deps/Risks/Study:** O(n²) duplicate check on `PolicyIdentifiers`; acceptable due small list size.

### FILE: `.../lint_ext_cert_policy_explicit_text_ia5_string.go`
- **Purpose/Integration:** Registers `e_ext_cert_policy_explicit_text_ia5_string`; explicitText must not be IA5String.
- **Symbols/Deps/Risks/Study:** checks ASN.1 tag `22`; relies on parsed `ExplicitTexts`.

### FILE: `.../lint_ext_cert_policy_explicit_text_includes_control.go`
- **Purpose/Integration:** Registers warning `w_ext_cert_policy_explicit_text_includes_control`; explicitText should avoid control chars.
- **Symbols/Deps/Risks/Study:** manual UTF-8 byte scanning for C0/C1 ranges; complexity and `i+1` access make it a careful review point for bounds-safety assumptions.

### FILE: `.../lint_ext_cert_policy_explicit_text_not_nfc.go`
- **Purpose/Integration:** Registers warning `w_ext_cert_policy_explicit_text_not_nfc`; UTF8/BMP explicitText should be NFC-normalized.
- **Symbols/Deps/Risks/Study:** uses `golang.org/x/text/unicode/norm`; checks tags `12` and `30`.

### FILE: `.../lint_ext_cert_policy_explicit_text_not_utf8.go`
- **Purpose/Integration:** Registers warning `w_ext_cert_policy_explicit_text_not_utf8`; recommends UTF8String for explicitText.
- **Symbols/Deps/Risks/Study:** warns when tag is not `12`; advisory compatibility check.

### FILE: `.../lint_ext_cert_policy_explicit_text_too_long.go`
- **Purpose/Integration:** Registers `e_ext_cert_policy_explicit_text_too_long`; explicitText max 200 chars.
- **Symbols/Deps/Risks/Study:** BMPString handled via `util.ParseBMPString`; note length uses `len(string)` (bytes), so multibyte UTF-8 may overcount vs rune-count intent.

### FILE: `.../lint_ext_crl_distribution_marked_critical.go`
- **Purpose/Integration:** Registers `w_ext_crl_distribution_marked_critical`; CRL DP should be non-critical.
- **Symbols/Deps/Risks/Study:** simple extension criticality warning; returns `NA` if extension unexpectedly absent after apply-check.

### FILE: `.../lint_ext_duplicate_extension.go`
- **Purpose/Integration:** Registers `e_ext_duplicate_extension`; forbids duplicate extension OIDs in v3 certs.
- **Symbols/Deps/Risks/Study:** builds `extensionOIDs` and `duplicateOIDs` maps; details include duplicated OID list.

### FILE: `.../lint_ext_freshest_crl_marked_critical.go`
- **Purpose/Integration:** Registers `e_ext_freshest_crl_marked_critical`; freshestCRL must be non-critical.
- **Symbols/Deps/Risks/Study:** checks `util.FreshCRLOID`; returns `NA` on logically unreachable path.

### FILE: `.../lint_ext_ian_critical.go`
- **Purpose/Integration:** Registers warning `w_ext_ian_critical`; issuerAltName should be non-critical.
- **Symbols/Deps/Risks/Study:** criticality-only check on IAN extension.

### FILE: `.../lint_ext_ian_dns_not_ia5_string.go`
- **Purpose/Integration:** Registers `e_ext_ian_dns_not_ia5_string`; IAN DNSName values must be IA5String.
- **Symbols/Deps/Risks/Study:** uses `util.AllAlternateNameWithTagAreIA5`; parse failures produce `Fatal`.

### FILE: `.../lint_ext_ian_empty_name.go`
- **Purpose/Integration:** Registers `e_ext_ian_empty_name`; IAN GeneralName entries must not be empty.
- **Symbols/Deps/Risks/Study:** raw ASN.1 sequence walk; invalid decode returns `Fatal`/`NA` depending stage.

### FILE: `.../lint_ext_ian_no_entries.go`
- **Purpose/Integration:** Registers `e_ext_ian_no_entries`; IAN sequence must contain at least one element.
- **Symbols/Deps/Risks/Study:** uses `util.IsEmptyASN1Sequence` on extension bytes.

### FILE: `.../lint_ext_ian_rfc822_format_invalid.go`
- **Purpose/Integration:** Registers `e_ext_ian_rfc822_format_invalid`; basic mailbox format checks for IAN emails.
- **Symbols/Deps/Risks/Study:** rejects spaces, leading `<`, trailing `)`; heuristic only (not full RFC mailbox parser).

### FILE: `.../lint_ext_ian_space_dns_name.go`
- **Purpose/Integration:** Registers `e_ext_ian_space_dns_name`; disallows literal `" "` dNSName in IAN.
- **Symbols/Deps/Risks/Study:** scans parsed `c.IANDNSNames`; narrow special-case RFC rule.

### FILE: `.../lint_ext_ian_uri_format_invalid.go`
- **Purpose/Integration:** Registers `e_ext_ian_uri_format_invalid`; IAN URIs need scheme and scheme-specific part.
- **Symbols/Deps/Risks/Study:** uses `net/url.Parse`; validates non-empty `Scheme` and non-empty authority/user/opaque/path aggregate.

### FILE: `.../lint_ext_ian_uri_host_not_fqdn_or_ip.go`
- **Purpose/Integration:** Registers `e_ext_ian_uri_host_not_fqdn_or_ip`; URI authority host must be FQDN/IP.
- **Symbols/Deps/Risks/Study:** uses `util.AuthIsFQDNOrIP(parsedUrl.Host)`; enforces host-format quality.

### FILE: `.../lint_ext_ian_uri_not_ia5.go`
- **Purpose/Integration:** Registers `e_ext_ian_uri_not_ia5`; IAN URIs must be IA5 (ASCII).
- **Symbols/Deps/Risks/Study:** loops runes and checks `> unicode.MaxASCII`; fast encoding guard.

### FILE: `.../lint_ext_ian_uri_relative.go`
- **Purpose/Integration:** Registers `e_ext_ian_uri_relative`; IAN URI must be absolute.
- **Symbols/Deps/Risks/Study:** `url.Parse` + `IsAbs()`; parse error is immediate error.

### FILE: `.../lint_ext_key_usage_cert_sign_without_ca.go`
- **Purpose/Integration:** Registers `e_ext_key_usage_cert_sign_without_ca`; `keyCertSign` requires CA/basic constraints context.
- **Symbols/Deps/Risks/Study:** checks KU bit + `c.BasicConstraintsValid` + `util.IsCACert`; links KU semantics to CA semantics.

### FILE: `.../lint_ext_key_usage_not_critical.go`
- **Purpose/Integration:** Registers warning `w_ext_key_usage_not_critical`; KU should be critical.
- **Symbols/Deps/Risks/Study:** simple extension criticality check; returns `NA` if lookup unexpectedly nil.

### FILE: `.../lint_ext_key_usage_without_bits.go`
- **Purpose/Integration:** Registers `e_ext_key_usage_without_bits`; KU extension must set at least one bit.
- **Symbols/Deps/Risks/Study:** checks parsed `c.KeyUsage == 0`; catches empty BIT STRING semantics.

### FILE: `.../lint_ext_name_constraints_not_critical.go`
- **Purpose/Integration:** Registers `e_ext_name_constraints_not_critical`; nameConstraints must be critical.
- **Symbols/Deps/Risks/Study:** extension criticality check only; content validated by other lints.

### FILE: `.../lint_ext_name_constraints_not_in_ca.go`
- **Purpose/Integration:** Registers `e_ext_name_constraints_not_in_ca`; nameConstraints only in CA certs.
- **Symbols/Deps/Risks/Study:** relies on `util.IsCACert`; isolates placement constraint.

### FILE: `.../lint_ext_policy_constraints_empty.go`
- **Purpose/Integration:** Registers `e_ext_policy_constraints_empty`; policyConstraints cannot be empty sequence.
- **Symbols/Deps/Risks/Study:** `CheckApplies` pre-validates DER sequence shape; execute checks `len(seq.Bytes)==0`.

### FILE: `.../lint_ext_policy_constraints_not_critical.go`
- **Purpose/Integration:** Registers `e_ext_policy_constraints_not_critical`; policyConstraints must be critical.
- **Symbols/Deps/Risks/Study:** direct critical flag enforcement.

### FILE: `.../lint_ext_policy_map_any_policy.go`
- **Purpose/Integration:** Registers `e_ext_policy_map_any_policy`; policy mappings cannot map to/from `anyPolicy`.
- **Symbols/Deps/Risks/Study:** uses `util.GetMappedPolicies`; parse failure is `Fatal`.

### FILE: `.../lint_ext_policy_map_not_critical.go`
- **Purpose/Integration:** Registers warning `w_ext_policy_map_not_critical`; policyMappings should be critical.
- **Symbols/Deps/Risks/Study:** simple flag check; advisory severity.

### FILE: `.../lint_ext_policy_map_not_in_cert_policy.go`
- **Purpose/Integration:** Registers warning `w_ext_policy_map_not_in_cert_policy`; mapped issuerDomainPolicy should appear in certPolicies.
- **Symbols/Deps/Risks/Study:** compares mapped policy OIDs against `c.PolicyIdentifiers`.

### FILE: `.../lint_ext_san_dns_name_too_long.go`
- **Purpose/Integration:** Registers `e_ext_san_dns_name_too_long`; SAN DNSName max 253 bytes.
- **Symbols/Deps/Risks/Study:** byte-length check (`len(dns)`), not rune count; aligns with DNS wire-size orientation.

### FILE: `.../lint_ext_san_dns_not_ia5_string.go`
- **Purpose/Integration:** Registers `e_ext_san_dns_not_ia5_string`; SAN DNSName must be IA5String.
- **Symbols/Deps/Risks/Study:** `util.AllAlternateNameWithTagAreIA5` on SAN extension; parse errors are fatal.

### FILE: `.../lint_ext_san_empty_name.go`
- **Purpose/Integration:** Registers `e_ext_san_empty_name`; SAN GeneralName entries cannot be empty.
- **Symbols/Deps/Risks/Study:** raw ASN.1 iteration; invalid ASN can yield `Fatal` or `NA`.

### FILE: `.../lint_ext_san_no_entries.go`
- **Purpose/Integration:** Registers `e_ext_san_no_entries`; SAN sequence must contain at least one entry.
- **Symbols/Deps/Risks/Study:** uses `util.IsEmptyASN1Sequence`.

### FILE: `.../lint_ext_san_not_critical_without_subject.go`
- **Purpose/Integration:** Registers `e_ext_san_not_critical_without_subject`; intended RFC rule is “if subject is empty, SAN must be critical.”
- **Symbols/Deps/Risks/Study:** current condition checks non-empty subject + non-critical SAN, which appears inverted vs description/citation; high-priority logic review item.

### FILE: `.../lint_ext_san_rfc822_format_invalid.go`
- **Purpose/Integration:** Registers `e_ext_san_rfc822_format_invalid`; basic SAN email mailbox formatting constraints.
- **Symbols/Deps/Risks/Study:** same heuristic pattern as IAN email lint; catches obvious invalid wrapping/comments but not full RFC 2821 grammar.

### FILE: `.../lint_ext_san_space_dns_name.go`
- **Purpose/Integration:** Registers `e_ext_san_space_dns_name`; disallows SAN dNSName equal to `" "`.
- **Symbols/Deps/Risks/Study:** narrow value-level guard.

### FILE: `.../lint_ext_san_uri_format_invalid.go`
- **Purpose/Integration:** Registers `e_ext_san_uri_format_invalid`; SAN URIs must include scheme and scheme-specific part.
- **Symbols/Deps/Risks/Study:** URL parse + component checks mirroring IAN URI format lint.

### FILE: `.../lint_ext_san_uri_host_not_fqdn_or_ip.go`
- **Purpose/Integration:** Registers `e_ext_san_uri_host_not_fqdn_or_ip`; SAN URI authority host must be FQDN/IP.
- **Symbols/Deps/Risks/Study:** distinguishes opaque URIs (vacuously OK) from authority URIs; uses `util.IsFQDNOrIP`.

### FILE: `.../lint_ext_san_uri_not_ia5.go`
- **Purpose/Integration:** Registers `e_ext_san_uri_not_ia5`; SAN URIs must be ASCII.
- **Symbols/Deps/Risks/Study:** rune check against `unicode.MaxASCII`.

### FILE: `.../lint_ext_san_uri_relative.go`
- **Purpose/Integration:** Registers `e_ext_san_uri_relative`; SAN URI must be absolute.
- **Symbols/Deps/Risks/Study:** parse + `IsAbs()`; mirrors IAN relative URI lint.

### FILE: `.../lint_ext_subject_directory_attr_critical.go`
- **Purpose/Integration:** Registers `e_ext_subject_directory_attr_critical`; SubjectDirectoryAttributes must be non-critical.
- **Symbols/Deps/Risks/Study:** direct criticality check.

### FILE: `.../lint_ext_subject_key_identifier_critical.go`
- **Purpose/Integration:** Registers `e_ext_subject_key_identifier_critical`; SKI must be non-critical.
- **Symbols/Deps/Risks/Study:** extension flag check via `util.SubjectKeyIdentityOID`.

### FILE: `.../lint_ext_subject_key_identifier_missing_ca.go`
- **Purpose/Integration:** Registers `e_ext_subject_key_identifier_missing_ca`; CA certs must include SKI extension.
- **Symbols/Deps/Risks/Study:** applies to `util.IsCACert(cert)` only; hard requirement.

### FILE: `.../lint_ext_subject_key_identifier_missing_sub_cert.go`
- **Purpose/Integration:** Registers warning `w_ext_subject_key_identifier_missing_sub_cert`; subscribers should include SKI.
- **Symbols/Deps/Risks/Study:** applies to non-CA; warns on absence, aligning with RFC SHOULD.

### FILE: `.../lint_generalized_time_does_not_include_seconds.go`
- **Purpose/Integration:** Registers `e_generalized_time_does_not_include_seconds`; GeneralizedTime must include seconds.
- **Symbols/Deps/Risks/Study:** uses `util.GetTimes`/`FindTimeType`; byte-length heuristics in `checkSeconds` are format-sensitive and worth edge-case testing.

### FILE: `.../lint_generalized_time_includes_fraction_seconds.go`
- **Purpose/Integration:** Registers `e_generalized_time_includes_fraction_seconds`; forbids fractional seconds in GeneralizedTime.
- **Symbols/Deps/Risks/Study:** length-based checks in `checkFraction`; complementary to seconds-required lint.

### FILE: `.../lint_generalized_time_not_in_zulu.go`
- **Purpose/Integration:** Registers `e_generalized_time_not_in_zulu`; GeneralizedTime must end with `Z`.
- **Symbols/Deps/Risks/Study:** raw byte tail check only; strict Greenwich-time enforcement.

### FILE: `.../lint_idn_dnsname_malformed_unicode.go`
- **Purpose/Integration:** Registers `e_international_dns_name_not_unicode`; punycode labels must decode to valid Unicode.
- **Symbols/Deps/Risks/Study:** detects `xn--` labels via `util.HasXNLabelPrefix`, decodes with `util.IdnaToUnicode`.

### FILE: `.../lint_idn_dnsname_must_be_nfc.go`
- **Purpose/Integration:** Registers `e_international_dns_name_not_nfc`; decoded IDN labels must be NFC.
- **Symbols/Deps/Risks/Study:** uses `norm.NFC.IsNormalString`; decode failure returns `NA` (not error), which may hide malformed inputs handled by sibling lint.

### FILE: `.../lint_incorrect_ku_encoding.go`
- **Purpose/Integration:** Registers `e_incorrect_ku_encoding`; enforces DER-efficient KU BIT STRING unused-bits encoding.
- **Symbols/Deps/Risks/Study:** compares declared unused bits (`ku[2]`) vs `TrailingZeroBits` on value bytes; rich details aid debugging raw ASN.1 encodings.

### FILE: `.../lint_inhibit_any_policy_not_critical.go`
- **Purpose/Integration:** Registers `e_inhibit_any_policy_not_critical`; inhibitAnyPolicy must be critical.
- **Symbols/Deps/Risks/Study:** direct extension critical flag enforcement.

### FILE: `.../lint_issuer_dn_country_not_printable_string.go`
- **Purpose/Integration:** Registers `e_issuer_dn_country_not_printable_string`; issuer country DN attribute must be PrintableString.
- **Symbols/Deps/Risks/Study:** raw issuer RDN parse (`util.RawRDNSequence`) and tag-level validation against `CountryNameOID`.

### FILE: `.../lint_issuer_field_empty.go`
- **Purpose/Integration:** Registers `e_issuer_field_empty`; issuer DN cannot be empty.
- **Symbols/Deps/Risks/Study:** universal applicability; uses `util.NotAllNameFieldsAreEmpty(&c.Issuer)`.

### FILE: `.../lint_key_usage_incorrect_length.go`
- **Purpose/Integration:** Registers `e_key_usage_incorrect_length`; KU bitstring must stay within 9 allowed flags.
- **Symbols/Deps/Risks/Study:** parses ASN.1 BIT STRING via `cryptobyte`; checks numeric bound `<512` after unused-bit shift; returns detailed parse errors.

### FILE: `.../lint_name_constraint_empty.go`
- **Purpose/Integration:** Registers `e_name_constraint_empty`; nameConstraints sequence cannot be empty.
- **Symbols/Deps/Risks/Study:** same parse-then-bytes-length strategy as policyConstraints empty lint.

### FILE: `.../lint_name_constraint_maximum_not_absent.go`
- **Purpose/Integration:** Registers `e_name_constraint_maximum_not_absent`; all NC `Max` values must be absent/zero.
- **Symbols/Deps/Risks/Study:** scans all parsed subtree slices; duplicate loop over `PermittedDNSNames` suggests minor copy/paste defect (should likely include `PermittedEmailAddresses` once).

### FILE: `.../lint_name_constraint_minimum_non_zero.go`
- **Purpose/Integration:** Registers `e_name_constraint_minimum_non_zero`; all NC `Min` values must be zero.
- **Symbols/Deps/Risks/Study:** exhaustive scan across all general-name forms; high cyclomatic complexity but straightforward rule mapping.

### FILE: `.../lint_name_constraint_not_fqdn.go`
- **Purpose/Integration:** Registers `e_name_constraint_not_fqdn`; URI name constraints must be FQDN-style (optional leading dot).
- **Symbols/Deps/Risks/Study:** helpers `collectNotFQDNEntries` and `buildErrorString`; good diagnostics listing invalid inclusions/exclusions.

### FILE: `.../lint_name_constraint_on_edi_party_name.go`
- **Purpose/Integration:** Registers warning `w_name_constraint_on_edi_party_name`; SHOULD NOT constrain EDI party name.
- **Symbols/Deps/Risks/Study:** warns when permitted/excluded EDI sets are non-nil.

### FILE: `.../lint_name_constraint_on_registered_id.go`
- **Purpose/Integration:** Registers warning `w_name_constraint_on_registered_id`; SHOULD NOT constrain registeredID.
- **Symbols/Deps/Risks/Study:** same pattern as EDI/X400 warning lints.

### FILE: `.../lint_name_constraint_on_x400.go`
- **Purpose/Integration:** Registers warning `w_name_constraint_on_x400`; SHOULD NOT constrain x400Address.
- **Symbols/Deps/Risks/Study:** presence-based warning check.

### FILE: `.../lint_path_len_constraint_improperly_included.go`
- **Purpose/Integration:** Registers `e_path_len_constraint_improperly_included`; pathLenConstraint allowed only with CA=true and KU keyCertSign.
- **Symbols/Deps/Risks/Study:** parses BasicConstraints raw sequence and checks leftover bytes as pathLen presence; ties to `cert.IsCA` and KU bit.

### FILE: `.../lint_path_len_constraint_zero_or_less.go`
- **Purpose/Integration:** Registers `e_path_len_constraint_zero_or_less`; pathLenConstraint must be >=0 if present.
- **Symbols/Deps/Risks/Study:** decodes into local `basicConst` struct; returns `Fatal` on parse failure.

### FILE: `.../lint_rsa_allowed_ku_ca.go`
- **Purpose/Integration:** Registers `e_rsa_allowed_ku_ca`; enforces allowed/disallowed KU bits for RSA CA certs.
- **Symbols/Deps/Risks/Study:** disallowed: keyAgreement/encipherOnly/decipherOnly; sorted detail output for deterministic tests.

### FILE: `.../lint_rsa_allowed_ku_ee.go`
- **Purpose/Integration:** Registers `e_rsa_allowed_ku_ee`; enforces allowed KU set for RSA subscriber certs.
- **Symbols/Deps/Risks/Study:** disallowed includes certSign/crlSign plus agreement/encipher-only bits; strong RFC3279 alignment.

### FILE: `.../lint_rsa_allowed_ku_no_encipherment_ca.go`
- **Purpose/Integration:** Registers `e_rsa_allowed_ku_no_encipherment_ca`; when CA has keyCertSign/crlSign, encipherment bits should not co-occur.
- **Symbols/Deps/Risks/Study:** code treats SHOULD-NOT as `Error` severity; stricter than advisory language.

### FILE: `.../lint_serial_number_longer_than_20_octets.go`
- **Purpose/Integration:** Registers `e_serial_number_longer_than_20_octets`; serial DER integer content must be <=20 octets.
- **Symbols/Deps/Risks/Study:** re-encodes `c.SerialNumber` then inspects raw ASN.1 bytes; details explain signed-integer 0x00 prefix pitfall.

### FILE: `.../lint_serial_number_not_positive.go`
- **Purpose/Integration:** Registers `e_serial_number_not_positive`; serial must be positive/non-zero.
- **Symbols/Deps/Risks/Study:** checks `Sign()==-1` or `BitLen()==0`; concise numeric guard.

### FILE: `.../lint_spki_rsa_encryption_parameter_not_null.go`
- **Purpose/Integration:** Registers `e_spki_rsa_encryption_parameter_not_null`; rsaEncryption AlgorithmIdentifier params must be NULL.
- **Symbols/Deps/Risks/Study:** applies specifically to `PublicKeyAlgorithmOID == OidRSAEncryption`; uses util helpers to inspect encoded SPKI AID.

### FILE: `.../lint_subject_common_name_max_length.go`
- **Purpose/Integration:** Registers `e_subject_common_name_max_length`; subject CN max 64 chars.
- **Symbols/Deps/Risks/Study:** uses UTF-8 rune count, not byte count.

### FILE: `.../lint_subject_dn_country_not_printable_string.go`
- **Purpose/Integration:** Registers `e_subject_dn_country_not_printable_string`; subject country must be PrintableString.
- **Symbols/Deps/Risks/Study:** raw subject RDN parse and tag check for `CountryNameOID`.

### FILE: `.../lint_subject_dn_not_printable_characters.go`
- **Purpose/Integration:** Registers `e_subject_dn_not_printable_characters`; rejects control characters in subject DN values.
- **Symbols/Deps/Risks/Study:** decodes UTF-8 over raw ASN.1 value bytes and blocks C0/C1 controls.

### FILE: `.../lint_subject_dn_serial_number_max_length.go`
- **Purpose/Integration:** Registers `e_subject_dn_serial_number_max_length`; subject DN serialNumber attr max 64 chars.
- **Symbols/Deps/Risks/Study:** applies only when `c.Subject.SerialNumber` present.

### FILE: `.../lint_subject_dn_serial_number_not_printable_string.go`
- **Purpose/Integration:** Registers `e_subject_dn_serial_number_not_printable_string`; subject serialNumber DN attribute must be PrintableString.
- **Symbols/Deps/Risks/Study:** raw RDN parse with OID match `util.SerialOID`.

### FILE: `.../lint_subject_email_max_length.go`
- **Purpose/Integration:** Registers `e_subject_email_max_length`; subject email attr max 255 chars.
- **Symbols/Deps/Risks/Study:** scans `c.Subject.EmailAddress` with rune-count; updated RFC5280 appendix bound reflected.

### FILE: `.../lint_subject_empty_without_san.go`
- **Purpose/Integration:** Registers `e_subject_empty_without_san`; empty subject sequence requires SAN extension presence.
- **Symbols/Deps/Risks/Study:** `subjectIsEmpty` defined as `len(cert.Subject.Names)==0`; strict dependency on parsed name model.

### FILE: `.../lint_subject_given_name_max_length.go`
- **Purpose/Integration:** Registers `e_subject_given_name_max_length`; GivenName max 32768 chars.
- **Symbols/Deps/Risks/Study:** iterates `c.Subject.GivenName`; enforces large X.520 bound.

### FILE: `.../lint_subject_given_name_recommended_max_length.go`
- **Purpose/Integration:** Registers warning `w_subject_given_name_recommended_max_length`; recommends <=64 for compatibility.
- **Symbols/Deps/Risks/Study:** advisory check only; helpful interoperability heuristic beyond strict RFC max.

### FILE: `.../lint_subject_info_access_marked_critical.go`
- **Purpose/Integration:** Registers `e_subject_info_access_marked_critical`; SIA must be non-critical.
- **Symbols/Deps/Risks/Study:** direct flag check on `SubjectInfoAccessOID`.

### FILE: `.../lint_subject_locality_name_max_length.go`
- **Purpose/Integration:** Registers `e_subject_locality_name_max_length`; Locality max 128 chars.
- **Symbols/Deps/Risks/Study:** iterates `c.Subject.Locality` with rune-count.

### FILE: `.../lint_subject_not_dn.go`
- **Purpose/Integration:** Registers `e_subject_not_dn`; intended to assert subject is DN type.
- **Symbols/Deps/Risks/Study:** current reflect-type comparison is effectively always true for typed field `c.Subject`; likely low-value/degenerate lint needing design review.

### FILE: `.../lint_subject_organization_name_max_length.go`
- **Purpose/Integration:** Registers `e_subject_organization_name_max_length`; Organization max 64 chars.
- **Symbols/Deps/Risks/Study:** scans `c.Subject.Organization`.

### FILE: `.../lint_subject_organizational_unit_name_max_length.go`
- **Purpose/Integration:** Registers `e_subject_organizational_unit_name_max_length`; OU max 64 chars.
- **Symbols/Deps/Risks/Study:** scans `c.Subject.OrganizationalUnit`.

### FILE: `.../lint_subject_postal_code_max_length.go`
- **Purpose/Integration:** Registers `e_subject_postal_code_max_length`; PostalCode max 16 chars.
- **Symbols/Deps/Risks/Study:** scans `c.Subject.PostalCode`; simple bound enforcement.

### FILE: `.../lint_subject_printable_string_badalpha.go`
- **Purpose/Integration:** Registers `e_subject_printable_string_badalpha`; validates PrintableString alphabet in subject DN raw attrs.
- **Symbols/Deps/Risks/Study:** `printableStringRegex`, `validatePrintableString`; catches illegal PrintableString chars at raw ASN.1 layer with detailed offending OID context.

### FILE: `.../lint_subject_state_name_max_length.go`
- **Purpose/Integration:** Registers `e_subject_state_name_max_length`; State/Province max 128 chars.
- **Symbols/Deps/Risks/Study:** scans `c.Subject.Province`.

### FILE: `.../lint_subject_street_address_max_length.go`
- **Purpose/Integration:** Registers `e_subject_street_address_max_length`; StreetAddress max 128 chars.
- **Symbols/Deps/Risks/Study:** scans `c.Subject.StreetAddress`; citation points to ITU-T X.520 bounds.

### FILE: `.../lint_subject_surname_max_length.go`
- **Purpose/Integration:** Registers `e_subject_surname_max_length`; Surname max 32768 chars.
- **Symbols/Deps/Risks/Study:** scans `c.Subject.Surname`; enforces X.520 upper bound for large DirectoryString fields.

**Cross-file study notes for this group**
- Most files follow a standard zlint pattern: `init` registration + `CheckApplies` scope gate + `Execute` decision.
- Heavy reliance on `util` OID helpers and parsed `x509.Certificate` fields; correctness depends on parser fidelity.
- Several pairs are SAN/IAN mirror lints (DNS/URI/email/empty-sequence), useful for comparative auditing.
- Potential review hotspots: `e_ext_san_not_critical_without_subject` logic, duplicated loop in `name_constraint_maximum_not_absent`, and low-signal `subject_not_dn`.

