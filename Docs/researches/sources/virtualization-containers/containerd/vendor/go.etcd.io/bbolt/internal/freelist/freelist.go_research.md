# Research: sources/virtualization-containers/containerd/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go

Source group: `group-029035-5aa4e73180d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/go.etcd.io/bbolt/internal/freelist/array.go`

- **Purpose:** Array-backed freelist implementation storing free page IDs as a sorted flat slice; optimized for simple serialization and linear contiguous-block allocation.
- **Important symbols/configuration:**
  - `type array struct { *shared; ids []common.Pgid }`
  - `Init(ids)` sets `ids` then rebuilds cache via `reindex()`.
  - `Allocate(txid, n)` linearly scans for `n` contiguous IDs, removes allocated run from `ids`, updates `cache`, records `allocs[start]=txid`.
  - `mergeSpans(ids)` sorts and verifies no duplicates/overlap, then merges via `common.Pgids(...).Merge(ids)`.
  - `NewArrayFreelist()` wires embedded `shared.Interface = a`.
- **Dependencies:** `common.Pgid/Pgids/Txid`, `common.Verify`, `common.Pgids.Merge`, `sort`, `fmt`.
- **Integration role:** One concrete `freelist.Interface` backend used by shared transaction/pending logic in `shared.go`.
- **Risks/behavioral notes:**
  - Allocation is `O(len(ids))`; large freelists may be slower than span-based hashmap variant.
  - Panics on invalid IDs (`<=1`), duplicate IDs, or overlap during merge (guardrails for corruption).
- **Study notes:** Contrast this with `hashMap.Allocate` to understand tradeoffs: deterministic scan vs span maps and potential fragmentation behavior.

---

### FILE: `sources/virtualization-containers/containerd/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go`

- **Purpose:** Contract definitions for freelist persistence plus lifecycle/allocation behavior.
- **Important symbols/configuration:**
  - `ReadWriter` handles page IO and sizing (`Read`, `Write`, `EstimatedWritePageSize`).
  - `Interface` extends `ReadWriter` with allocation, pending-page lifecycle, reload paths, and internal hooks (`freePageIds`, `pendingPageIds`, `release`, `releaseRange`, `mergeSpans`).
- **Dependencies:** `common.Page`, `common.Pgid`, `common.Pgids`, `common.Txid`.
- **Integration role:** Central abstraction allowing interchangeable freelist backends (`array`, `hashMap`) while reusing shared logic in `shared`.
- **Risks/behavioral notes:**
  - Interface includes unexported/internal methods; implementations must preserve strict invariants around pending/free merge semantics.
- **Study notes:** Use this file as the behavioral checklist when reading `array.go`, `hashmap.go`, and `shared.go`.

---

### FILE: `sources/virtualization-containers/containerd/vendor/go.etcd.io/bbolt/internal/freelist/hashmap.go`

- **Purpose:** Span-based freelist implementation optimized for faster contiguous allocations and merges.
- **Important symbols/configuration:**
  - Core structures:
    - `freemaps map[uint64]pidSet` (`size -> {span starts}`)
    - `forwardMap map[start]size`
    - `backwardMap map[end]size`
    - `freePagesCount uint64`
  - `Init(pgids)` requires sorted input, compresses contiguous IDs into spans via `addSpan`.
  - `Allocate(txid, n)` tries exact-size span first, then any larger span; splits remainder back with `addSpan`.
  - `mergeSpans(ids)` validates internal map consistency, then merges each ID using `mergeWithExistingSpan`.
  - `FreeCount()` checks `freePagesCount` against slow recomputation in `common.Verify`.
- **Dependencies:** `common` types/utilities, `sort`, `reflect.DeepEqual`, `fmt`.
- **Integration role:** Alternate `freelist.Interface` backend with better span operations, still relying on shared pending/cache/IO behavior from `shared`.
- **Risks/behavioral notes:**
  - Go map iteration order is non-deterministic; allocation choice among eligible spans is not stable and may affect fragmentation patterns.
  - Heavy invariant checks live behind `common.Verify`; disabled verify builds may miss early corruption signals.
  - Panics on duplicate/overlap/inconsistency detections.
- **Study notes:** Track `addSpan`/`delSpan` as critical invariant points; all three maps plus `freePagesCount` must stay synchronized.

---

### FILE: `sources/virtualization-containers/containerd/vendor/go.etcd.io/bbolt/internal/freelist/shared.go`

- **Purpose:** Shared freelist transaction semantics: pending frees, read-only transaction tracking, cache/index maintenance, and freelist page serialization.
- **Important symbols/configuration:**
  - `txPending { ids, alloctx, lastReleaseBegin }` tracks deferred frees and allocation provenance.
  - `shared` fields:
    - `readonlyTXIDs []Txid`
    - `allocs map[Pgid]Txid` (who allocated a page)
    - `cache map[Pgid]struct{}` (free or pending membership test)
    - `pending map[Txid]*txPending`
  - `Free(txid, page)` appends page+overflow to pending, updates cache, prevents meta/double-free.
  - `Rollback(txid)` removes pending frees from cache and restores prior alloc ownership when needed.
  - `ReleasePendingPages()` computes releasable windows from sorted read-only TXIDs and applies `release`/`releaseRange`.
  - `Read`/`Write` implement freelist page IO, including `count==0xFFFF` overflow encoding.
  - `NoSyncReload` filters persisted free IDs against current pending IDs before re-init.
- **Dependencies:** `common.Page` and freelist page helpers (`IsFreelistPage`, `FreelistPageIds`, flags/count), `sort`, `math`, `unsafe`, `fmt`.
- **Integration role:** Implements most cross-cutting logic once; concrete backends only supply storage/merge/allocation primitives (`freePageIds`, `mergeSpans`, etc.).
- **Risks/behavioral notes:**
  - Safety relies on panic-based invariant enforcement (meta-page free, double-free, invalid same-tx free).
  - Uses `unsafe` for on-page slice views in `Write`; correctness depends on exact page layout assumptions.
  - `releaseRange` mutates slices in-place with swap-delete; subtle but intentional for linear-time removal.
- **Study notes:** This file is the semantic core; backend files mostly differ in free-set representation and allocation/merge complexity.

