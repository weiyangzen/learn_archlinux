# Research: sources/base-system/glibc/rt/tst-clock_nanosleep2-time64.c

Source group: `group-002571-9e2dfeefe31e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/rt/Depend`
- **Purpose:** Declares `rt` subdir build dependencies.
- **Key config:** `nptl` and `htl` indicate threading backends this directory depends on.
- **Integration/risk:** `rt` code assumes pthread/runtime primitives supplied by thread implementation; backend mismatch would break AIO/timer internals.

### `sources/base-system/glibc/rt/Makefile`
- **Purpose:** Build manifest for real-time (`rt`) components and tests.
- **Key symbols/config:** `routines` (AIO/mqueue/shm/timer entry points), `librt-routines = librt-compat`, `install-lib-ldscripts = librt.so`, `LDFLAGS-rt.so ... -z,nodelete`, per-file exception/unwind flags, `routines_no_fortify += mq_open`.
- **Dependencies/integration:** Pulls `../Makeconfig`/`../Rules`; ties `librt.so` behavior to libc migration (`RT_IN_LIBC` model).
- **Risks/study notes:** Coverage is broad (many tests, including time64 variants). `mq_open` fortify exclusion and custom linker/compat handling are ABI-sensitive.

### `sources/base-system/glibc/rt/Versions`
- **Purpose:** Symbol version script for `libc` and legacy `librt` symbols.
- **Key symbols/config:** AIO/timer/shm/mqueue symbols mapped across `GLIBC_2.1`, `2.2`, `2.3.4`, `2.4`, `2.7`, `2.34`, `2.44`; `librt` exports placeholder versions.
- **Integration:** Preserves old ABI while actual implementations moved into libc.
- **Risks/study notes:** Version map edits can cause loader/runtime breakage; placeholder strategy is crucial for backward compatibility.

### `sources/base-system/glibc/rt/aio.h`
- **Purpose:** Public POSIX/GNU AIO API and types.
- **Key symbols/config:** `struct aiocb`, `struct aiocb64`, `struct aioinit`; enums `AIO_*`, `LIO_*`; APIs `aio_*`, `lio_listio*`; large-file and time64 redirect logic (`__REDIRECT`, `__USE_TIME64_REDIRECTS`).
- **Dependencies/integration:** Uses feature-test macros and bits headers (`sigevent`, timespec types, fortify behavior via build).
- **Risks/study notes:** Layout compatibility between `aiocb`/`aiocb64` is explicitly required; redirect macro paths are a common source of subtle ABI/API mismatches.

### `sources/base-system/glibc/rt/aio_cancel.c`
- **Purpose:** Implements `aio_cancel`/`aio_cancel64`.
- **Key symbols/config:** `__aio_cancel`, global `__aio_requests_mutex`, request helpers `__aio_find_req_fd`, `__aio_remove_request`, `__aio_notify`.
- **Dependencies/integration:** Uses pthread internals, fd validation via `__fcntl(F_GETFL)`, symbol versioning/compat exports.
- **Risks/study notes:** Cancellation races are carefully handled (`running == allocated` => not canceled). Correct per-request list unlinking is critical.

### `sources/base-system/glibc/rt/aio_error.c`
- **Purpose:** Returns current AIO request error status.
- **Key symbols:** `__aio_error` reads `aiocbp->__error_code` under `__aio_requests_mutex`.
- **Integration/risk:** Minimal wrapper but ABI-versioned for both `aio_error` and `aio_error64`; locking ensures visibility consistency.

### `sources/base-system/glibc/rt/aio_fsync.c`
- **Purpose:** Enqueues async fsync/fdatasync request.
- **Key symbols/config:** `__aio_fsync`, validates `op` (`O_SYNC`/`O_DSYNC`), verifies fd with `__fcntl`, enqueues `LIO_SYNC`/`LIO_DSYNC`.
- **Integration:** Uses common AIO queue engine (`__aio_enqueue_request`).
- **Risks/study notes:** Input validation is strict; failure paths propagate via `errno` and aiocb status.

