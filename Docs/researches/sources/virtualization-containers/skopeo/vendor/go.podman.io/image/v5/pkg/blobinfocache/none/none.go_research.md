# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/none/none.go

Source group: `group-037513-65ee13e3d875`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/none/none.go`

### Purpose
Implements a **null object** for blob metadata caching: a `BlobInfoCache` that intentionally stores nothing and always returns “unknown/no candidates.”  
Used when cache semantics are required by an interface but caching is unnecessary or undesirable (notably config inspection paths).

### Important symbols / configuration
- `type noCache struct{}`
  - Zero-state dummy implementation.
- `var NoCache blobinfocache.BlobInfoCache2 = blobinfocache.FromBlobInfoCache(&noCache{})`
  - Exported singleton-style instance.
  - Wrapped via `FromBlobInfoCache` to expose the newer `BlobInfoCache2` interface compatibility layer.
- Method behavior (all no-op / empty):
  - `UncompressedDigest(...)` → `""`
  - `RecordDigestUncompressedPair(...)` → no-op
  - `UncompressedDigestForTOC(...)` → `""`
  - `RecordTOCUncompressedPair(...)` → no-op
  - `RecordKnownLocation(...)` → no-op
  - `CandidateLocations(...)` → `nil`

### Dependencies
- `github.com/opencontainers/go-digest` for digest types.
- `go.podman.io/image/v5/internal/blobinfocache` for interface adapter (`FromBlobInfoCache`).
- `go.podman.io/image/v5/types` for transport/scope/location/candidate types.

### Integration role
Provides a safe default where callers need a cache object but should not persist or reuse blob-location/digest mapping data.  
Prevents side effects and avoids poisoning risk from unverified metadata by refusing to record anything at all.

### Risks
- Performance tradeoff: disables all reuse hints, so blob lookup/reuse optimizations are lost.
- Silent behavior: methods succeed but do nothing; misuse in blob-heavy paths can degrade efficiency without obvious errors.
- If used where substitution/location caching is expected, functionality remains correct but less optimized.

### Study notes
- This is a classic “do-nothing implementation” pattern to simplify call paths without nil checks.
- The warning comments in record methods document the broader security model: digest-pair claims must be locally verified; this implementation sidesteps that by never trusting/recording anything.
- Compare against default cache implementations (`blobinfocache.DefaultCache`) to understand optimization pathways this disables.

