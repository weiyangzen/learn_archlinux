# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go

Source group: `group-034089-2ea67be2d513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.etcd.io/bbolt/internal/freelist/array.go`

**Purpose**
- Implements an `Interface` freelist backend using a sorted flat slice (`ids []common.Pgid`) of free page IDs.
- Optimized for straightforward contiguous-scan allocation and merge-on-free behavior.

**Important symbols / configuration**
- `type array struct { *shared; ids []common.Pgid }`: embeds shared transaction/pending/cache logic.
- `Init(ids)`: sets `ids` and rebuilds cache via `reindex()`.
- `Allocate(txid, n)`: linear scan for `n` contiguous pages; removes span from slice; records `allocs[initial]=txid`; removes allocated IDs from `cache`.
- `mergeSpans(ids)`: sorts incoming IDs, validates duplicates/overlap in `common.Verify`, then merges via `common.Pgids(f.ids).Merge(ids)`.
- `NewArrayFreelist()`: constructor wiring `shared` and self-`Interface`.

**Dependencies**
- `sort`, `fmt`.
- `go.etcd.io/bbolt/internal/common` types/utilities (`Pgid`, `Pgids`, `Txid`, `Verify`, `Merge`).

**Integration role**
- One concrete freelist strategy behind `freelist.Interface`; depends on `shared` for pending/free lifecycle, serialization, and cache handling.

**Risks**
- `Allocate` is O(number of free pages), potentially costly with fragmented large freelists.
- Heavy reliance on ordering invariants; corrupted ordering or duplicate IDs causes panic paths.
- Slice compaction/copy behavior can cause temporary memory churn.

**Study notes**
- Compare with `hashMap` backend for allocation-time tradeoff.
- Trace when `reindex()` is called to understand cache correctness guarantees after `Init/Reload`.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go`

**Purpose**
- Defines core freelist abstractions and contract used by bbolt internals.

**Important symbols / configuration**
- `ReadWriter`:
  - `Read(*Page)`, `Write(*Page)`, `EstimatedWritePageSize()`.
- `Interface`:
  - Lifecycle: `Init`, `Reload`, `NoSyncReload`.
  - Allocation/freeing: `Allocate`, `Free`, `Rollback`, `Freed`.
  - Accounting: `Count`, `FreeCount`, `PendingCount`, `Copyall`.
  - Read-only txn tracking and release: `AddReadonlyTXID`, `RemoveReadonlyTXID`, `ReleasePendingPages`.
  - Internal hooks for implementations: `freePageIds`, `pendingPageIds`, `release`, `releaseRange`, `mergeSpans`.

**Dependencies**
- `go.etcd.io/bbolt/internal/common` (`Page`, `Pgid`, `Txid`, `Pgids`).

**Integration role**
- Unifies behavior across freelist implementations (`array`, `hashMap`) while allowing backend-specific data structures.

**Risks**
- Contract includes panic-based invariant enforcement (in implementations); misuse can crash.
- Internal methods in the interface increase coupling between `shared` and concrete backends.

**Study notes**
- Use this as the checklist for verifying backend parity between `array` and `hashMap`.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/bbolt/internal/freelist/hashmap.go`

**Purpose**
- Implements an `Interface` freelist backend using span-indexed hash maps for faster allocation/merge of contiguous blocks.

**Important symbols / configuration**
- Core structures:
  - `freemaps map[uint64]pidSet`: span size -> start pgids.
  - `forwardMap map[Pgid]uint64`: start -> size.
  - `backwardMap map[Pgid]uint64`: end -> size.
  - `freePagesCount uint64`: cached free count.
- `Init(pgids)`: requires sorted input, compresses contiguous IDs into spans via `addSpan`, then `reindex()`.
- `Allocate(txid, n)`:
  - Fast path exact-size span from `freemaps[n]`.
  - Fallback picks any larger span, splits remainder.
  - Updates `allocs` and `cache`.
- Span ops:
  - `addSpan`, `delSpan`.
  - `mergeSpans(ids)` -> per-id `mergeWithExistingSpan` (backward/forward coalesce).
- Debug/invariant helpers (`idsFromFreemaps/Forward/Backward`, `hashmapFreeCountSlow`) under `common.Verify`.
- `NewHashMapFreelist()`: constructor.

**Dependencies**
- `fmt`, `sort`, `reflect`.
- `go.etcd.io/bbolt/internal/common`.

**Integration role**
- Alternative backend to `array`, sharing transaction/pending/serialization logic through embedded `shared`.

**Risks**
- Map iteration order is nondeterministic, so allocation choice may vary run-to-run (behavioral nondeterminism, not correctness by itself).
- More complex state synchronization across three maps + counter; invariant drift guarded by verify-only checks.
- `mergeSpans` merges one page at a time; many IDs may incur overhead vs batch span merge.

**Study notes**
- Key mental model: every free span must be represented consistently in all three maps.
- Verify when `common.Verify` is active in build/test settings, since many safety checks live there.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/bbolt/internal/freelist/shared.go`

**Purpose**
- Provides shared freelist logic used by both concrete backends:
  - pending/free bookkeeping by txid,
  - read-only transaction gating,
  - cache maintenance,
  - freelist page read/write serialization.

**Important symbols / configuration**
- `txPending`:
  - `ids []Pgid`, `alloctx []Txid`, `lastReleaseBegin`.
- `shared` fields:
  - `readonlyTXIDs`, `allocs`, `cache`, `pending`, plus embedded `Interface`.
- Free/pending lifecycle:
  - `Free(txid, *Page)`: moves page+overflow into `pending`, checks duplicates/meta pages.
  - `Rollback(txid)`: removes tx pending frees, restores `allocs` when needed.
  - `ReleasePendingPages()`: computes releasable extents from `readonlyTXIDs`, calls `release` and `releaseRange`.
  - `release`, `releaseRange`: move eligible pending IDs into backend free structure via `mergeSpans`.
- Consistency/utilities:
  - `reindex()` rebuilds `cache` from free+pending IDs.
  - `NoSyncReload` filters pending IDs from freelist snapshot before `Init`.
- Serialization:
  - `Read(*Page)`: validates freelist page, copies+sorts IDs, `Init`.
  - `Write(*Page)`: writes combined free+pending IDs; handles `count` overflow via `0xFFFF` sentinel + first element storing true length.
  - `EstimatedWritePageSize()` mirrors serialization sizing rule.
  - `Copyall(dst)` merges sorted free and pending IDs.

**Dependencies**
- `fmt`, `math`, `sort`, `unsafe`.
- `go.etcd.io/bbolt/internal/common` page/types/helpers.

**Integration role**
- Central behavior layer that concrete `array`/`hashMap` implementations plug into through `freePageIds` and `mergeSpans`.

**Risks**
- Uses `unsafe` for page serialization; incorrect size/count assumptions could corrupt on-disk freelist data.
- `readonlyTXIDs` sorting each release cycle is simple but may become overhead at high reader counts.
- Panic-on-invariant violations (double free, meta free, same-tx free) is strict and crash-prone if caller invariants break.
- `releaseRange` mutates slices in-place while iterating; logic is careful (`i--`) but subtle.

**Study notes**
- This file is the best entry point for freelist transaction semantics.
- Understand `allocs` + `pending.alloctx` interaction to reason about when pages become safely reusable.

