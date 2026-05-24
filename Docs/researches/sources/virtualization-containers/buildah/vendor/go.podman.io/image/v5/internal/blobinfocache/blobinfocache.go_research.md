# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/blobinfocache/blobinfocache.go

Source group: `group-027950-94d447af6157`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/blobinfocache/blobinfocache.go`

- **Purpose**
  - Compatibility bridge between legacy `types.BlobInfoCache` and newer `BlobInfoCache2`.
  - Provides conversion helpers so callers can use a v2-shaped API even when only v1 cache is available.

- **Important symbols**
  - `FromBlobInfoCache(bic types.BlobInfoCache) BlobInfoCache2`
    - Returns original object if it already implements `BlobInfoCache2`.
    - Otherwise wraps it in `v1OnlyBlobInfoCache`.
  - `v1OnlyBlobInfoCache`
    - Embeds `types.BlobInfoCache`.
    - Implements v2-only methods as no-ops/empty results (`Open`, `Close`, TOC methods, compressor-data record, `CandidateLocations2`).
  - `CandidateLocationsFromV2(...)`
    - Down-converts v2 candidates to legacy `types.BICReplacementCandidate` by dropping compression metadata.

- **Dependencies**
  - `github.com/opencontainers/go-digest` for digest identifiers.
  - `go.podman.io/image/v5/types` for transport/cache/candidate types.
  - Local `BlobInfoCache2` and related v2 structs (from sibling file).

- **Integration role**
  - Lets higher-level image-copy/reuse flows operate against a single v2 interface while still accepting old cache implementations.
  - Serves as a controlled degradation path: functionality remains callable, but compression-aware behavior is unavailable for v1-backed caches.

- **Risks**
  - Silent feature loss: v2 compression and TOC mapping data are discarded when wrapping v1.
  - `CandidateLocations2` returns `nil` in wrapper, so v2 lookup paths may produce no reuse candidates unless callers also use legacy candidate APIs.
  - No-op `Open/Close` may hide lifecycle expectations in code that assumes stateful caches.

- **Study notes**
  - This file is intentionally an adapter layer; correctness depends on callers understanding that v1 wrapping is “best effort,” not equivalent behavior.
  - Watch call sites for assumptions that `BlobInfoCache2` methods always provide meaningful data.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/blobinfocache/types.go`

- **Purpose**
  - Defines the v2 blob-info-cache contract and compression-aware data model used for layer reuse decisions.

- **Important symbols/configuration**
  - Constants:
    - `Uncompressed = "uncompressed"`
    - `UnknownCompression = "unknown"`
  - Interface `BlobInfoCache2`:
    - Extends `types.BlobInfoCache`.
    - Adds lifecycle (`Open/Close`), TOC↔uncompressed mapping, compressor metadata recording, and `CandidateLocations2`.
  - `DigestCompressorData`
    - Tracks base compressor variant plus optional specific variant and required annotations.
  - `CandidateLocations2Options`
    - `CanSubstitute` enables uncompressed-equivalence based substitution.
    - `PossibleManifestFormats` constrains reuse to compatible manifest outputs.
    - `RequiredCompression` filters by compression algorithm.
  - `BICReplacementCandidate2`
    - Rich candidate output including digest, compression operation/algorithm/annotations, and location-known flag.

- **Dependencies**
  - `go-digest` for content addressing.
  - `pkg/compression/types` for algorithm representation.
  - `types` for image transport, location references, and layer compression enums.

- **Integration role**
  - Core contract for advanced blob reuse logic, especially when compression format/variant affects correctness and manifest edits.
  - Bridges cache knowledge into transport-scoped candidate selection.

- **Risks**
  - Explicit cache-poisoning risk if `RecordTOCUncompressedPair` or `RecordDigestCompressorData` use unverified remote claims.
  - Potential manifest mutation errors if compressor variant/annotations are recorded without local verification.
  - API sharp edges around nil pointers/maps and sentinel strings (`UnknownCompression`, `Uncompressed`) require strict caller discipline.

- **Study notes**
  - Security model is emphasized in comments: data must be **locally verified** before persisting.
  - The comment for `CanSubstitute` references `RecordDigestUncompressedPair` (legacy naming), worth checking against current implementation paths for consistency.

