# Research: sources/virtualization-containers/buildah/vendor/github.com/sigstore/fulcio/pkg/certificate/extensions.go

Source group: `group-027826-1f7e60c84b8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/sigstore/fulcio/pkg/certificate/doc.go`

**Purpose**
- Package-level documentation for `certificate`.
- States scope: helpers for extracting/handling data from Fulcio-issued X.509 certs.

**Important symbols/config**
- Declares package `certificate`; no executable logic.

**Dependencies**
- None in this file.

**Integration role**
- Acts as the package entry doc in vendored Fulcio code used by Buildah’s Sigstore path.
- Signals that extension/certificate parsing helpers in sibling files are intended for Fulcio cert metadata handling.

**Risks**
- No runtime risk; only documentation drift risk if behavior changes elsewhere but doc text is not updated.

**Study notes**
- Treat this as orientation only; real behavior is in `extensions.go` and related package files.


### FILE: `sources/virtualization-containers/buildah/vendor/github.com/sigstore/fulcio/pkg/certificate/extensions.go`

**Purpose**
- Defines Fulcio custom X.509 extension OIDs and the encode/decode path between Go structs and `pkix.Extension`.
- Supports both legacy GitHub-specific fields and newer generalized CI/provenance fields.

**Important symbols/configuration**
- OID constants:
  - Deprecated: `OIDIssuer` (`...1.1`), GitHub workflow OIDs (`...1.2` to `...1.6`).
  - Current: `OIDIssuerV2` (`...1.8`) and CI/provenance OIDs (`...1.9` to `...1.23`).
- `type Extensions struct`:
  - Canonical in-memory model for Fulcio custom claims (issuer, repo/build/run/deployment metadata).
  - JSON/YAML tags exist for many fields (useful for serialization pipelines).
- `func (e Extensions) Render() ([]pkix.Extension, error)`:
  - Requires non-empty `Issuer`.
  - Emits both deprecated issuer (`OIDIssuer`, raw bytes) and correct DER-encoded issuer (`OIDIssuerV2`) for compatibility.
  - Encodes modern fields with `asn1.MarshalWithParams(..., "utf8")`.
- `func ParseExtensions(ext []pkix.Extension) (Extensions, error)`:
  - Maps known OIDs into `Extensions`.
  - Legacy fields parsed as raw bytes-to-string; modern fields parsed as DER strings.
- `func ParseDERString(val []byte, parsedVal *string) error`:
  - Strict DER unmarshal with trailing-byte check.

**Dependencies**
- Standard library only: `crypto/x509/pkix`, `encoding/asn1`, `errors`, `fmt`.
- Implicit contract with Fulcio-issued cert format and consumers that expect these OIDs.

**Integration role**
- Core compatibility layer between Fulcio certificate issuance/parsing and downstream Sigstore consumers in Buildah’s vendored tree.
- Critical for provenance/identity extraction used in verification, policy decisions, and metadata display.

**Risks**
- Backward-compat complexity: dual issuer encoding can create ambiguity if consumers prefer one OID inconsistently.
- Parse precedence: if both deprecated and V2 issuer are present, later encountered extension wins (order-dependent behavior).
- Unknown OIDs are silently ignored; may hide schema evolution unless upstream validation exists.
- `Issuer` hard requirement in `Render` may break callers constructing partial extensions.
- String-only treatment means no semantic validation of URI/digest formats.

**Study notes**
- Key mental model: legacy raw-string extensions vs modern DER-encoded UTF8 string extensions.
- For audits, verify how callers order extensions and which issuer OID verifiers trust.
- Follow-up files to inspect next: certificate creation/verification call sites and any policy logic consuming `Extensions`.

