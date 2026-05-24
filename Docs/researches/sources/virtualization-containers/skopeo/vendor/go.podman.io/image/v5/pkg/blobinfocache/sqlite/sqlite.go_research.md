# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/sqlite/sqlite.go

Source group: `group-037514-567bd7b17d98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/sqlite/sqlite.go`

### Purpose
SQLite-backed implementation of `types.BlobInfoCache` for container image blob metadata: digest-to-uncompressed mappings, compressor metadata, and known blob locations used to find reusable layers during image copy.

### Important Symbols / Configuration
- `sqliteOptions`:
  - `_loc=auto` for timestamp parsing.
  - `_sync=FULL` for durability (fsync on each txn).
  - `_foreign_keys=1` enabled (future-proofing; no FK currently used).
  - `_txlock=exclusive` to avoid read-to-write lock upgrade contention.
- `type cache`:
  - `path`, `lock`, `refCount`, `db`.
  - Implements open/close lifecycle via private `BlobInfoCache2` pattern.
- Lifecycle/helpers:
  - `New/new2`, `rawOpen`, `Open`, `Close`.
  - `transaction`, `dbTransaction`, `querySingleValue`.
- Schema bootstrap:
  - `ensureDBHasCurrentSchema` creates:
    - `DigestUncompressedPairs` (+ index by `uncompressedDigest`)
    - `DigestCompressors`
    - `KnownLocations`
    - `DigestTOCUncompressedPairs`
    - `DigestSpecificVariantCompressors`
- Core API methods:
  - Digest mapping: `UncompressedDigest`, `RecordDigestUncompressedPair`
  - TOC mapping: `UncompressedDigestForTOC`, `RecordTOCUncompressedPair`
  - Location tracking: `RecordKnownLocation`
  - Compression tracking: `RecordDigestCompressorData`
  - Candidate lookup/prioritization:
    - `CandidateLocations`, `CandidateLocations2`
    - internal `candidateLocations`, `appendReplacementCandidates`

### Dependencies
- DB layer: `database/sql`, `github.com/mattn/go-sqlite3`.
- Image digest model: `github.com/opencontainers/go-digest`.
- Logging: `github.com/sirupsen/logrus`.
- Internal integration:
  - `go.podman.io/image/v5/internal/blobinfocache`
  - `.../pkg/blobinfocache/internal/prioritize`
  - `go.podman.io/image/v5/types`
- Encoding: `encoding/json` for specific variant annotations.

### Integration Role
Acts as a local persistence/cache component for image copy workflows:
- Stores verified blob facts across operations.
- Supplies prioritized reuse candidates (same digest, plus substitution candidates sharing uncompressed digest when allowed).
- Bridges v1/v2 candidate APIs (`CandidateLocationsFromV2`) while supporting richer compression-aware candidate selection in v2.

### Risks / Weak Spots
- Many write/read operations intentionally ignore returned errors (`_, _ = transaction(...)`); failures become silent cache misses/degradation.
- Multiple `FIXME` comments about missing throttled error logging.
- Schema compatibility is filename-based, not versioned in DB; operationally simple but easy to mis-handle during upgrades if filename strategy is inconsistent.
- `_txlock=exclusive` reduces lock errors but may reduce concurrency under heavy parallel access.
- Package comment says “boltdb” while file is SQLite (documentation drift).
- Security model depends on callers honoring “locally verified only” warnings; misuse can poison cache data.

### Study Notes
- Design favors readability/operational simplicity over SQL micro-optimization (explicitly documented).
- Candidate assembly does N+1 style queries in substitution paths; acknowledged tradeoff.
- Uncompressed digest logic treats “seen as uncompressed target” as evidence a digest is uncompressed, avoiding redundant `(uncompressed, uncompressed)` rows.
- Open/Close reference counting is a deliberate compromise between long-lived DB pools and per-operation open/close overhead.

