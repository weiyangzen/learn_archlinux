# Research: sources/virtualization-containers/qemu/block/filter-compress.c

Source group: `group-036076-042d88285a91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/block/file-posix.c`

- **Purpose:** POSIX-side raw file protocol driver plus host block-device/CD-ROM protocol drivers; implements open/reopen, permissions/locking, sync and async I/O paths, discard/zero/truncate/copy-range, block status, zoned-device ops, and platform-specific size/ioctl handling.
- **Important symbols/config:** `BDRVRawState`, `RawPosixAIOData`, `raw_open_common()`, `raw_co_prw()`, `raw_refresh_limits()`, `raw_handle_perm_lock()`, `raw_check_perm()/raw_set_perm()`, `raw_co_create()`, `raw_co_block_status()`. Runtime opts include `filename`, `aio` (`threads/native/io_uring`), `aio-max-batch`, `locking`, `pr-manager`, `drop-cache`, `x-check-cache-dropped`.
- **Dependencies:** QEMU block core (`block_int.h`, `block-io.h`), thread pool, Linux AIO/io_uring backends, many OS ioctls/sysfs interfaces, SCSI PR manager, tracing, permission-byte file locking helpers.
- **Integration role:** Registers `bdrv_file`, `bdrv_host_device`, and platform `bdrv_host_cdrom`; serves as the default raw protocol backend on Unix-like hosts and bridges host capabilities into block-layer feature flags/limits.
- **Risks:** Heavy `#ifdef` matrix can diverge behavior across OSes; lock fallback (OFD→POSIX) can lose guarantees; alignment probing is heuristic and failure-prone on odd filesystems; flush failure sets persistent `page_cache_inconsistent`; zoned WP tracking recovery paths are subtle; many ioctl fallback chains can hide capability mismatches.
- **Study notes:** Trace call paths for `raw_co_prw` (io_uring/libaio/threadpool fallback), permission transitions during reopen, and zoned flows (`BLKREPORTZONE`/`BLKRESETZONE`). Review live-migration cache-drop logic and SG_IO multipath retry behavior for correctness under transient errors.

## FILE: `sources/virtualization-containers/qemu/block/file-win32.c`

- **Purpose:** Windows raw file + host device protocol implementation with Win32 handle-based I/O, optional native overlapped AIO for regular files, reopen support, and basic create/truncate/length operations.
- **Important symbols/config:** `BDRVRawState`, `RawWin32AIOData`, `raw_open()`, `raw_aio_preadv/pwritev/flush`, `raw_co_truncate()`, `raw_reopen_prepare/commit/abort()`, `hdev_open()`. Runtime opts: `filename`, `aio` (`threads/native`), `locking` (`on` rejected).
- **Dependencies:** Win32 APIs (`CreateFile`, `ReadFile/WriteFile`, `DeviceIoControl`, `FlushFileBuffers`, geometry ioctls), QEMU thread pool and `win32_aio` layer.
- **Integration role:** Registers Windows `bdrv_file` and `bdrv_host_device`; provides host-specific protocol backend where POSIX features are unavailable.
- **Risks:** No Windows lock-mode parity (`locking=on` unsupported); host-device AIO explicitly unsupported; short I/O handling maps to `-EINVAL` broadly; capability surface is narrower (no posix prealloc/nocow/discard stack); share-mode choices may affect concurrent access behavior.
- **Study notes:** Compare semantics vs `file-posix.c` for feature gaps (permissions, discard/zeroes, cache invalidation). Audit reopen + AIO attach/detach ordering and error translation (`GetLastError` → errno-like returns).

## FILE: `sources/virtualization-containers/qemu/block/filter-compress.c`

- **Purpose:** Thin filter driver that forwards I/O to a child while forcing compressed-write semantics.
- **Important symbols/config:** `compress_open()` checks `block_driver_can_compress()`, `compress_co_pwritev_part()` adds `BDRV_REQ_WRITE_COMPRESSED`, `compress_refresh_limits()` aligns requests to child cluster size when available.
- **Dependencies:** QEMU block filter framework (`bdrv_open_file_child`, child perms, coroutine I/O forwarders).
- **Integration role:** Registered as format `"compress"` with `is_filter=true`; used to layer compression behavior over another block node without implementing storage itself.
- **Risks:** Strictly depends on child driver compression support; limited logic means failures propagate directly; alignment tuning is best-effort (only when `bdrv_get_info()` exposes `cluster_size`).
- **Study notes:** Useful as a reference “minimal filter” pattern: open child, validate capability, adjust supported flags, forward all operations with one semantic tweak.

## FILE: `sources/virtualization-containers/qemu/block/graph-lock.c`

- **Purpose:** Global graph RW-lock implementation protecting block graph topology changes across main loop and coroutine contexts.
- **Important symbols/config:** `has_writer` atomic flag, per-`AioContext` `BdrvGraphRWlock.reader_count`, `orphaned_reader_count`, `reader_queue`, `wrlock_quiesced_counter`; APIs `bdrv_graph_wrlock[_drained]`, `bdrv_graph_wrunlock`, `bdrv_graph_co_rdlock/rdunlock`, `register_aiocontext()/unregister_aiocontext()`.
- **Dependencies:** QEMU main loop, coroutine queueing, atomics/memory barriers, drain API (`bdrv_drain_all_*`), AIO wakeups (`aio_wait_kick`).
- **Integration role:** Concurrency primitive underlying `GRAPH_RDLOCK`/write-side graph mutations in block layer internals.
- **Risks:** Correctness depends on delicate memory-ordering and lock/queue choreography; re-entrancy during poll/BH paths is explicitly handled but complex; counter/accounting bugs could deadlock or starve writers/readers.
- **Study notes:** Read comments around fast/slow reader paths and `wrlock_quiesced_counter` carefully; this file is effectively the contract for safe graph mutations and should be reviewed together with callers that assume drained+write-lock behavior.

