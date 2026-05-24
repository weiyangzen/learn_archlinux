# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/none/none.go

Source group: `group-035704-98909dbb8c6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/none/none.go`

### Purpose
Implements a **no-op `BlobInfoCache`** backend (`noCache`) for the image library. It satisfies cache interfaces while intentionally storing and returning nothing.

### Important symbols / configuration
- `type noCache struct{}`
  - Zero-state dummy implementation.
- `var NoCache blobinfocache.BlobInfoCache2 = blobinfocache.FromBlobInfoCache(&noCache{})`
  - Exported singleton-like adapter that exposes this no-op cache as `BlobInfoCache2`.
  - Uses `FromBlobInfoCache` to bridge interface generations.
- Read methods:
  - `UncompressedDigest(...)` → `""`
  - `UncompressedDigestForTOC(...)` → `""`
  - `CandidateLocations(...)` → `nil`
- Write/record methods are empty:
  - `RecordDigestUncompressedPair(...)`
  - `RecordTOCUncompressedPair(...)`
  - `RecordKnownLocation(...)`

### Dependencies
- `github.com/opencontainers/go-digest` for digest types.
- `go.podman.io/image/v5/internal/blobinfocache` for interface/adapter glue.
- `go.podman.io/image/v5/types` for transport/scope/location/candidate types.

### Integration role
- Safe fallback when callers need a `BlobInfoCache` object but **must not persist cache state**.
- Comment indicates a main use case: config-oriented paths (e.g., inspect flows) where caching blob variants is unnecessary.
- Prevents nil-check branching in higher layers by providing a valid, inert implementation.

### Risks / tradeoffs
- Performance/efficiency tradeoff: no reuse metadata, so potential missed layer reuse and extra remote operations.
- Functional behavior is intentionally conservative: no substitution candidates, no known-location acceleration.
- Security posture is strong by omission: it cannot be poisoned because it records nothing (relevant given poisoning warnings in interface docs).

### Study notes
- This is a textbook Null Object pattern in Go.
- Worth comparing with `blobinfocache.DefaultCache` to understand what optimizations are skipped.
- The adapter `FromBlobInfoCache` suggests compatibility layering between cache interface versions; useful to inspect when tracing call chains.

