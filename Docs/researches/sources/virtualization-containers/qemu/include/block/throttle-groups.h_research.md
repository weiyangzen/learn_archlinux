# Research: sources/virtualization-containers/qemu/include/block/throttle-groups.h

Source group: `group-036363-1a1319e647fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/block/raw-aio.h`
- **Purpose:** Declares the raw block protocol AIO interface and backend-specific submit/capability hooks (Linux AIO, io_uring, Win32).
- **Important symbols/configuration:** `QEMU_AIO_*` request type bitmask (`QEMU_AIO_TYPE_MASK`), flags (`QEMU_AIO_MISALIGNED`, `QEMU_AIO_BLKDEV`, `QEMU_AIO_NO_FALLBACK`), `CONFIG_LINUX_AIO`, `CONFIG_LINUX_IO_URING`, `_WIN32`.
- **Dependencies:** `qemu/aiocb.h`, `qemu/aio.h`, `block/block-common.h`, `qemu/iov.h`; depends on `AioContext`, `QEMUIOVector`, `BdrvRequestFlags`, `BlockDriverState`, `Error`.
- **Integration role:** Common contract used by raw/file-posix style code to dispatch async IO to platform backends while preserving coroutine/AioContext semantics.
- **Risks:** Bitflag misuse between type/flag domains; backend capability mismatch (`*_has_fua`, `laio_has_fdsync`) can cause durability assumptions to fail; fallback behavior controlled by `QEMU_AIO_NO_FALLBACK` is easy to get wrong.
- **Study notes:** Trace callsites of `laio_co_submit`, `luring_co_submit`, and `thread_pool` fallback paths to understand backend selection and sync guarantees.

### `sources/virtualization-containers/qemu/include/block/replication.h`
- **Purpose:** Defines a generic replication filter framework with per-node callbacks and global “operate on all replication states” helpers.
- **Important symbols/configuration:** `ReplicationState`, `ReplicationOps` (`start/stop/checkpoint/get_error`), lifecycle APIs `replication_new`/`replication_remove`, global orchestrators `replication_*_all`.
- **Dependencies:** `qapi-types-block-core.h` (`ReplicationMode`), `qemu/module.h`, `qemu/queue.h`; uses `Error **errp` patterns and QLIST linkage.
- **Integration role:** Allows block drivers/filters to register replication behavior so migration/checkpoint code can trigger consistent operations across all registered instances.
- **Risks:** Global list ordering/ownership issues; callbacks may assume VM stop state (explicitly documented) and can misbehave if preconditions are violated; error propagation across multiple nodes can be partial.
- **Study notes:** Inspect implementation for list locking/serialization and how `*_all` handles first-error vs aggregate-error semantics.

### `sources/virtualization-containers/qemu/include/block/reqlist.h`
- **Purpose:** Provides request-overlap tracking and coroutine wait/wake primitives for block-region conflict serialization.
- **Important symbols/configuration:** `BlockReq` (`offset`, `bytes`, `wait_queue`), `BlockReqList`, APIs `reqlist_find_conflict`, `reqlist_wait_one/all`, `reqlist_shrink_req`, `reqlist_remove_req`.
- **Dependencies:** `qemu/coroutine.h`; QLIST and `CoQueue`/`CoMutex` coroutine synchronization.
- **Integration role:** Lightweight conflict manager embedded into higher-level block components (not thread-safe by design) to prevent overlapping in-flight operations.
- **Risks:** Not thread-safe; caller must provide external locking and conflict-free insertion guarantees; `reqlist_wait_all` can livelock if new requests keep appearing in the same region.
- **Study notes:** Review `block/block-copy.c` usage pattern mentioned in comments to learn expected lock discipline and lifecycle sequencing.

### `sources/virtualization-containers/qemu/include/block/snapshot.h`
- **Purpose:** Public snapshot API for per-device and multi-device snapshot operations in QEMU block layer.
- **Important symbols/configuration:** `QEMUSnapshotInfo`, option keys `SNAPSHOT_OPT_*`, `internal_snapshot_opts`; APIs for find/create/goto/delete/list/load; group APIs `bdrv_all_*`; annotations `GRAPH_RDLOCK`/`GRAPH_UNLOCKED`.
- **Dependencies:** `block/graph-lock.h`, `qapi/qapi-builtin-types.h`; relies on `BlockDriverState`, `Error`, `strList`, graph-lock/BQL conventions.
- **Integration role:** Core interface used by HMP/QMP/migration-like flows to coordinate snapshot consistency across VM state and selected devices.
- **Risks:** Locking context mistakes (graph lock vs unlocked vs GS/BQL APIs); ambiguity between snapshot id/name; cross-device operations can partially fail and require rollback/error handling.
- **Study notes:** Correlate each API with lock annotations in implementation and verify how `vm_state_bs` is selected via `bdrv_all_find_vmstate_bs`.

