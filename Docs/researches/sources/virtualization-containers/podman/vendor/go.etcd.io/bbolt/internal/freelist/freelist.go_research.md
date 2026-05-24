# Research: sources/virtualization-containers/podman/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go

Source group: `group-035530-66a81d9e5195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.etcd.io/bbolt/internal/freelist/array.go`
- **Purpose**: Implements the `Interface` freelist backend using a sorted flat slice (`ids`) of free page IDs; optimized for simple contiguous-scan allocation.
- **Important symbols/config**
  - `type array { *shared; ids []common.Pgid }`: concrete freelist state.
  - `Init(ids)`: sets free IDs then rebuilds cache via `reindex()`.
  - `Allocate(txid, n)`: linear scan for first contiguous run of length `n`, removes it from `ids`, clears from `cache`, records `allocs[start]=txid`.
  - `mergeSpans(ids)`: sorts and merges incoming IDs into existing free IDs with debug-time duplicate/overlap checks.
  - `NewArrayFreelist()`: wires embedded `shared.Interface = a`.
- **Dependencies**: `common.Pgid/Pgids/Txid`, `common.Pgids.Merge`, `common.Verify`, `sort`, and shared-layer maps (`cache`, `allocs`).
- **Integration role**: One of the pluggable freelist implementations behind the common `freelist.Interface`; relies on `shared` for pending/rollback/reload/read-write behavior.
- **Risks**
  - `Allocate` is O(number of free pages); can degrade on large fragmented files.
  - Multiple panic guards on invalid IDs/duplication/overlap; corruption surfaces as hard failure.
- **Study notes**
  - Allocation removes exact contiguous window in-place (`copy` path for non-prefix allocation).
  - Array backend’s correctness depends on sorted unique `ids` invariant maintained by init/merge.

### `sources/virtualization-containers/podman/vendor/go.etcd.io/bbolt/internal/freelist/freelist.go`
- **Purpose**: Defines contracts for freelist serialization and lifecycle/transaction semantics.
- **Important symbols/config**
  - `ReadWriter`: `Read`, `Write`, `EstimatedWritePageSize`.
  - `Interface`: adds allocation, free/pending tracking, rollback/reload/release APIs, and internal hooks (`freePageIds`, `pendingPageIds`, `mergeSpans`, etc.).
- **Dependencies**: `common.Page`, `common.Pgid/Pgids/Txid`.
- **Integration role**: Central abstraction used by bbolt internals to swap freelist strategies (array vs hashmap) while preserving transactional behavior and on-disk format flow.
- **Risks**
  - Mixes public-like and internal methods in one interface; misuse can violate invariants.
  - Implementers must keep cache/pending/free structures consistent across many methods.
- **Study notes**
  - This file is the behavioral checklist for backend parity; compare concrete backends against this method set when auditing correctness.

### `sources/virtualization-containers/podman/vendor/go.etcd.io/bbolt/internal/freelist/hashmap.go`
- **Purpose**: Implements freelist backend using span-indexed hash maps for faster contiguous allocation and merging.
- **Important symbols/config**
  - Core state:
    - `freemaps map[uint64]pidSet`: span size -> starting pgids.
    - `forwardMap map[start]size`, `backwardMap map[end]size`: bidirectional span lookup.
    - `freePagesCount uint64`: maintained aggregate count.
  - `Init(pgids)`: requires sorted IDs, compacts contiguous runs into spans.
  - `Allocate(txid, n)`: exact-size fast path via `freemaps[n]`, otherwise any larger span split.
  - `mergeSpans(ids)` + `mergeWithExistingSpan(pid)`: coalesces single-page inserts with adjacent spans.
  - `FreeCount()`: debug verification against recomputed count.
  - `freePageIds()`: reconstructs sorted flat IDs from spans.
- **Dependencies**: `shared` (cache/allocs/pending workflow), `common` types/utilities, `sort`, `reflect` (consistency checks).
- **Integration role**: Performance-oriented freelist alternative; still obeys `Interface` and delegates transactional/read-write mechanics to `shared`.
- **Risks**
  - More complex invariants across three correlated maps; divergence would corrupt allocation logic.
  - Iterating Go maps for non-exact allocation picks arbitrary eligible span, so allocation choice is non-deterministic.
  - Panic-heavy verification paths catch duplication/overlap inconsistencies.
- **Study notes**
  - `addSpan`/`delSpan` are invariant-critical primitives.
  - The “test-only” ID reconstruction helpers document expected equivalence among internal representations.

### `sources/virtualization-containers/podman/vendor/go.etcd.io/bbolt/internal/freelist/shared.go`
- **Purpose**: Shared transactional freelist machinery used by concrete backends: pending-free tracking, rollback/release semantics, cache maintenance, and freelist page read/write.
- **Important symbols/config**
  - `txPending`: pending IDs, allocator txids per ID, and `lastReleaseBegin` memoization for `releaseRange`.
  - `shared` fields: `readonlyTXIDs`, `allocs`, `cache`, `pending`.
  - Transaction methods: `Free`, `Rollback`, `AddReadonlyTXID`, `RemoveReadonlyTXID`, `ReleasePendingPages`, `release`, `releaseRange`.
  - Serialization: `Read`, `Write`, `EstimatedWritePageSize`, `Reload`, `NoSyncReload`, `Copyall`.
  - `reindex()`: rebuilds `cache` from free + pending.
- **Dependencies**: `common.Page` APIs (`IsFreelistPage`, `FreelistPageIds`, flags/count setters), unsafe memory slicing for page serialization, `sort`, `math`.
- **Integration role**: Acts as the behavioral core embedded by `array` and `hashMap`; concrete backend supplies storage/merge/allocation details while `shared` enforces tx lifecycle rules.
- **Risks**
  - Uses `unsafe` in `Write`; correctness depends on exact page layout assumptions.
  - Many panic paths for invariant violations (double free, meta page free, invalid page type).
  - `releaseRange` mutates slices in-place while iterating; logic is careful but subtle.
- **Study notes**
  - Two-phase release model: full release by oldest open read tx boundary plus range-based release of pages allocated/freed within closed extents.
  - `cache` is authoritative for `Freed(pgId)` and double-free detection; `reindex` consistency is central after reload/init paths.

