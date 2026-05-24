# Research: sources/virtualization-containers/qemu/block/progress_meter.c

Source group: `group-036079-17cff816fda1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/block/parallels.c`
- **Purpose:** Full Parallels image format driver: probe/open/create/read/write/discard/check/repair/close, plus runtime preallocation policy.
- **Important symbols/config:**
  - Format constants: `HEADER_MAGIC`, `HEADER_MAGIC2`, `HEADER_VERSION`, `HEADER_INUSE_MAGIC`.
  - Runtime opts: `prealloc-size` (default `128M`), `prealloc-mode` (`falloc`/`truncate`).
  - Core mapping helpers: `bat2sect()`, `seek_to_sector()`, `block_status()`, `allocate_clusters()`.
  - Integrity paths: `parallels_co_check()` with sub-checks for `data_off`, out-of-image BAT entries, leaks, duplicates.
- **Dependencies:** QEMU block core APIs (`bdrv_*`), coroutine locking (`CoMutex`), bitmap helpers, QAPI create-option visitors, migration blocker APIs.
- **Integration role:** Registers `bdrv_parallels`; participates in generic block graph with backing files, block status reporting, create/open lifecycle, and repair via `bdrv_check`.
- **Risks/edge cases:**
  - Header/BAT corruption recovery is best-effort; duplicate-cluster repair rewrites data and can fail mid-path.
  - `discard/zero` only supported in constrained cases; with backing file, discard is rejected to avoid stale-data exposure.
  - Preallocation mode can downgrade from truncate to fallocate at runtime (`-ENOTSUP`).
  - Live migration is explicitly blocked.
- **Study notes:** Focus on lock boundaries around BAT/allocator state, `used_bmap` consistency, and how repair steps mutate on-disk metadata incrementally.

### FILE: `sources/virtualization-containers/qemu/block/parallels.h`
- **Purpose:** Shared Parallels format definitions and in-memory state.
- **Important symbols/config:**
  - `ParallelsHeader` layout (packed, little-endian).
  - Defaults/geometry constants: `DEFAULT_CLUSTER_SIZE`, `HEADS_NUMBER`, `SEC_IN_CYL`.
  - `ParallelsPreallocMode` and `BDRVParallelsState` (BAT pointers, used bitmap, allocation/end tracking, lock, migration blocker).
  - Declares `parallels_read_format_extension()`.
- **Dependencies:** QEMU coroutine header and block-driver types.
- **Integration role:** Contract between `parallels.c` and extension handling; centralizes state fields used by runtime I/O and consistency checks.
- **Risks/edge cases:** Header is packed raw-disk ABI; field misinterpretation or endianness mistakes would be destructive.
- **Study notes:** Map each `BDRVParallelsState` field to where it is initialized and later consumed in `parallels.c`.

### FILE: `sources/virtualization-containers/qemu/block/preallocate.c`
- **Purpose:** Filter node that preallocates trailing file space on writes past EOF to reduce repeated growth overhead.
- **Important symbols/config:**
  - Options: `prealloc-align` (default `1M`), `prealloc-size` (default `128M`).
  - State tracking trio: `data_end`, `zero_start`, `file_end` with validity tied to exclusive write+resize permissions.
  - Core logic: `handle_write()` preallocation windowing and merge-with-zero optimization.
  - Permission choreography: `preallocate_set_perm()`, `preallocate_child_perm()`, delayed drop via BH.
- **Dependencies:** Block I/O/filter APIs, permission model, reopen hooks, bottom-half scheduling.
- **Integration role:** Interposed filter (`is_filter=true`) forwarding most requests while mutating growth/truncate behavior and permission needs.
- **Risks/edge cases:**
  - State invalidation when permissions change is subtle; correctness depends on strict permission ownership.
  - Failed preallocation may leave cached `file_end` invalid (<0 via error code path).
  - Reopen RO path must drop preallocation early to avoid child RO conflicts.
