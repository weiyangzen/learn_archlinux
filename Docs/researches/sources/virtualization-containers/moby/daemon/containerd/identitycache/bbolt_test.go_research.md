# Research: sources/virtualization-containers/moby/daemon/containerd/identitycache/bbolt_test.go

Source group: `group-032416-5acea8f4448a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/containerd/identitycache/backend.go`

- **Purpose**
  - Defines the persistence contract for image signature identity cache entries.
  - Provides a no-op implementation (`nopBackend`) for environments where persistence is disabled (e.g., empty root path).

- **Important symbols / configuration**
  - `Entry`: `{CachedAt, ExpiresAt, Signature *imagetypes.SignatureIdentity}`.
  - `Backend` interface:
    - `Load(ctx, cacheKey, now) (Entry, found, err)`
    - `Store(ctx, cacheKey, entry, now) error`
    - `Walk(ctx, now, fn) error`
    - `PruneExpired(ctx, now) error`
    - `Close() error`
  - `NewNopBackend()` returns a backend that always misses and performs no persistence.

- **Dependencies**
  - `context`, `time`
  - `github.com/moby/moby/api/types/image` (`SignatureIdentity` payload type)

- **Integration role**
  - Serves as the abstraction layer consumed by containerd-side image identity caching code; allows swapping storage backend without changing higher-level cache logic.
  - `nopBackend` is the safe fallback path and avoids nil checks by conforming to the same interface.

- **Risks / edge behavior**
  - `Backend` includes `now` in method signatures; implementations may differ in TTL handling policy, so callers must not assume identical semantics across backends.
  - `nopBackend` silently discards writes; useful but can hide configuration mistakes if persistence was expected.

- **Study notes**
  - Key design is interface-first with explicit lifecycle (`Close`) and maintenance operation (`PruneExpired`), indicating expected long-lived cache with periodic cleanup.


### `sources/virtualization-containers/moby/daemon/containerd/identitycache/bbolt.go`

- **Purpose**
  - Implements `Backend` using bbolt for on-disk persistence of image identity cache entries.
  - Adds corruption recovery (`safeOpen` + backup-and-reset flow).

- **Important symbols / configuration**
  - Bucket constant: `bboltCacheBucket = "image-identity-cache-v1"`.
  - DB location: `${root}/image/identity-cache.db`; directory mode `0700`, file mode `0600`.
  - `NewBoltDBBackend(root)`:
    - `root == ""` -> returns `NewNopBackend()`.
    - Creates bucket on init.
  - `Load`:
    - Reads raw value, JSON-unmarshals to `Entry`.
    - On unmarshal failure: deletes bad record (`b.delete`) and returns miss.
    - If `now.After(entry.ExpiresAt)`: returns miss **without deleting**.
  - `Store`: JSON marshal + bucket put.
  - `Walk`: iterates all records, respects `ctx.Err()`, skips malformed JSON entries.
  - `PruneExpired`: removes malformed or expired records.
  - `Close`: idempotent via `sync.Once`.
  - `safeOpen`:
    - Catches panic from open path.
    - If open fails and DB file is non-empty, renames corrupted DB to timestamped `.bak` and recreates empty DB.
    - Emits error log with remediation/reporting hint.

- **Dependencies**
  - `go.etcd.io/bbolt` (transactional KV store)
  - `github.com/containerd/log` (error logging)
  - stdlib: `encoding/json`, `os`, `filepath`, `sync`, `time`, `fmt`, `context`

- **Integration role**
  - Primary persistent backend behind `Backend` interface for dockerd/containerd identity cache.
  - Encapsulates storage format and corruption handling so upper layers see stable cache semantics (miss/hit + errors).

- **Risks / edge behavior**
  - `Walk` includes expired entries until explicit prune, so consumers must not treat `Walk` as “currently valid only.”
  - Expired entries remain on disk until `PruneExpired`; potential growth if pruning cadence is poor.
  - Corruption fallback resets cache (availability over retention), which may cause temporary cache cold starts.
  - `Load` deletes malformed entries but `Walk` only skips malformed entries; cleanup relies on prune or load path.

- **Study notes**
  - Semantics are intentionally split:
    - `Load`: validity check at read time.
    - `Walk`: raw enumeration view.
    - `PruneExpired`: maintenance compaction/cleanup.
  - Recovery strategy is operationally conservative: preserve broken file as forensic backup, then restore service.


### `sources/virtualization-containers/moby/daemon/containerd/identitycache/bbolt_test.go`

- **Purpose**
  - Validates nuanced behavior of bbolt backend around expiration, traversal, and prune lifecycle.

- **Important symbols / cases**
  - `TestBoltBackendWalkIncludesExpiredEntriesUntilPrune`:
    - Stores fresh + expired entries.
    - Asserts `Walk` returns both pre-prune.
    - After `PruneExpired`, asserts only fresh remains.
  - `TestBoltBackendLoadExpiredReturnsMissWithoutDelete`:
    - Stores expired entry.
    - `Load` must return miss (`ok == false`).
    - `Walk` still sees entry, proving no delete-on-load for expired records.

- **Dependencies**
  - `gotest.tools/v3/assert`, `assert/cmp`
  - stdlib `sort`, `testing`, `time`

- **Integration role**
  - Locks in backend contract details that higher-level cache code may depend on:
    - traversal vs validity are distinct concerns,
    - pruning is explicit, not implicit on load.

- **Risks / gaps**
  - No direct tests here for corruption recovery (`safeOpen`/`fallbackOpen`) or malformed JSON handling path.
  - No cancellation-path assertion for `Walk` with canceled context.
  - Type assertion `backend.(*boltBackend)` assumes constructor returns bolt backend in these setups (fine for current tests).

- **Study notes**
  - Tests document intended semantics better than comments: expired data is retained for maintenance phase, not auto-removed on reads.

