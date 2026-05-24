# Research: sources/virtualization-containers/skopeo/vendor/github.com/sigstore/fulcio/pkg/certificate/extensions.go

Source group: `group-037398-fdcf059d2c33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/fulcio/pkg/certificate/doc.go`
- **Purpose**: Package-level documentation for `certificate`; states this package provides helpers for extracting data from Fulcio-issued X.509 certs.
- **Important symbols/config**: Only `package certificate`; no runtime logic.
- **Dependencies**: None in this file.
- **Integration role**: Entry-point docs for vendored Fulcio certificate helper package.
- **Risks**: No direct code risk; only a brief description, so behavior details must be learned from implementation files.
- **Study notes**: Treat this as package intent, then rely on `extensions.go` for actual encoding/parsing behavior.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/fulcio/pkg/certificate/extensions.go`
- **Purpose**: Defines Fulcio custom X.509 extension OIDs plus encode/decode helpers between Go struct form (`Extensions`) and `[]pkix.Extension`.
- **Important symbols/config**:
  - OID constants for legacy GitHub-specific claims and newer generalized CI/SLSA-style claims.
  - `Extensions` struct: canonical data model for certificate extension payloads.
  - `Render()`: serializes struct fields to `pkix.Extension`.
    - Requires non-empty `Issuer`.
    - Emits both deprecated `OIDIssuer` (raw bytes) and current `OIDIssuerV2` (DER UTF8) for compatibility.
    - Non-empty optional fields are DER-encoded UTF8 strings (except deprecated legacy fields, which are raw bytes).
  - `ParseExtensions()`: parses known OIDs from cert extensions into `Extensions`.
    - Legacy OIDs parsed as raw string bytes.
    - New OIDs parsed via strict DER decoding (`ParseDERString`).
    - Unknown OIDs ignored.
  - `ParseDERString()`: ASN.1 unmarshal + trailing-byte check.
- **Dependencies**:
  - `crypto/x509/pkix` for extension types.
  - `encoding/asn1` for DER encoding/decoding.
  - `errors`, `fmt` for error construction.
- **Integration role**:
  - Central compatibility layer between Fulcio certificate extension wire format and higher-level consumers in sigstore tooling (here vendored into skopeo).
  - Supports migration from deprecated GitHub-only extension schema to newer generalized OID set.
- **Risks / edge cases**:
  - **Dual issuer representation** can create ambiguity if consumers disagree on which OID to trust.
  - `ParseExtensions` does not enforce required issuer presence; callers must validate after parse.
  - If both legacy and v2 issuer are present, effective value depends on extension order encountered.
  - Legacy fields use raw bytes, while newer fields use DER UTF8; inconsistent encoding expectations can break third-party parsers.
  - Unknown extensions are silently skipped (forward-compatible, but may hide missed policy checks).
- **Study notes**:
  - Verify downstream verification logic prefers `OIDIssuerV2` and tolerates legacy issuer.
  - Track deprecation cleanup path for old GitHub OIDs and raw-byte encoding.
  - If adding new OIDs, update both `Extensions` and parse/render switch paths together to maintain round-trip behavior.