### `sources/base-system/glibc/rt/aio_misc.c`
- **Purpose:** Core AIO runtime engine (queues, worker threads, request pool).
- **Key symbols/config:** Global state (`requests`, `runlist`, `freelist`, pool sizing), `optim` (`aio_threads`, `aio_num`, idle time), mutex/condvar, `__aio_enqueue_request`, worker `handle_fildes_io`, `__aio_init`.
- **Dependencies/integration:** Heavy dependency on pthread internals, scheduling params, pread/pwrite/fsync syscalls, notification hooks.
- **Risks/study notes:** Complex concurrency and lifecycle management; correctness depends on lock discipline, state transitions (`yes/queued/allocated/done`), and wait/notify ordering.

### `sources/base-system/glibc/rt/aio_notify.c`
- **Purpose:** Delivers completion notifications and awakens waiters.
- **Key symbols/config:** `__aio_notify_only` handles `SIGEV_THREAD`/`SIGEV_SIGNAL`; `notify_func_wrapper`; `__aio_notify` walks waitlist.
- **Dependencies/integration:** Uses `__aio_sigqueue`, pthread thread creation, and waitlist contracts used by `aio_suspend`/`lio_listio`.
- **Risks/study notes:** Correct copying of `sigval`/callback data avoids UAF/calling-convention issues; waitlist counter semantics are delicate.

### `sources/base-system/glibc/rt/aio_read.c`
- **Purpose:** `aio_read` frontend.
- **Key symbols:** `__aio_read` enqueues `LIO_READ`.
- **Integration/risk:** Versioned aliases for `aio_read` (and `aio_read64` on 64-bit); behavior depends entirely on `aio_misc` backend.

### `sources/base-system/glibc/rt/aio_read64.c`
- **Purpose:** 64-bit-offset read entry point on non-64-bit wordsize.
- **Key symbols:** `__aio_read64` enqueues `LIO_READ64`.
- **Integration/risk:** Built only for `__WORDSIZE != 64`; prevents duplicate symbol logic on native 64-bit.

### `sources/base-system/glibc/rt/aio_return.c`
- **Purpose:** Returns completion value from `aiocb`.
- **Key symbols:** `__aio_return` returns `aiocbp->__return_value` directly.
- **Integration/risk:** No locking here; caller must follow AIO completion protocol to avoid stale reads.

### `sources/base-system/glibc/rt/aio_sigqueue.c`
- **Purpose:** Default `__aio_sigqueue` stub.
- **Key symbols/config:** Returns `ENOSYS`, `stub_warning`.
- **Integration/risk:** Indicates platform/sysdeps must provide real queued-signal path for full SIGEV_SIGNAL behavior.

### `sources/base-system/glibc/rt/aio_suspend.c`
- **Purpose:** Waits until one of AIO requests completes (with optional timeout).
- **Key symbols/config:** `___aio_suspend_time64` core implementation, waitlist registration/cleanup, cancellation-safe cleanup handler, time64/32 bridge.
- **Dependencies/integration:** Uses `__aio_requests_mutex`, waitlist links in request nodes, condvar or `AIO_MISC_WAIT` path.
- **Risks/study notes:** Cancellation and timeout translation (`ETIMEDOUT -> EAGAIN`) are subtle; stale waitlist pointer cleanup is critical.

### `sources/base-system/glibc/rt/aio_write.c`
- **Purpose:** `aio_write` frontend.
- **Key symbols:** `__aio_write` enqueues `LIO_WRITE`.
- **Integration/risk:** Versioned dual-export like `aio_read`; queue backend governs semantics.

### `sources/base-system/glibc/rt/aio_write64.c`
- **Purpose:** 64-bit-offset write entry on non-64-bit wordsize.
- **Key symbols:** `__aio_write64` enqueues `LIO_WRITE64`.
- **Integration/risk:** Conditional build avoids redundant implementation on 64-bit.

