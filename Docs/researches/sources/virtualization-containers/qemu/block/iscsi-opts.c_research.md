# Research: sources/virtualization-containers/qemu/block/iscsi-opts.c

Source group: `group-036077-974ae751dee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/block/io.c`
- **Purpose:** Core block-layer I/O orchestration for QEMU. It implements generic read/write/zero/discard/flush/block-status/truncate/copy-range behavior, request tracking, alignment handling, and coroutine-safe drain/quiesce flows.
- **Important symbols/config:**
  - Drain/quiesce: `bdrv_drained_begin/end`, `bdrv_drain_all_begin/end`, `bdrv_parent_drained_*`, `quiesce_counter`.
  - Limits/alignment: `bdrv_refresh_limits`, `bdrv_merge_limits`, `BlockLimits`, `request_alignment`, `max_transfer`, `max_pwrite_zeroes`, `max_pdiscard`.
  - Request tracking/serialization: `BdrvTrackedRequest`, `tracked_request_begin/end`, `bdrv_make_request_serialising`, conflict detection via overlap windows.
  - I/O paths: `bdrv_co_preadv_part`, `bdrv_co_pwritev_part`, `bdrv_aligned_preadv/pwritev`, padding+RMW via `BdrvRequestPadding`.
  - Zero/discard/status: `bdrv_co_do_pwrite_zeroes`, `bdrv_co_pdiscard`, `bdrv_co_do_block_status`, `bdrv_co_common_block_status_above`.
  - Completion/accounting: `in_flight`, `write_gen`, dirty bitmap/threshold updates.
- **Dependencies:** Block graph and child/parent APIs, coroutine scheduler, AIO wait/poll, dirty bitmap, replay subsystem, driver callback table (`BlockDriver` ops), atomics/mutexes.
- **Integration role:** This is the protocol/format-driver-agnostic “policy and safety” layer between callers (block backend/jobs/migration paths) and concrete driver callbacks (`bdrv_co_*`, `bdrv_aio_*`).
- **Risks:**
  - Concurrency/deadlock risk around serializing overlaps and recursive requests (asserts guard some reentrancy cases).
  - Semantic drift risk in fallback paths (FUA emulation, zero-write fallback, EOF zero-fill behavior).
  - High complexity in padding/RMW and status recursion logic makes regressions likely if touched without broad tests.
- **Study notes:** Read in slices: (1) drain lifecycle, (2) tracked request locking model, (3) aligned read/write + padding, (4) block-status recursion/caching rules, (5) write-finish side effects (`total_sectors`, dirty bitmaps, resize callbacks).

## `sources/virtualization-containers/qemu/block/io_uring.c`
- **Purpose:** io_uring-backed async submit/completion path for raw block I/O in coroutine style.
- **Important symbols/config:**
  - Request state: `LuringRequest` (tracks coroutine, iov, offset, partial-progress state).
  - Submit builder: `luring_prep_sqe()` maps QEMU op types (`READ/WRITE/FLUSH/ZONE_APPEND`) to io_uring SQEs.
  - Completion: `luring_cqe_handler()` handles retries (`-EINTR`, `-EAGAIN`), short I/O resubmission, EOF-zero fill for reads, ENOSPC mapping for short/zero writes.
  - Entry point: `luring_co_submit()`.
  - Feature probe: `luring_has_fua()` gated by `HAVE_IO_URING_PREP_WRITEV2`.
- **Dependencies:** `liburing`, QEMU AIO SQE/CQE plumbing, coroutine wake/yield, block request flags (`BDRV_REQ_FUA`).
- **Integration role:** Fast Linux backend used by raw/file paths when io_uring is enabled in build/runtime plumbing.
- **Risks:**
  - Subtle short-I/O logic correctness (tail resubmission and total_done accounting).
  - Assumptions about safe immediate resubmit for `-EAGAIN` may not hold for future op types.
- **Study notes:** Compare behavior with `linux-aio.c`; semantics are intentionally aligned (short I/O handling, EOF/ENOSPC mapping, coroutine wake discipline).

## `sources/virtualization-containers/qemu/block/iscsi-opts.c`
- **Purpose:** Registers static `-iscsi` option schema.
- **Important symbols/config:** `qemu_iscsi_opts` with `user`, `password`, `password-secret`, `header-digest`, `initiator-name`, `timeout`; init via `block_init(iscsi_block_opts_init)` and `module_opts("iscsi")`.
- **Dependencies:** QEMU opts/config module infrastructure.
- **Integration role:** Feeds defaults/legacy CLI config consumed later by runtime iSCSI open logic.
- **Risks:** Password option is still present (deprecated in main driver); potential insecure usage if users don’t migrate to secret-based auth.
- **Study notes:** Tiny but important bridge between legacy config and QAPI/runtime option dict handling in `iscsi.c`.