- **Study notes:** Trace transitions where permissions are gained/lost and confirm invariants (`<0` means unknown).

### FILE: `sources/virtualization-containers/qemu/block/progress_meter.c`
- **Purpose:** Tiny thread-safe progress counter utility.
- **Important symbols/config:** `ProgressMeter` lock-protected operations: init/destroy, snapshot, increment done, set/increase remaining.
- **Dependencies:** QEMU mutex and lock-guard macros.
- **Integration role:** Reusable helper for long-running block workflows needing monotonic progress accounting.
- **Risks/edge cases:** No overflow checks on `uint64_t` counters.
- **Study notes:** Straightforward; useful as reference for minimal lock-guard pattern.

### FILE: `sources/virtualization-containers/qemu/block/qapi-system.c`
- **Purpose:** System-emulator-specific QMP block command handlers (tray/media operations, throttle config, latency histogram config).
- **Important symbols/config:**
  - Device resolution gate: `qmp_get_blk()` enforcing exactly one of `device`/`id`.
  - Tray flow: `do_open_tray()`, `qmp_blockdev_open_tray()`, `qmp_blockdev_close_tray()`.
  - Media replacement path: `qmp_blockdev_change_medium()` orchestrates open/new medium, tray handling, remove+insert.
  - Throttling: `qmp_block_set_io_throttle()` populates `ThrottleConfig`.
  - Histograms: `qmp_block_latency_histogram_set()`.
- **Dependencies:** Block backend/device callbacks, graph lock helpers, QMP/QAPI error propagation, throttle/accounting subsystems.
- **Integration role:** Management-plane bridge from QMP to block backend/device state transitions.
- **Risks/edge cases:**
  - Tray-lock semantics return `-EINPROGRESS`; callers must retry.
  - Tray-less devices rely on special callbacks during remove/insert.
  - Partial failures in change-medium flow require careful ref/unref and rollback behavior.
- **Study notes:** Follow each QMP command’s error policy (which errno classes are intentionally ignored vs propagated).

### FILE: `sources/virtualization-containers/qemu/block/qapi.c`
- **Purpose:** Core block-layer query/reporting and human-readable dump helpers for QMP/HMP.
- **Important symbols/config:**
  - Rich info builders: `bdrv_block_device_info()`, `bdrv_do_query_node_info()`, `bdrv_query_image_info()`, `bdrv_query_block_graph_info()`.
  - Stats collection: `bdrv_query_blk_stats()`, `bdrv_query_bds_stats()`, `qmp_query_blockstats()`.
  - Formatting/dump helpers: `dump_qobject()` stack, `bdrv_node_info_dump()`, snapshot table printer.
- **Dependencies:** QAPI generated types/visitors, block stats/dirty bitmap/throttle subsystems, QObject tree primitives.
- **Integration role:** Canonical introspection layer powering `query-block`, `query-blockstats`, and image/node dumps.
- **Risks/edge cases:**
  - Recursion over backing/children can be heavy; correctness depends on graph assumptions.
  - Some errors are treated as recoverable (`ENOMEDIUM`, `ENOTSUP` for snapshots).
  - Formatting path relies on QObject type coverage; unknown types abort.
- **Study notes:** Distinguish “block backend view” vs “node graph view”; implicit filters are skipped in some APIs for UX compatibility.

### FILE: `sources/virtualization-containers/qemu/block/qcow.c`
- **Purpose:** Legacy qcow v1 format driver with cluster mapping, optional compression, and deprecated AES-CBC-style encryption support.
- **Important symbols/config:**
  - On-disk header `QCowHeader`, constants `QCOW_MAGIC`, `QCOW_VERSION`.
  - Mapping/cache core: `get_cluster_offset()` (L1/L2 management and allocation), L2 cache (`L2_CACHE_SIZE`).
  - I/O paths: `qcow_co_preadv()`, `qcow_co_pwritev()`, compressed write/read helpers.
  - Create/open option translation (`qcow_co_create_opts()`), encryption option normalization.
