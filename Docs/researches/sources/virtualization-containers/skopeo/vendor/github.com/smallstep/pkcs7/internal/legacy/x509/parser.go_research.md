# Research: sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/parser.go

Source group: `group-037410-a41dd5fe517d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/debug.go`
- **Purpose:** Provides a tiny local stand-in for Go’s internal `godebug` setting API so vendored legacy code compiles without importing internal runtime packages.
- **Important symbols/config:** `legacyGodebugSetting`, `Value()` (stringifies int), `IncNonDefault()` (no-op).
- **Dependencies:** Only `fmt`.
- **Integration role:** Used by parser logic (`x509negativeserial`) to gate negative-serial behavior while avoiding real godebug plumbing.
- **Risks:** Behavior is static/no-op; any runtime toggling/telemetry expected from real godebug is absent.
- **Study notes:** This is compatibility scaffolding, not feature logic.

## `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/doc.go`
- **Purpose:** Documents why this package forks parts of Go `crypto/x509` (based on Go 1.23 subset) for certificate parsing compatibility.
- **Important symbols/config:** Package-level rationale: tolerate certs (notably Windows/SCEP flows) that newer strict RFC 5280 handling may reject.
- **Dependencies:** None (doc-only).
- **Integration role:** Sets policy context for downstream parser decisions (legacy-acceptance bias).
- **Risks:** Divergence from upstream security/standards behavior can preserve interoperability but also preserve weak/invalid inputs.
- **Study notes:** Treat this package as intentional “legacy parser mode,” not a full modern validator.

## `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/oid.go`
- **Purpose:** Implements custom OID type/codec for robust ASN.1 OBJECT IDENTIFIER parsing, encoding, equality, and text/binary marshaling.
- **Important symbols/config:** `OID{der []byte}`, `ParseOID`, `OIDFromInts`, `UnmarshalBinary/Text`, `Equal`, `EqualASN1OID`, `String`; strict DER minimal-encoding checks in `newOIDFromDER` and `parseBase128Int`.
- **Dependencies:** `encoding/asn1`, `math/big`, `math/bits`, `bytes`, `strconv`, `strings`, `errors`.
- **Integration role:** Enables extension/OID handling where standard `asn1.ObjectIdentifier` may be too limited (large components, canonical DER checks).
- **Risks:** Big-int paths and manual base-128 logic are correctness-sensitive; subtle encoding edge cases can break parsing or comparisons.
- **Study notes:** Focus on first two arc rules, minimal DER enforcement, and overflow-handling path in `String()`.

## `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/parser.go`
- **Purpose:** Core DER certificate parser producing `*crypto/x509.Certificate` with legacy-tolerant extension handling.
- **Important symbols/config:** `ParseCertificates`, `parseCertificate`, `processExtensions`; string parsers (`parseASN1String`, `parseName`), key parser (`parsePublicKey`), extension parsers (SAN, NameConstraints, AKID, EKU, KeyUsage, BasicConstraints); `x509negativeserial` gate.
- **Dependencies:** Go crypto key types (`rsa`, `ecdsa`, `dsa`, `ed25519`, `elliptic`), `crypto/x509/pkix`, `encoding/asn1`, `net`, `url`, `time`, `golang.org/x/crypto/cryptobyte`.
- **Integration role:** Main ingestion path for PKCS7/SCEP embedded certs; converts raw ASN.1 into populated stdlib certificate objects for higher-level PKCS7 flows.
- **Risks:** Large attack surface from ASN.1 parsing; deliberate relaxations (e.g., AKID critical check commented out, permissive printable chars) trade strictness for interoperability; unknown critical extensions still tracked but not interpreted.
- **Study notes:** Compare against upstream Go `crypto/x509` for deltas; extension-processing switch is the highest-value audit area.

## `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/pkcs1.go`
- **Purpose:** Defines ASN.1 shape for PKCS#1 RSA public key parsing.
- **Important symbols/config:** `pkcs1PublicKey { N *big.Int; E int }`.
- **Dependencies:** `math/big`.
- **Integration role:** Used by `parsePublicKey` in `parser.go` when decoding RSA SPKI payload.
- **Risks:** Minimal by itself; validation correctness depends on caller checks (`N`/`E` positivity).
- **Study notes:** Pure data model; semantics live in parser.

## `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/verify.go`
- **Purpose:** Provides mailbox/domain parsing helpers used for SAN and NameConstraints validation.
- **Important symbols/config:** `parseRFC2821Mailbox`, `domainToReverseLabels`, `rfc2821Mailbox`.
- **Dependencies:** `bytes`, `strings`.
- **Integration role:** Called from extension parsing (`parser.go`) for `rfc822Name`, URI host/domain checks, and constraints normalization.
- **Risks:** Email/domain syntax is notoriously tricky; intentionally pragmatic acceptance (comments cite RFC errata/practice) may admit borderline inputs.
- **Study notes:** `domainToReverseLabels` is a key normalization primitive reused across multiple name checks.

## `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/x509.go`
- **Purpose:** Shared types, OIDs, and algorithm-mapping logic supporting certificate parser behavior.
- **Important symbols/config:** `SignatureAlgorithm`, `PublicKeyAlgorithm`, `signatureAlgorithmDetails`, RSA-PSS parameter constants/decoder (`pssParameters`, `getSignatureAlgorithmFromAI`), public key OIDs and `getPublicKeyAlgorithmFromOID`, named-curve mapping, EKU OID tables, SAN tag constants, AIA OIDs, `isIA5String`.
- **Dependencies:** `crypto`, `crypto/x509`, `crypto/x509/pkix`, `encoding/asn1`, `crypto/elliptic`; hash blank imports for `crypto.RegisterHash`.
- **Integration role:** Central lookup/config layer consumed by parser for interpreting algorithm IDs, key types, curves, and extension OIDs.
- **Risks:** Hardcoded OID maps can lag standards; strict PSS parameter checks may reject non-canonical but seen-in-wild encodings.
- **Study notes:** This file is the policy table; parser correctness depends heavily on these mappings and parameter constraints.

