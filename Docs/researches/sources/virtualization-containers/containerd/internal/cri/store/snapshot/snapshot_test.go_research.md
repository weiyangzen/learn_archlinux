# Research: sources/virtualization-containers/containerd/internal/cri/store/snapshot/snapshot_test.go

Source group: `group-028479-1aea34dfd7f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/internal/cri/store/snapshot/snapshot.go`

**Purpose**
- Implements an in-memory CRI snapshot metadata store keyed by `(snapshot key, snapshotter name)`.
- Provides thread-safe CRUD-style operations: `Add`, `Get`, `List`, `Delete`.

**Important symbols / configuration**
- `type Key { Key string; Snapshotter string }`:
  - Composite identity prevents collisions across different snapshotters for same snapshot key.
- `type Snapshot`:
  - Tracks `Kind` (`active/committed/view`), `Size`, `Inodes`, and `Timestamp` (nanoseconds).
- `type Store`:
  - `lock sync.RWMutex` for concurrent access.
  - `snapshots map[Key]Snapshot` as backing storage.
- `Get` returns `errdefs.ErrNotFound` when missing.

**Dependencies**
- `sync` from stdlib for RW locking.
- `github.com/containerd/containerd/v2/core/snapshots` for `snapshot.Kind`.
- `github.com/containerd/errdefs` for canonical not-found error.

**Integration role**
- Acts as a local state/cache layer for CRI snapshot accounting/visibility inside containerd internals.
- Likely used by higher CRI components that need quick lookup/listing without direct snapshotter RPC round-trips.

**Risks / caveats**
- Purely in-memory: no persistence or recovery behavior in this layer.
- `List()` iteration over map is unordered; callers must not assume stable ordering.
- `Add` overwrites existing entry for same `Key` silently (no conflict detection).
- Returns full `Snapshot` value copies; safe for immutability but updates require re-`Add`.

**Study notes**
- Key design choice is composite map key (`Key` struct) instead of nested maps.
- Lock strategy is straightforward RW split (`RLock` for `Get/List`, `Lock` for `Add/Delete`).
- Error contract (`ErrNotFound`) is explicit and tested.

---

## `sources/virtualization-containers/containerd/internal/cri/store/snapshot/snapshot_test.go`

**Purpose**
- Unit test validating basic behavior of `Store`: add/get/list/delete and missing-key semantics.

**Important symbols / scenarios covered**
- Defines three keys:
  - Same `Snapshotter`, different keys (`key1`, `key2`).
  - Same key string across different snapshotters (`key1` in `snapshotter2`) to confirm composite-key isolation.
- Verifies:
  - `Add` then `Get` returns exact stored struct.
  - `List` count reflects inserted/deleted state.
  - Deleting with non-existent composite key is a no-op.
  - `Get` after delete returns `Snapshot{}` + `errdefs.ErrNotFound`.

**Dependencies**
- `testing`, `time` stdlib.
- containerd snapshots enum package and `errdefs`.
- `github.com/stretchr/testify/assert` for assertions.

**Integration role**
- Serves as contract documentation for store behavior consumed by CRI internals.
- Ensures error compatibility (`errdefs.ErrNotFound`) expected by callers.

**Risks / caveats**
- Test checks only cardinality for `List`, not content/order (order is intentionally undefined for map).
- No explicit concurrency test despite lock usage.
- Uses `time.Now().UnixNano()` in fixtures; acceptable because equality compares same stored struct values, not expected ranges.

**Study notes**
- Confirms that `(Key, Snapshotter)` is the effective identity boundary.
- Log line says “ErrNotExist” but actual asserted error is `ErrNotFound`; behavior is correct, wording is slightly inconsistent.

