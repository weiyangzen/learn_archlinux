# Research: sources/virtualization-containers/qemu/block/qcow2-snapshot.c

Source group: `group-036080-81beee5f4733`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/block/qcow2-cluster.c`

**Purpose**
Manages qcow2 cluster mapping lifecycle: L1/L2 growth/shrink, guest-to-host offset translation, COW data path, cluster/subcluster allocation, discard/zeroize, and zero-cluster expansion for downgrade/repair workflows.

**Important symbols / configuration**
- L1/L2 management: `qcow2_shrink_l1_table()`, `qcow2_grow_l1_table()`, `l2_load()`, `l2_allocate()`, `qcow2_write_l1_entry()`.
- Mapping/type logic: `qcow2_get_host_offset()`, `qcow2_get_subcluster_range_type()`, `count_contiguous_subclusters()`.
- Write allocation pipeline: `qcow2_alloc_host_offset()` orchestrates `handle_dependencies()` -> `handle_copied()` -> `handle_alloc()` and emits `QCowL2Meta`.
- COW/linking: `perform_cow()`, `qcow2_alloc_cluster_link_l2()`, `qcow2_alloc_cluster_abort()`.
- Discard/zero: `qcow2_cluster_discard()`, `zero_in_l2_slice()`, `qcow2_subcluster_zeroize()`.
- Feature gates: `has_subclusters()`, `has_data_file()`, `data_file_is_raw()`, `s->qcow_version` (v2/v3 behavior differences).

**Dependencies**
- Heavy reliance on `qcow2-refcount.c` APIs: `qcow2_alloc_clusters*`, `qcow2_alloc_bytes`, `qcow2_free_clusters`, `qcow2_free_any_cluster`, `qcow2_pre_write_overlap_check()`, discard queue processing.
- Uses qcow2 cache layer for L2/refcount ordering and dirty tracking (`qcow2_cache_*`).
- Uses block layer I/O (`bdrv_co_pread/pwrite*`, flush, zeroes, discard) and coroutine lock choreography (`qemu_co_mutex_*`).

**Integration role**
This is the core data-plane metadata translator between guest writes and on-disk qcow2 structures. It enforces ordering (refcount/cache/metadata), concurrency safety for overlapping allocations, and correctness of subcluster semantics, feeding both normal VM I/O and maintenance operations (discard/zero/downgrade prep).

**Risks / sharp edges**
- Crash-consistency windows around table rewrites and header pointer switches; code mitigates with flush/order but partial-write risk remains.
- Concurrency complexity (`cluster_allocs`, dependency queues, re-entry on `-EAGAIN`) is easy to regress.
- External data file mode has strict offset invariants; mismatch is corruption.
- Subcluster bitmap math is subtle; invalid states trigger corruption paths and can cause EIO.
- Zero/discard semantics vary by qcow2 version and backing presence; wrong branching can change read-after-discard behavior.

**Study notes**
Trace the write fast/slow path end-to-end:
1. `qcow2_alloc_host_offset()` decision flow,
2. `calculate_l2_meta()` COW boundary computation,
3. `perform_cow()` unlock/read/encrypt/write/relock ordering,
4. `qcow2_alloc_cluster_link_l2()` final metadata commit and old-cluster freeing.
Then compare full-cluster discard vs subcluster zeroize behavior.

---

## `sources/virtualization-containers/qemu/block/qcow2-refcount.c`

**Purpose**
Implements qcow2 refcount metadata engine: refcount table/block I/O, allocation/free accounting, discard queuing, consistency checking/repair, reftable rebuild, refcount-order conversion, and metadata-overlap safety checks.

**Important symbols / configuration**
- Refcount accessors by width: `get_refcount_ro0..ro6` / `set_refcount_ro0..ro6` selected by `s->refcount_order`.
- Core mutator: `update_refcount()` (increment/decrement ranges, rollback attempt on failure).
- Allocation: `alloc_clusters_noref()`, `qcow2_alloc_clusters()`, `qcow2_alloc_clusters_at()`, `qcow2_alloc_bytes()`, `qcow2_free_clusters()`.
- Refcount structure growth: `alloc_refcount_block()`, `qcow2_refcount_area()`.
- Integrity/repair: `qcow2_check_refcounts()` with `calculate_refcounts()`, `compare_refcounts()`, optional `rebuild_refcount_structure()`, plus `check_oflag_copied()`.
- Safety gate: `qcow2_pre_write_overlap_check()` / `qcow2_check_metadata_overlap()`.

**Dependencies**
- Consumed by cluster/snapshot code for every allocation and snapshot refcount transition.
- Uses cache subsystem (`refcount_block_cache`, `l2_table_cache`) with dependency ordering to avoid stale metadata commits.
- Uses block layer for direct metadata writes and discard passthrough.
- Uses snapshot and bitmap metadata traversal during full refcount validation.

**Integration role**
This file is the authoritative allocator/accountant for qcow2 physical space ownership. All higher-level operations depend on its refcount correctness to preserve COW isolation, reclaim space safely, and detect/correct metadata corruption.

**Risks / sharp edges**
- Recursive/bootstrapping paths when allocating refcount metadata are complex; `-EAGAIN` restart logic is critical.
- Partial failures can leave leaks; code often favors safety (no corruption) over reclaim completeness.
- Overlap-check coverage is central; omissions could permit metadata self-overwrite.
- Rebuild and refcount-order conversion do multiple passes with temporary structures; interruption mid-process can strand allocations (later check/fix expected).
- Discard queue behavior (`cache_discards`) must align with transaction boundaries to avoid reallocation of soon-to-be-discarded clusters.

**Study notes**
Focus on invariants:
1. every allocated cluster must have nonzero refcount,
2. metadata writes must pass overlap checks,
3. refcount block/table transitions are atomic enough via write ordering.
Walk `qcow2_check_refcounts()` repair branches (`BDRV_FIX_ERRORS` vs `BDRV_FIX_LEAKS`) to understand operational recovery.

---

## `sources/virtualization-containers/qemu/block/qcow2-snapshot.c`

**Purpose**
Handles qcow2 internal snapshot metadata lifecycle: read/validate/repair snapshot table, create/list/delete/load/goto snapshots, and synchronize snapshot L1 trees with refcount updates.

**Important symbols / configuration**
- Table parsing/repair: `qcow2_do_read_snapshots()` with repair knobs (`nb_clusters_reduced`, `extra_data_dropped`).
- Persistent rewrite: `qcow2_write_snapshots()` (alloc new table, write entries, flush, header switch, free old table).
- Snapshot operations: `qcow2_snapshot_create()`, `qcow2_snapshot_goto()`, `qcow2_snapshot_delete()`, `qcow2_snapshot_load_tmp()`, `qcow2_snapshot_list()`.
- Refcount coupling: `qcow2_update_snapshot_refcount()` (in `qcow2-refcount.c`) is called before/after L1 switches.
- Constraints: unsupported with external data files (`has_data_file()` checks), qcow2 limits (`QCOW_MAX_SNAPSHOTS`, `QCOW_MAX_SNAPSHOTS_SIZE`, L1 bounds).

**Dependencies**
- Depends on cluster/refcount code for L1 table allocation/free and refcount accounting.
- Uses metadata validation (`qcow2_validate_table`) and overlap checks before writes.
- Uses block backend only for resize during `snapshot_goto` when disk size differs.

**Integration role**
Provides control-plane snapshot semantics on top of qcow2 metadata: captures point-in-time L1 roots, restores active mapping, and coordinates refcount correctness so snapshot lineage remains consistent with COW semantics.

**Risks / sharp edges**
- Snapshot table rewrite is allocate-new then header-switch; failures can leak but should avoid immediate corruption.
- `snapshot_goto` has a sensitive ordering: increment new refs, overwrite active L1, decrement old refs, then resync copied flags.
- Repair mode may truncate/dismiss malformed snapshot metadata, intentionally leaking until refcount check/fix cleans up.
- In-memory vs on-disk L1 synchronization windows are explicitly managed; incorrect changes here can desync refcount updates.

**Study notes**
Trace lifecycle ordering for:
1. `qcow2_snapshot_create()` (new L1 clone -> refcount++ -> table rewrite),
2. `qcow2_snapshot_goto()` (validate/resize -> refcount++ new -> switch -> refcount-- old -> copied-flag refresh),
3. `qcow2_check_read_snapshot_table()` repair path and why header `nb_snapshots` may be rewritten early before full refcount check.

