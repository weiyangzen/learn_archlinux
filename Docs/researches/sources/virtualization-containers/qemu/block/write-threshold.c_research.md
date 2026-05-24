# Research: sources/virtualization-containers/qemu/block/write-threshold.c

Source group: `group-036085-7b1c9acd7356`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/block/vvfat.c`

**Purpose**
- Implements QEMU `vvfat` block format/protocol (`fat:`) that presents a host directory as a virtual FAT filesystem image.
- Supports read-only mapping by default, and optional writable mode via a temporary qcow overlay plus commit-back to host files.

**Important symbols / configuration**
- Core state: `BDRVVVFATState` (FAT metadata, directory/mapping arrays, active file/cluster cache, qcow write target, commit queue, migration blocker).
- On-disk packed structs: `bootsector_t`, `mbr_t`, `partition_t`, `direntry_t` model FAT/MBR layout bytes exactly.
- Dynamic storage helper: `array_t` with manual grow/insert/remove utilities used for FAT table, direntries, mappings, commit list.
- Filename handling: `create_long_filename()`, `create_short_filename()`, `fat_chksum()`, `parse_long_name()`, `parse_short_name()`.
- Layout/init path: `init_fat()`, `read_directory()`, `init_directories()`, `init_mbr()`.
- I/O path: `vvfat_co_preadv()`/`vvfat_read()` and `vvfat_co_pwritev()`/`vvfat_write()`.
- Writeback pipeline: `is_consistent()` → `do_commit()` (`handle_renames_and_mkdirs`, `commit_direntries`, `handle_commits`, `handle_deletes`).
- Runtime options: `dir`, `fat-type` (12/16/32), `floppy`, `label`, `rw`; parser supports filename form like `fat:...`.

**Dependencies**
- QEMU block layer and graph locking APIs (`block-io.h`, `block_int.h`, coroutine I/O, child nodes, permissions).
- GLib memory/string/UTF conversion (`g_malloc`, `g_realloc`, `g_utf8_to_utf16`, `g_utf16_to_utf8`).
- Host filesystem syscalls (`opendir/readdir/stat`, `open/read/write/lseek/ftruncate`, `rename/unlink/rmdir/mkdir`).
- Migration blocker API for disabling live migration in rw mode.

**Integration role**
- Registered as `BlockDriver bdrv_vvfat` (`format_name=vvfat`, `protocol_name=fat`).
- Bridges guest FAT sector operations to host directory tree, synthesizing boot sector/FAT/root structures.
- In rw mode, delegates sector writes to qcow child (`write-target`) and periodically commits reconciled changes to host FS.

**Risks / caveats**
- FAT32 path is explicitly warned as untested; multiple comments note FAT32 assumptions are incomplete.
- Consistency logic is complex; many `abort()` paths on unexpected states can terminate process in edge cases.
- Commit model depends on overlay/FAT reconciliation; unusual guest FAT edits may fail commit or trigger expensive copy paths.
- Some behavior is intentionally permissive/non-strict (e.g., read fallback zeros on cluster read errors).
- Migration is blocked when rw is enabled.

**Study notes**
- Best learning order: open/init (`vvfat_open` + `init_directories`) → read path → write path → consistency/commit internals.
- Track two models simultaneously: virtual FAT view (`directory`, `fat`) vs host mappings (`mapping`) and qcow delta.
- Pay attention to mapping index/direntry index adjustment helpers; they maintain internal referential integrity after insert/remove.

---

## `sources/virtualization-containers/qemu/block/win32-aio.c`

**Purpose**
- Windows-specific async raw I/O helper using IOCP for QEMU block requests.

**Important symbols / configuration**
- `QEMUWin32AIOState`: IO completion port handle, event notifier, in-flight count, attached `AioContext`.
- `QEMUWin32AIOCB`: per-request control block (`OVERLAPPED`, request context, buffer mode, read/write, result).
- Submit path: `win32_aio_submit()` sets up buffer/OVERLAPPED and issues `ReadFile`/`WriteFile`.
- Completion path: `win32_aio_completion_cb()` drains IOCP; `win32_aio_process_completion()` handles status, short-read zero-fill, bounce-buffer copyback, callback dispatch in correct AioContext.
- Context wiring: `win32_aio_attach_aio_context()` / `win32_aio_detach_aio_context()`.
- Lifecycle: `win32_aio_init()`, `win32_aio_attach()`, `win32_aio_cleanup()`.

**Dependencies**
- Windows APIs: `CreateIoCompletionPort`, `GetQueuedCompletionStatus`, `ReadFile`, `WriteFile`, `OVERLAPPED`.
- QEMU async infra: `BlockAIOCB`, `AioContext`, event notifier, bottom halves, iovec helpers, aligned allocation.

**Integration role**
- Provides backend async execution primitive for Windows raw/block drivers (`block/raw-aio.h` integration).
- Ensures completions are delivered to the request’s original `AioContext` even if processed elsewhere.

**Risks / caveats**
- `win32_aio_submit()` returns `NULL` on immediate setup/submit failure (caller must handle).
- Short writes are treated as error; short reads are padded with zeros.
- Correct notifier/context attach-detach ordering is required; cleanup asserts detached context.

**Study notes**
- Focus on context handoff (`req_ctx` vs `aio_ctx`) and why completion may be rescheduled via BH.
- Understand linear vs non-linear iov behavior (bounce buffer allocation/copy).

---

## `sources/virtualization-containers/qemu/block/write-threshold.c`

**Purpose**
- Implements per-node write-threshold notification: emit one QMP event when writes cross configured byte offset.

**Important symbols / configuration**
- Accessors: `bdrv_write_threshold_get()` / `bdrv_write_threshold_set()` use `bs->write_threshold_offset`.
- QMP command: `qmp_block_set_write_threshold(node_name, threshold_bytes)`.
- Check hook: `bdrv_write_threshold_check_write(bs, offset, bytes)` computes `end`, compares to threshold, emits `BLOCK_WRITE_THRESHOLD`, then auto-disables threshold (`set 0`).

**Dependencies**
- QEMU block core state (`BlockDriverState`).
- QAPI command/event interfaces (`qapi-commands-block-core.h`, `qapi-events-block-core.h`).

**Integration role**
- Lightweight policy hook called by write paths in block layer to notify management tooling once threshold is exceeded.

**Risks / caveats**
- Potential integer overflow risk in `end = offset + bytes` if invalid large signed inputs propagate (depends on caller guarantees).
- One-shot behavior (auto-disable) is intentional; operators must re-arm threshold after event.

**Study notes**
- This file is intentionally minimal; main behavior is event emission + flood prevention via auto-disable.

