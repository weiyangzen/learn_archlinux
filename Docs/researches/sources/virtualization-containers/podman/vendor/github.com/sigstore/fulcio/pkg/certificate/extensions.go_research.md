# Research: sources/virtualization-containers/podman/vendor/github.com/sigstore/fulcio/pkg/certificate/extensions.go

Source group: `group-035479-ffd7b6a020dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/sigstore/fulcio/pkg/certificate/doc.go`

- **Purpose**: Package doc stub. Declares that `certificate` provides helpers to extract data from Fulcio-issued X.509 certs.
- **Important symbols/config**: Only package comment + `package certificate`; no runtime logic.
- **Dependencies**: None.
- **Integration role**: Entry-point documentation for the vendored Fulcio certificate helper package.
- **Risks**: None in code behavior; only risk is documentation drift if package scope changes elsewhere.
- **Study notes**: Treat this as intent metadata; real behavior is in sibling files (e.g., extension render/parse logic).

## `sources/virtualization-containers/podman/vendor/github.com/sigstore/fulcio/pkg/certificate/extensions.go`

- **Purpose**: Defines Fulcio custom X.509 extension OIDs and provides bidirectional conversion:
  - `Extensions.Render()` -> `[]pkix.Extension`
  - `ParseExtensions()` -> `Extensions`
  - `ParseDERString()` helper for strict DER string parsing.
- **Important symbols/configuration**:
  - OID constants under enterprise arc `1.3.6.1.4.1.57264.1.*`.
  - Deprecated OIDs (`OIDIssuer`, GitHub workflow-specific OIDs 1.2–1.6) are still supported.
  - Current OIDs include `OIDIssuerV2` and CI/SLSA-style provenance fields (`BuildSignerURI`, `SourceRepository*`, `BuildConfig*`, `RunInvocationURI`, etc.).
  - `Extensions` struct is the canonical field map; comment says new extensions must also be documented in `docs/oidc-info.md`.
  - `Issuer` is effectively required by `Render()` (empty issuer returns error).
- **Dependencies**:
  - Stdlib only: `crypto/x509/pkix`, `encoding/asn1`, `errors`, `fmt`.
  - Internal helper coupling: `ParseExtensions()` depends on `ParseDERString()` for non-deprecated fields.
- **Integration role**:
  - Core serialization boundary between Fulcio identity/provenance metadata and raw certificate extensions.
  - Backward-compatibility layer: writes both deprecated issuer encoding (`OIDIssuer`, raw bytes) and corrected RFC 5280-compatible encoding (`OIDIssuerV2`, DER UTF8String); parser reads both.
- **Risks / edge cases**:
  - **Dual issuer encoding ambiguity**: both old and new issuer OIDs can appear; later loop matches can overwrite earlier values depending on extension order.
  - **Strict DER parsing**: any malformed DER or trailing bytes causes hard parse failure for a recognized OID.
  - **Silent unknowns**: unrecognized OIDs are ignored, which is forward-compatible but can hide unexpected data.
  - **Partial field validation**: only `Issuer` required at render time; other fields are accepted without format checks (URI/digest semantics not enforced here).
  - **Legacy byte-string path**: deprecated fields are not DER-encoded; consumers must keep compatibility expectations clear.
- **Study notes**:
  - The deprecated/new split is intentional migration logic, not dead code.
  - `ParseExtensions()` currently always returns `nil` error on success path; comment indicates future-compatible API for stricter validation later.
  - Good follow-up reading target: where `Render()` output is injected into cert templates and where `ParseExtensions()` is used for policy/verification decisions.

