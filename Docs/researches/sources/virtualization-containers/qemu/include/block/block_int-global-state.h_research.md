# Research: sources/virtualization-containers/qemu/include/block/block_int-global-state.h

Source group: `group-036362-b41d06bb3103`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/block/accounting.h`
- **Purpose:** Defines block I/O accounting data structures/APIs for bytes/ops/time stats, failures/invalids, timed averages, and latency histograms by I/O type.
- **Important symbols/config:** `BlockAcctType` (`READ/WRITE/FLUSH/ZONE_APPEND/UNMAP`), `BlockAcctStats`, `BlockAcctTimedStats`, `BlockLatencyHistogram`, `BlockAcctCookie`, setup flags `account_invalid`/`account_failed`.
- **Dependencies:** `qemu/timed-average.h`, `qemu/thread.h`, `qapi-types-common.h` (`OnOffAuto`, `uint64List`, `Error`).
- **Integration role:** Used by block layer call sites to bracket ops (`block_acct_start/done/failed/invalid`) and expose interval/histogram metrics.
- **Risks:** Caller must pair start/done correctly; histogram boundary ownership/lifetime must be handled carefully; concurrent updates rely on `QemuMutex lock`.
- **Study notes:** Trace where `block_acct_setup()` and histogram setters are called to understand runtime-configured statistics exposure (likely through QMP stats paths).

### FILE: `sources/virtualization-containers/qemu/include/block/aio_task.h`
- **Purpose:** Coroutine-oriented bounded task-pool interface for async block sub-tasks.
- **Important symbols/config:** `AioTaskPool`, `AioTask`, `AioTaskFunc`, `aio_task_pool_new(max_busy_tasks)`, wait primitives (`wait_slot/one/all`), pooled status aggregation.
- **Dependencies:** Coroutine annotations (`coroutine_fn`) and block async execution context.
- **Integration role:** Supports parallelized internal copy/check/job workflows while limiting in-flight work.
- **Risks:** Misuse of `AioTask.pool` (auto-set) or forgetting waits can leak in-flight tasks; status is aggregate and may hide first-failure provenance.
- **Study notes:** Check implementation for scheduling/fairness and cancellation behavior; header guarantees only API contract.

### FILE: `sources/virtualization-containers/qemu/include/block/block-common.h`
- **Purpose:** Core shared block-layer constants/types/macros independent of strict GS/I/O split.
- **Important symbols/config:** coroutine wrapper marker macros (`co_wrapper*`, `no_co_wrapper*`), request flags `BdrvRequestFlags`, open flags `BDRV_O_*`, block status flags `BDRV_BLOCK_*`, permissions `BLK_PERM_*`, child role bits `BDRV_CHILD_*`, zoned enums/structs.
- **Dependencies:** QAPI block core types, queue primitives, `blockjob.h`.
- **Integration role:** Foundational ABI for driver interfaces, request semantics, graph permissions, and option key names.
- **Risks:** Bitmask misuse is easy (many flags with context-specific validity); macro `BDRV_WANT_PRECISE` repeats `BDRV_WANT_OFFSET_VALID` (likely harmless but worth verifying intent).
- **Study notes:** Map these flags to enforcement points in `block/io.c` and graph/permission code to understand actual runtime constraints.

### FILE: `sources/virtualization-containers/qemu/include/block/block-copy.h`
- **Purpose:** Thread-safe API for block range copy engine used by backup/mirror-like flows.
- **Important symbols/config:** `BlockCopyState`, `BlockCopyCallState`, sync/async entrypoints (`block_copy`, `block_copy_async`), copy options (`use_copy_range`, `compress`, `skip_unallocated`), speed control/cancel/status APIs.
- **Dependencies:** `block-common.h`, `graph-lock.h`, `progress_meter.h`, dirty bitmap types.
- **Integration role:** Mid-layer service coordinating bitmap-aware copying, throttling, worker parallelism, and callback completion.
- **Risks:** Async cancel is non-immediate; freeing running `BlockCopyCallState` is documented crash; callback ordering (`finished` before callback) must be respected.
- **Study notes:** Follow users in backup/mirror jobs to see pause/resume semantics via cancel + rerun with same parameters.

### FILE: `sources/virtualization-containers/qemu/include/block/block-global-state.h`
- **Purpose:** Public Global State (BQL-scoped) block API for graph mutation, open/reopen, lifecycle, job orchestration helpers, and global traversal.
- **Important symbols/config:** Large surface of `bdrv_*` functions annotated with `GRAPH_RDLOCK/WRLOCK/UNLOCKED`, activation/inactivation, drain-all, child attach/detach, AioContext migration.
- **Dependencies:** `aiocb`, `graph-lock`, `block-common`, coroutines, transactions.
- **Integration role:** Primary management/control-plane API used by monitor/QMP flows and internals that must run under GS discipline.
- **Risks:** High lock-discipline complexity (BQL + graph lock + coroutine wrappers); misuse can deadlock during drain/context-switch operations.
- **Study notes:** Read alongside category comments in `block-io.h` and `graph-lock.h`; annotations are key to understanding valid call paths.

### FILE: `sources/virtualization-containers/qemu/include/block/block-hmp-cmds.h`
- **Purpose:** HMP command handler declarations for block operations.
- **Important symbols/config:** `hmp_drive_*`, `hmp_block_job_*`, snapshot/NBD/info commands, coroutine resize handler.
- **Dependencies:** monitor/QDict plumbing and coroutine support.
- **Integration role:** Legacy/interactive monitor front-end that maps CLI commands to block subsystem operations.
- **Risks:** HMP command paths can diverge from QMP behavior over time; error/reporting semantics may be less structured.
- **Study notes:** Compare these handlers with corresponding QMP commands to track feature parity and deprecation trajectory.

### FILE: `sources/virtualization-containers/qemu/include/block/block-io.h`
- **Purpose:** Public thread-safe I/O API plus “I/O or GS” APIs that have AioContext-thread affinity constraints.
- **Important symbols/config:** `bdrv_pread/pwrite/...`, coroutine variants, block status queries, zero/discard/copy-range, drain APIs, `BDRV_POLL_WHILE`.
- **Dependencies:** aio wait/callbacks, graph-lock annotations, coroutine/iov types, `block-common.h`.
- **Integration role:** Data-plane entrypoints used by device emulation and block jobs for actual I/O and metadata queries.
- **Risks:** Incorrect context usage for “I/O or GS” functions can deadlock; request flags and alignment contracts must be obeyed.
- **Study notes:** The category comments are essential: they define what callers may invoke from where, not just function docs.

### FILE: `sources/virtualization-containers/qemu/include/block/block.h`
- **Purpose:** Convenience umbrella include for public block API.
- **Important symbols/config:** Includes only `block-global-state.h` and `block-io.h`; explicit “do not add anything” policy.
- **Dependencies:** Those two headers.
- **Integration role:** Stable single include point for most block consumers.
- **Risks:** Adding content here would blur API boundaries; maintainers intentionally prevent that.
- **Study notes:** Treat this as API facade, not a definition site.

### FILE: `sources/virtualization-containers/qemu/include/block/block_backup.h`
- **Purpose:** Minimal backup-specific public hook.
- **Important symbols/config:** `backup_do_checkpoint(BlockJob*, Error**)`.
- **Dependencies:** `blockjob.h`.
- **Integration role:** Exposes checkpoint action into backup job flow.
- **Risks:** Sparse API implies logic is elsewhere; misuse likely around job state timing.
- **Study notes:** Inspect backup job implementation to see when checkpoint is legal and its bitmap implications.

### FILE: `sources/virtualization-containers/qemu/include/block/block_int-common.h`
- **Purpose:** Internal block core definitions: driver vtable, internal structs, request tracking, and `BlockDriverState` layout.
- **Important symbols/config:** `struct BlockDriver`, `BdrvTrackedRequest`, `BlockLimits`, `BdrvChildClass`, `BdrvChild`, `BlockDriverState`, many internal helpers/macros/options.
- **Dependencies:** public block headers plus snapshot/RCU/iov/aiocb internals.
- **Integration role:** Central internal contract binding driver implementations to block core.
- **Risks:** Very high coupling; field semantics rely on lock discipline (BQL, graph lock, atomics, mutexes) and are easy to violate in new code.
- **Study notes:** Prioritize understanding `BlockDriver` callbacks by API category (GS vs I/O) and `BdrvChildRole` semantics; they drive most graph behavior.

### FILE: `sources/virtualization-containers/qemu/include/block/block_int-global-state.h`
- **Purpose:** Internal GS-level orchestration APIs for stream/commit/mirror/backup jobs, permissions, bitmap helpers, and tree construction.
- **Important symbols/config:** `stream_start`, `commit_start`, `mirror_start`, `backup_job_create`, permission refresh APIs, root attach/unref helpers.
- **Dependencies:** `blockjob.h`, `block_int-common.h`, hbitmap/main-loop.
- **Integration role:** Job-control backend used by QMP/HMP commands and transaction orchestration.
- **Risks:** Graph + permission mutations are sensitive to drain/lock ordering; job creation parameters are extensive and easy to misconfigure.
- **Study notes:** Cross-reference with job drivers and QAPI command handlers to map user-visible options to internal calls.

### FILE: `sources/virtualization-containers/qemu/include/block/block_int-io.h`
- **Purpose:** Internal I/O-side helpers and lower-level declarations supplementing public `block-io.h`.
- **Important symbols/config:** core coroutine read/write entrypoints, tracked request helpers, block-status cache helpers (`bdrv_bsc_*`), child selection helpers (`bdrv_cow_child`, etc.).
- **Dependencies:** `block_int-common.h`, hbitmap, main-loop.
- **Integration role:** Shared internals for `block/io.c` and related modules implementing scheduling/serialization/caching behavior.
- **Risks:** Request tracking modifications outside core checks can break overlap/deadlock detection (explicit warning in comments).
- **Study notes:** Follow `BdrvTrackedRequest` lifecycle and block-status cache invalidation/fill paths for correctness under concurrent writes/holes.

### FILE: `sources/virtualization-containers/qemu/include/block/block_int.h`
- **Purpose:** Internal umbrella include for block internals.
- **Important symbols/config:** Includes `block_int-global-state.h`, `block_int-io.h`, `graph-lock.h`; “do not add anything” directive.
- **Dependencies:** those headers.
- **Integration role:** Internal counterpart to public `block.h`.
- **Risks:** Same boundary risk as `block.h`: accidental additions obscure layering.
- **Study notes:** Use to pull full internal API, but prefer narrower headers when possible.

### FILE: `sources/virtualization-containers/qemu/include/block/blockjob.h`
- **Purpose:** Public declarations for long-running block jobs and their common control/query APIs.
- **Important symbols/config:** `BlockJob` struct (embedded `Job`, speed/ratelimit/blocker/notifiers/nodes), iteration/get/query/change/speed APIs.
- **Dependencies:** QAPI block core types, generic job framework, ratelimit.
- **Integration role:** Shared job abstraction used by backup/mirror/commit/stream subsystems and management interfaces.
- **Risks:** Mixed locking model (`job` mutex vs BQL) requires strict API-side discipline.
- **Study notes:** Track where `nodes` blockers are attached/removed to understand how jobs serialize conflicting operations.

### FILE: `sources/virtualization-containers/qemu/include/block/blockjob_int.h`
- **Purpose:** Internal block job driver interface and internal lifecycle helpers.
- **Important symbols/config:** `BlockJobDriver` callbacks (`drained_poll`, `attached_aio_context`, `set_speed`, `change`, `query`), `block_job_create`, ratelimit/error helpers.
- **Dependencies:** `blockjob.h`.
- **Integration role:** Extension point for concrete job implementations atop generic `JobDriver`.
- **Risks:** Incorrect callback category usage (I/O vs GS) can create threading bugs; context migration callback is easy to miss.
- **Study notes:** Compare each concrete job driver’s callback set to understand capability differences.

### FILE: `sources/virtualization-containers/qemu/include/block/dirty-bitmap.h`
- **Purpose:** Dirty bitmap management API (creation, mutation, persistence, iteration, serialization, status checks).
- **Important symbols/config:** bitmap state flags (`BUSY/RO/INCONSISTENT`), name limits, successor/abdication/reclaim APIs, serialization/deserialization routines, manual lock APIs.
- **Dependencies:** block common/graph lock, QAPI types, `hbitmap`.
- **Integration role:** Core incremental backup/change-tracking substrate used by backup/mirror and QMP bitmap commands.
- **Risks:** Some APIs require manual locking; mixing locked/unlocked variants incorrectly can corrupt bitmap state.
- **Study notes:** Map persistence-related APIs to storage format implementations for durability guarantees and failure handling.

### FILE: `sources/virtualization-containers/qemu/include/block/export.h`
- **Purpose:** Generic block export framework (NBD/FUSE/etc.) with driver abstraction and lifetime management.
- **Important symbols/config:** `BlockExportDriver` (`create/delete/request_shutdown`), `BlockExport` fields (`id`, atomic `refcount`, `user_owned`, `ctx`, `blk`), add/find/ref/unref/close APIs.
- **Dependencies:** block-export QAPI types, queue support.
- **Integration role:** Base layer for serving block nodes to external clients/protocols.
- **Risks:** Refcount + user-owned semantics can cause double-close misuse if API contracts are violated.
- **Study notes:** Verify how each export driver handles shutdown ordering vs active client refs.

### FILE: `sources/virtualization-containers/qemu/include/block/fuse.h`
- **Purpose:** Conditional declaration for FUSE block export driver.
- **Important symbols/config:** `blk_exp_fuse` exposed only under `CONFIG_FUSE`.
- **Dependencies:** `export.h`.
- **Integration role:** Optional export backend plugged into common export framework.
- **Risks:** Build-time feature gating means code paths must handle absence cleanly.
- **Study notes:** Check compile-time guards where FUSE exports are selectable.

### FILE: `sources/virtualization-containers/qemu/include/block/graph-lock.h`
- **Purpose:** Defines graph RW lock model and TSA annotations protecting block graph mutation/traversal across threads/AioContexts.
- **Important symbols/config:** lock annotation macros (`GRAPH_RDLOCK/WRLOCK/...`), `bdrv_graph_wrlock*`, `bdrv_graph_co_rdlock`, main-loop rdlock helpers, RAII guard macros.
- **Dependencies:** TSA attributes, coroutine/main-loop/aiocontext integration.
- **Integration role:** Concurrency foundation for safe coexistence of GS graph updates and thread-safe I/O readers.
- **Risks:** Incorrect lock acquisition context (main loop vs coroutine) can deadlock or violate graph consistency; annotation gaps can hide bugs.
- **Study notes:** Read with `block-global-state.h`/`block-io.h` category rules; this file explains the lock protocol rationale.

### FILE: `sources/virtualization-containers/qemu/include/block/nbd.h`
- **Purpose:** NBD protocol definitions plus client/server/export APIs for QEMU’s NBD support.
- **Important symbols/config:** on-wire structs, negotiation modes (`NBDMode`), command/reply flags/opcodes, limits (`NBD_MAX_BUFFER_SIZE`, handshake timeout), `blk_exp_nbd`, client/server helper APIs.
- **Dependencies:** `export.h`, socket channels, TLS creds, QAPI error, endian helpers.
- **Integration role:** Bridges block export framework with NBD wire protocol and connection lifecycle.
- **Risks:** Protocol compatibility and mode negotiation are complex; mixing simple/structured/extended reply handling incorrectly is error-prone.
- **Study notes:** Focus on handshake transitions (`OPT_GO`, structured replies, extended headers) and mapping between protocol errors and host errno.

### FILE: `sources/virtualization-containers/qemu/include/block/nvme.h`
- **Purpose:** Comprehensive NVMe/NVMe-ZNS/FDP protocol/register/layout definitions and bitfield helpers used by NVMe-related code.
- **Important symbols/config:** MMIO register layouts (`NvmeBar`), command/completion structs, identify/log page structs, status/feature enums, extensive `*_SHIFT/MASK` macros, size assertions.
- **Dependencies:** registerfields helper macros; standard packed struct conventions.
- **Integration role:** Single source of truth for NVMe wire/register ABI constants used across emulation and block integrations.
- **Risks:** Heavy macro/setter usage can lead to silent bitfield mistakes; packed struct/endianness assumptions must match spec exactly.
- **Study notes:** Use with NVMe spec side-by-side; `_nvme_check_size()` compile-time checks are critical confidence anchors.

### FILE: `sources/virtualization-containers/qemu/include/block/qapi.h`
- **Purpose:** Block-layer helpers to build/dump QAPI-facing info structures (device/image/snapshot/graph).
- **Important symbols/config:** `bdrv_block_device_info`, snapshot/image/graph query builders, dump helpers.
- **Dependencies:** graph lock, snapshot types, QAPI block-core types.
- **Integration role:** Adapter layer between internal block graph/state and monitor/QMP information reporting.
- **Risks:** Queries require proper graph read-lock discipline; stale/partial info risks if called outside expected synchronization.
- **Study notes:** Trace callers in QMP command handlers to see `flat`/`skip_implicit_filters` behavior impact.

### FILE: `sources/virtualization-containers/qemu/include/block/qdict.h`
- **Purpose:** Block-specific `QDict` utility API for option-shape transformations and compatibility handling.
- **Important symbols/config:** flatten/crumple, default copy/set, join, subdict extraction/array split, key renaming, “flat confused” visitor constructor.
- **Dependencies:** QObject/QDict core.
- **Integration role:** Normalizes and rewrites block option dictionaries between CLI/QMP/driver-open paths.
- **Risks:** Key rewriting and flattening can subtly change semantics; careful error handling needed on schema mismatches.
- **Study notes:** Pair this with block option parsing sites (`bdrv_open`, create/amend/reopen paths) to understand actual transformation pipelines.

