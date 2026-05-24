# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/memory/memory.go

Source group: `group-035703-c2fbbd9762c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/memory/memory.go`

**Purpose**
- Implements an in-memory `types.BlobInfoCache` backend (`memory.cache`) for blob digest relationships, known blob locations, and compression metadata.
- Used mainly for tests and as fallback when persistent cache setup is unavailable (`New()` comment).

**Important symbols / configuration**
- `type cache struct` (mutex-protected state):
  - `uncompressedDigests map[digest]digest`: compressed/any digest -> uncompressed digest.
  - `uncompressedDigestsByTOC map[digest]digest`: TOC digest -> uncompressed digest.
  - `digestsByUncompressed map[digest]*set.Set[digest]`: reverse index of variants by uncompressed digest.
  - `knownLocations map[locationKey]map[BICLocationReference]time.Time`: reuse candidates with last-seen timestamps.
  - `compressors map[digest]DigestCompressorData`: base/specific compressor metadata.
- `locationKey{transport, scope, blobDigest}`: composite key for location lookup.
- `new2()` initializes all maps; `Open()`/`Close()` are no-ops for this backend.
- Core APIs:
  - Digest mapping: `UncompressedDigest`, `RecordDigestUncompressedPair`, `UncompressedDigestForTOC`, `RecordTOCUncompressedPair`.
  - Location tracking: `RecordKnownLocation`.
  - Compression tracking: `RecordDigestCompressorData` (with merge behavior preserving specific variant info when incoming data is partial).
  - Candidate resolution: `CandidateLocations`, `CandidateLocations2`, internal `candidateLocations` + `appendReplacementCandidates`.

**Dependencies**
- `github.com/opencontainers/go-digest`: digest identity type.
- `go.podman.io/image/v5/types`: cache interface and transport/scope/location abstractions.
- Internal packages:
  - `internal/blobinfocache`: compressor metadata types, v2 options, conversion helpers.
  - `internal/set`: generic set for reverse digest index.
  - `pkg/blobinfocache/internal/prioritize`: candidate templating and final prioritization.
- `sync`, `time`, `logrus` for locking, timestamps, and conflict warnings.

**Integration role**
- Supplies a thread-safe, process-local cache implementation compatible with Podman/image copy/pull/push flows that need blob reuse decisions.
- Bridges older and newer candidate APIs:
  - `CandidateLocations` adapts from v2 via `blobinfocache.CandidateLocationsFromV2`.
  - `CandidateLocations2` keeps compression/unknown-location semantics.
- Prioritization is delegated to `prioritize.DestructivelyPrioritizeReplacementCandidates`, after local candidate gathering (primary digest + substitution set).

**Risks / edge cases**
- Cache poisoning risk is explicitly documented on record methods; correctness depends on callers only storing locally verified data.
- Conflicting records only warn (`logrus.Warnf`) and continue; inconsistent upstream behavior can degrade decision quality.
- No eviction/TTL cleanup despite storing `time.Time`; memory can grow unbounded in long-lived processes.
- Single global mutex can become contention point under high concurrency.
- `Open`/`Close` no-op means no lifecycle-managed resources, but also no explicit reset unless a new instance is created.

**Study notes**
- Substitution logic depends on `digestsByUncompressed`; presence of non-empty set marks a digest as known-uncompressed even without self-mapping.
- Candidate collection behavior differs in v2 mode (`v2Options != nil`):
  - Can include unknown-location candidates.
  - Template creation can filter out unknown compression candidates.
- Compressor data merge rule intentionally preserves prior specific-variant annotations when new data lacks them, reducing metadata regression from partial observations.