- **Dependencies:** zlib, block crypto APIs, block core I/O/truncate, migration blocker.
- **Integration role:** Registers `bdrv_qcow` format driver for qcow v1 images; interoperates with backing chains and block introspection.
- **Risks/edge cases:**
  - Old encryption method is constrained; system emulators may reject it.
  - Manual cluster/L2 update ordering is sensitive to crash consistency.
  - Compression/decompression failures map to `-EIO`; partial overwrite of compressed clusters triggers read-modify-write.
  - Live migration is blocked.
- **Study notes:** Compare `get_cluster_offset()` behavior for allocate modes `0/1/2`; that function is the control center for most correctness properties.

### FILE: `sources/virtualization-containers/qemu/block/qcow2-bitmap.c`
- **Purpose:** Persistent dirty bitmap metadata/data handling for qcow2 (directory/table parsing, validation, load/store/update/reopen flows).
- **Important symbols/config:**
  - BME constraints: max table/phys sizes, granularity/name limits, reserved flags/masks.
  - Directory/table structs: `Qcow2BitmapDirEntry`, `Qcow2BitmapTable`, `Qcow2Bitmap`.
  - Core flows: `bitmap_list_load()/store()`, `load_bitmap_data()`, `store_bitmap_data()`, `update_ext_header_and_dir*()`.
  - Public operations: load on open, store on close/inactivate, remove persistent bitmap, reopen RO/RW handling, size estimation.
- **Dependencies:** qcow2 metadata allocator/refcount/overlap checks, dirty bitmap serialization APIs, coroutine + block I/O.
- **Integration role:** Extends qcow2 with durable bitmap state and keeps on-disk headers/extensions coherent with in-memory bitmap lifecycle.
- **Risks/edge cases:**
  - Multi-step header+directory updates are crash-sensitive; autoclear flag transitions are carefully staged.
  - IN_USE semantics are critical for consistency and migration/shared-storage cases.
  - Large/low-granularity bitmaps can violate physical/table limits.
  - Failure paths must free newly allocated bitmap clusters to avoid leaks.
- **Study notes:** Track invariants around `BME_FLAG_IN_USE` and `QCOW2_AUTOCLEAR_BITMAPS`; these determine whether on-disk bitmaps are considered valid.

### FILE: `sources/virtualization-containers/qemu/block/qcow2-cache.c`
- **Purpose:** Generic cache for qcow2 metadata tables (not guest data), used by L2 and refcount blocks with LRU replacement and dirty flush ordering.
- **Important symbols/config:**
  - `Qcow2Cache`/`Qcow2CachedTable` structures (`offset`, `ref`, `dirty`, `lru_counter`, dependency links).
  - Entry lifecycle APIs: `qcow2_cache_get*()`, `qcow2_cache_put()`, `qcow2_cache_entry_mark_dirty()`, `qcow2_cache_discard()`.
  - Writeback: `qcow2_cache_entry_flush()`, `qcow2_cache_write()`, `qcow2_cache_flush()`, dependency and `depends_on_flush`.
  - Memory pressure helper: `qcow2_cache_clean_unused()` with Linux `madvise(DONTNEED)`.
- **Dependencies:** qcow2 overlap checks, block I/O flush/pwrite/pread, tracing hooks, host-page alignment helpers.
- **Integration role:** Shared infra underpinning qcow2 metadata mutation performance and correctness ordering.
- **Risks/edge cases:**
  - Correctness depends on refcounts and `put()` discipline; leaked refs prevent eviction.
  - Wrong dependency handling can violate metadata ordering durability.
  - Offset alignment checks treat bad metadata as corruption (`-EIO` path).
- **Study notes:** Understand replacement policy (`(offset/table_size*4)%size` probe + min LRU unreferenced victim) and why dirty entry flush includes overlap checks.

