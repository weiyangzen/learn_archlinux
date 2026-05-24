# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/blobinfocache/blobinfocache.go

Source group: `group-037481-fb8282e0aef6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/blobinfocache/blobinfocache.go`

**Purpose**
Bridges old and new blob cache interfaces by upgrading `types.BlobInfoCache` to internal `BlobInfoCache2`, with compatibility behavior when only v1 features exist.

**Important symbols / behavior**
- `FromBlobInfoCache(bic types.BlobInfoCache) BlobInfoCache2`
  - Fast path: returns `bic` unchanged if it already implements `BlobInfoCache2`.
  - Fallback: wraps v1 cache in `v1OnlyBlobInfoCache`.
- `v1OnlyBlobInfoCache`
  - Embeds `types.BlobInfoCache`.
  - Implements v2-only methods as no-ops/empty results:
    - `Open`, `Close`: no-op lifecycle hooks.
    - `UncompressedDigestForTOC`: returns empty digest (`""`).
    - `RecordTOCUncompressedPair`, `RecordDigestCompressorData`: no-op (drops extra metadata).
    - `CandidateLocations2`: returns `nil`.
- `CandidateLocationsFromV2(...)`
  - Down-converts `[]BICReplacementCandidate2` to `[]types.BICReplacementCandidate`, intentionally dropping compression metadata and preserving only `Digest` + `Location`.

**Dependencies**
- `github.com/opencontainers/go-digest` for digest type.
- `go.podman.io/image/v5/types` for legacy cache interfaces and candidate/location types.

**Integration role**
- Compatibility layer in vendored image stack.
- Allows callers to code against `BlobInfoCache2` without forcing every implementation to support compression-aware metadata.
- Supports mixed environments where some components are still v1-only.

**Risks**
- Silent feature degradation: wrapping v1 cache causes compression/TOC-related intelligence to be unavailable.
- `CandidateLocations2` returning `nil` may reduce layer reuse efficiency if callers assume non-empty behavior.
- Down-conversion helper loses compression annotations/algorithm context; misuse could lead to suboptimal manifest/layer decisions.

**Study notes**
- This file is intentionally thin and policy-free; real logic likely lives in concrete `BlobInfoCache2` implementations elsewhere.
- Track call sites of `FromBlobInfoCache` to see where fallback behavior may impact performance or correctness expectations.

---

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/blobinfocache/types.go`

**Purpose**
Defines the v2 blob info cache contract and data model for compression-aware blob reuse decisions, including safety expectations against cache poisoning.

**Important symbols / configuration**
- Constants:
  - `Uncompressed = "uncompressed"`
  - `UnknownCompression = "unknown"`
- `BlobInfoCache2` interface extends `types.BlobInfoCache` with:
  - Lifecycle: `Open()`, `Close()`.
  - TOC mapping: `UncompressedDigestForTOC`, `RecordTOCUncompressedPair`.
  - Compression metadata recording: `RecordDigestCompressorData`.
  - Advanced candidate lookup: `CandidateLocations2(...)`.
- `DigestCompressorData`
  - `BaseVariantCompressor` plus optional specific variant fields:
    - `SpecificVariantCompressor`
    - `SpecificVariantAnnotations`
- `CandidateLocations2Options`
  - `CanSubstitute`: allow reuse via shared uncompressed digest.
  - `PossibleManifestFormats`: constrain by target manifest compatibility.
  - `RequiredCompression`: constrain by required compression algorithm.
- `BICReplacementCandidate2`
  - Carries digest, compression operation (`types.Decompress`/`types.Compress`), optional algorithm, annotations, and location presence (`UnknownLocation` vs `Location`).

**Dependencies**
- `github.com/opencontainers/go-digest`
- `go.podman.io/image/v5/types`
- `go.podman.io/image/v5/pkg/compression/types` (algorithm typing)

**Integration role**
- Core contract for modern layer-reuse selection in the image pipeline.
- Enables cache-backed decisions that incorporate compression transforms and manifest constraints, not just digest/location lookup.
- Serves as internal API boundary between cache implementations and higher-level copy/push/pull logic.

**Risks**
- Explicit poisoning risk documented in comments:
  - Recording unverified TOC/uncompressed or compressor claims from remote metadata can enable wrong blob substitution or invalid manifest edits.
- Variant metadata correctness is critical; incorrect annotations for a digest can produce invalid reuse paths.
- `CanSubstitute` broadens match scope; misuse can trade correctness for reuse unless verification discipline is strict.

**Study notes**
- Security model relies heavily on caller discipline (“locally verified” data only); audit call sites for enforcement.
- `PossibleManifestFormats` and `RequiredCompression` are key knobs for understanding why reuse succeeds/fails in practice.
- `UnknownCompression` semantics matter for fallback behavior and should be traced through candidate ranking logic in implementations.

