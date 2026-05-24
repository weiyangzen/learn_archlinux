# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/blobinfocache/blobinfocache.go

Source group: `group-035671-d810cfd316a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/blobinfocache/blobinfocache.go`

**Purpose**
- Provides compatibility glue between legacy `types.BlobInfoCache` and newer internal `BlobInfoCache2`.
- Preserves old behavior when only v1 cache is available by wrapping it in a v2-shaped adapter.

**Important symbols / configuration**
- `FromBlobInfoCache(bic types.BlobInfoCache) BlobInfoCache2`
  - Fast path: returns `bic` directly if it already implements `BlobInfoCache2`.
  - Fallback: wraps with `v1OnlyBlobInfoCache`.
- `v1OnlyBlobInfoCache`
  - Embeds `types.BlobInfoCache`.
  - Implements new v2 methods as no-ops / empty returns:
    - `Open`, `Close`: no-op
    - `UncompressedDigestForTOC`: returns `""`
    - `RecordTOCUncompressedPair`, `RecordDigestCompressorData`: no-op
    - `CandidateLocations2`: returns `nil`
- `CandidateLocationsFromV2`
  - Down-converts `[]BICReplacementCandidate2` to legacy `[]types.BICReplacementCandidate` by dropping compression metadata.

**Dependencies**
- `github.com/opencontainers/go-digest` for digest type.
- `go.podman.io/image/v5/types` for legacy cache and replacement candidate types.
- Internal `BlobInfoCache2` and `BICReplacementCandidate2` from same package.

**Integration role**
- Acts as a boundary layer so callers can code against v2 internally without breaking existing v1 cache implementations.
- Enables gradual migration: advanced compression-aware features are available only when underlying cache truly supports v2.

**Risks**
- Silent capability loss with v1 wrapper:
  - Compression metadata is discarded or unavailable.
  - `CandidateLocations2` on wrapper yields no candidates.
- Callers may assume v2 semantics exist when they don’t; behavior degrades to minimal compatibility.

**Study notes**
- This file is intentionally about interface adaptation, not storage logic.
- Key design pattern: type assertion + no-op shim to preserve API compatibility.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/blobinfocache/types.go`

**Purpose**
- Defines the v2 blob info cache contract and compression-aware data model used for layer reuse decisions.

**Important symbols / configuration**
- Constants:
  - `Uncompressed = "uncompressed"`
  - `UnknownCompression = "unknown"`
- `BlobInfoCache2` interface:
  - Extends `types.BlobInfoCache`.
  - Lifecycle hooks: `Open()`, `Close()`.
  - Compression/TOC mapping:
    - `UncompressedDigestForTOC`
    - `RecordTOCUncompressedPair`
    - `RecordDigestCompressorData`
  - Candidate query:
    - `CandidateLocations2(..., options CandidateLocations2Options) []BICReplacementCandidate2`
- `DigestCompressorData`:
  - `BaseVariantCompressor`
  - Optional specific variant + required annotations.
- `CandidateLocations2Options`:
  - `CanSubstitute` (digest-variant substitution via uncompressed mapping)
  - `PossibleManifestFormats`
  - `RequiredCompression`
- `BICReplacementCandidate2`:
  - Digest + compression operation/algorithm/annotations
  - Location tracking (`UnknownLocation`, `Location`)

**Dependencies**
- `github.com/opencontainers/go-digest`
- `go.podman.io/image/v5/types`
- `go.podman.io/image/v5/pkg/compression/types` (`Algorithm`)

**Integration role**
- Central type contract for compression-aware blob reuse within image copy/optimization flows.
- Bridges digest identity, compression compatibility, and transport-scoped location hints.

**Risks**
- Explicit cache-poisoning risk documented in comments:
  - Recording unverified remote claims can cause incorrect blob substitution or manifest edits.
- Misuse of `SpecificVariantAnnotations` or base/specific compressor fields can break reuse correctness.
- `CanSubstitute` broadens matches; unsafe data provenance can amplify impact.

**Study notes**
- Security model is provenance-driven: only locally verified mappings/compressor facts should be persisted.
- Candidate selection is not only about digest equality; it is constrained by manifest format and required compression compatibility.