### `sources/base-system/glibc/rt/librt-compat.c`
- **Purpose:** Provides placeholder symbols for removed/merged `librt` versions.
- **Key symbols:** `__librt_version_placeholder_*`, multiple `compat_symbol` mappings.
- **Integration/risk:** Pure ABI glue; required so old binaries linked to `librt` still resolve expected versions.

### `sources/base-system/glibc/rt/lio_listio-common.c`
- **Purpose:** Template implementation for `lio_listio` and `lio_listio64`.
- **Key symbols/config:** `lio_listio_internal`, old vs new semantics (`NO_INDIVIDUAL_EVENT_P` compat mode), waitlist wiring for `LIO_WAIT`/`LIO_NOWAIT`.
- **Dependencies/integration:** Uses AIO enqueue core and notification system; macro-parameterized by including source files.
- **Risks/study notes:** Mixed sync/async completion paths, legacy behavior compatibility, and counter ownership in async mode are easy bug surfaces.

### `sources/base-system/glibc/rt/lio_listio.c`
- **Purpose:** Instantiates common template for `lio_listio` (`aiocb`, opcode base 0).
- **Integration/risk:** Defines symbol names for old/new version hooks; all logic lives in shared template.

### `sources/base-system/glibc/rt/lio_listio64.c`
- **Purpose:** Instantiates template for `lio_listio64` on 32-bit (`aiocb64`, opcode base 128).
- **Integration/risk:** Exists only when `__WORDSIZE != 64`; keeps 64-bit offset opcodes distinct.

### `sources/base-system/glibc/rt/mq_close.c`
- **Purpose:** Stub `mq_close`.
- **Key symbols:** `__mq_close` returns `ENOSYS`, versioned + compat export.
- **Integration/risk:** Generic fallback; real platform implementation must override for functional mqueue support.

### `sources/base-system/glibc/rt/mq_getattr.c`
- **Purpose:** Stub `mq_getattr` (`ENOSYS`).
- **Integration/risk:** Placeholder ABI entry point only.

### `sources/base-system/glibc/rt/mq_notify.c`
- **Purpose:** Stub `mq_notify` (`ENOSYS`).
- **Integration/risk:** Without sysdeps override, notification tests/features are unavailable.

### `sources/base-system/glibc/rt/mq_open.c`
- **Purpose:** Stub `mq_open` plus fortified helper `__mq_open_2`.
- **Key symbols/config:** `__mq_open` returns `ENOSYS`; `___mq_open_2` rejects `O_CREAT` without varargs via `__fortify_fail`.
- **Integration/risk:** Fortify path is active even with stubbed backend; ABI/versioning for both classic and `__mq_open_2`.

### `sources/base-system/glibc/rt/mq_receive.c`
- **Purpose:** Stub `mq_receive` (`ENOSYS`).
- **Integration/risk:** ABI scaffold only.

### `sources/base-system/glibc/rt/mq_send.c`
- **Purpose:** Stub `mq_send` (`ENOSYS`).
- **Integration/risk:** ABI scaffold only.

### `sources/base-system/glibc/rt/mq_setattr.c`
- **Purpose:** Stub `mq_setattr` (`ENOSYS`).
- **Key symbols:** Includes hidden version aliasing.
- **Integration/risk:** Internal callers may use hidden symbol when real implementation exists in sysdeps.

### `sources/base-system/glibc/rt/mq_timedreceive.c`
- **Purpose:** Stub timed receive (`ENOSYS`).
- **Key symbols:** `hidden_def`, `libc_hidden_ver`, versioned export.
- **Integration/risk:** Time64 redirect targets depend on real implementation elsewhere.

### `sources/base-system/glibc/rt/mq_timedsend.c`
- **Purpose:** Stub timed send (`ENOSYS`).
- **Integration/risk:** Same as timed receive: ABI/hidden plumbing exists, functionality is sysdeps-dependent.

