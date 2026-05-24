# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/attestation/types.go

Source group: `group-033647-bb5455efd76e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/attestation/types.go`

**Purpose**
- Defines canonical string constants for Docker annotation keys used by BuildKit attestation metadata.
- Centralizes annotation naming to avoid typo-prone inline literals across codepaths.

**Important symbols / configuration**
- `DockerAnnotationReferenceType = "vnd.docker.reference.type"`
- `DockerAnnotationReferenceDigest = "vnd.docker.reference.digest"`
- `DockerAnnotationReferenceDescription = "vnd.docker.reference.description"`
- `DockerAnnotationReferenceTypeDefault = "attestation-manifest"`
- The `*Default` value indicates expected default semantic for `reference.type` when emitting/reading attestation references.

**Dependencies**
- No imports; pure constant definitions.
- Implicit contract dependency with OCI/Docker artifact annotation consumers/producers elsewhere in BuildKit/Moby.

**Integration role**
- Acts as a shared vocabulary layer between attestation generation, manifest annotation writing, and downstream parsing/verification logic.
- Especially important in cross-component interoperability where annotations are serialized into image/index metadata.

**Risks**
- String constants are protocol-like: changing values would break compatibility with existing artifacts and tooling.
- Ambiguity risk if callers assume `DockerAnnotationReferenceTypeDefault` is always set explicitly versus inferred when missing.

**Study notes**
- Track where these constants are read/written to confirm fallback behavior for missing `reference.type`.
- Verify whether `reference.digest` format is enforced (e.g., algorithm prefix like `sha256:`) in consumers, since this file does not validate content.

