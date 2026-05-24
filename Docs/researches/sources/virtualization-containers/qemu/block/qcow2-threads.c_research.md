# Research: sources/virtualization-containers/qemu/block/qcow2-threads.c

Source group: `group-036081-8118d7cd1469`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/block/qcow2-threads.c`

**Purpose**
- Implements qcow2 offloaded data transforms in coroutine-safe form: compression/decompression (zlib, optional zstd) and sector-aligned encryption/decryption.
- Limits concurrent worker-thread usage per image via `s->nb_threads` and `QCOW2_MAX_THREADS`.

**Important symbols / configuration**
- `qcow2_co_process()`: central coroutine wrapper around `thread_pool_submit_co()`, with queue-based backpressure (`s->thread_task_queue`).
- Compression dispatch:
  - `qcow2_co_compress()`, `qcow2_co_decompress()`
  - Algorithm backends: `qcow2_zlib_*`, `qcow2_zstd_*` (guarded by `#ifdef CONFIG_ZSTD`)
  - `s->compression_type` selects backend (`QCOW2_COMPRESSION_TYPE_*`).
- Crypto dispatch:
  - `qcow2_co_encrypt()`, `qcow2_co_decrypt()` via `qcow2_co_encdec()`
  - Uses `qcrypto_block_encrypt/decrypt`, enforces sector alignment, chooses IV offset source with `s->crypt_physical_offset`.

**Dependencies**
- QEMU coroutine/locking/threadpool primitives (`qemu_co_mutex_*`, `qemu_co_queue_*`, `thread_pool_submit_co`).
- Compression libs: zlib always, zstd optionally.
- QEMU crypto block layer (`QCryptoBlock`, `qcrypto_block_get_sector_size`).

**Integration role**
- Called by qcow2 read/write paths for compressed clusters and encrypted data paths; isolates CPU-heavy transforms from I/O coroutine hot path while preserving per-BDS concurrency limits.

**Risks / edge cases**
- zstd compression path assumes single `ZSTD_compressStream2(..., ZSTD_e_end)` completion; non-zero return treated as failure/ENOMEM.
- Decompression loops rely on progress checks to avoid infinite loops; malformed streams map to `-EIO`.
- Error normalization is intentionally coarse (`-ENOMEM` vs `-EIO`), which can hide root-cause granularity.

**Study notes**
- Read this with `qcow2_co_preadv_compressed()` / `qcow2_co_pwritev_compressed_task()` and encrypted pread/pwrite callers in `qcow2.c`.
- Concurrency control is local to a qcow2 image state (`BDRVQcow2State`), not global thread-pool capacity control.

---

## `sources/virtualization-containers/qemu/block/qcow2.c`

**Purpose**
- Main qcow2 block driver implementation: probe/open/close, header/extensions parsing and rewrite, metadata/refcount/snapshot/bitmap lifecycle, read-write I/O mapping, create/resize/amend/upgrade/downgrade flows.

**Important symbols / configuration**
- Driver entrypoint: `BlockDriver bdrv_qcow2` (registers all callbacks).
- Open/validation path:
  - `qcow2_open()` -> `qcow2_do_open()`
  - Parses `QCowHeader`, validates tables via `qcow2_validate_table()`, initializes refcounts/caches/options/extensions/crypto/data-file.
- Header extension handling:
  - `qcow2_read_extensions()` parses known extension magics and preserves unknown ones.
  - `qcow2_update_header()` rewrites fixed+variable header parts (backing/data-file/crypto/features/bitmaps/unknown ext/end marker).
- Runtime options and reopen:
  - `qcow2_runtime_opts`, `mutable_opts`
  - `qcow2_update_options_prepare/commit/abort()` manage caches, overlap checks, discard behavior, lazy refcounts, crypto runtime opts, cache-clean timer.
- I/O core:
  - Read/write chunking with `qcow2_get_host_offset()` / `qcow2_alloc_host_offset()`
  - Async splitting via `AioTaskPool` (`qcow2_add_task`, `qcow2_co_preadv_part`, `qcow2_co_pwritev_part`)
  - Special paths for encrypted and compressed clusters.
- Image state bits:
  - Dirty/corrupt management via `qcow2_mark_dirty/clean/corrupt/consistent`.
  - Automatic repair on open if dirty and writable (`qcow2_co_check_locked`).
- Create/amend/compat:
  - `qcow2_co_create[_opts]`, `qcow2_amend_options`, `qcow2_co_amend`
  - Version transitions: `qcow2_upgrade()` / `qcow2_downgrade()`.

**Dependencies**
- QEMU block graph/core (`bdrv_*`, child permissions, reopen flow, block status/copy-range/trim APIs).
- qcow2 internal modules via `qcow2.h` (refcount, cache, snapshots, bitmaps, cluster alloc).
- QAPI/QDict/QemuOpts for option translation and validation.
- Crypto integration (`qcrypto_block_*`) and optional external data-file semantics.

**Integration role**
- This is the qcow2 format layer between generic block APIs and protocol/backing/data children.
- Coordinates metadata consistency, on-disk format constraints, and feature negotiation while serving coroutine I/O callbacks.

**Risks / edge cases**
- Heavy lock choreography (`s->lock`) plus graph lock transitions; mistakes can deadlock or race.
- Header rewrite is constrained to first cluster; extension growth can fail with `-ENOSPC`.
- Many feature interactions are compatibility-sensitive (version, compression-type bit, lazy refcounts, data-file/raw, snapshots, bitmaps, encryption type).
- Failure paths in open/create/resize/amend are complex; partial state rollback correctness is critical.
- Compressed/encrypted paths add additional limits (alignment, chunk sizing, unsupported operations like compressed copy-range).

**Study notes**
- Good reading order: `bdrv_qcow2` callback table -> `qcow2_do_open()` -> `qcow2_co_preadv_part`/`qcow2_co_pwritev_part` -> `qcow2_update_header()` -> `qcow2_co_create()`/`qcow2_amend_options()`.
- Track invariants tied to `s->incompatible_features`, `s->autoclear_features`, and `has_data_file()/data_file_is_raw()`.
- Pay special attention to “open with `BDRV_O_NO_IO`”, migration/invalidation bitmap logic, and downgrade guards for incompatible on-disk states.

