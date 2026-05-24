# Research: sources/virtualization-containers/qemu/block/qed-l2-cache.c

Source group: `group-036082-e0e46ec7a2a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/block/qcow2.h`
- **Purpose:** Central on-disk format definitions and in-memory runtime state for qcow2; shared contract for qcow2 implementation units (`qcow2.c`, refcount/cluster/snapshot/cache/bitmap paths).
- **Important symbols/config:** `QCowHeader`, `QCowSnapshot*`, `BDRVQcow2State`, feature bitmasks (`QCOW2_INCOMPAT_*`, `QCOW2_COMPAT_*`, `QCOW2_AUTOCLEAR_*`), L1/L2/refcount size limits, overlap-check flags (`QCOW2_OL_*`), discard policies, and inline offset/index/type helpers.
- **Dependencies:** QEMU block core (`block_int.h`), coroutine/locking primitives, crypto block layer, endian helpers; exposes many cross-file function prototypes that define module boundaries.
- **Integration role:** Canonical API/type layer for qcow2 driver internals; all qcow2 metadata I/O, allocation, snapshots, persistent bitmaps, compression/encryption paths rely on this ABI-like header.
- **Risks:** Bit-level semantics are dense (L2 flags/subcluster bitmap interpretation); mistakes in feature negotiation or offset masks can silently corrupt metadata; many helpers assume caller lock discipline (`GRAPH_RDLOCK`) and valid state invariants.
- **Study notes:** Trace the state machine from `qcow2_get_subcluster_type()` + `qcow2_get_host_offset()` through allocation (`QCowL2Meta`) and refcount update routines to understand write correctness.

### `sources/virtualization-containers/qemu/block/qed-check.c`
- **Purpose:** Offline/online consistency checker and optional repair logic for QED images.
- **Important symbols/config:** `QEDCheck`, `qed_set_used_clusters()`, `qed_check_l1_table()`, `qed_check_l2_table()`, `qed_check_for_leaks()`, `qed_check_mark_clean()`.
- **Dependencies:** QED table readers/writers, offset validators, L2 cache request object, `BdrvCheckResult` accounting.
- **Integration role:** Called by QED open/check paths to detect duplicate references, invalid table/data offsets, leaked clusters, and to clear `QED_F_NEED_CHECK` when safe.
- **Risks:** Repair mode zeroes invalid entries, which preserves consistency but may drop data mappings; leak detection only runs after full successful scan; partial I/O failures degrade diagnostic completeness.
- **Study notes:** Follow how `corruptions`, `corruptions_fixed`, `leaks`, and `check_errors` are incremented to map user-visible check output to internal conditions.

### `sources/virtualization-containers/qemu/block/qed-cluster.c`
- **Purpose:** Cluster lookup and contiguous-run analysis for QED read/write path.
- **Important symbols/config:** `qed_count_contiguous_clusters()`, `qed_find_cluster()`, return classes `QED_CLUSTER_FOUND/L1/L2/ZERO`.
- **Dependencies:** L1/L2 indexing helpers, table offset validation, L2 table cache loading.
- **Integration role:** Core translator from guest byte offset to image-file cluster offset; drives whether caller does direct I/O, COW/allocation, backing read, or zero handling.
- **Risks:** Any misclassification (allocated vs zero vs unallocated) directly affects correctness/performance; boundary limiting at L2 edge is critical to avoid cross-table corruption.
- **Study notes:** The function intentionally returns contiguous extents capped at L2 boundary, enabling upper layers to process large requests incrementally but coherently.

### `sources/virtualization-containers/qemu/block/qed-l2-cache.c`
- **Purpose:** In-memory write-through cache for QED L2 tables with reference counting and bounded eviction.
- **Important symbols/config:** `L2TableCache`, `CachedL2Table`, `MAX_L2_CACHE_SIZE`, `qed_find/commit/unref_*`.
- **Dependencies:** QTAILQ list management, aligned allocation (`qemu_vfree`/`qed_alloc_table` contract), caller-held `table_lock`.
- **Integration role:** Reduces repeated L2 disk I/O across cluster lookup and allocation/update paths; supports concurrent request sharing via refcounts.
- **Risks:** Eviction only removes entries with `ref <= 1`; under sustained contention cache can temporarily exceed target size; misuse of ownership rules around `commit` can leak/free incorrectly.
- **Study notes:** The duplicate-commit race is handled by preferring already-cached entry and dropping the newcomer, which is key for concurrent miss handling.

### `sources/virtualization-containers/qemu/block/qed-table.c`
- **Purpose:** Unified read/write I/O for QED L1/L2 tables, including endian conversion and sector-aligned partial updates.
- **Important symbols/config:** `qed_read_table()`, `qed_write_table()`, `qed_read/write_l1_*`, `qed_read/write_l2_*`.
- **Dependencies:** coroutine I/O APIs (`bdrv_co_pread/pwrite/flush`), `table_lock`, L2 cache API.
- **Integration role:** Low-level metadata persistence layer used by open, allocation, repair, and request-processing paths.
- **Risks:** Requires lock release around blocking I/O and reacquire afterward; partial-write sector rounding must be correct to avoid metadata tearing.
- **Study notes:** L2 read path uses allocate-read-commit-refind pattern to deduplicate concurrent loads and normalize ownership.