### `sources/base-system/glibc/rt/mq_unlink.c`
- **Purpose:** Stub `mq_unlink` (`ENOSYS`).
- **Integration/risk:** Placeholder export for ABI.

### `sources/base-system/glibc/rt/mqueue.h`
- **Purpose:** Public POSIX mqueue API header.
- **Key symbols/config:** Declares `mq_*`; time64 redirection for timed APIs; includes `bits/mqueue.h` and optional fortify inlines (`bits/mqueue2.h`).
- **Dependencies/integration:** Feature-test macro controlled declarations and redirects.
- **Risks/study notes:** Header contracts assume underlying symbol implementations (possibly sysdeps) honor both classic/time64 ABI variants.

### `sources/base-system/glibc/rt/shm_open.c`
- **Purpose:** Generic POSIX shared-memory open.
- **Key symbols/config:** `__shm_open`, path normalization via `__shm_get_name`, enforced `O_NOFOLLOW|O_CLOEXEC`, optional `SHM_ANON + O_TMPFILE`.
- **Dependencies/integration:** Uses `shm-directory.h`, nocancel open path, symbol compat from `GLIBC_2.2` to `2.34`.
- **Risks/study notes:** Security/path containment hinges on `__shm_get_name`; explicit EISDIR->EINVAL translation.

### `sources/base-system/glibc/rt/shm_unlink.c`
- **Purpose:** Generic POSIX shared-memory unlink.
- **Key symbols/config:** `__shm_unlink`, normalized name via `__shm_get_name`, EPERM mapped to EACCES.
- **Integration/risk:** ABI compat handling mirrors `shm_open`; error translation behavior is intentional POSIX-facing normalization.

### `sources/base-system/glibc/rt/timer_create.c`
- **Purpose:** Creates POSIX timers in glibc timer subsystem.
- **Key symbols/config:** `__timer_create`, timer/thread node allocation, notify mode handling (`SIGEV_*`), one-time init and global mutex.
- **Dependencies/integration:** Deeply tied to `posix-timer.h` infrastructure and helper threads.
- **Risks/study notes:** Strict clock acceptance here (`CLOCK_REALTIME`, CPU clocks rejected in this path) and thread lifecycle failures return `EAGAIN`.

### `sources/base-system/glibc/rt/timer_delete.c`
- **Purpose:** Deletes timer and waits for in-flight callback completion.
- **Key symbols:** `__timer_delete`, `timer_valid`, queue unlink/refcount handling, cancellation cleanup around condwait.
- **Risks/study notes:** Avoids deleting while current handler runs; lock/cancel interactions are correctness-critical.

### `sources/base-system/glibc/rt/timer_getoverr.c`
- **Purpose:** Returns timer overrun counter.
- **Key symbols:** `__timer_getoverrun` under `__timer_mutex`.
- **Integration/risk:** Straightforward, but relies on timer validity checks and internal overrun accounting integrity.

### `sources/base-system/glibc/rt/timer_gettime.c`
- **Purpose:** Reports remaining expiration and interval.
- **Key symbols/config:** Snapshot under lock, then computes remaining time outside lock via `clock_gettime` and timespec helpers.
- **Risks/study notes:** Two-phase lock-free computation avoids long lock hold; slight race tolerated by design.

### `sources/base-system/glibc/rt/timer_settime.c`
- **Purpose:** Arms/disarms timer and optionally returns previous state.
- **Key symbols/config:** Validates nsec fields, supports relative/absolute mode, queue reinsert/wakeup via timer thread.
- **Dependencies/integration:** Uses timer refcounting, mutex, queue primitives from `posix-timer.h`.
- **Risks/study notes:** Complex control flow around `ovalue`, relocking, and wakeup decisions; potential hotspot for race/regression.

