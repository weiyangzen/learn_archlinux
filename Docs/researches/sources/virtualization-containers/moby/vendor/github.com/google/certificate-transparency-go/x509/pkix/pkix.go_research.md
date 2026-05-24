# Research: sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/pkix/pkix.go

Source group: `group-033424-65ffce2aedef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/pkix/pkix.go`

### Purpose
Defines low-level PKIX/X.509 ASN.1 data structures and DN/CRL helpers used by the vendored `certificate-transparency-go` stack. This file is mostly model types plus conversion/stringification utilities.

### Important symbols and configuration
- `AlgorithmIdentifier`, `Extension`, `CertificateList`, `TBSCertificateList`, `RevokedCertificate`: direct ASN.1 mirrors for RFC 5280 certificate/CRL fields.
- `Name`, `RDNSequence`, `RelativeDistinguishedNameSET`, `AttributeTypeAndValue`, `AttributeTypeAndValueSET`: distinguished name representation and conversion helpers.
- ASN.1 struct tags are critical config points (e.g. `optional`, `default:0`, `tag:0,explicit`, `set`) and control wire encoding/decoding behavior.
- OID constants (`OIDCountry`, `OIDCommonName`, etc.) and `attributeTypeNames` map encode known DN attributes and display abbreviations.
- `Name.FillFromRDNSequence` parses recognized `2.5.4.*` string attributes into typed fields and preserves all attributes in `Names`.
- `Name.ToRDNSequence` rebuilds RDNs in canonical-ish field order, appending `ExtraNames` last; `ExtraNames` suppress same-OID auto fields.

### Dependencies
- Stdlib: `encoding/hex`, `fmt`, `math/big`, `time`.
- External: `github.com/google/certificate-transparency-go/asn1` for object identifiers, raw ASN.1 values/content, marshalling, bit strings.

### Integration role
Acts as foundational schema/utility layer for certificate and CRL parsing/serialization in the vendored CT/X.509 codepath inside Moby; higher-level verification logic consumes these structures.

### Risks / edge cases
- `RDNSequence.String()` escaping checks trailing-space via `k == len(valueString)-1`; `k` is rune index while `len` is bytes, so multibyte UTF-8 may mis-detect final rune.
- Unknown attribute stringification falls back to DER hex (`oid=#...`) if marshalling succeeds; output may be less human-readable but standards-compatible.
- `FillFromRDNSequence` only maps string-valued known OIDs into typed `Name` fields; other types/OIDs remain only in `Names`.

### Study notes
- DN print order is reversed RDN traversal (RFC 2253-style output).
- `HasExpired(now)` is a simple `NextUpdate` boundary check (`!now.Before(...)`), so zero/absent `NextUpdate` semantics depend on decoded value handling upstream.

