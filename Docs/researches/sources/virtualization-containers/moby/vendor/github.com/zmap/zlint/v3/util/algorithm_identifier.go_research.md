# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/algorithm_identifier.go

Source group: `group-034085-a865ea07e92c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/algorithm_identifier.go`
- **Purpose:** ASN.1 helpers for certificate algorithm identifiers (signature/public key), with strict RSA `AlgorithmIdentifier` NULL-parameter checks.
- **Important symbols/config:** `RSAAlgorithmIDToDER` (canonical DER blobs per RSA OID), `CheckAlgorithmIDParamNotNULL`, `GetSignatureAlgorithmInTBSEncoded`, `GetPublicKeyOID`, `GetPublicKeyAidEncoded`, plus `OidSignatureSHA224withECDSA`.
- **Dependencies:** `zcrypto/cryptobyte`, `zcrypto/encoding/asn1`, `zcrypto/x509`.
- **Integration role:** Used by lints that enforce exact DER/canonical encoding and inspect raw TBS/SPKI algorithm fields.
- **Risks:** Very strict byte-wise checks can reject semantically equivalent but non-canonical encodings; final fallback error (`"appears correct, but didn't match byte-wise comparison"`) is intentionally strict but may confuse users.
- **Study notes:** This file prefers “raw encoded element” extraction (`ReadAnyASN1Element`) to preserve tag+length for lint-level fidelity.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/ca.go`
- **Purpose:** Certificate role classification helpers (CA/root/subscriber/OCSP responder/server-auth).
- **Important symbols/config:** `IsCACert`, `IsRootCA`, `IsSubCA`, `IsSelfSigned`, `IsSubscriberCert`, `IsDelegatedOCSPResponderCert`, `IsServerAuthCert`.
- **Dependencies:** `zcrypto/x509`, plus local `HasEKU`.
- **Integration role:** Common predicates used by lint `CheckApplies`/policy branching.
- **Risks:** Relies on parsed `x509.Certificate` booleans (`IsCA`, `SelfSigned`), not full path validation semantics.
- **Study notes:** `IsServerAuthCert` treats empty EKU as valid-for-server-auth (standard-compatible default behavior).

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/countries.go`
- **Purpose:** Validate 2-letter country codes against an internal allowlist.
- **Important symbols/config:** `countries` map, `IsISOCountryCode`; includes special entries like `XX`.
- **Dependencies:** stdlib `strings`.
- **Integration role:** Used in subject/issuer DN country checks.
- **Risks:** Static list aging and unclear provenance (`TODO` notes source missing); includes legacy/exceptional codes.
- **Study notes:** Input is normalized with `strings.ToUpper`.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/eku.go`
- **Purpose:** Minimal EKU presence helper.
- **Important symbols/config:** `HasEKU(cert, eku)`.
- **Dependencies:** `zcrypto/x509`.
- **Integration role:** Building block for EKU-based lints and CA role checks.
- **Risks:** Only checks `ExtKeyUsage` slice values, not unknown/custom EKU OIDs.
- **Study notes:** Simple linear scan; no side effects.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/encodings.go`
- **Purpose:** String/ASN.1 encoding utilities for DN/SAN validation.
- **Important symbols/config:** `CheckRDNSequenceWhiteSpace`, `IsIA5String`, `IsInPrefSyn`, `AllAlternateNameWithTagAreIA5`, `IsEmptyASN1Sequence`, `ParseBMPString`.
- **Dependencies:** `zcrypto/encoding/asn1`, `zcrypto/x509/pkix`, regex/unicode packages.
- **Integration role:** Used by lints checking SAN/DN syntax, whitespace, IA5 constraints, BMPString decoding.
- **Risks:** `IsInPrefSyn` compiles regex on each call (avoidable overhead); `IsEmptyASN1Sequence` treats `len<2` as empty by design (broad behavior).
- **Study notes:** `ParseBMPString` strips optional NUL terminator and decodes UTF-16 BE code units.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/ev.go`
- **Purpose:** EV policy detection via known EV policy OID set.
- **Important symbols/config:** `evoids` map, `IsEV([]ObjectIdentifier)`, `OnionTLD = ".onion"`.
- **Dependencies:** `zcrypto/encoding/asn1`.
- **Integration role:** EV lint gating/logic based on certificate policies.
- **Risks:** Static OID list can drift from ecosystem changes if not updated.
- **Study notes:** Fast membership check via stringified OID map.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/fqdn.go`
- **Purpose:** Domain/URI authority parsing and host classification helpers.
- **Important symbols/config:** wildcard/question-mark stripping, `IsFQDN`, `GetAuthority`, `GetHost`, `IsFQDNOrIP`, `DNSNamesExist`, `CommonNameIsIP`.
- **Dependencies:** stdlib `net`, `url`, `strings`; `zcrypto/util` and `zcrypto/x509`.
- **Integration role:** Input normalization for name/URI lints.
- **Risks:** `GetHost` is simplistic (not robust for bracketed IPv6 or complex userinfo/ports); `IsFQDN` delegates to `zcutil.IsURL` despite name suggesting strict FQDN validation.
- **Study notes:** `GetAuthority` intentionally enforces RFC3986 `scheme://authority` presence.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/gtld.go`
- **Purpose:** TLD validity checks against delegation/removal dates.
- **Important symbols/config:** `GTLDPeriod`, `GTLDPeriod.Valid`, `HasValidTLD`, `IsInTLDMap`, `CertificateSubjInTLD`, `GTLDPeriodDateFormat`.
- **Dependencies:** stdlib `time`, `strings`, `fmt`; `zcrypto/x509`; generated `tldMap`.
- **Integration role:** Time-aware domain/TLD policy checks.
- **Risks:** Assumes generated dates are parse-safe; domain suffix checks are string-based and do not perform full IDNA/canonical DNS normalization.
- **Study notes:** Distinguishes “ever delegated” (`IsInTLDMap`) from “delegated at issuance time” (`HasValidTLD`).

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/gtld_map.go`
- **Purpose:** Generated registry snapshot mapping TLD label -> `{DelegationDate, RemovalDate}`.
- **Important symbols/config:** `tldMap` huge static map; includes special `.onion` note.
- **Dependencies:** `GTLDPeriod` type from `gtld.go`.
- **Integration role:** Data backbone for all TLD-time validation logic.
- **Risks:** Snapshot staleness unless regenerated (`go:generate zlint-gtld-update`); very large static table impacts binary/data size.
- **Study notes:** Marked generated/DO NOT EDIT; correctness depends on update pipeline.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/idna.go`
- **Purpose:** IDNA label prefix checks and safe Unicode conversion wrapper.
- **Important symbols/config:** `HasReservedLabelPrefix`, `HasXNLabelPrefix`, `IdnaToUnicode`; regexes for reserved and ACE prefixes.
- **Dependencies:** `golang.org/x/net/idna`, stdlib regex.
- **Integration role:** Domain label linting and normalization.
- **Risks:** Wrapper is a targeted workaround for historical Go IDNA ACE-case bug; behavior coupled to external library semantics.
- **Study notes:** Coerces `xn--` prefix to lowercase before conversion.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/ip.go`
- **Purpose:** Reserved/special IP and CIDR detection based on IANA ranges.
- **Important symbols/config:** `IsIANAReserved`, `IntersectsIANAReserved`, `reservedNetworks` initialized in `init()` from categorized CIDRs.
- **Dependencies:** stdlib `net`, `fmt`.
- **Integration role:** Lints forbidding reserved IP SANs/CIDRs.
- **Risks:** Static embedded CIDR list can become outdated; overlap/duplication is intentional but increases maintenance burden.
- **Study notes:** First gates on `IsGlobalUnicast`; then checks explicit registry-derived CIDRs.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/ku.go`
- **Purpose:** KeyUsage constants-to-name map and bitmask helpers.
- **Important symbols/config:** `KeyUsageToString`, `HasKeyUsageOID`, `HasKeyUsage`, `KeyUsageIsPresent`.
- **Dependencies:** `zcrypto/x509`; local `IsExtInCert`.
- **Integration role:** Reused by key usage lints for presence and diagnostics.
- **Risks:** `HasKeyUsage` checks bitmap only, independent of extension presence (documented but easy to misuse).
- **Study notes:** Separates syntactic extension existence from semantic bit checks.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/names.go`
- **Purpose:** Name-attribute OID classification utilities.
- **Important symbols/config:** `IsNameAttribute`, `nameAttributePrefix`, `nameAttributeLeaves`, `NotAllNameFieldsAreEmpty`.
- **Dependencies:** `zcrypto/encoding/asn1`, `zcrypto/x509/pkix`.
- **Integration role:** DN parsing checks (e.g., whitespace handling only for name attributes).
- **Risks:** Restricts to OIDs with exact length 4 and `2.5.4.*`; excludes nonstandard/longer enterprise name attributes by design.
- **Study notes:** Includes RFC 5280 attributes plus Go `pkix` extras (`street`, `postalCode`).

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/oid.go`
- **Purpose:** Central OID catalog + extension/name/policy helper functions.
- **Important symbols/config:** many OID constants (extensions, CABF policies, algos), `IsExtInCert`, `GetExtFromCert`, `SliceContainsOID`, `TypeInName`, `GetMappedPolicies`.
- **Dependencies:** `zcrypto/encoding/asn1`, `zcrypto/x509`, `zcrypto/x509/pkix`.
- **Integration role:** Shared namespace for virtually all lints touching OIDs/extensions.
- **Risks:** OID sprawl and stale constants risk; `GetMappedPolicies` is strict and returns coarse error strings for malformed encodings.
- **Study notes:** `GetExtFromCert` uses `cert.ExtensionsMap` for O(1) lookups (zcrypto-specific optimization).

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/onion.go`
- **Purpose:** Detect `.onion` v2/v3 hostnames and whether cert SAN/CN contains them.
- **Important symbols/config:** lowercase `onionBase32Encoding`, `IsOnionV3Address`, `IsOnionV2Address`, `IsOnionV3Cert`, `IsOnionV2Cert`, `anyAreOnionVX`, `allAreOnionVX`.
- **Dependencies:** stdlib `encoding/base32`, `strings`; `zcrypto/x509`.
- **Integration role:** Tor/onion-specific policy lints.
- **Risks:** `IsOnionV2Address` uses `HasSuffix(dnsName, "onion")` (not strict `.onion` label boundary); classification functions are syntactic, not cryptographic validation.
- **Study notes:** Custom lowercase base32 is intentional due to Tor/Go casing mismatch.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/primes.go`
- **Purpose:** Small-prime divisibility test helper for big integers.
- **Important symbols/config:** `bigIntPrimes` list, `PrimeNoSmallerThan752(dividend)`.
- **Dependencies:** `math/big`.
- **Integration role:** Likely used in key material sanity checks (e.g., weak RSA prime factors).
- **Risks:** Name can be misread; function only ensures “not divisible by listed primes” (not primality). Prime list ordering has minor irregularity but functionally fine.
- **Study notes:** Returns `false` on any zero remainder against listed divisors.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/qc_stmt.go`
- **Purpose:** Parse ETSI QCStatements extension and expose typed results/errors.
- **Important symbols/config:** `ParseQcStatem`, `IsAnyEtsiQcStatementPresent`, interfaces/types (`EtsiQcStmtIf`, `EtsiQcLimitValue`, `EtsiQcPds`, etc.), ASN.1 re-encoding validator `checkAsn1Reencoding`.
- **Dependencies:** `zcrypto/encoding/asn1`, `bytes`, `reflect`, `fmt`.
- **Integration role:** EU/ETSI-specific certificate policy lints, with both presence and format diagnostics.
- **Risks:** Complex control flow with mixed parse/error semantics (`isPresent` may be true with parsing errors); typo-like labels in messages (e.g., “Complicance”, “SCSD”).
- **Study notes:** Tries both numeric and alphabetic ISO-4217 currency forms for `QcLimitValue`; emits semicolon-joined diagnostic strings.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/rdn.go`
- **Purpose:** Raw RDN ASN.1 container types preserving raw value encoding.
- **Important symbols/config:** `AttributeTypeAndRawValue`, `AttributeTypeAndRawValueSET`, `RawRDNSequence`.
- **Dependencies:** `zcrypto/encoding/asn1`.
- **Integration role:** Enables lints that need raw DER-level RDN inspection beyond decoded `pkix.Name`.
- **Risks:** Type-only file; correctness depends on how callers unmarshal and interpret ordering/set semantics.
- **Study notes:** Useful when canonical-string views lose original ASN.1 details.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/util/time.go`
- **Purpose:** Shared policy cutover dates and validity-time ASN.1 helpers.
- **Important symbols/config:** many constants (`CAB*`, `RFC*`, `GeneralizedDate`, etc.), `GetTimes`, `FindTimeType`, `BeforeOrOn`, `OnOrAfter`.
- **Dependencies:** stdlib `time`; `zcrypto/encoding/asn1`, `zcrypto/x509`.
- **Integration role:** Date-threshold checks across lints (BR versions, SHA-1 sunset, lifetime rules, etc.).
- **Risks:** Hardcoded cutover dates require ongoing maintenance; `GetTimes` does manual sequential ASN.1 stepping and is acknowledged as rough/brittle in TODO.
- **Study notes:** `GetTimes` extracts raw validity tags (UTCTime vs GeneralizedTime) rather than only parsed `time.Time`, supporting encoding-form lints.

