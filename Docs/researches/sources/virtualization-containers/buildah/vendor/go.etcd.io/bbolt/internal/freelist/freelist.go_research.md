# Research: sources/virtualization-containers/buildah/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go

Source group: `group-027863-564ae4bddd47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.etcd.io/bbolt/internal/freelist/array.go`
- **Purpose:** Implements freelist storage as a sorted flat slice of free page IDs (`ids`), optimized for simple contiguous-scan allocation.
- **Important symbols/config:**
  - `type array struct { *shared; ids []common.Pgid }`
  - `Init(ids)` sets free IDs and rebuilds cache via `reindex()`.
  - `Allocate(txid, n)` scans for a contiguous run of `n`; removes run from `ids`, clears `cache`, records `allocs[start]=txid`.
  - `mergeSpans(ids)` sorts incoming IDs, verifies no duplicates/overlap (under `common.Verify`), then merges with existing sorted IDs.
  - `NewArrayFreelist()` wires embedded `shared.Interface = a`.
- **Dependencies:** `sort`, `fmt`, and `go.etcd.io/bbolt/internal/common` (`Pgid`, `Pgids`, `Txid`, `Verify`, `Merge`).
- **Integration role:** One concrete backend for `freelist.Interface`; relies on `shared` for pending/free bookkeeping and IO methods.
- **Risks:** `Allocate` is O(F) scan and can be slower on large free sets; correctness depends on sorted, deduplicated IDs; panics on invalid/reserved IDs or overlap.
- **Study notes:** Compare this linear model against `hashMap` model for fragmentation-heavy workloads.

### `sources/virtualization-containers/buildah/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go`
- **Purpose:** Defines freelist contracts: persistence (`ReadWriter`) plus lifecycle/allocation/pending management (`Interface`).
- **Important symbols/config:**
  - `ReadWriter`: `Read`, `Write`, `EstimatedWritePageSize`.
  - `Interface`: high-level API (`Init`, `Allocate`, `Free`, `Rollback`, `ReleasePendingPages`, `Reload`, etc.) plus internal hooks (`freePageIds`, `pendingPageIds`, `release`, `releaseRange`, `mergeSpans`).
- **Dependencies:** `go.etcd.io/bbolt/internal/common` types (`Page`, `Pgid`, `Pgids`, `Txid`).
- **Integration role:** Central abstraction allowing interchangeable freelist implementations (`array`, `hashMap`) behind the same DB/tx code paths.
- **Risks:** Includes internal-only methods in the interface, so implementers must preserve subtle invariants; allocation/release semantics are tightly coupled to transaction visibility.
- **Study notes:** This file is the behavioral checklist for any alternative freelist implementation.

### `sources/virtualization-containers/buildah/vendor/go.etcd.io/bbolt/internal/freelist/hashmap.go`
- **Purpose:** Implements freelist as span maps for faster contiguous allocation/merge than linear slice scanning.
- **Important symbols/config:**
  - `freePagesCount` tracks total free pages.
  - `freemaps map[uint64]pidSet`: span-size -> set of start pgids.
  - `forwardMap map[start]size`, `backwardMap map[end]size` for bidirectional span merge.
  - `Init(pgids)` requires sorted input, compresses into spans with `addSpan`.
  - `Allocate(txid, n)` tries exact span-size hit first, then any larger span and splits remainder.
  - `mergeWithExistingSpan(pid)` merges freed page with adjacent spans using forward/backward maps.
  - Strong `common.Verify`/panic consistency checks (`idsFrom*` helpers).
- **Dependencies:** `sort`, `reflect`, `fmt`, `common` types/assert helpers.
- **Integration role:** Performance-oriented `freelist.Interface` implementation; shares transaction/pending/cache logic via embedded `shared`.
- **Risks:** Map-iteration order is nondeterministic, so chosen span may vary run-to-run; multiple maps must stay perfectly synchronized; panics on invariant drift.
- **Study notes:** Key optimization is O(1)-ish span merge and near-constant exact-size allocation vs array’s linear scan.

### `sources/virtualization-containers/buildah/vendor/go.etcd.io/bbolt/internal/freelist/shared.go`
- **Purpose:** Holds common freelist logic shared by concrete backends: pending tracking, cache, serialization, reload, rollback/release behavior.
- **Important symbols/config:**
  - `txPending { ids, alloctx, lastReleaseBegin }` tracks pages pending by tx and original allocating tx IDs.
  - `shared` fields: `readonlyTXIDs`, `allocs`, `cache`, `pending`.
  - `Free(txid,p)` moves page+overflow into `pending[txid]`, records alloc txid lineage, populates cache, rejects meta/double-free.
  - `ReleasePendingPages()` uses sorted RO tx IDs to call `release`/`releaseRange` and safely promote pending pages to free.
  - `Rollback(txid)` removes pending frees for tx and restores allocation state where needed.
  - `Read`/`Write` handle freelist page serialization format, including `count==0xFFFF` overflow convention.
  - `NoSyncReload` filters persisted freelist against still-pending pages.
- **Dependencies:** `common.Page` APIs (`IsFreelistPage`, `FreelistPageIds`, flags/count setters), `common.Mergepgids`, `common.Verify/Assert`, `sort`, `math`, `unsafe`.
- **Integration role:** Behavioral core of freelist correctness; concrete implementations mainly supply storage/merge/allocation over free-page sets.
- **Risks:** Unsafe pointer/slice writes require exact size estimation; transaction-range release logic is subtle and easy to regress; panic-based invariant enforcement can crash on corruption/bugs.
- **Study notes:** Most concurrency/visibility correctness lives here; backend differences are mainly data-structure/performance tradeoffs, not transaction semantics.