## `sources/virtualization-containers/qemu/block/iscsi.c`
- **Purpose:** Full iSCSI/iser block driver using libiscsi, including connect/auth/discovery, read/write/flush/discard/zero, block-status, SG ioctl passthrough, and XCOPY offload.
- **Important symbols/config:**
  - Core state: `IscsiLun`, `IscsiTask`, `IscsiAIOCB`.
  - Option path: URL parsing (`iscsi_parse_filename`), `-iscsi` merge (`iscsi_parse_iscsi_option`), CHAP/header-digest/initiator/timeout application.
  - Event loop integration: FD handlers + periodic timers (`event_timer`, `nop_timer`) + reconnect trigger on timeouts.
  - Retry model: exponential randomized retry (`iscsi_retry_times`, `exp_random`), sense translation.
  - Data path: `iscsi_co_readv`, `iscsi_co_writev`, `iscsi_co_flush`, `iscsi_co_pdiscard`, `iscsi_co_pwrite_zeroes`.
  - Allocation optimization: `allocmap`/`allocmap_valid` cache with LBA-status probing and zero-read short-circuit.
  - Limits and capabilities: `iscsi_refresh_limits` maps INQUIRY/READ CAPACITY/Block Limits to `bs->bl`.
  - Offload: `iscsi_co_copy_range_to/from` via SCSI `EXTENDED COPY` if designators exist.
  - Driver registration: `bdrv_iscsi` (+ `bdrv_iser` when supported).
- **Dependencies:** libiscsi + SCSI low-level structs/APIs, QEMU block core, timers/AIO context, QAPI UUID/secret, bitmap utilities.
- **Integration role:** Protocol driver plugged into block layer callbacks; cooperates with `io.c` generic logic for alignment, request splitting, flags, and flush semantics.
- **Risks:**
  - Locking/timer/reconnect interactions are intricate; mis-ordering can stall or livelock.
  - Fallback behavior for unsupported SCSI features (WRITE SAME/UNMAP/LBA STATUS) can silently reduce guarantees/perf.
  - Version-compat blocks for older libiscsi increase conditional-path complexity.
- **Study notes:** Trace open sequence first (`iscsi_open`), then request coroutine pattern (`*_co_*` + `iscsi_co_generic_cb`), then allocmap policy, then XCOPY path.

## `sources/virtualization-containers/qemu/block/linux-aio.c`
- **Purpose:** Linux native AIO (libaio) backend for coroutine-based raw I/O submission/completion.
- **Important symbols/config:**
  - Queue model: `LinuxAioState`, `LaioQueue`, `MAX_EVENTS`, batching (`DEFAULT_MAX_BATCH`, `laio_max_batch`).
  - Submit path: `laio_do_submit`, deferred submit when under batch threshold.
  - Completion path: ring peek/commit helpers (`io_getevents_*`), `qemu_laio_process_completions` with nested-loop safety.
  - Short I/O handling: `laio_resubmit_short_io`, EOF zero-fill for reads, ENOSPC mapping for writes/zone-append.
  - Entry point: `laio_co_submit`.
  - Context lifecycle: `laio_init/cleanup`, attach/detach AioContext.
  - Feature probes: `laio_has_fdsync`, `laio_has_fua`.
- **Dependencies:** `libaio`, event notifier, QEMU coroutine + AioContext, raw-aio abstraction.
- **Integration role:** Alternative Linux async backend parallel to io_uring, selected by build/runtime capabilities.
- **Risks:**
  - Batching/blocked-queue logic can impact latency fairness under mixed workloads.
  - Kernel AIO edge cases (`io_submit` errors/EAGAIN) require careful retry/failure mapping.
- **Study notes:** Compare completion semantics with io_uring backend to verify equivalent guest-visible behavior.

## `sources/virtualization-containers/qemu/block/meson.build`
- **Purpose:** Build graph for block subsystem sources, optional formats/protocols, and generated sources.
- **Important symbols/config:**
  - Base block sources include `io.c`; Linux extras gate `linux-aio.c` (`libaio`) and `io_uring.c` (`linux_io_uring`).
  - iSCSI split: `iscsi-opts.c` in base when `libiscsi`; `iscsi.c` as loadable block module in `block_modules`.
  - Module map includes protocol drivers (`iscsi`, `nfs`, `rbd`, etc.) depending on found libs.
  - Generated files: `module_block.h` from `module_block.py`, `block-gen.c` from coroutine wrapper script.
- **Dependencies:** Meson options (`get_option(...)`, `found()`), external libs (`libiscsi`, `libaio`, etc.), generation scripts.
- **Integration role:** Determines which backends/features are compiled and whether they are built-in vs module-based.
- **Risks:** Feature-gated combinations can hide codepaths in CI if matrix coverage is sparse (notably libiscsi/libaio/io_uring permutations).
- **Study notes:** For runtime behavior questions, always confirm whether relevant option/library was enabled in this build.

