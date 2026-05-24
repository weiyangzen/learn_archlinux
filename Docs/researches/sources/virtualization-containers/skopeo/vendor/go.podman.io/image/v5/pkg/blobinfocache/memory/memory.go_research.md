# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/memory/memory.go

Source group: `group-037512-86e7e562535d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/memory/memory.go`

**Purpose**
- Implements an in-memory `types.BlobInfoCache` backend (`package memory`) for blob reuse metadata.
- Intended mainly for tests and fallback usage when persistent cache setup is unavailable.
- Stores digest relationships, candidate blob locations, and compressor metadata for reuse decisions.

**Important symbols / configuration**
- `type cache`: core state holder with `sync.Mutex` and five maps:
  - `uncompressedDigests`: `anyDigest -> uncompressedDigest`
  - `uncompressedDigestsByTOC`: `tocDigest -> uncompressedDigest`
  - `digestsByUncompressed`: reverse index `uncompressedDigest -> set[anyDigest]`
  - `knownLocations`: `(transport, scope, digest) -> location -> lastSeenTime`
  - `compressors`: `digest -> DigestCompressorData`
- `type locationKey`: composite key (`transport.Name()`, scope, blob digest) for `knownLocations`.
- `New()` / `new2()`: constructors; initialize empty maps.
- `Open()` / `Close()`: no-op lifecycle hooks to satisfy interface expectations.
- Mutation APIs:
  - `RecordDigestUncompressedPair`
  - `RecordTOCUncompressedPair`
  - `RecordKnownLocation`
  - `RecordDigestCompressorData`
- Query APIs:
  - `UncompressedDigest`
  - `UncompressedDigestForTOC`
  - `CandidateLocations` (legacy v1 form)
  - `CandidateLocations2` (v2 with richer options)
- Internal selection flow:
  - `appendReplacementCandidates` builds candidate templates with compression and optional unknown-location entries.
  - `candidateLocations` aggregates exact + substitutable variants and prioritizes via `prioritize.DestructivelyPrioritizeReplacementCandidates`.

**Dependencies**
- External:
  - `github.com/opencontainers/go-digest` for digest typing.
  - `github.com/sirupsen/logrus` for conflict warnings.
- Internal podman/image packages:
  - `internal/blobinfocache` types/options and conversion helpers.
  - `internal/set` generic set for reverse digest index.
  - `pkg/blobinfocache/internal/prioritize` for candidate construction and ranking.
  - `types` interfaces and transport/scope/location abstractions.

**Integration role**
- Acts as the non-persistent implementation of blob info cache used by higher-level image copy/pull/push flows.
- Feeds candidate reuse logic with:
  - Known blob-equivalence relationships (compressed/uncompressed/TOC),
  - Known locations per transport scope,
  - Compression metadata needed for safe manifest/media-type decisions.
- Bridges old and new candidate APIs by implementing both `CandidateLocations` and `CandidateLocations2`.

**Risks / edge cases**
- Cache poisoning risk is explicitly called out: callers must only record locally verified data.
- Conflicting records are accepted but only warned; inconsistent inputs can degrade decision quality.
- Entire cache is mutex-serialized; safe but may become contention-heavy under high concurrency.
- In-memory only: no persistence across process lifetime.
- Uses `time.Now()` for location freshness; clock issues could affect ordering heuristics.
- Specific compressor annotations are not equality-checked, acknowledging possible nondeterminism.

**Study notes**
- Substitution logic hinges on `digestsByUncompressed`: variants are considered only when uncompressed linkage is known and `canSubstitute` is true.
- `UncompressedDigest` treats presence in reverse index as proof that a digest is itself uncompressed, avoiding redundant self-mappings.
- `CandidateLocations2` can emit unknown-location candidates and filter by compression compatibility through template creation.
- `RecordDigestCompressorData` preserves older specific-variant info when new input only supplies base variant, preventing metadata loss.

