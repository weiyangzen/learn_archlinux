# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pkix/oid_names.go

Source group: `group-034073-be788f04b32d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pkix/json.go`

- **Purpose**: Custom JSON encoding/decoding for PKIX/X.509 primitives (`AttributeTypeAndValue`, `OtherName`, `Extension`, `Name`) so ASN.1-heavy structures can be represented in JSON-friendly forms (mostly OID dot strings + byte/string payloads).
- **Important symbols/config**:
  - `MarshalJSON`/`UnmarshalJSON` methods on `AttributeTypeAndValue`, `OtherName`, `Extension`, `Name`.
  - `appendATV(...)` helper used to rebuild `Name.Names`/`ExtraNames`.
  - `aux*` structs define wire JSON schema.
- **Dependencies**: `encoding/json`, `strings`, `strconv`, `errors`, and `github.com/zmap/zcrypto/encoding/asn1`.
- **Integration role**: Bridge between parsed PKIX objects and JSON output/input used by higher-level certificate tooling in this vendored zcrypto stack.
- **Risks / edge cases**:
  - `AttributeTypeAndValue.MarshalJSON` only emits `Value` when it is a `string`; non-string values are dropped.
  - `auxName.UnknownAttributes` is tagged `json:"-"`; unknown DN attributes collected during marshal are not serialized.
  - `Name.UnmarshalJSON` does not repopulate `OrganizationID`/`OrganizationIDs` from `aux.OrganizationID`.
  - Several unmarshal paths append into existing slices (`ext.Id`, `n.Names`, etc.) without clearing first; reusing the same object can accumulate stale data.
  - `OtherName.UnmarshalJSON` rebuilds ASN.1 as context-specific tag 0 compound from raw bytes; malformed bytes surface at marshal time.
- **Study notes**:
  - Compare `Name.UnmarshalJSON` output with `Name.ToRDNSequence()` expectations to verify lossless round-trip for modern EV/QWAC fields.
  - Check callers for object reuse before unmarshal to avoid slice accumulation bugs.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pkix/oid.go`

- **Purpose**: `AuxOID` type (`[]int`) with JSON string (dot-notation) behavior for OID transport.
- **Important symbols/config**:
  - `type AuxOID []int`
  - Methods: `AsSlice`, `CopyAsSlice`, `Equal`, `MarshalJSON`, `UnmarshalJSON`.
- **Dependencies**: `encoding/json`, `fmt`, `strconv`, `strings`, and `asn1.ObjectIdentifier` for string formatting.
- **Integration role**: Utility adapter for OID fields when JSON needs canonical `"1.2.840..."` form instead of integer arrays.
- **Risks / edge cases**:
  - Pointer receivers assume non-nil receiver in practice.
  - Validation is minimal: checks parseability/non-negative integers, but not full ASN.1 OID semantic constraints.
- **Study notes**:
  - Good candidate for reuse anywhere else in repo currently hand-parsing OID strings.
  - If strict OID validation is needed, add ASN.1-level structural checks after parse.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pkix/oid_names.go`

- **Purpose**: Static lookup table from OID dot notation to `{ShortName, LongName}` display metadata.
- **Important symbols/config**:
  - `type OIDName`
  - Global `oidDotNotationToNames map[string]OIDName`
  - `init()` bulk-populates map with hundreds of known PKIX/crypto/vendor OIDs.
- **Dependencies**: none beyond package scope.
- **Integration role**: Human-readable rendering path for DN/OID display (used by `RDNSequence.String()` in `pkix.go`).
- **Risks / edge cases**:
  - Duplicate map keys exist; later assignments silently overwrite earlier ones.
  - Large hardcoded table increases maintenance burden and may lag evolving OID registries.
  - Inconsistent naming conventions/casing across entries can affect output uniformity.
- **Study notes**:
  - If output stability matters, consider tests for key collisions and expected canonical names.
  - Consider generating from authoritative registries to reduce drift/manual errors.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/pkix/pkix.go`

- **Purpose**: Core PKIX data model and DN/CRL helpers for ASN.1 parsing/serialization in zcrypto’s X.509 stack.
- **Important symbols/config**:
  - Core structs: `AlgorithmIdentifier`, `AttributeTypeAndValue`, `Extension`, `Name`, `CertificateList`, `TBSCertificateList`, `RevokedCertificate`, `OtherName`, `EDIPartyName`.
  - DN helpers: `FillFromRDNSequence`, `ToRDNSequence`, `RDNSequence.String`, `Name.String`.
  - Global behavior flag: `LegacyNameString` (controls DN order rendering).
  - OID constants for standard, EV, and QWAC name attributes.
- **Dependencies**: `encoding/hex`, `fmt`, `math/big`, `time`, `github.com/zmap/zcrypto/encoding/asn1`, plus local OID-name map.
- **Integration role**: Foundational type layer used by certificate, CRL, and OCSP parsing/printing across the vendored x509 implementation.
- **Risks / edge cases**:
  - `LegacyNameString` is a mutable global toggle; runtime mutation can cause nondeterministic output across goroutines.
  - `FillFromRDNSequence` flattens multi-valued RDN semantics into field slices (grouping lost unless `OriginalRDNS` is preserved/used).
  - `appendRDNs` intentionally allows potential duplicate OIDs vs `ExtraNames` (stdlib guard removed).
  - `RDNSequence.String()` separates same-RDN attributes with `", "` rather than `"+"`, which is not strict RFC 2253 formatting.
- **Study notes**:
  - Track when callers rely on parsed fields vs `OriginalRDNS`; this affects exact DN round-trip fidelity.
  - For compliance-sensitive output, review `RDNSequence.String()` formatting and escaping behavior against target RFC/profile.

