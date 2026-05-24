# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/cabf_br/lint_subject_contains_organizational_unit_name_and_no_organization_name.go

Source group: `group-034077-61e538ccf908`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/cabf_br/lint_ca_common_name_missing.go`
- **Purpose:** Enforces BR 7.1.4.3.1: CA certs must include `subject.commonName`.
- **Key symbols/deps:** `caCommonNameMissing`, lint name `e_ca_common_name_missing`, `util.IsCACert`, `x509.Certificate`.
- **Integration/risk/study:** Simple CA-scope gate in lint registry; returns `Error` when CN empty. No normalization or whitespace checks.

### `.../lint_ca_country_name_invalid.go`
- **Purpose:** Validates CA `subject.countryName` values are ISO 3166-1 two-letter codes.
- **Key symbols/deps:** `e_ca_country_name_invalid`, `util.IsISOCountryCode`, applies to `c.IsCA`.
- **Integration/risk/study:** Returns `NA` if country absent (paired with “missing” lint). Multi-value country list supported.

### `.../lint_ca_country_name_missing.go`
- **Purpose:** Requires CA `subject.countryName` presence.
- **Key symbols/deps:** `e_ca_country_name_missing`, `c.IsCA`, checks `c.Subject.Country[0]`.
- **Integration/risk/study:** Complements invalid-country lint; only checks first entry non-empty, not all entries.

### `.../lint_ca_crl_sign_not_set.go`
- **Purpose:** Requires CA `keyUsage` to include `cRLSign`.
- **Key symbols/deps:** `e_ca_crl_sign_not_set`, `util.KeyUsageOID`, bit test `x509.KeyUsageCRLSign`.
- **Integration/risk/study:** Applies only when KU extension exists; missing KU handled by separate lint.

### `.../lint_ca_digital_signature_not_set.go`
- **Purpose:** Notices when CA cert lacks `digitalSignature` (needed for OCSP signing use-cases).
- **Key symbols/deps:** `n_ca_digital_signature_not_set`, KU bit `x509.KeyUsageDigitalSignature`.
- **Integration/risk/study:** `Notice` severity (not hard failure); intent is operational readiness, not strict BR error.

### `.../lint_ca_is_ca.go`
- **Purpose:** Ensures basicConstraints `cA` is `true` for certs that look like CA signers.
- **Key symbols/deps:** `e_ca_is_ca`, ASN.1 parse of `BasicConstOID`, `KeyUsageCertSign`.
- **Integration/risk/study:** Returns `Fatal` on malformed ASN.1. Good example of raw extension parsing vs parsed struct fields.

### `.../lint_ca_key_cert_sign_not_set.go`
- **Purpose:** Requires CA KU `keyCertSign`.
- **Key symbols/deps:** `e_ca_key_cert_sign_not_set`, applies to `IsCA` with KU extension.
- **Integration/risk/study:** Straight bit enforcement; complements CRLSign/KU-critical lints.

### `.../lint_ca_key_usage_missing.go`
- **Purpose:** Requires keyUsage presence for CA certificates.
- **Key symbols/deps:** `e_ca_key_usage_missing`, checks `c.KeyUsage != 0`.
- **Integration/risk/study:** Uses parsed KU value as proxy for extension presence; edge-case if parser defaulting changes.

### `.../lint_ca_key_usage_not_critical.go`
- **Purpose:** Requires CA KU extension marked critical.
- **Key symbols/deps:** `e_ca_key_usage_not_critical`, `util.GetExtFromCert(util.KeyUsageOID)`.
- **Integration/risk/study:** Only runs if KU exists; severity `Error`.

### `.../lint_ca_organization_name_missing.go`
- **Purpose:** Requires CA `subject.organizationName`.
- **Key symbols/deps:** `e_ca_organization_name_missing`, checks first org entry.
- **Integration/risk/study:** Presence-only check; no verified-content semantics.

### `.../lint_cab_dv_conflicts_with_locality.go`
- **Purpose:** For DV policy OID, forbids `localityName` in subject.
- **Key symbols/deps:** `e_cab_dv_conflicts_with_locality`, `util.BRDomainValidatedOID`, `util.TypeInName`.
- **Integration/risk/study:** Subscriber-only via `!IsCACert`; one of a DV-conflict lint family.

### `.../lint_cab_dv_conflicts_with_org.go`
- **Purpose:** For DV policy OID, forbids `organizationName`.
- **Key symbols/deps:** `e_cab_dv_conflicts_with_org`, `util.OrganizationNameOID`.
- **Integration/risk/study:** Same pattern as locality/postal/province/street conflict checks.

### `.../lint_cab_dv_conflicts_with_postal.go`
- **Purpose:** For DV policy OID, forbids `postalCode`.
- **Key symbols/deps:** `e_cab_dv_conflicts_with_postal`, `util.PostalCodeOID`.
- **Integration/risk/study:** Presence-based subject attribute lint.

### `.../lint_cab_dv_conflicts_with_province.go`
- **Purpose:** For DV policy OID, forbids `stateOrProvinceName`.
- **Key symbols/deps:** `e_cab_dv_conflicts_with_province`, `util.StateOrProvinceNameOID`.
- **Integration/risk/study:** Complements locality requirement/prohibition family.

### `.../lint_cab_dv_conflicts_with_street.go`
- **Purpose:** For DV policy OID, forbids `streetAddress`.
- **Key symbols/deps:** `e_cab_dv_conflicts_with_street`, `util.StreetAddressOID`.
- **Integration/risk/study:** Subject hygiene for DV profile.

### `.../lint_cab_iv_requires_personal_name.go`
- **Purpose:** IV policy must include org OR both givenName+surname.
- **Key symbols/deps:** `e_cab_iv_requires_personal_name`, `util.BRIndividualValidatedOID`.
- **Integration/risk/study:** Policy-driven subscriber identity completeness check.

### `.../lint_cab_ov_requires_org.go`
- **Purpose:** OV policy must include `organizationName`.
- **Key symbols/deps:** `e_cab_ov_requires_org`, `util.BROrganizationValidatedOID`.
- **Integration/risk/study:** Core OV subject requirement.

### `.../lint_cert_policy_iv_requires_country.go`
- **Purpose:** IV policy requires `countryName`.
- **Key symbols/deps:** `e_cert_policy_iv_requires_country`, checks `util.CountryNameOID`.
- **Integration/risk/study:** Applies broadly to IV policy (not limited to subscribers in `CheckApplies`).

### `.../lint_cert_policy_iv_requires_province_or_locality.go`
- **Purpose:** IV subscriber certs require locality or province.
- **Key symbols/deps:** `e_cert_policy_iv_requires_province_or_locality`, `util.IsSubscriberCert`.
- **Integration/risk/study:** Correctly scopes 7.1.4.2.2 applicability to subscribers.

### `.../lint_cert_policy_ov_requires_country.go`
- **Purpose:** OV policy requires `countryName`.
- **Key symbols/deps:** `e_cert_policy_ov_requires_country`, OID check + subject type lookup.
- **Integration/risk/study:** Similar to IV-country check but OV policy.

### `.../lint_cert_policy_ov_requires_province_or_locality.go`
- **Purpose:** OV subscriber certs require locality or province.
- **Key symbols/deps:** `e_cert_policy_ov_requires_province_or_locality`, subscriber + OV policy scope.
- **Integration/risk/study:** Helps enforce subject location completeness.

### `.../lint_dh_params_missing.go`
- **Purpose:** DSA certs must include non-empty domain parameters `P/Q/G`.
- **Key symbols/deps:** `e_dsa_params_missing`, `*dsa.PublicKey`, effective/ineffective BR dates.
- **Integration/risk/study:** Historical DSA quality lint; `Fatal` avoided by type assertion guard with `Error/Fatal` semantics.

### `.../lint_dnsname_bad_character_in_label.go`
- **Purpose:** Enforces allowed characters in CN/SAN DNS labels via regex.
- **Key symbols/deps:** `e_dnsname_bad_character_in_label`, compiled regex, `util.CommonNameIsIP`.
- **Integration/risk/study:** Regex allows `_` and `*`; other lints tighten underscore/wildcard constraints.

### `.../lint_dnsname_check_left_label_wildcard.go`
- **Purpose:** Leftmost label wildcard must be exactly `"*"`.
- **Key symbols/deps:** `e_dnsname_left_label_wildcard_correct`, helper `wildcardInLeftLabelIncorrect`.
- **Integration/risk/study:** Applies to all certs (`CheckApplies=true`), including CA certs.

### `.../lint_dnsname_contains_bare_iana_suffix.go`
- **Purpose:** Rejects bare TLD names (e.g., just `com`) in CN/SAN DNS.
- **Key symbols/deps:** `e_dnsname_contains_bare_iana_suffix`, `util.IsInTLDMap`.
- **Integration/risk/study:** Subscriber+DNSNames scope; dependent on TLD map freshness in `util`.

### `.../lint_dnsname_contains_empty_label.go`
- **Purpose:** Rejects empty labels (`..` or trailing dot artifacts).
- **Key symbols/deps:** `e_dnsname_empty_label`, `domainHasEmptyLabel`.
- **Integration/risk/study:** Presence check only; no IDNA canonicalization.

### `.../lint_dnsname_contains_prohibited_reserved_label.go`
- **Purpose:** Forbids reserved LDH labels unless xn-- prefixed (P-label rule).
- **Key symbols/deps:** `e_dnsname_contains_prohibited_reserved_label`, `util.HasReservedLabelPrefix`, `HasXNLabelPrefix`.
- **Integration/risk/study:** SAN-only loop (doesn’t inspect CN).

### `.../lint_dnsname_hyphen_in_sld.go`
- **Purpose:** Disallows SLD starting/ending with hyphen.
- **Key symbols/deps:** `e_dnsname_hyphen_in_sld`, parsed domain helpers `GetParsedSubjectCommonName/GetParsedDNSNames`.
- **Integration/risk/study:** Returns `NA` on parse failures; depends on zcrypto domain parser behavior.

### `.../lint_dnsname_label_too_long.go`
- **Purpose:** Enforces per-label length <= 63.
- **Key symbols/deps:** `e_dnsname_label_too_long`, string split and len check.
- **Integration/risk/study:** Byte-length check on raw label strings; no punycode expansion logic here.

### `.../lint_dnsname_right_label_valid_tld.go`
- **Purpose:** Requires valid TLD at issuance time.
- **Key symbols/deps:** `e_dnsname_not_valid_tld`, `util.HasValidTLD(dns, c.NotBefore)`.
- **Integration/risk/study:** Time-aware validation tied to cert `NotBefore`.

### `.../lint_dnsname_underscore_in_sld.go`
- **Purpose:** Errors on underscore in SLD.
- **Key symbols/deps:** `e_dnsname_underscore_in_sld`, parsed-domain SLD checks.
- **Integration/risk/study:** `NA` on parsing failure; stricter than generic char lint.

### `.../lint_dnsname_underscore_in_trd.go`
- **Purpose:** Warns on underscore in TRD (left-of-SLD labels).
- **Key symbols/deps:** `w_dnsname_underscore_in_trd`, parsed-domain TRD checks.
- **Integration/risk/study:** Warn-level compromise for operational legacy names.

### `.../lint_dnsname_wildcard_left_of_public_suffix.go`
- **Purpose:** Notices wildcard directly left of public suffix (`*.co.uk`-style risk).
- **Key symbols/deps:** `n_dnsname_wildcard_left_of_public_suffix`, checks parsed `SLD == "*"`.
- **Integration/risk/study:** Informational (`Notice`) rather than hard fail.

### `.../lint_dnsname_wildcard_only_in_left_label.go`
- **Purpose:** Forbids wildcard in non-leftmost labels.
- **Key symbols/deps:** `e_dnsname_wildcard_only_in_left_label`, helper `wildcardNotInLeftLabel`.
- **Integration/risk/study:** Global applicability; simple split-based logic.

### `.../lint_dsa_correct_order_in_subgroup.go`
- **Purpose:** Ensures DSA public key has subgroup order (`Y^Q mod P == 1`).
- **Key symbols/deps:** `e_dsa_correct_order_in_subgroup`, big.Int exponentiation.
- **Integration/risk/study:** Cryptographic quality check; DSA-only historic relevance.

### `.../lint_dsa_improper_modulus_or_divisor_size.go`
- **Purpose:** Enforces allowed DSA `(L,N)` sizes.
- **Key symbols/deps:** `e_dsa_improper_modulus_or_divisor_size`, accepted tuples `(2048,224/256),(3072,256)`.
- **Integration/risk/study:** Effective `ZeroDate`; mostly legacy after DSA deprecation.

### `.../lint_dsa_shorter_than_2048_bits.go`
- **Purpose:** Enforces minimum DSA modulus size rule.
- **Key symbols/deps:** `e_dsa_shorter_than_2048_bits`, checks `L>=2048 && N>=244`.
- **Integration/risk/study:** `N>=244` appears unusual (likely intended 224); noteworthy for review.

### `.../lint_dsa_unique_correct_representation.go`
- **Purpose:** Validates DSA public value range `2 <= Y <= P-2`.
- **Key symbols/deps:** `e_dsa_unique_correct_representation`, big.Int bounds.
- **Integration/risk/study:** Companion to subgroup-order lint.

### `.../lint_e_sub_ca_aia_missing.go`
- **Purpose:** Requires AIA extension in subordinate CA certs (historic window).
- **Key symbols/deps:** `e_sub_ca_aia_missing`, effective+ineffective dates (`1.7.1` sunset).
- **Integration/risk/study:** Applies to CA non-root only; policy-window-sensitive.

### `.../lint_ec_improper_curves.go`
- **Purpose:** Restricts ECDSA curves to P-256/P-384/P-521.
- **Key symbols/deps:** `e_ec_improper_curves`, handles `*x509.AugmentedECDSA` and `*ecdsa.PublicKey`.
- **Integration/risk/study:** No nil default branch safety if unknown key type slips in; assumes parser consistency.

### `.../lint_ext_nc_intersects_reserved_ip.go`
- **Purpose:** Rejects nameConstraints permitted IP ranges intersecting IANA reserved space.
- **Key symbols/deps:** `e_ext_nc_intersects_reserved_ip`, `c.PermittedIPAddresses`, `util.IntersectsIANAReserved`.
- **Integration/risk/study:** Date-gated by `NoReservedIP`; only runs when NC extension exists.

### `.../lint_ext_san_contains_reserved_ip.go`
- **Purpose:** Rejects SAN IPs in IANA reserved ranges.
- **Key symbols/deps:** `e_ext_san_contains_reserved_ip`, loops `c.IPAddresses`.
- **Integration/risk/study:** Applies after reserved-IP prohibition date.

### `.../lint_ext_san_critical_with_subject_dn.go`
- **Purpose:** Warns when SAN is critical while subject DN is non-empty.
- **Key symbols/deps:** `w_ext_san_critical_with_subject_dn`, `util.NotAllNameFieldsAreEmpty`.
- **Integration/risk/study:** RFC 5280 “SHOULD non-critical” guidance enforcement.

### `.../lint_ext_san_directory_name_present.go`
- **Purpose:** Forbids `directoryName` SAN type for BR subscriber profile.
- **Key symbols/deps:** `e_ext_san_directory_name_present`, checks `c.DirectoryNames != nil`.
- **Integration/risk/study:** One of several SAN-type exclusion lints.

### `.../lint_ext_san_edi_party_name_present.go`
- **Purpose:** Forbids `ediPartyName` SAN type.
- **Key symbols/deps:** `e_ext_san_edi_party_name_present`, checks `c.EDIPartyNames`.
- **Integration/risk/study:** Same SAN type narrowing family.

### `.../lint_ext_san_missing.go`
- **Purpose:** Requires SAN extension in subscriber certs.
- **Key symbols/deps:** `e_ext_san_missing`, applies to non-CA certs.
- **Integration/risk/study:** Foundational BR compliance gate used by many downstream checks.

### `.../lint_ext_san_other_name_present.go`
- **Purpose:** Forbids `otherName` SAN entries.
- **Key symbols/deps:** `e_ext_san_other_name_present`, checks `c.OtherNames`.
- **Integration/risk/study:** BR 7.1.4.2.1-constrained SAN typing.

### `.../lint_ext_san_registered_id_present.go`
- **Purpose:** Forbids `registeredID` SAN entries.
- **Key symbols/deps:** `e_ext_san_registered_id_present`, checks `c.RegisteredIDs`.
- **Integration/risk/study:** SAN profile restriction.

### `.../lint_ext_san_rfc822_name_present.go`
- **Purpose:** Forbids `rfc822Name` (email) SAN entries.
- **Key symbols/deps:** `e_ext_san_rfc822_name_present`, checks `c.EmailAddresses`.
- **Integration/risk/study:** Strict WebPKI SAN type confinement.

### `.../lint_ext_san_uniform_resource_identifier_present.go`
- **Purpose:** Forbids URI SAN entries.
- **Key symbols/deps:** `e_ext_san_uniform_resource_identifier_present`, checks `c.URIs`.
- **Integration/risk/study:** SAN restriction for BR server cert profile.

### `.../lint_ext_tor_service_descriptor_hash_invalid.go`
- **Purpose:** Validates TorServiceDescriptor extension structure/coverage for relevant `.onion` EV/v2 cases.
- **Key symbols/deps:** `e_ext_tor_service_descriptor_hash_invalid`, helpers `lintOnionURL`, `failResult`, maps of expected hash algorithms/bits.
- **Integration/risk/study:** Complex cross-field consistency lint (subjects vs descriptors). Strong detail diagnostics; high-value for `.onion` correctness.

### `.../lint_extra_subject_common_names.go`
- **Purpose:** Warns if multiple `subject.commonName` values exist.
- **Key symbols/deps:** `w_extra_subject_common_names`, checks `len(c.Subject.CommonNames)>1`.
- **Integration/risk/study:** Intent-based warning, not explicit BR hard prohibition.

### `.../lint_invalid_certificate_version.go`
- **Purpose:** Requires X.509 version 3 certs.
- **Key symbols/deps:** `e_invalid_certificate_version`, checks `cert.Version != 3`.
- **Integration/risk/study:** Universal applicability, simple baseline invariant.

### `.../lint_no_underscores_before_1_6_2.go`
- **Purpose:** Pre-BR 1.6.2 underscore prohibition for SAN DNS names.
- **Key symbols/deps:** `e_no_underscores_before_1_6_2`, has `IneffectiveDate util.CABFBRs_1_6_2_Date`.
- **Integration/risk/study:** Historical transition lint with explanatory details in result.

### `.../lint_ocsp_id_pkix_ocsp_nocheck_ext_not_included_server_auth.go`
- **Purpose:** OCSP responder certs used for serverAuth must include `id-pkix-ocsp-nocheck`.
- **Key symbols/deps:** `e_ocsp_id_pkix_ocsp_nocheck_ext_not_included_server_auth`, `util.IsDelegatedOCSPResponderCert`, `util.OscpNoCheckOID`.
- **Integration/risk/study:** Tight specialized profile enforcement.

### `.../lint_old_root_ca_rsa_mod_less_than_2048_bits.go`
- **Purpose:** Historical RSA key-size minimum for old root CA validity windows.
- **Key symbols/deps:** `e_old_root_ca_rsa_mod_less_than_2048_bits`, date check vs `NoRSA1024RootDate`.
- **Integration/risk/study:** Temporal rule for archival cert analysis.

### `.../lint_old_sub_ca_rsa_mod_less_than_1024_bits.go`
- **Purpose:** Historical minimum modulus for old subordinate CA certs.
- **Key symbols/deps:** `e_old_sub_ca_rsa_mod_less_than_1024_bits`, both start/end date gating in `CheckApplies`.
- **Integration/risk/study:** Contains TODO-like stray comment (“CHANGE THIS COMMENT...”), minor maintainability smell.

### `.../lint_old_sub_cert_rsa_mod_less_than_1024_bits.go`
- **Purpose:** Historical minimum RSA size for old subscriber certs ending by 2013.
- **Key symbols/deps:** `e_old_sub_cert_rsa_mod_less_than_1024_bits`, end-date gate `NoRSA1024Date`.
- **Integration/risk/study:** Temporal exception handling pattern.

### `.../lint_organizational_unit_name_prohibited.go`
- **Purpose:** Prohibits OU in subscriber certs from BR-defined date.
- **Key symbols/deps:** `e_organizational_unit_name_prohibited`, `EffectiveDate util.CABFBRs_OU_Prohibited_Date`.
- **Integration/risk/study:** Straight `Subject.OrganizationalUnit != nil` check; no CA scope.

### `.../lint_prohibit_dsa_usage.go`
- **Purpose:** Errors on DSA public key usage after BR 1.7.1.
- **Key symbols/deps:** `e_br_prohibit_dsa_usage`, effective date `CABFBRs_1_7_1_Date`.
- **Integration/risk/study:** Decommission guard for legacy algorithm.

### `.../lint_public_key_type_not_allowed.go`
- **Purpose:** Ensures parsed public key algorithm is recognized (not unknown).
- **Key symbols/deps:** `e_public_key_type_not_allowed`, checks `alg != UnknownPublicKeyAlgorithm`.
- **Integration/risk/study:** Description mentions RSA/DSA/ECDSA but implementation allows any non-unknown parser-recognized type.

### `.../lint_root_ca_basic_constraints_path_len_constraint_field_present.go`
- **Purpose:** Warns when root CA basicConstraints includes pathLenConstraint.
- **Key symbols/deps:** `w_root_ca_basic_constraints_path_len_constraint_field_present`, ASN.1 raw parsing.
- **Integration/risk/study:** Distinguishes absent pathLen from present-bytes; `Fatal` on malformed extension.

### `.../lint_root_ca_contains_cert_policy.go`
- **Purpose:** Warns if root CA cert has certificatePolicies extension.
- **Key symbols/deps:** `w_root_ca_contains_cert_policy`, root-only scope.
- **Integration/risk/study:** BR “SHOULD NOT” mapping to warning.

### `.../lint_root_ca_extended_key_usage_present.go`
- **Purpose:** Errors if root CA contains EKU extension.
- **Key symbols/deps:** `e_root_ca_extended_key_usage_present`, checks `util.EkuSynOid`.
- **Integration/risk/study:** Hard prohibition for root profile.

### `.../lint_root_ca_key_usage_must_be_critical.go`
- **Purpose:** Requires root CA KU extension critical bit.
- **Key symbols/deps:** `e_root_ca_key_usage_must_be_critical`, root+KU scope.
- **Integration/risk/study:** Paired with root KU presence lint.

### `.../lint_root_ca_key_usage_present.go`
- **Purpose:** Requires KU extension on root CAs.
- **Key symbols/deps:** `e_root_ca_key_usage_present`, root scope.
- **Integration/risk/study:** Basic profile completeness check.

### `.../lint_rsa_mod_factors_smaller_than_752_bits.go`
- **Purpose:** Warns if RSA modulus may have factors smaller than 752.
- **Key symbols/deps:** `w_rsa_mod_factors_smaller_than_752`, `util.PrimeNoSmallerThan752`.
- **Integration/risk/study:** Advisory crypto-quality check; computational helper in `util` is key dependency.

### `.../lint_rsa_mod_less_than_2048_bits.go`
- **Purpose:** Enforces RSA >=2048 bits for certs valid beyond cutoff.
- **Key symbols/deps:** `e_rsa_mod_less_than_2048_bits`, date check `OnOrAfter(NotAfter, NoRSA1024Date)`.
- **Integration/risk/study:** Uses NotAfter cutoff, not issue date.

### `.../lint_rsa_mod_not_odd.go`
- **Purpose:** Warns if RSA modulus is not odd.
- **Key symbols/deps:** `w_rsa_mod_not_odd`, big.Int `%2` check.
- **Integration/risk/study:** Advisory only; malformed parser outputs could trigger.

### `.../lint_rsa_public_exponent_not_in_range.go`
- **Purpose:** Warns when RSA exponent outside recommended [65537, 2^256-1).
- **Key symbols/deps:** `w_rsa_public_exponent_not_in_range`, precomputed `upperBound`.
- **Integration/risk/study:** Uses int exponent from Go RSA key; upper bound practically unreachable in standard keys.

### `.../lint_rsa_public_exponent_not_odd.go`
- **Purpose:** Errors if RSA exponent is even.
- **Key symbols/deps:** `e_rsa_public_exponent_not_odd`, `key.E%2`.
- **Integration/risk/study:** Hard cryptographic sanity condition.

### `.../lint_rsa_public_exponent_too_small.go`
- **Purpose:** Errors if RSA exponent < 3.
- **Key symbols/deps:** `e_rsa_public_exponent_too_small`, integer bound check.
- **Integration/risk/study:** Minimum mandatory bound; complements oddness/range lints.

### `.../lint_san_dns_name_onion_invalid.go`
- **Purpose:** Validates `.onion` SAN/CN format and policy constraints (v2 vs v3, base32 charset).
- **Key symbols/deps:** `e_san_dns_name_onion_invalid`, constants `onionV2Len/onionV3Len`, `base32SubsetRegex`, EV policy checks.
- **Integration/risk/study:** Central `.onion` correctness lint with detailed per-name errors.

### `.../lint_san_dns_name_onion_not_ev_cert.go`
- **Purpose:** Pre-SC27 rule: subscriber certs with `.onion` must be EV.
- **Key symbols/deps:** `e_san_dns_name_onion_not_ev_cert`, applies only before `CABFBRs_1_6_9_Date`.
- **Integration/risk/study:** Historical migration lint for ballot transition.

### `.../lint_signature_algorithm_not_supported.go`
- **Purpose:** Validates cert signature algorithm against allowed/warn lists.
- **Key symbols/deps:** `e_signature_algorithm_not_supported`, maps `passSigAlgs`, `warnSigAlgs`.
- **Integration/risk/study:** Treats RSA-PSS as `Warn`, unknown as `Error`; SHA1 allowed here but separately date-restricted by another lint.

### `.../lint_sub_ca_aia_does_not_contain_issuing_ca_url.go`
- **Purpose:** Warns if sub-CA AIA lacks HTTP issuing CA URL.
- **Key symbols/deps:** `w_sub_ca_aia_does_not_contain_issuing_ca_url`, scans `IssuingCertificateURL`.
- **Integration/risk/study:** “SHOULD contain” mapped to warning.

### `.../lint_sub_ca_aia_marked_critical.go`
- **Purpose:** Errors if sub-CA AIA is critical.
- **Key symbols/deps:** `e_sub_ca_aia_marked_critical`, `util.AiaOID`.
- **Integration/risk/study:** Presence+criticality enforcement pair.

### `.../lint_sub_ca_certificate_policies_marked_critical.go`
- **Purpose:** Warns if sub-CA certPolicies extension is critical.
- **Key symbols/deps:** `w_sub_ca_certificate_policies_marked_critical`.
- **Integration/risk/study:** BR “SHOULD NOT critical” mapping.

### `.../lint_sub_ca_certificate_policies_missing.go`
- **Purpose:** Requires sub-CA certPolicies extension.
- **Key symbols/deps:** `e_sub_ca_certificate_policies_missing`, sub-CA scope.
- **Integration/risk/study:** Hard requirement for subordinate CA profile.

### `.../lint_sub_ca_crl_distribution_points_does_not_contain_url.go`
- **Purpose:** Requires HTTP URL in sub-CA CRL distribution points.
- **Key symbols/deps:** `e_sub_ca_crl_distribution_points_does_not_contain_url`, `CRLDistributionPoints`.
- **Integration/risk/study:** Value-content enforcement beyond mere extension presence.

### `.../lint_sub_ca_crl_distribution_points_marked_critical.go`
- **Purpose:** Errors if sub-CA CRLDP marked critical.
- **Key symbols/deps:** `e_sub_ca_crl_distribution_points_marked_critical`.
- **Integration/risk/study:** Criticality rule complementing missing/url lints.

### `.../lint_sub_ca_crl_distribution_points_missing.go`
- **Purpose:** Requires CRLDP extension in sub-CA certs.
- **Key symbols/deps:** `e_sub_ca_crl_distribution_points_missing`.
- **Integration/risk/study:** Hard presence requirement.

### `.../lint_sub_ca_eku_critical.go`
- **Purpose:** Warns when sub-CA EKU is marked critical.
- **Key symbols/deps:** `w_sub_ca_eku_critical`, effective date `CABV116Date`.
- **Integration/risk/study:** Applies only if EKU exists; profile advisory.

### `.../lint_sub_ca_eku_missing.go`
- **Purpose:** Notices when sub-CA EKU missing (technical constraint guidance).
- **Key symbols/deps:** `n_sub_ca_eku_missing`.
- **Integration/risk/study:** Informational signal, not strict failure.

### `.../lint_sub_ca_eku_valid_fields.go`
- **Purpose:** Notices when sub-CA EKU lacks serverAuth/clientAuth.
- **Key symbols/deps:** `n_sub_ca_eku_not_technically_constrained`, loops `c.ExtKeyUsage`.
- **Integration/risk/study:** Encodes “technically constrained” heuristic.

### `.../lint_sub_ca_name_constraints_not_critical.go`
- **Purpose:** Warns if sub-CA nameConstraints present but non-critical.
- **Key symbols/deps:** `w_sub_ca_name_constraints_not_critical`, `NameConstOID`.
- **Integration/risk/study:** BR exception-aware advisory relative to RFC 5280.

### `.../lint_sub_cert_aia_does_not_contain_issuing_ca_url.go`
- **Purpose:** Warns when subscriber AIA lacks issuing CA cert URL.
- **Key symbols/deps:** `w_sub_cert_aia_does_not_contain_issuing_ca_url`, scans `IssuingCertificateURL`.
- **Integration/risk/study:** “SHOULD” guidance lint.

### `.../lint_sub_cert_aia_does_not_contain_ocsp_url.go`
- **Purpose:** Requires subscriber AIA to include HTTP OCSP URL.
- **Key symbols/deps:** `e_sub_cert_aia_does_not_contain_ocsp_url`, scans `OCSPServer`.
- **Integration/risk/study:** Hard requirement; typo in description (“OSCP”) is cosmetic.

### `.../lint_sub_cert_aia_marked_critical.go`
- **Purpose:** Errors if subscriber AIA is critical.
- **Key symbols/deps:** `e_sub_cert_aia_marked_critical`.
- **Integration/risk/study:** Applies when AIA extension present.

### `.../lint_sub_cert_aia_missing.go`
- **Purpose:** Requires subscriber AIA extension presence.
- **Key symbols/deps:** `e_sub_cert_aia_missing`.
- **Integration/risk/study:** Core subscriber profile requirement (except stapling cases are not explicitly modeled here).

### `.../lint_sub_cert_cert_policy_empty.go`
- **Purpose:** Requires subscriber certPolicies extension and non-nil parsed policy IDs.
- **Key symbols/deps:** `e_sub_cert_cert_policy_empty`.
- **Integration/risk/study:** Guards both extension presence and parsed identifiers; parser behavior matters.

### `.../lint_sub_cert_certificate_policies_marked_critical.go`
- **Purpose:** Warns if certPolicies is critical.
- **Key symbols/deps:** `w_sub_cert_certificate_policies_marked_critical`.
- **Integration/risk/study:** Applies whenever certPolicies extension exists.

### `.../lint_sub_cert_certificate_policies_missing.go`
- **Purpose:** Requires subscriber certPolicies extension.
- **Key symbols/deps:** `e_sub_cert_certificate_policies_missing`.
- **Integration/risk/study:** Hard presence rule.

### `.../lint_sub_cert_country_name_must_appear.go`
- **Purpose:** Requires countryName when org/givenName/surname exists.
- **Key symbols/deps:** `e_sub_cert_country_name_must_appear`, effective date `CABGivenNameDate`.
- **Integration/risk/study:** Conditional subject completeness logic.

### `.../lint_sub_cert_crl_distribution_points_does_not_contain_url.go`
- **Purpose:** If CRLDP present, requires HTTP URL in subscriber cert.
- **Key symbols/deps:** `e_sub_cert_crl_distribution_points_does_not_contain_url`.
- **Integration/risk/study:** Value-content check for optional extension.

### `.../lint_sub_cert_crl_distribution_points_marked_critical.go`
- **Purpose:** If CRLDP present, it must not be critical.
- **Key symbols/deps:** `e_sub_cert_crl_distribution_points_marked_critical`.
- **Integration/risk/study:** Optional-extension correctness check.

### `.../lint_sub_cert_eku_extra_values.go`
- **Purpose:** Warns if subscriber EKU contains values beyond serverAuth/clientAuth/emailProtection.
- **Key symbols/deps:** `w_sub_cert_eku_extra_values`, iterates `c.ExtKeyUsage`.
- **Integration/risk/study:** Encodes SHOULD NOT for extra usages; stops at first disallowed value.

### `.../lint_sub_cert_eku_missing.go`
- **Purpose:** Requires EKU extension in subscriber certs.
- **Key symbols/deps:** `e_sub_cert_eku_missing`.
- **Integration/risk/study:** Base EKU presence gate.

### `.../lint_sub_cert_eku_server_auth_client_auth_missing.go`
- **Purpose:** Requires EKU include serverAuth or clientAuth.
- **Key symbols/deps:** `e_sub_cert_eku_server_auth_client_auth_missing`.
- **Integration/risk/study:** Note: applies whenever `ExtKeyUsage != nil`, including CA certs if present.

### `.../lint_sub_cert_gn_sn_contains_policy.go`
- **Purpose:** If givenName/surname present, requires IV policy OID `2.23.140.1.2.3`.
- **Key symbols/deps:** `e_sub_cert_given_name_surname_contains_correct_policy`, policy scan.
- **Integration/risk/study:** Good cross-check between subject identity fields and policy semantics.

### `.../lint_sub_cert_is_ca.go`
- **Purpose:** Ensures subscriber profile certs don’t set basicConstraints `cA=true`.
- **Key symbols/deps:** `e_sub_cert_not_is_ca`, applies when KU lacks `CertSign` but BC exists, ASN.1 parse.
- **Integration/risk/study:** Narrow applicability; some nonstandard subscriber cases may bypass if KU missing.

### `.../lint_sub_cert_key_usage_cert_sign_bit_set.go`
- **Purpose:** Forbids `keyCertSign` bit in subscriber KU.
- **Key symbols/deps:** `e_sub_cert_key_usage_cert_sign_bit_set`.
- **Integration/risk/study:** Applies only when KU extension present.

### `.../lint_sub_cert_key_usage_crl_sign_bit_set.go`
- **Purpose:** Forbids `cRLSign` bit in subscriber KU.
- **Key symbols/deps:** `e_sub_cert_key_usage_crl_sign_bit_set`.
- **Integration/risk/study:** Companion lint to certSign-bit check.

### `.../lint_sub_cert_locality_name_must_appear.go`
- **Purpose:** Requires locality when identity fields present and province absent.
- **Key symbols/deps:** `e_sub_cert_locality_name_must_appear`.
- **Integration/risk/study:** One branch of locality/province conditional pair.

### `.../lint_sub_cert_locality_name_must_not_appear.go`
- **Purpose:** Forbids locality when org/givenName/surname are all absent.
- **Key symbols/deps:** `e_sub_cert_locality_name_must_not_appear`.
- **Integration/risk/study:** Prevents unnecessary identity fields in minimal-subject certs.

### `.../lint_sub_cert_or_sub_ca_using_sha1.go`
- **Purpose:** Prohibits SHA-1 signatures for new sub-CA/subscriber certs after cutoff.
- **Key symbols/deps:** `e_sub_cert_or_sub_ca_using_sha1`, effective date `NO_SHA1`.
- **Integration/risk/study:** Applies globally post-effective-date; signature algorithm family check.

### `.../lint_sub_cert_postal_code_prohibited.go`
- **Purpose:** Forbids postalCode when org/givenName/surname all absent.
- **Key symbols/deps:** `e_sub_cert_postal_code_must_not_appear`.
- **Integration/risk/study:** Includes comment clarifying BR wording ambiguity (“or” vs intended “and”).

### `.../lint_sub_cert_province_must_appear.go`
- **Purpose:** Requires province when identity fields present and locality absent.
- **Key symbols/deps:** `e_sub_cert_province_must_appear`.
- **Integration/risk/study:** Complementary to locality-must-appear logic.

### `.../lint_sub_cert_province_must_not_appear.go`
- **Purpose:** Forbids province when org/givenName/surname all absent.
- **Key symbols/deps:** `e_sub_cert_province_must_not_appear`.
- **Integration/risk/study:** Minimal subject profile enforcement.

### `.../lint_sub_cert_sha1_expiration_too_long.go`
- **Purpose:** Warns when SHA-1 subscriber cert expires after 2017-01-01.
- **Key symbols/deps:** `w_sub_cert_sha1_expiration_too_long`, constant `sha1SunsetDate`.
- **Integration/risk/study:** Transitional risk signal, not hard error.

### `.../lint_sub_cert_street_address_should_not_exist.go`
- **Purpose:** Forbids streetAddress when org/givenName/surname all absent.
- **Key symbols/deps:** `e_sub_cert_street_address_should_not_exist`.
- **Integration/risk/study:** Subject minimization/control lint.

### `.../lint_sub_cert_valid_time_longer_than_39_months.go`
- **Purpose:** Enforces 39-month max validity for specific issuance era.
- **Key symbols/deps:** `e_sub_cert_valid_time_longer_than_39_months`, `NotBefore.AddDate(0,39,0)`.
- **Integration/risk/study:** Date-window enforcement mostly delegated by effective date.

### `.../lint_sub_cert_valid_time_longer_than_825_days.go`
- **Purpose:** Enforces 825-day max validity for later issuance era.
- **Key symbols/deps:** `e_sub_cert_valid_time_longer_than_825_days`, `AddDate(0,0,825)`.
- **Integration/risk/study:** Another era-specific subscriber lifetime cap.

### `.../lint_subject_common_name_included.go`
- **Purpose:** Notices that subscriber CN is deprecated (discouraged).
- **Key symbols/deps:** `n_subject_common_name_included`, non-CA scope.
- **Integration/risk/study:** `Notice` on CN presence, pass when absent.

### `.../lint_subject_common_name_not_exactly_from_san.go`
- **Purpose:** Post-BR 1.8.0 strict check: every CN value must exactly match SAN dNSName or iPAddress string.
- **Key symbols/deps:** `e_subject_common_name_not_exactly_from_san`, iterates `Subject.CommonNames`.
- **Integration/risk/study:** Exact string match (no case-fold for DNS); stricter than pre-1.8.0 behavior.

### `.../lint_subject_common_name_not_from_san.go`
- **Purpose:** Pre-BR 1.8.0 CN must come from SAN (case-insensitive DNS match).
- **Key symbols/deps:** `e_subject_common_name_not_from_san`, `IneffectiveDate CABFBRs_1_8_0_Date`, `strings.EqualFold`.
- **Integration/risk/study:** Historical predecessor to exact-match lint.

### `.../lint_subject_contains_malformed_arpa_ip.go`
- **Purpose:** Warns on malformed reverse-DNS `.in-addr.arpa` / `.ip6.arpa` subject names.
- **Key symbols/deps:** `w_subject_contains_malformed_arpa_ip`, helpers `lintReversedIPAddressLabels`, shared constants from reserved-arpa lint file.
- **Integration/risk/study:** Structural validation only; reserved-range checking delegated to sibling lint.

### `.../lint_subject_contains_noninformational_value.go`
- **Purpose:** Rejects subject attributes with only placeholder metadata (`.`, `-`, spaces, etc.).
- **Key symbols/deps:** `e_subject_contains_noninformational_value`, helper `checkAlphaNumericOrUTF8Present`.
- **Integration/risk/study:** Generic subject sanitation across all certs; may allow symbolic strings if any non-ASCII rune present.

### `.../lint_subject_contains_organizational_unit_name_and_no_organization_name.go`
- **Purpose:** Forbids OU when O is absent.
- **Key symbols/deps:** `e_subject_contains_organizational_unit_name_and_no_organization_name`, `TypeInName` checks.
- **Integration/risk/study:** Captures one OU prohibition branch; date-gated by BR 1.7.9.

### `.../lint_subject_contains_reserved_arpa_ip.go`
- **Purpose:** Errors when well-formed reverse-DNS `.arpa` names map to reserved IPs (or wrong address family for zone).
- **Key symbols/deps:** `e_subject_contains_reserved_arpa_ip`, constants for rDNS label counts/suffixes, helpers `reversedLabelsToIPv4/IPv6`, `util.IsIANAReserved`.
- **Integration/risk/study:** Paired with malformed-arpa warning lint; only evaluates well-formed label counts for reserved-IP verdict.

