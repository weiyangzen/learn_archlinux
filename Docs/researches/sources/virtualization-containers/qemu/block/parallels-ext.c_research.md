# Research: sources/virtualization-containers/qemu/block/parallels-ext.c

Source group: `group-036078-49d5e80d6a48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/block/mirror.c`

- **Purpose:** Implements QEMU mirror/active-commit block jobs: background copy, write-blocking sync mode, completion/switchover, and graph rewiring.
- **Core state/symbols:** `MirrorBlockJob`, `MirrorOp`, `MirrorBDSOpaque`, `mirror_job_driver`, `commit_active_job_driver`, `bdrv_mirror_top` filter driver.
- **Key configuration:** `MAX_IN_FLIGHT`, `DEFAULT_MIRROR_BUF_SIZE`, `granularity`, `buf_size`, `copy_mode` (`BACKGROUND` vs `WRITE_BLOCKING`), sync/backing modes, source/target error policies.
- **Copy engine:** Uses dirty bitmap + iterator (`dirty_bitmap`, `dbi`) and in-flight chunk tracking (`in_flight_bitmap`, `ops_in_flight`) to schedule `COPY`, `ZERO`, or `DISCARD` operations with overlap avoidance (`mirror_wait_on_conflicts`).
- **Concurrency model:** Coroutine-based I/O pipeline; lock-sensitive graph access via `WITH_GRAPH_RDLOCK_GUARD`; atomics for `copy_mode` and `actively_synced`; explicit drain phases for safe graph transitions.
- **Integration role:** Called via `mirror_start()` and `commit_active_start()`, inserts `mirror_top` filter above source, optionally replaces graph node on completion (`bdrv_replace_node`), and manages permission/blocker choreography.
- **Error/consistency handling:** Source/target errors routed through `block_job_error_action`; failed writes re-dirty regions; completion path drains source/target before switch; cancellation semantics differ pre/post READY.
- **Notable risks:** Complex deadlock-avoidance logic in conflict waits; subtle correctness dependence on bitmap/in-flight synchronization; graph/permission transitions are high-risk for regressions.
- **Study notes:** Follow lifecycle in order: `mirror_start_job` → `mirror_run` loop → `mirror_complete`/cancel → `mirror_exit_common`; compare behavior differences for mirror vs active commit and background vs write-blocking modes.

## FILE: `sources/virtualization-containers/qemu/block/nbd.c`

- **Purpose:** NBD client block driver with reconnect logic, structured-reply parsing, and block-layer I/O integration.
- **Core state/symbols:** `BDRVNBDState`, `NBDClientRequest`, `NBDClientState`, request table (`MAX_NBD_REQUESTS`), `free_sema`, `send_mutex`, `receive_mutex`, `reply`.
- **Key configuration:** URI/legacy parsing (`nbd_parse_uri`, `nbd_parse_filename`), options for `export`, TLS creds/hostname, `x-dirty-bitmap`, `reconnect-delay`, `open-timeout`.
- **Protocol handling:** Sends commands via `nbd_co_send_request`; receives simple or structured replies with cookie demux (`nbd_receive_replies`); parses `OFFSET_DATA`, `OFFSET_HOLE`, `BLOCK_STATUS`, and structured error chunks.
- **Reconnect model:** On socket errors transitions to `CONNECTING_WAIT/NOWAIT`; timers gate retry behavior; requests can pause/retry or fail fast depending on reconnect window.
- **Integration role:** Implements `preadv/pwritev/zeroes/trim/flush/block_status`, open/reopen/close, runtime limits refresh, yank support, and aio-context attach/detach for block graph nodes.
- **Capability mapping:** Server flags drive read-only behavior, supported write/zero flags, and request size/alignment limits (`nbd_refresh_limits`).
- **Notable risks:** Reply-cookie/state-machine correctness is delicate; malformed structured payload handling is security-sensitive; reconnect + in-flight synchronization can cause hard-to-reproduce bugs.
- **Study notes:** Trace request path: `nbd_client_co_*` → `nbd_co_send_request` → iterator-based receive (`NBD_FOREACH_REPLY_CHUNK`) for each command type.

## FILE: `sources/virtualization-containers/qemu/block/nfs.c`

- **Purpose:** Native NFS protocol block driver built on `libnfs`, exposing async coroutine I/O over an NFS file handle.
- **Core state/symbols:** `NFSClient` (libnfs context/fh/event state/cache settings), `NFSRPC` coroutine task object, event handlers `nfs_process_read/write`.
- **Key configuration:** URI parsing (`nfs://host/path?...`) with params `uid`, `gid`, `tcp-syncnt`, `readahead`, `pagecache`, `debug`; conflict checks against explicit options.
- **I/O model:** Uses libnfs async APIs (`nfs_pread_async`, `nfs_pwrite_async`, `nfs_fsync_async`) and wakes coroutines via scheduled callbacks (`aio_co_schedule`) to avoid mutex re-entry deadlocks.
- **Integration role:** Implements open/create/truncate/reopen/read/write/flush, filename refresh, dirname behavior, limits, optional cache invalidation, and AIO fd handler registration.
- **Platform/feature gates:** Uses compile-time `LIBNFS_FEATURE_*` and `_WIN32` guards; allocated-size query unavailable on Windows path.
- **Consistency/constraints:** Reopen blocks RW escalation on read-only mount and rejects `cache.direct=on` when libnfs readahead/pagecache is configured.
- **Notable risks:** Mutex + callback scheduling discipline is critical; URI query parsing rejects unknown params; behavior varies significantly by libnfs build features.
- **Study notes:** Focus on event-loop coupling (`nfs_set_events`) and callback wakeup rationale comment in `nfs_co_generic_cb` for deadlock prevention.