### `sources/base-system/glibc/rt/tst-aio.c`
- **Purpose:** Main AIO functional test (read/write/listio/fsync/cancel).
- **Key coverage:** End-to-end queueing, completion wait loop (`aio_suspend` + `aio_error`/`aio_return`), data integrity checks.
- **Risks/study notes:** Treats `ENOSYS` as unsupported config; validates cancel semantics and fsync completion ordering.

### `sources/base-system/glibc/rt/tst-aio10.c`
- **Purpose:** Tests `lio_listio(LIO_WAIT)` interruption by signal.
- **Key coverage:** Signal delivery to waiting thread should produce `-1/EINTR`.
- **Risks/study notes:** Timing-dependent (uses sleep to align state), may be flaky on overloaded systems.

### `sources/base-system/glibc/rt/tst-aio2.c`
- **Purpose:** Tests SIGEV_THREAD callback execution with `lio_listio(LIO_WAIT)`.
- **Key coverage:** Barrier synchronization proves callback thread runs.
- **Risks/study notes:** Unsupported configs skip via `ENOSYS`.

### `sources/base-system/glibc/rt/tst-aio3.c`
- **Purpose:** Similar to `tst-aio2`, but with `LIO_NOWAIT` + explicit `aio_suspend`.
- **Key coverage:** Async completion plus callback dispatch correctness.

### `sources/base-system/glibc/rt/tst-aio4.c`
- **Purpose:** Tests SIGEV_SIGNAL notification for `aio_write` and `lio_listio`.
- **Key coverage:** realtime signal selection/handler validation, `aio_init` call path.
- **Risks/study notes:** Requires RT signals availability; polling `flag` loop makes runtime environment sensitive.

### `sources/base-system/glibc/rt/tst-aio5.c`
- **Purpose:** Tests SIGEV_THREAD completion callback value propagation.
- **Key coverage:** callback receives expected `sigval` for both `aio_write` and `lio_listio`.

### `sources/base-system/glibc/rt/tst-aio6-time64.c`
- **Purpose:** Time64 build wrapper for `tst-aio6.c`.
- **Integration/risk:** Ensures same timeout behavior under time64 ABI path.

### `sources/base-system/glibc/rt/tst-aio6.c`
- **Purpose:** Tests `aio_suspend` timeout handling.
- **Key coverage:** blocking read on pipe with timeout should return `-1/EAGAIN` after delay.
- **Risks/study notes:** Timing assertion is loose (checks not “too early”), designed for portability.

### `sources/base-system/glibc/rt/tst-aio64.c`
- **Purpose:** 64-bit-offset counterpart of `tst-aio.c`.
- **Key coverage:** `aio_*64`/`lio_listio64`/`ftruncate64` paths mirror base AIO tests.

### `sources/base-system/glibc/rt/tst-aio7.c`
- **Purpose:** POSIX-compliance edge cases.
- **Key coverage:** EBADF checks for `aio_cancel`/`aio_fsync`; verifies `aio_suspend` should return immediately if any listed request already completed.
- **Risks/study notes:** Includes outstanding request at process exit to test cleanup robustness.

### `sources/base-system/glibc/rt/tst-aio8.c`
- **Purpose:** Validates `lio_listio(LIO_WAIT)` error mapping on failing write (`/dev/full`).
- **Key coverage:** expects `-1` with `errno=EIO`.

### `sources/base-system/glibc/rt/tst-aio9.c`
- **Purpose:** Tests `aio_suspend` interruption by signal (`EINTR`).
- **Key coverage:** pending `aio_read` on pipe + external `SIGUSR1`.

### `sources/base-system/glibc/rt/tst-bz28213.c`
- **Purpose:** Regression test for BZ#28213 (`mq_notify` NULL-deref path).
- **Key coverage:** register/unregister notifier then re-register + send; callback performs receive/verify.
- **Risks/study notes:** Exercises SIGEV_THREAD notifier lifecycle where prior bug existed.

### `sources/base-system/glibc/rt/tst-clock_nanosleep2-time64.c`
- **Purpose:** Time64 wrapper for `tst-clock_nanosleep2.c`.

