# Research: sources/virtualization-containers/qemu/block/block-ram-registrar.c

Source group: `group-036074-f6b45e1cd511`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/block/accounting.c`
- **Purpose:** Implements block I/O accounting primitives (ops/bytes/failures/invalids, latency totals, interval averages, histograms) used by higher block-layer components.
- **Important symbols/config:** `BlockAcctStats`, `BlockAcctCookie`, `BlockAcctTimedStats`; `block_acct_*` lifecycle/API; `clock_type` switches to `QEMU_CLOCK_VIRTUAL` under `qtest`; `account_invalid`/`account_failed` toggles via `OnOffAuto`.
- **Dependencies:** QEMU clocks/timers, qtest mode, `timed_average_*`, QSLIST containers, QAPI `uint64List`, error reporting.
- **Integration role:** Called by block backend/job paths to mark start/end/failure/invalid events and expose queue depth and histogram behavior to management/stat reporting.
- **Risks:** Global `clock_type` is process-wide mutable state; histogram boundary assumptions rely on strictly increasing input; `block_acct_idle_time_ns()` reads `last_access_time_ns` unlocked.
- **Study notes:** Distinguish semantics: failed ops increment failure counters and may still affect total latency depending on `account_failed`; invalid ops do not update `total_time_ns`.

## `sources/virtualization-containers/qemu/block/aio_task.c`
- **Purpose:** Small coroutine task-pool utility with bounded parallelism and first-error status capture.
- **Important symbols/config:** `AioTaskPool` (`max_busy_tasks`, `busy_tasks`, `status`, `waiting`); APIs `aio_task_pool_new/start_task/wait_slot/wait_all/status`.
- **Dependencies:** QEMU coroutines (`qemu_coroutine_create/enter/yield`), `aio_co_wake`, GLib allocation.
- **Integration role:** Used by subsystems (notably block-copy) to run multiple independent coroutine tasks concurrently without unbounded worker creation.
- **Risks:** Single waiter model (`waiting` bool) assumes only main coroutine waits; misuse from non-owner coroutine is guarded by asserts.
- **Study notes:** `aio_task_pool_status(NULL)==0` is intentional “lazy allocation sugar”.

## `sources/virtualization-containers/qemu/block/amend.c`
- **Purpose:** Implements QMP `x-blockdev-amend` job flow for online amendment of image options via driver-provided amend hooks.
- **Important symbols/config:** `BlockdevAmendJob`; `blockdev_amend_run/pre_run/free`; `JOB_TYPE_AMEND`; `JOB_MANUAL_DISMISS`; optional `force`.
- **Dependencies:** Job framework, graph read locks, QAPI clone/free of `BlockdevAmendOptions`, block driver ops (`bdrv_co_amend`, `bdrv_amend_pre_run`, `bdrv_amend_clean`).
- **Integration role:** Validates node/driver compatibility and whitelist, then schedules amend as a managed job in node’s AioContext.
- **Risks:** Driver hook correctness is critical; pre-run failure triggers `job_early_fail`; explicit refusal to change format driver avoids unsafe cross-driver mutation.
- **Study notes:** Options are cloned into job state and freed in `run`, not in QMP entrypoint.

## `sources/virtualization-containers/qemu/block/backup.c`
- **Purpose:** Backup block job implementation coordinating bitmap sync semantics, copy-before-write filter, and async block-copy execution.
- **Important symbols/config:** `BackupBlockJob`; modes `MirrorSyncMode` + `BitmapSyncMode`; `backup_loop`; callbacks for block-copy completion/error handling; `backup_job_driver`.
- **Dependencies:** `block-copy` API, dirty bitmap APIs, block-job framework, CBW filter (`bdrv_cbw_*`), graph locks, on-error policy mapping.
- **Integration role:** Entrypoint `backup_job_create()` validates source/target/perf/options, constructs copy pipeline, runs full/top/bitmap/none backup behavior with pause/cancel/speed controls.
- **Risks:** Complex cancellation/pause interleaving (`bg_bcs_call`, `wait`) can be fragile; bitmap successor/merge logic must preserve correctness on failure paths.
- **Study notes:** `sync=none` does not actively copy everything; it keeps CoW servicing until cancellation/checkpoint semantics drive copied regions.

## `sources/virtualization-containers/qemu/block/blkdebug.c`
- **Purpose:** Error-injection/debug filter driver for deterministic fault/state/suspend behavior in block I/O tests.
- **Important symbols/config:** `BDRVBlkdebugState`; rule model (`ACTION_INJECT_ERROR`, `ACTION_SET_STATE`, `ACTION_SUSPEND`); config groups `inject-error` and `set-state`; runtime overrides for align/max-transfer/zero/discard limits.
- **Dependencies:** QEMU config parser/opts/QDict/QAPI visitors, coroutine scheduling, qtest hooks, block debug-event callbacks.
- **Integration role:** Wraps child image I/O and intercepts operations/events to inject failures, delay/yield behavior, suspend/resume tagged requests, and state-machine transitions.
- **Risks:** Rule interaction complexity (stateful/event-driven, once/removal) can hide test bugs; suspend/resume paths temporarily unlock/relock mutex and re-enter coroutines.
- **Study notes:** `blkdebug:` filename parsing supports `config:image`; permission tuning via `take-child-perms.*` and `unshare-child-perms.*` affects sharing behavior under tests.

## `sources/virtualization-containers/qemu/block/blkio.c`
- **Purpose:** Block protocol drivers backed by `libblkio` (`io_uring`, NVMe io_uring, virtio-blk variants) with coroutine-based async completion.
- **Important symbols/config:** `BDRVBlkioState`; two-lock model (`blkio_lock`, `bounce_lock`); bounce-pool allocator; mem-region registration policy (`needs_mem_regions`, `needs_mem_region_fd`, `may_pin_mem_regions`).
- **Dependencies:** `libblkio` APIs (`blkio_*`, `blkioq_*`), QEMU Aio fd handlers, deferred submission, RAMBlock registration APIs.
- **Integration role:** Exposes QEMU block driver methods (pread/pwrite/flush/discard/zeroes/limits/register_buf) over libblkio queue/completion-fd mechanism.
- **Risks:** libblkio non-thread-safe requirement enforces strict locking; bounce allocator is linear-gap search (potential scalability concern); memory pinning may disable RAM discard features.
- **Study notes:** Driver-specific connect logic handles property differences and fd-passing fallback behavior for virtio-blk backends.

## `sources/virtualization-containers/qemu/block/blklogwrites.c`
- **Purpose:** Filter driver that logs write/flush/discard operations into a side log image (dm-log-writes-compatible layout).
- **Important symbols/config:** On-disk structs `log_write_super`, `log_write_entry`; options `log-append`, `log-sector-size`, `log-super-update-interval`; mutable state guarded by mutex (`cur_log_sector`, `nr_entries`, `super_update_seq`).
- **Dependencies:** Child nodes (`file`, `log`), coroutine queue for serialized superblock updates, block I/O vector utilities, endian helpers.
- **Integration role:** For each mutating request: execute target-file op, append log entry/data to log file, periodically or on flush update/flush superblock.
- **Risks:** Ordering is “file op then log op”; failures after file write but before log write can produce incomplete audit trail; append-mode recovery relies on scanning entries and flag validation.
- **Study notes:** Superblock update queue uses fairness (`CO_QUEUE_WAIT_FRONT`) and sequence checks to avoid stale updaters overwriting newer entry counts.

## `sources/virtualization-containers/qemu/block/blkreplay.c`
- **Purpose:** Record/replay filter ensuring deterministic completion timing for block operations.
- **Important symbols/config:** `Request {co,bh}`; per-op wrappers (`co_preadv/pwritev/pwrite_zeroes/pdiscard/flush`) create replay event and yield until BH resumes coroutine.
- **Dependencies:** Replay subsystem (`blkreplay_next_id`, `replay_block_event`), BH APIs, standard child passthrough I/O.
- **Integration role:** Sits above real image and injects replay checkpoints around operation completion return path.
- **Risks:** Determinism depends on correct replay event sequencing; minimal error handling in BH path by design.
- **Study notes:** Snapshot-goto is delegated to underlying child BDS outside coroutine wrappers.

## `sources/virtualization-containers/qemu/block/blkverify.c`
- **Purpose:** Correctness-testing filter that mirrors I/O to a raw reference and a test image, then hard-fails on divergence.
- **Important symbols/config:** `BDRVBlkverifyState` with `test_file`; `BlkverifyRequest`; filename syntax `blkverify:raw:test`; fatal `blkverify_err()` calls `exit(1)`.
- **Dependencies:** Parallel coroutine execution for raw+test requests, iovec clone/compare helpers, child block I/O.
- **Integration role:** Reads/writes are issued to both backends and compared for return code/content; flush targets only test file.
- **Risks:** Any mismatch terminates QEMU process (intentional for test harness, unsafe for production use); comparison path allocates buffers per read.
- **Study notes:** Registered-buffer flag is masked for read comparison on raw path to avoid capability mismatch noise.

## `sources/virtualization-containers/qemu/block/block-backend.c`
- **Purpose:** Core BlockBackend management layer: lifecycle, attachment, permissions, I/O entrypoints, draining/quiesce, AIO emulation, throttling, media/error integration.
- **Important symbols/config:** `BlockBackend` struct; global backend lists; `child_root` class hooks; permission APIs (`blk_set_perm`, `blk_insert_bs/remove_bs`); hot-path I/O (`blk_co_preadv/pwritev/...`); in-flight accounting and queued request handling during drain.
- **Dependencies:** Block graph/child APIs, coroutine and AioContext APIs, throttle groups, runstate/migration/replay/QMP events, block accounting module.
- **Integration role:** Acts as the canonical bridge between device models/monitor and BDS graph, enforcing permissions, synchronization, and user-visible semantics.
- **Risks:** High concurrency complexity (in-flight counters, atomic flags, queues, context migration); drain semantics correctness is critical to avoid deadlocks/use-after-detach.
- **Study notes:** `blk_wait_while_drained()` plus queued coroutine wakeup in `blk_root_drained_end()` is central to safe request quiescing.

## `sources/virtualization-containers/qemu/block/block-copy.c`
- **Purpose:** Generic dirty-bitmap-driven copy engine used by backup/mirror-like jobs, with parallel task execution, rate limiting, and copy method adaptation.
- **Important symbols/config:** `BlockCopyState`, `BlockCopyCallState`, `BlockCopyTask`; methods `COPY_READ_WRITE*`, `COPY_WRITE_ZEROES`, `COPY_RANGE_*`; limits (`BLOCK_COPY_MAX_*`), cluster sizing, internal `copy_bitmap`.
- **Dependencies:** Dirty bitmap APIs, request conflict list (`reqlist`), shared memory resource limiter, rate limiter, `aio_task_pool`, block status/allocation queries.
- **Integration role:** Schedules non-conflicting dirty regions, performs copy via copy-range or buffered I/O, retries around concurrent failures, exposes sync and async call interfaces.
- **Risks:** Many moving parts: partial task shrink/requeue, cancellation races, method downgrades after copy-range failures, and skip-unallocated correctness.
- **Study notes:** Internal bitmap is authoritative work queue; failed tasks re-dirty regions, enabling retry and cooperation across concurrent calls.

## `sources/virtualization-containers/qemu/block/block-gen.h`
- **Purpose:** Minimal coroutine-poll wrapper interface used by auto-generated `block/block-gen.c` sync wrappers.
- **Important symbols/config:** `BdrvPollCo {ctx,in_progress,co}` and `bdrv_poll_co()` helper.
- **Dependencies:** Aio coroutine entry/wait macros.
- **Integration role:** Enables non-coroutine callers to drive coroutine-based block operations by entering coroutine and waiting for completion.
- **Risks:** Must only be called outside coroutine context (`assert(!qemu_in_coroutine())`).
- **Study notes:** Very small but hot in generated sync wrapper paths.

## `sources/virtualization-containers/qemu/block/block-ram-registrar.c`
- **Purpose:** Utility that ties RAM block add/remove notifications to backend buffer registration APIs.
- **Important symbols/config:** `BlockRAMRegistrar`; callbacks `ram_block_added/removed`; `ok` latch disables future attempts after first failure.
- **Dependencies:** RAM block notifier framework, `blk_register_buf`/`blk_unregister_buf`, error reporting.
- **Integration role:** Keeps backend memory registration in sync with dynamic RAMBlock lifecycle (important for drivers requiring registered memory regions).
- **Risks:** On first registration failure it unregisters notifier and stops tracking, so subsequent RAM changes are not propagated.
- **Study notes:** Uses `max_size` for registration, so no resize callback is needed.

## `sources/virtualization-containers/qemu/block/bochs.c`
- **Purpose:** Read-only format driver for Bochs “Growing” redolog images.
- **Important symbols/config:** Bochs on-disk header parsing (`HEADER_MAGIC`, versions V1/V2); `BDRVBochsState` catalog/extent metadata; per-sector lookup via extent bitmap.
- **Dependencies:** Raw child file access, endian helpers, graph locks, coroutine mutex for serialized reads.
- **Integration role:** Probes/opens Bochs image, translates logical sectors to backing offsets, returns zeroes for unallocated sectors.
- **Risks:** No write support; per-sector read loop may be slow for large sequential reads; strict format checks can reject malformed-but-partially-readable images.
- **Study notes:** Catalog size is capped (1M entries) to prevent unbounded allocation; extent size must be power-of-two and within bounds.

