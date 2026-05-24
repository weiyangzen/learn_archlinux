# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/signature/payload/payload.go

Source group: `group-033968-921e9126545e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/signature/payload/doc.go`

- **Purpose**: Package-level doc stub for `payload`; states this package holds types/utilities for Cosign signature payload format.
- **Important symbols/configuration**: Only `package payload`; no runtime logic.
- **Dependencies**: None.
- **Integration role**: Documentation anchor for Go package indexing and vendor readability.
- **Risks**: Minimal; possible doc drift if implementation behavior changes without updating this comment.
- **Study notes**: Treat as package intent statement; actual behavior is in `payload.go`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/signature/payload/payload.go`

- **Purpose**: Defines Cosign container-signature payload model and JSON (un)marshal behavior compatible with `containers/image` simple-signing JSON structure.
- **Important symbols/configuration**:
  - `CosignSignatureType = "cosign container image signature"`: strict discriminator for `critical.type`.
  - Schema structs: `SimpleContainerImage`, `Critical`, `Identity`, `Image`.
  - Main runtime type: `Cosign` with `Image name.Digest`, `ClaimedIdentity string`, `Annotations map[string]any`.
  - `SimpleContainerImage()`: projects `Cosign` into wire-format struct.
  - `MarshalJSON()` / `UnmarshalJSON()`: custom JSON encoding/decoding; compile-time interface assertions for `json.Marshaler` and `json.Unmarshaler`.
- **Dependencies**:
  - Standard lib: `encoding/json`, `fmt`.
  - External: `github.com/google/go-containerregistry/pkg/name` (`name.Digest`, `name.NewDigest` parsing/validation).
- **Integration role**:
  - Bridges internal Cosign representation and canonical JSON payload used for container signatures.
  - Enforces payload-type check during decode and validates digest/reference format via `name.NewDigest`.
  - Carries optional metadata through `Optional`/`Annotations`.
- **Risks**:
  - Security-sensitive identity semantics: comments explicitly warn most consumers must verify `ClaimedIdentity` against user-intended image reference; decoding alone is not enough.
  - Backward-compat behavior around older cosign identities (repo-only identity) is policy-sensitive and may cause acceptance/rejection ambiguity if caller policy is weak.
  - `UnmarshalJSON` treats `"null"` as no-op, which can leave prior struct state unchanged if reused.
  - Type check is strict string match; incompatible/changed type values fail hard.
- **Study notes**:
  - Decode path reconstructs `Image` from `docker-reference + "@" + docker-manifest-digest`; this couples identity and digest into one parse step.
  - `SimpleContainerImage()` uses repository name by default unless `ClaimedIdentity` is explicitly set, so producer behavior depends on caller-populated identity.
  - This file is a core boundary where signature payload structure, validation strictness, and identity policy expectations meet.

