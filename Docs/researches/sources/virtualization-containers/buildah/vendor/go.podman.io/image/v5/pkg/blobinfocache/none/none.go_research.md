# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/none/none.go

Source group: `group-027983-fa1d05c36566`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/none/none.go`

**Purpose**
- Provides a no-op `BlobInfoCache` implementation (`none` package) that intentionally stores and returns no cache data.
- Exposes `NoCache` for callers that must satisfy cache interfaces but should avoid persistence/reuse behavior (notably config-related paths like manifest inspect).

**Important symbols / configuration**
- `type noCache struct{}`: empty receiver type implementing cache methods.
- `var NoCache blobinfocache.BlobInfoCache2 = blobinfocache.FromBlobInfoCache(&noCache{})`:
  - Adapts the legacy/underlying cache implementation into `BlobInfoCache2`.
- Read methods always miss:
  - `UncompressedDigest(...)` → `""`
  - `UncompressedDigestForTOC(...)` → `""`
  - `CandidateLocations(...)` → `nil`
- Write methods are no-ops:
  - `RecordDigestUncompressedPair(...)`
  - `RecordTOCUncompressedPair(...)`
  - `RecordKnownLocation(...)`

**Dependencies**
- `github.com/opencontainers/go-digest`: digest types for blob identity.
- `go.podman.io/image/v5/internal/blobinfocache`: interface/adapter (`BlobInfoCache2`, `FromBlobInfoCache`).
- `go.podman.io/image/v5/types`: transport/scope/location and replacement candidate types.

**Integration role**
- Acts as a safe “null object” in the image pipeline where caching is optional or undesirable.
- Preserves call compatibility with components expecting blob cache hooks, without influencing candidate selection or digest substitution.
- Contrasts with recommended real caches (`blobinfocache.DefaultCache`) for blob-heavy paths.

**Risks / implications**
- Performance/efficiency risk: no reuse hints means more remote lookups/transfers in workflows that could benefit from cache locality.
- Functional conservatism: no substitution/candidate return reduces optimization opportunities but avoids cache poisoning concerns by never trusting/storing mappings.
- If accidentally used in blob copy/pull hot paths, can degrade throughput.

**Study notes**
- This is a deliberate design pattern: satisfy interface contracts while enforcing “record nothing, return nothing.”
- Security warning comments in write methods are retained even though no-op here; useful context for why real cache writers require locally verified mappings.
- Useful baseline when tracing behavior differences between cache-enabled and cache-disabled execution paths.