### `sources/base-system/glibc/rt/tst-clock_nanosleep2.c`
- **Purpose:** Validates `clock_nanosleep` parameter checks and minimum sleep duration.
- **Key coverage:** invalid timespecs across multiple clocks/flags; relative and absolute sleep correctness; CPU-clock cases with busy worker.
- **Risks/study notes:** Timing-sensitive but checks “at least requested time,” reducing false failures.

### `sources/base-system/glibc/rt/tst-cpuclock2-time64.c`
- **Purpose:** Time64 wrapper for `tst-cpuclock2.c`.

### `sources/base-system/glibc/rt/tst-cpuclock2.c`
- **Purpose:** Process/thread CPU clock behavior and nanosleep tests.
- **Key coverage:** `clock_getcpuclockid`, `pthread_getcpuclockid`, timer availability probe, relative/absolute `clock_nanosleep` checks on CPU clocks.
- **Risks/study notes:** Contains skip/heuristic paths for kernels lacking full semantics.

### `sources/base-system/glibc/rt/tst-cputimer1.c`
- **Purpose:** Runs generic timer tests (`tst-timer4.c`) for process CPU clocks.
- **Key config:** Defines `TEST_CLOCK = CLOCK_PROCESS_CPUTIME_ID` and setup that spawns CPU burner thread.
- **Integration/risk:** Depends on timer_create support for CPU clocks; skips if unsupported.

### `sources/base-system/glibc/rt/tst-cputimer2.c`
- **Purpose:** Timer tests on another thread’s CPU clock.
- **Key config:** Obtains `worker_thread_clock` via `pthread_getcpuclockid`, then includes shared timer test body.
- **Risks/study notes:** Explicitly handles unsupported cross-thread CPU clock platforms.

### `sources/base-system/glibc/rt/tst-cputimer3.c`
- **Purpose:** Timer tests on another process’s CPU clock.
- **Key config:** Child process CPU burner, `clock_getcpuclockid(child, ...)`, cleanup handler to kill/wait child.
- **Risks/study notes:** Cross-process permission/support differences are expected and handled.

### `sources/base-system/glibc/rt/tst-mqueue.h`
- **Purpose:** Shared helper for mqueue tests.
- **Key symbols/config:** `add_temp_mq`, `do_cleanup` (unlink recorded queues), `PREPARE`/`CLEANUP_HANDLER`.
- **Integration/risk:** Centralizes temporary queue cleanup; if helper file IO fails, stale test queues may remain.

### `sources/base-system/glibc/rt/tst-mqueue1-time64.c`
- **Purpose:** Time64 wrapper for `tst-mqueue1.c`.

### `sources/base-system/glibc/rt/tst-mqueue1.c`
- **Purpose:** Comprehensive mqueue send/receive/attr behavior test.
- **Key coverage:** queue fullness/emptiness semantics, priority ordering, timed/nonblocking errors, forked producer/consumer consistency, `mq_setattr` behavior.
- **Risks/study notes:** Strong functional baseline for POSIX MQ semantics; skips on `ENOSYS`.

### `sources/base-system/glibc/rt/tst-mqueue10-time64.c`
- **Purpose:** Time64 wrapper for `tst-mqueue10.c`.

### `sources/base-system/glibc/rt/tst-mqueue10.c`
- **Purpose:** Large-timeout robustness test for timed MQ operations.
- **Key coverage:** `time_t` max timeout with interruption/overflow expectations (`EINTR` or `EOVERFLOW`), both receive and full-queue send.
- **Risks/study notes:** Specifically targets overflow edge cases in timeout conversion paths.

### `sources/base-system/glibc/rt/tst-mqueue2-time64.c`
- **Purpose:** Time64 wrapper for `tst-mqueue2.c`.

