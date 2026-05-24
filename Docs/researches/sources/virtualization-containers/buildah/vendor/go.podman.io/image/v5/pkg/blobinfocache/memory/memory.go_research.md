# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/memory/memory.go

Source group: `group-027982-27efd78884c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/memory/memory.go`

**Purpose**
- Implements an in-memory `types.BlobInfoCache` for blob reuse metadata (digest relationships, known blob locations, compression data).
- Intended mainly for tests and fallback when persistent cache setup fails (`New()` delegates to `new2()`).

**Important Symbols / Data Model**
- `type cache`: mutex-protected state holder.
- `locationKey`: composite map key of `(transport name, scope, blob digest)` for location indexing.
- Core maps:
- `uncompressedDigests map[digest]digest`: any digest -> uncompressed digest.
- `uncompressedDigestsByTOC map[digest]digest`: TOC digest -> uncompressed digest.
- `digestsByUncompressed map[digest]*set.Set[digest]`: reverse index for substitution candidates.
- `knownLocations map[locationKey]map[BICLocationReference]time.Time`: per-location last-seen timestamp.
- `compressors map[digest]DigestCompressorData`: compression/variant metadata.

**Behavior and Configuration-Relevant Logic**
- Thread safety: all mutable state guarded by `sync.Mutex`; most public methods lock/unlock.
- `Open()`/`Close()` are no-ops for memory backend but satisfy cache lifecycle interface.
- `RecordDigestUncompressedPair` and `RecordTOCUncompressedPair` warn on conflicting prior values (via `logrus.Warnf`) and overwrite.
- `RecordDigestCompressorData`:
- Preserves previous specific-variant info when new data lacks it.
- Deletes compressor entry if `BaseVariantCompressor == UnknownCompression`.
- Candidate generation:
- `CandidateLocations` (legacy v1 return type) wraps v2 path.
- `CandidateLocations2` supports unknown location candidates and compression-aware filtering via `CandidateLocations2Options`.
- `candidateLocations` can include substitution digests sharing uncompressed content when `canSubstitute` is true.
- Final ordering/limiting delegated to `prioritize.DestructivelyPrioritizeReplacementCandidates`.

**Dependencies**
- External:
- `github.com/opencontainers/go-digest` for digest identity.
- `github.com/sirupsen/logrus` for conflict warnings.
- Internal (`go.podman.io/image/v5`):
- `internal/blobinfocache` (types/options, unknown compression constants, v1/v2 adapter).
- `internal/set` generic set for digest grouping.
- `pkg/blobinfocache/internal/prioritize` for candidate template creation and prioritization.
- `types` for transport/scope/location/cache interfaces.

**Integration Role**
- Serves as non-persistent implementation behind blob reuse decisions in image copy/push/pull flows.
- Feeds higher-level logic with prioritized replacement candidates using both locality (`knownLocations`) and transform equivalence (shared uncompressed digest, compressor metadata).
- Acts as compatibility bridge by exposing both `CandidateLocations` and `CandidateLocations2`.

**Risks / Caveats**
- Explicit poisoning risk if callers record unverified remote claims; comments strongly require locally verified data.
- Conflict handling is warn-and-overwrite, not reject/merge with validation.
- Entire cache is process-memory only; no persistence, no cross-process sharing.
- Single mutex around all operations may become contention point under heavy concurrency.
- Uses `time.Now()` for location freshness; monotonicity/clock skew assumptions are implicit.

**Study Notes**
- Key flow to trace: `Record*` methods populate indexes -> `candidateLocations` expands digest set -> `prioritize` ranks output.
- Substitution semantics depend on both forward (`uncompressedDigests`) and reverse (`digestsByUncompressed`) indexes.
- Compression metadata affects candidate inclusion in v2 path via `CandidateTemplateWithCompression`; worth cross-reading with `prioritize` and `blobinfocache` option handling for exact filtering rules.