### `sources/virtualization-containers/qemu/include/block/thread-pool.h`
- **Purpose:** Defines both block-layer AioContext-aware thread-pool submission and generic reusable thread-pool APIs.
- **Important symbols/configuration:** `THREAD_POOL_MAX_THREADS_DEFAULT`, `ThreadPoolFunc`, `ThreadPoolAio`, `thread_pool_submit_aio/co`, generic `ThreadPool` with `submit`, `submit_immediate`, `wait`, max-thread controls.
- **Dependencies:** `qemu/aiocb.h`, `qemu/aio.h`; uses `BlockAIOCB`, `BlockCompletionFunc`, `GDestroyNotify`, coroutine API.
- **Integration role:** Bridge for offloading blocking work from event-loop/coroutine context and for general parallel task execution inside QEMU.
- **Risks:** Starvation/latency if max thread settings are wrong; `submit_immediate` can increase thread count aggressively; destruction/wait semantics must match ownership to avoid leaks/use-after-free.
- **Study notes:** Compare `submit_aio` vs `submit_co` call patterns and confirm which code paths require strict AioContext affinity.

### `sources/virtualization-containers/qemu/include/block/throttle-groups.h`
- **Purpose:** Declares shared I/O throttling group infrastructure for multiple block nodes.
- **Important symbols/configuration:** `ThrottleGroupMember` (queues, pending counters, timers, round-robin node), `TYPE_THROTTLE_GROUP`, registration/lifecycle APIs, intercept API `throttle_group_co_io_limits_intercept`.
- **Dependencies:** `qemu/coroutine.h`, `qemu/throttle.h`, `qom/object.h`; atomic operations and lock-protected fields are explicitly documented.
- **Integration role:** Central mechanism to enforce aggregate bandwidth/IOPS policies across related block devices and contexts.
- **Risks:** Mixed synchronization model (atomics + group lock + global mutex for `throttle_group_exists`) is easy to misuse; AioContext attach/detach bugs can strand queued requests.
- **Study notes:** Follow lock ordering and restart flow (`restart_pending`, `throttle_group_restart_tgm`) to understand fairness and deadlock avoidance.

### `sources/virtualization-containers/qemu/include/block/ufs.h`
- **Purpose:** Massive protocol/hardware definition header for QEMU UFS emulation: host controller registers, MCQ layout, descriptors, UPIU/query/task/transfer structures, constants, and enums.
- **Important symbols/configuration:**  
  - Register maps: `UfsReg`, `UfsMcqReg`, `UfsMcqOpReg` with `REG32`/`FIELD` macros.  
  - Protocol structs: `UtpUpiuHeader`, `UtpUpiuReq/Rsp`, `UtpTransferReqDesc`, `UtpTaskReqDesc`, `UfshcdSgEntry`, `UfsCqEntry`.  
  - Descriptor models: `DeviceDescriptor`, `GeometryDescriptor`, `UnitDescriptor`, `Flags`, `Attributes`, etc.  
  - Constants/enums for transaction types, query opcodes/idns, power modes, WB/EE flags.  
  - ABI guards: `_ufs_check_size()` with many `QEMU_BUILD_BUG_ON`.
- **Dependencies:** `hw/core/registerfields.h`; implicit dependencies on endian helpers (`be32_to_cpu`), bit helpers (`BIT`), and QEMU packing/build-assert macros.
- **Integration role:** Acts as canonical shared ABI contract between UFS controller emulation, command parsing, descriptor handling, and guest-visible MMIO/protocol behavior.
- **Risks:** Very high spec-coupling and binary-layout fragility; endianness/bitfield extraction mistakes can break guest interoperability; duplicated/modified Linux constants can drift from upstream specs.
- **Study notes:** Use `_ufs_check_size()` as integrity anchor; map each enum/offset set to the code paths handling QUERY and UTRD/UTMRD flows before making behavioral changes.

### `sources/virtualization-containers/qemu/include/block/write-threshold.h`
- **Purpose:** Declares write-threshold notification API for thin-provisioned block devices approaching capacity.
- **Important symbols/configuration:** `bdrv_write_threshold_set/get/check_write`; threshold unit is bytes; `0` disables.
- **Dependencies:** Uses `BlockDriverState`; event emission behavior is implied in comments.
- **Integration role:** Lets block layer trigger one-shot “nearly full” notification so management layer can resize storage transparently.
- **Risks:** Threshold is disabled after trigger (`check_write` comment), so callers must explicitly re-arm if needed; incorrect offset/bytes accounting can suppress or spam events.
- **Study notes:** Verify where events are emitted and how reconfiguration is handled after threshold crossing in monitor/QMP management flows.