### `sources/base-system/glibc/rt/tst-mqueue2.c`
- **Purpose:** MQ error-path and boundary-condition test suite.
- **Key coverage:** invalid attrs, invalid timespecs, interruption (`EINTR`), size checks (`EMSGSIZE`), priority limits, invalid descriptor behavior.
- **Risks/study notes:** Stresses errno correctness; broad negative testing useful for syscall-wrapper conformance.

### `sources/base-system/glibc/rt/tst-mqueue3.c`
- **Purpose:** Tests `mq_notify` with `SIGEV_THREAD` across processes.
- **Key coverage:** child registers notification; callback receives and validates message/attrs; process-shared barrier synchronization.
- **Risks/study notes:** Requires pthread/process-shared barrier support.

### `sources/base-system/glibc/rt/tst-mqueue4-time64.c`
- **Purpose:** Time64 wrapper for `tst-mqueue4.c`.

### `sources/base-system/glibc/rt/tst-mqueue4.c`
- **Purpose:** MQ naming/path-length and multi-descriptor semantics tests.
- **Key coverage:** `NAME_MAX`/`ENAMETOOLONG`, queue persistence across opens, attr visibility across descriptors, timeout on empty/full.
- **Risks/study notes:** Validates namespace handling and shared object semantics.

### `sources/base-system/glibc/rt/tst-mqueue5.c`
- **Purpose:** Deep `mq_notify` state-machine test for `SIGEV_NONE` and `SIGEV_SIGNAL`.
- **Key coverage:** ownership exclusivity (`EBUSY`), registration transfer across processes/descriptors/threads, signal `siginfo_t` correctness.
- **Risks/study notes:** Very synchronization-heavy (multiple barriers/fork/thread); high-value for race/regression detection.

### `sources/base-system/glibc/rt/tst-mqueue6.c`
- **Purpose:** `mq_notify(SIGEV_THREAD)` behavior with thread attributes.
- **Key coverage:** callback execution count, guard-size propagation from `pthread_attr_t`, repeated register/unregister cycles.
- **Risks/study notes:** Checks internal notify-thread creation honors requested attributes.

### `sources/base-system/glibc/rt/tst-mqueue7.c`
- **Purpose:** Ensures MQ descriptors are closed across `exec`.
- **Key coverage:** exec self with descriptor argument; post-exec `mq_getattr` must fail `EBADF`.
- **Integration/risk:** Verifies `O_CLOEXEC`-like semantics at MQ descriptor layer.

### `sources/base-system/glibc/rt/tst-mqueue8-time64.c`
- **Purpose:** Time64 wrapper for `tst-mqueue8.c`.

### `sources/base-system/glibc/rt/tst-mqueue8.c`
- **Purpose:** Cancellation cleanup behavior for blocking MQ ops.
- **Key coverage:** `mq_receive`, `mq_timedreceive`, `mq_send`, `mq_timedsend` cancellation both “in-time” and “early”; cleanup handler called exactly once.
- **Risks/study notes:** Detects cancellation-point/resource-leak regressions.

### `sources/base-system/glibc/rt/tst-mqueue9.c`
- **Purpose:** Permission test for `mq_unlink`.
- **Key coverage:** requires root, drops euid and expects `EACCES`, then restores and unlinks successfully.
- **Risks/study notes:** Environment-dependent; effectively a privilege/ownership semantics check.

### `sources/base-system/glibc/rt/tst-shm-cancel.c`
- **Purpose:** Regression test for `shm_open` cancellation handling (BZ#18243).
- **Key coverage:** thread cancellation state transitions around `shm_unlink`/`shm_open`; canceled thread must not terminate at wrong point.
- **Risks/study notes:** Confirms shm operations are not unintended cancellation points in this sequence.

### `sources/base-system/glibc/rt/tst-shm.c`
- **Purpose:** End-to-end POSIX shared memory test.
- **Key coverage:** name sanitization (path escape rejection), create/size/map shared object, forked processes coordinate via mapped memory, unlink cleanup.
- **Risks/study notes:** Verifies both security boundary (`/../` escape) and functional interprocess mapping behavior.

