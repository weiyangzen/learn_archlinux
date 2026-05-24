# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/sqlite/sqlite.go

Source group: `group-035705-0ac838a7e31a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/sqlite/sqlite.go`

- **Purpose**
  - Implements a `types.BlobInfoCache` backed by SQLite for Podman/containers-image blob reuse metadata.
  - Stores digest relationships, compressor metadata, and known blob locations to improve layer reuse decisions.

- **Important symbols / configuration**
  - `sqliteOptions`: DSN options `_loc=auto`, `_sync=FULL`, `_foreign_keys=1`, `_txlock=exclusive` to enforce safer timestamp parsing, durability, FK behavior, and lock strategy.
  - `type cache`: owns `path`, `lock`, `refCount`, `db`; supports optional lifecycle via `Open()`/`Close()` while still allowing ad-hoc operations.
  - `transaction[T]` + `dbTransaction[T]`: central transaction wrapper with rollback/commit handling; opens temporary DB if not already open.
  - `ensureDBHasCurrentSchema`: creates schema lazily (no in-file schema versioning).
  - Core tables:
    - `DigestUncompressedPairs`
    - `DigestTOCUncompressedPairs`
    - `DigestCompressors`
    - `DigestSpecificVariantCompressors`
    - `KnownLocations`
  - Read/write APIs:
    - `UncompressedDigest`, `RecordDigestUncompressedPair`
    - `UncompressedDigestForTOC`, `RecordTOCUncompressedPair`
    - `RecordKnownLocation`
    - `RecordDigestCompressorData`
    - `CandidateLocations`, `CandidateLocations2` (via `candidateLocations`, `appendReplacementCandidates`)

- **Dependencies**
  - `database/sql` + `github.com/mattn/go-sqlite3` driver.
  - `github.com/opencontainers/go-digest` for digest parsing/validation.
  - Internal packages:
    - `internal/blobinfocache` for compression/candidate option types.
    - `pkg/blobinfocache/internal/prioritize` for candidate ranking.
    - `types` for transport/scope/location interfaces.
  - `logrus` for warnings/errors.

- **Integration role**
  - Acts as persistence layer behind blob cache lookups during image copy/pull/push flows.
  - Feeds prioritized replacement candidates to higher-level copy logic, including substitution by shared uncompressed digest and compression-aware filtering (v2 path).

- **Risks / caveats**
  - Error swallowing in many public methods (`FIXME` comments): failures usually return empty results silently.
  - Concurrency relies on SQLite exclusive tx lock + busy timeout behavior; throughput may be constrained under heavy parallelism.
  - Schema compatibility is filename-based, not migration-based; incompatible upgrades require cache file change.
  - Security-sensitive warning is explicit: recording unverified remote digest/compression claims can poison cache and cause unsafe blob substitution/type edits.
  - `RecordDigestCompressorData` deletes on `UnknownCompression`; mixed old/new data states are possible if partial updates fail.

- **Study notes**
  - Design strongly favors readability and operational safety over aggressive SQL optimization.
  - Candidate assembly currently uses multiple queries (`N+1` noted in comments); intentional simplicity tradeoff.
  - Useful focus points for deeper review: silent failure behavior, poisoning protections at call sites, and lock/contention behavior under concurrent image operations.