### `sources/virtualization-containers/qemu/block/qed.c`
- **Purpose:** Main QED block driver: probe/open/create/read/write/zero/truncate/check/timer lifecycle and integration with block layer.
- **Important symbols/config:** `bdrv_qed` registration; `qed_write_header*`; allocation/COW flow (`qed_aio_write_*`); clean-bit timer (`QED_F_NEED_CHECK`, `QED_NEED_CHECK_TIMEOUT`); create option validation.
- **Dependencies:** QED helpers (`qed.h`, table/cache/check modules), block graph locks, coroutine scheduler, timers, backup/backing-file semantics.
- **Integration role:** End-to-end format implementation consumed by QEMU block stack via `BlockDriver` callbacks.
- **Risks:** Complex concurrency between allocating writes, queue plugging, and timer-driven header updates; crash-consistency depends on precise flush ordering (especially with backing files).
- **Study notes:** Track the “allocating write serialization” (`allocating_acb` + queue) and when `QED_F_NEED_CHECK` is set/cleared; this explains recovery behavior on reopen.

### `sources/virtualization-containers/qemu/block/qed.h`
- **Purpose:** Public internal header for QED format constants, structures, inline validators/indexers, and cross-module prototypes.
- **Important symbols/config:** `QEDHeader`, `BDRVQEDState`, feature bits (`QED_F_*`), sizing limits, cluster markers (`0` unalloc, `1` zero), request/cache structs.
- **Dependencies:** QEMU block internals and utility headers.
- **Integration role:** Shared type/semantic contract across all QED source files.
- **Risks:** Inline math helpers are correctness-critical; in this excerpt, `qed_bytes_to_clusters()` divides by `(cluster_size - 1)`, which is suspicious and should be verified against upstream intent.
- **Study notes:** Read this before `qed.c`; it defines the invariants (`table_lock`, file layout, sentinel offsets) that the implementation assumes everywhere.

### `sources/virtualization-containers/qemu/block/quorum.c`
- **Purpose:** Redundant-child block filter implementing majority voting on reads and replicated writes, with optional corruption rewrite.
- **Important symbols/config:** `BDRVQuorumState`, `QuorumAIOCB`, vote structs (`QuorumVotes/Version/Item`), options `vote-threshold`, `blkverify`, `rewrite-corrupted`, `read-pattern`.
- **Dependencies:** Multiple child BDS nodes, qapi event emission (`quorum_report_bad/failure`), crypto hash (SHA-256), coroutine fan-out/fan-in.
- **Integration role:** Reliability/consistency layer above storage backends; can function as strict validator (`blkverify`) or quorum-repairing read path.
- **Risks:** In `blkverify` mode, mismatch aborts process (`exit(1)`); rewrite-on-read may mask latent backend issues; threshold misconfiguration can trade availability for integrity incorrectly.
- **Study notes:** Compare `read-pattern=quorum` vs `fifo`: one gives consistency voting, the other availability-first fallback.

### `sources/virtualization-containers/qemu/block/raw-format.c`
- **Purpose:** Raw format driver (minimal metadata) with optional `offset`/`size` windowing and safe probing behavior.
- **Important symbols/config:** `BDRVRawState`, mutable runtime opts (`offset`, `size`), `raw_adjust_offset()`, guarded first-sector writes when format was probed.
- **Dependencies:** Delegates most operations to child file backend; relies on block layer permission/feature propagation.
- **Integration role:** Baseline format and common wrapper over protocols/files; often endpoint beneath higher filters.
- **Risks:** Mis-set `offset/size` can silently constrain visible disk area; probed raw images intentionally restrict low-offset writes (anti-unsafe auto-detect behavior).
- **Study notes:** Strong example of option-driven child role differences (`FILTERED` vs `DATA`) and precise permission minimization in `raw_child_perm()`.

### `sources/virtualization-containers/qemu/block/rbd.c`
- **Purpose:** Ceph RBD protocol driver supporting image I/O, snapshots, resize, block-status via fast-diff, and optional librbd encryption.
- **Important symbols/config:** `BDRVRBDState`, filename parser (`rbd:pool/image@snap:...`), connect/auth/keypair setup, coroutine AIO bridge (`qemu_rbd_start_co`), encryption load/format paths, strong runtime opts.
- **Dependencies:** `librados`/`librbd`, QEMU secret subsystem, QAPI conversion visitors, optional compile-time feature macros (`LIBRBD_SUPPORTS_*`).
- **Integration role:** Networked block backend in QEMU’s block graph, exposing snapshot and sparse-allocation semantics from Ceph.
- **Risks:** Legacy filename keypair parsing is deprecated but still supported; feature behavior varies with librbd version/macros; encryption capability is compile-time and runtime dependent.
- **Study notes:** Follow open-path fallback from modern QAPI options to legacy parser, then connection/auth flow; this explains many user-facing configuration errors.

### `sources/virtualization-containers/qemu/block/replication.c`
- **Purpose:** Replication filter coordinating primary/secondary roles, backup checkpointing, and failover commit workflow.
- **Important symbols/config:** `BDRVReplicationState`, stage machine (`NONE/RUNNING/FAILOVER/...`), runtime opts (`mode`, `top-id`), `replication_start/stop/checkpoint/get_error`.
- **Dependencies:** Block jobs (`backup`, `commit_active`), replication control API (`replication_new`), graph lock operations, child attachment/reopen mechanics.
- **Integration role:** Control-plane filter for VM replication pipelines; mediates I/O routing and background sync/failover transitions.
- **Risks:** Stage-dependent I/O semantics are nontrivial; failover-failed mode writes conditionally split across layers; correctness depends on job lifecycle and child graph topology validation.
- **Study notes:** Map each stage to allowed read/write behavior (`replication_get_io_status`) and to which child is authoritative; this is key for debugging failover outcomes.

