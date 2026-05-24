# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/fulcio/certificate/extensions.go

Source group: `group-033957-285dc2a5d98a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/fulcio/certificate/extensions.go`

**Purpose**
- Defines Fulcio-specific X.509 extension OIDs and the `Extensions` data model.
- Parses raw certificate extensions (`[]pkix.Extension`) into typed `Extensions`.
- Provides DER string decoding helper (`ParseDERString`).

**Important symbols / configuration**
- OID constants (`OIDIssuerV2`, `OIDBuildSignerURI`, `OIDSourceRepositoryURI`, etc.) under Sigstore enterprise arc `1.3.6.1.4.1.57264.1.*`.
- Deprecated OIDs retained for compatibility (`OIDIssuer`, GitHub workflow legacy fields).
- `Extensions` struct: canonical container for parsed identity/build provenance fields.
- `ParseExtensions(ext []pkix.Extension)`: OID switch-based mapper.
- `ParseDERString(val []byte, parsedVal *string)`: strict ASN.1 decode + trailing-byte check.

**Dependencies**
- Stdlib: `crypto/x509/pkix`, `encoding/asn1`, `errors`, `fmt`.
- Internal coupling: expected to align with Fulcio extension encoding conventions.

**Integration role**
- Core normalization layer between raw certificate extensions and higher-level verification/summarization logic.
- Backward compatibility bridge between deprecated GitHub-specific claims and newer generic build/source provenance claims.
- Comment notes this file is a near-verbatim Fulcio copy, with exported rename (`parseExtensions` -> `ParseExtensions`) for external use.

**Risks / edge cases**
- Deprecated fields are read as raw `string(e.Value)` (not DER-decoded), while newer fields require DER decoding: mixed encoding behavior can surprise consumers.
- Unknown OIDs are silently ignored.
- `Issuer` is documented as required for validity, but parser does not enforce presence.
- Duplicate extensions overwrite earlier values by last-match in iteration order.

**Study notes**
- Track OID evolution: legacy GitHub workflow fields vs newer generalized CI provenance fields.
- If adding a new extension, update both constants and `Extensions` + switch mapping (as file comments indicate).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/fulcio/certificate/summarize.go`

**Purpose**
- Produces a compact certificate view (`Summary`) for policy/inspection.
- Compares expected vs actual Fulcio extension values (`CompareExtensions`) with partial-match semantics.

**Important symbols / configuration**
- `Summary`:
  - `CertificateIssuer` (`cert.Issuer.String()`),
  - `SubjectAlternativeName`,
  - embedded `Extensions`.
- `SummarizeCertificate(cert *x509.Certificate)`:
  1. parses extensions via `ParseExtensions`,
  2. picks SAN from first URI, else first email, else OtherName SAN fallback,
  3. errors if SAN missing.
- `ErrCompareExtensions`: structured mismatch error.
- `CompareExtensions(expectedExt, actualExt)`:
  - reflection-based field iteration,
  - ignores zero-valued expected fields,
  - returns on first mismatch.

**Dependencies**
- Stdlib: `crypto/x509`, `errors`, `fmt`, `reflect`.
- External: `github.com/sigstore/sigstore/pkg/cryptoutils` for `UnmarshalOtherNameSAN`.

**Integration role**
- Bridges low-level certificate parsing into a policy-friendly summary object.
- Enables lightweight assertion checks where callers specify only fields they care about (partial expected struct).

**Risks / edge cases**
- SAN selection is first-entry only for URIs/emails; additional SANs are ignored.
- OtherName parse errors are ignored (`san, _ = ...`), potentially hiding malformed SAN encoding.
- `CompareExtensions` returns only first mismatch (not full diff), which may slow debugging.
- Reflection-based comparison assumes string-like comparable fields; future non-comparable fields would complicate logic.

**Study notes**
- Review call sites to confirm “first SAN wins” behavior matches security/policy expectations.
- If stronger diagnostics are needed, extend compare to aggregate mismatches and/or report parse warnings.

