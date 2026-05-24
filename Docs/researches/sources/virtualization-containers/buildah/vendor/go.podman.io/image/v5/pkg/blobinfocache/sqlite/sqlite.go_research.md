# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/sqlite/sqlite.go

Source group: `group-027984-9b27c8c1dad6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/sqlite/sqlite.go`

### Purpose
SQLite-backed implementation of Podman/c/image `BlobInfoCache`, used to persist and query blob metadata (digest relationships, compressors, and known blob locations) for image-copy reuse decisions.

### Important symbols and configuration
- `type cache`: core state (`path`, mutex, `refCount`, optional shared `*sql.DB`).
- `sqliteOptions`: DSN flags:
  - `_loc=auto` for timestamp parsing behavior.
  - `_sync=FULL` for stronger durability/fsync behavior.
  - `_foreign_keys=1` enabled (future-proofing).
  - `_txlock=exclusive` to avoid lock-upgrade contention patterns.
- Lifecycle:
  - `New`/`new2`: validate/open DB and ensure schema exists.
  - `Open`/`Close`: reference-counted pooled DB lifetime for `BlobInfoCache2` callers.
  - `transaction` + `dbTransaction`: unified transactional wrapper with rollback-on-failure.
- Schema bootstrap:
  - `ensureDBHasCurrentSchema` creates:
    - `DigestUncompressedPairs` (+ index on `uncompressedDigest`)
    - `DigestCompressors`
    - `KnownLocations`
    - `DigestTOCUncompressedPairs`
    - `DigestSpecificVariantCompressors`
- Read/write APIs:
  - Digest mapping: `UncompressedDigest`, `RecordDigestUncompressedPair`
  - TOC mapping: `UncompressedDigestForTOC`, `RecordTOCUncompressedPair`
  - Location cache: `RecordKnownLocation`
  - Compression metadata: `RecordDigestCompressorData`
  - Candidate lookup/prioritization: `CandidateLocations`, `CandidateLocations2`, `candidateLocations`, `appendReplacementCandidates`

### Dependencies
- Standard library: `database/sql`, `sync`, `time`, `encoding/json`, `errors`, `fmt`.
- Driver: `github.com/mattn/go-sqlite3` (blank import).
- OCI digest handling: `github.com/opencontainers/go-digest`.
- Logging: `github.com/sirupsen/logrus`.
- Internal Podman/c-image packages:
  - `internal/blobinfocache`
  - `pkg/blobinfocache/internal/prioritize`
  - `types`

### Integration role
Acts as the persistent metadata backend for blob reuse heuristics during image operations. It feeds candidate generation with:
- direct digest matches,
- substitution candidates via shared uncompressed digest,
- optional compressor/annotation metadata for V2 candidate APIs,
then delegates ranking/limiting to `prioritize.DestructivelyPrioritizeReplacementCandidates`.

### Risks and edge cases
- Errors are often swallowed in public methods (`FIXME` comments); failures usually degrade silently to empty/unknown results.
- Schema compatibility is file-name based (no in-DB versioning/migration path).
- `BEGIN EXCLUSIVE` favors avoiding lock errors but reduces read concurrency.
- Potential query inefficiency (`N+1` pattern in substitution expansion is explicitly noted).
- Cache poisoning risk is documented; correctness depends on callers only recording locally verified data.
- Minor inconsistency: file header comment says “Package boltdb” while package is `sqlite`.

### Study notes
- This file prioritizes robustness/simplicity over micro-optimization and treats cache as disposable.
- Good follow-up files: `prioritize` package and `blobinfocache` interfaces to understand ranking semantics and API contracts.
- Key design pattern: transactions wrap almost all operations, with opportunistic short-lived DB open if shared handle is unavailable.