## FILE: `sources/virtualization-containers/qemu/block/null.c`

- **Purpose:** Synthetic null block drivers for testing/benchmarking: coroutine variant (`null-co`) and AIO callback variant (`null-aio`).
- **Core state/symbols:** `BDRVNullState` (`length`, `latency_ns`, `read_zeroes`), `NullAIOCB`, shared helpers `null_co_common`/`null_aio_common`.
- **Key configuration:** Options `size`, `latency-ns`, `read-zeroes`; strict pseudo-filenames `null-co://` and `null-aio://`.
- **Behavior:** Reads optionally return zeroes; writes/flushes succeed without backing storage; optional artificial latency via coroutine sleep or timer/BH.
- **Integration role:** Provides block callbacks for read/write/flush/getlength/block_status, reopen prepare, filename refresh, and “allocated size = 0”.
- **Testing value:** Useful for isolating block-layer overhead, timing, and I/O path behavior without real media effects.
- **Notable risks:** Easy to misuse in production-like tests because it hides persistence and error realism; `latency-ns` negative rejected.
- **Study notes:** Compare callback style differences between `null-co` and `null-aio`; semantics are intentionally minimal and deterministic.

## FILE: `sources/virtualization-containers/qemu/block/nvme.c`

- **Purpose:** Direct NVMe block driver over VFIO PCI passthrough, bypassing host filesystem protocol layers.
- **Core state/symbols:** `BDRVNVMeState`, `NVMeQueuePair`, `NVMeQueue`, `NVMeRequest`; admin + I/O queues; shared MSI-X notifier; DMA map/unmap tracking.
- **Key configuration:** Runtime options `device` (PCI BDF) and `namespace`; constants for queue sizing and doorbell layout.
- **Initialization flow:** Maps BAR0, resets/enables controller, creates admin queue, identify controller/namespace, configures features/limits, creates I/O queue, wires IRQ/poll handlers.
- **I/O path:** Builds NVMe commands (`READ/WRITE/FLUSH/WRITE_ZEROES/DSM`), maps guest buffers to IOVA PRP lists, submits SQ entries, handles CQ completions/callback wakeups.
- **Integration role:** Implements block read/write/flush/zero/discard/getlength/limits/block-size probe, attach/detach AIO context, buffer registration, and driver-specific stats.
- **Performance/correctness details:** Tracks aligned vs buffered accesses; uses deferred kicks + BH completion handling for re-entrancy safety; enforces page/block alignment and max transfer constraints.
- **Notable risks:** VFIO DMA mapping exhaustion/recovery paths are subtle (`-ENOMEM`/`-ENOSPC` handling); queue/completion synchronization is lock/context sensitive; hardware- and kernel-dependent behavior.
- **Study notes:** Trace request lifecycle across `nvme_get_free_req` → `nvme_cmd_map_qiov` → `nvme_submit_command` → completion callback → `nvme_cmd_unmap_qiov`.

## FILE: `sources/virtualization-containers/qemu/block/parallels-ext.c`

- **Purpose:** Parses Parallels format extension cluster, currently focused on loading persistent dirty bitmap features for Parallels images.
- **Core state/symbols:** Extension/feature structs (`ParallelsFormatExtensionHeader`, `ParallelsFeatureHeader`, `ParallelsDirtyBitmapFeature`), feature magics, loader functions.
- **Data integrity checks:** Verifies extension magic and MD5 checksum, validates feature sizes/flags/alignment, and rejects unknown feature magic.
- **Bitmap loading:** Builds QEMU dirty bitmap from feature metadata + L1 table; supports sparse encoding (`entry==0` empty, `entry==1` all-ones, otherwise cluster payload deserialize).
- **Integration role:** Entry point `parallels_read_format_extension()` reads extension cluster from image file and delegates parse/load into block dirty bitmap infrastructure.
- **Constraints:** Extension support is effectively read-only path (`assert(!(bs->open_flags & BDRV_O_RDWR))`), and loaded bitmaps are marked read-only.
- **Dependencies:** Uses block I/O helpers, dirty bitmap serialization APIs, UUID parsing, and crypto hash API (`qcrypto_hash_bytes`).
- **Notable risks:** Corrupted extension metadata can cause parse failures; strict validation is good for safety but may reject nonconforming producer variants.
- **Study notes:** Follow parsing order exactly: extension header/checksum → feature loop → dirty bitmap feature decode → bitmap data materialization.

