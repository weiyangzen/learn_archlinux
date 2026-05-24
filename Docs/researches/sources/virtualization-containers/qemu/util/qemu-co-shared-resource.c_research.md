# Research: sources/virtualization-containers/qemu/util/qemu-co-shared-resource.c

Source group: `group-037015-2a9b48b427a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/util/osdep.c`
- **Purpose:** Cross-platform low-level wrappers for fd/socket/memory primitives (`open/close/dup`, `madvise/mprotect`, locks, send/write loops), with QEMU-style error semantics.
- **Key symbols/config:** `qemu_open_internal`, `qemu_dup_flags`, `qemu_lock_fd*`, `qemu_socket`, `qemu_accept`, `qemu_write_full`, `qemu_send_full`; compile-time gates like `_WIN32`, `CONFIG_MADVISE`, `CONFIG_ACCEPT4`, `O_DIRECT`, `F_OFD_SETLK`.
- **Dependencies:** monitor fdset lifecycle (`monitor_fdset_dup_fd_add/remove`), QAPI error API, host syscalls (`fcntl`, `mprotect`, `setsockopt`, `accept4`).
- **Integration role:** Central compatibility layer consumed by block/net/chardev and monitor paths; ensures CLOEXEC discipline and consistent error reporting.
- **Risks:** `qemu_write_full/qemu_send_full` are not suitable for nonblocking fds (documented); OFD-lock probing depends on runtime kernel behavior; `qemu_mprotect__osdep` asserts page alignment.
- **Study notes:** Understand negative-errno vs `errno` conventions across callers; trace `/dev/fdset/*` path handling because it changes open/close semantics.

## `sources/virtualization-containers/qemu/util/oslib-posix.c`
- **Purpose:** POSIX-specific OS utilities shared by QEMU core/tools: pidfile, anon RAM alloc/free, preallocation, thread IDs/signals, fd management, shm alloc.
- **Key symbols/config:** `qemu_prealloc_mem`, `touch_all_pages`, `qemu_finish_async_prealloc_mem`, `qemu_close_all_open_fd`, `qemu_alloc_stack`; guards `CONFIG_LINUX`, `EMSCRIPTEN`, `CONFIG_CLOSE_RANGE`.
- **Dependencies:** QEMU threading (`QemuThread`, `ThreadContext`, BQL), signal handling (`SIGBUS`), mmap helpers (`qemu_ram_mmap`, `qemu_fd_getpagesize`), GLib (`g_unix_set_fd_nonblocking`).
- **Integration role:** Critical for large-memory VM startup behavior (hugepage pre-touch/populate), process setup/sandbox-style fd cleanup, and runtime diagnostics.
- **Risks:** Complex SIGBUS handler choreography in prealloc path; async prealloc requires BQL and context discipline; fallback fd-closing loops can be expensive on high `_SC_OPEN_MAX`.
- **Study notes:** Compare `MADV_POPULATE_WRITE` fast path vs legacy touch loop; review how prealloc errors propagate into user-visible startup failures.

## `sources/virtualization-containers/qemu/util/oslib-win32.c`
- **Purpose:** Windows equivalents for OS/thread/socket/file behaviors, including Winsock errno mapping and socket-fd wrapping.
- **Key symbols/config:** `socket_error`, `qemu_socket_wrap`/`qemu_accept_wrap`/`qemu_close_wrap`, `qemu_socketpair`, `qemu_prealloc_mem`, `qemu_win32_map_alloc`.
- **Dependencies:** Win32 APIs (`VirtualAlloc`, `WSAEventSelect`, `CreateFileMapping`, `_open_osfhandle`), QAPI error plumbing, main-loop socket select helpers.
- **Integration role:** Makes POSIX-ish QEMU interfaces work on Windows CRT fd model while preserving common higher-level call sites.
- **Risks:** Some stubs/limitations (`qemu_shm_alloc` unsupported, `qemu_get_pid_name` aborts); socketpair emulation is intricate and security-checked via peer PID.
- **Study notes:** Follow fd/socket lifetime carefully (`qemu_close_socket_osfhandle` exists to avoid double-close/resource leaks).

## `sources/virtualization-containers/qemu/util/path.c`
- **Purpose:** Prefix-based path translation/cache for user-mode style emulation roots.
- **Key symbols/config:** `init_paths`, `path`; global `base`, `hash`, `lock`.
- **Dependencies:** GLib hash table/string/path helpers, QEMU mutex.
- **Integration role:** Rewrites absolute guest-facing paths to host-prefixed alternatives when available.
- **Risks:** Global mutable state; cache can become stale if filesystem changes after first lookup.
- **Study notes:** Only absolute paths are transformed; missing paths cache as `NULL` sentinel entries.

## `sources/virtualization-containers/qemu/util/qdist.c`
- **Purpose:** Lightweight frequency-distribution utility with binning and histogram-style text rendering.
- **Key symbols/config:** `qdist_add`, `qdist_bin__internal`, `qdist_pr_plain`, `qdist_pr`, `qdist_avg`; option flags (`QDIST_PR_*`).
- **Dependencies:** GLib alloc/string APIs, libc `qsort/bsearch`, floating-point math.
- **Integration role:** Human-readable stats rendering for tooling/tests/telemetry-like outputs.
- **Risks:** Repeated `qsort` on insert is O(n log n) per add; floating-point equality checks in equal-spacing shortcut may be fragile.
- **Study notes:** `qdist_avg` uses pairwise recursion for numerical stability; empty distribution returns `NAN`/`"(empty)"` by API.

## `sources/virtualization-containers/qemu/util/qemu-co-shared-resource.c`
- **Purpose:** Coroutine-safe allocator for a fixed abstract quota shared by many coroutines.
- **Key symbols/config:** `SharedResource`, `shres_create/destroy`, `co_get_from_shres`, `co_put_to_shres`.
- **Dependencies:** `CoQueue`, `QemuMutex`, coroutine context (`coroutine_fn`).
- **Integration role:** Backpressure/control primitive for limiting concurrent resource consumption in async subsystems.
- **Risks:** Wake policy is `restart_all`, so fairness is not strict and may cause wake storms under contention.
- **Study notes:** Invariants are assert-based (`n <= total`, no over-return); destroy requires all resources returned.

## `sources/virtualization-containers/qemu/util/qemu-co-timeout.c`
- **Purpose:** Runs a coroutine entry with timeout and optional cleanup on timeout.
- **Key symbols/config:** `qemu_co_timeout`, `QemuCoTimeoutState`, `qemu_co_timeout_entry`, `QemuCoSleep`.
- **Dependencies:** coroutine engine (`qemu_coroutine_create`, `aio_co_enter`), sleep/wake API (`qemu_co_sleep_ns_wakeable`).
- **Integration role:** Generic timeout wrapper for cancellable-looking operations where true cancellation is unavailable.
- **Risks:** Timed-out task is not canceled; state intentionally leaked to running coroutine and cleaned later via marker/cleanup callback.
- **Study notes:** `timeout_ns==0` is synchronous fast path; caller must ensure `clean` is safe when work may still complete later.

## `sources/virtualization-containers/qemu/util/qemu-config.c`
- **Purpose:** Option-group registration and config-file/QDict parsing into `QemuOpts`.
- **Key symbols/config:** `vm_config_groups`, `drive_config_groups`, `qemu_config_foreach`, `qemu_config_parse_qdict`, `config_parse_qdict_section`.
- **Dependencies:** option subsystem (`qemu_opts_*`), QDict/QList utilities, location/error reporting.
- **Integration role:** Bridges textual config and programmatic dictionaries into runtime option objects for many subsystems.
- **Risks:** Fixed-size group arrays can overflow (`abort`); parser is simple and strict (line length/format constraints).
- **Study notes:** Supports enumerated sections via `qdict_array_split`; unknown/unused keys are surfaced explicitly.

## `sources/virtualization-containers/qemu/util/qemu-coroutine-io.c`
- **Purpose:** Coroutine-aware send/recv helpers and fd-readable yielding.
- **Key symbols/config:** `qemu_co_sendv_recvv`, `qemu_co_send_recv`, `yield_until_fd_readable`.
- **Dependencies:** iov helpers (`iov_send_recv`), coroutine scheduler, Aio fd handlers.
- **Integration role:** Enables nonblocking socket I/O loops without blocking thread, using yield on `EAGAIN`.
- **Risks:** Caller must ensure external event loop drives re-entry; partial-progress semantics return bytes done, not always full request.
- **Study notes:** EOF handling differs for send vs recv path (recv `0` breaks).

## `sources/virtualization-containers/qemu/util/qemu-coroutine-lock.c`
- **Purpose:** Core coroutine synchronization primitives: wait queues, mutex, rwlock.
- **Key symbols/config:** `qemu_co_queue_*`, `qemu_co_mutex_*`, `qemu_co_rwlock_*`; handoff fields (`handoff`, `sequence`, waiter lists).
- **Dependencies:** coroutine internals, atomics/barriers, Aio wake scheduling, tracepoints.
- **Integration role:** Fundamental concurrency substrate for many async block/network paths.
- **Risks:** Highly subtle memory-ordering and handoff protocol; misuse outside coroutine context or lock-order mistakes can deadlock.
- **Study notes:** Fairness logic in rwlock uses ticket queue; writers block new readers once queued.

## `sources/virtualization-containers/qemu/util/qemu-coroutine-sleep.c`
- **Purpose:** Timed coroutine sleep/wakeup primitive integrated with Aio timers.
- **Key symbols/config:** `QemuCoSleep`, `qemu_co_sleep`, `qemu_co_sleep_ns_wakeable`, `qemu_co_sleep_wake`.
- **Dependencies:** timer API (`aio_timer_init`, `timer_mod/del`), coroutine scheduling state field `co->scheduled`.
- **Integration role:** Base waiting primitive used by timeout and async throttling code.
- **Risks:** Schedule-state misuse triggers hard aborts (intentional invariant enforcement).
- **Study notes:** Callback runs in same AioContext, avoiding race between timer arm and coroutine yield.

## `sources/virtualization-containers/qemu/util/qemu-coroutine.c`
- **Purpose:** Coroutine lifecycle/switch entry points plus global+thread-local pooling for reuse.
- **Key symbols/config:** `qemu_coroutine_create/enter/yield`, `qemu_aio_coroutine_enter`, pool machinery (`CoroutinePoolBatch`, global/local pools), constructor init.
- **Dependencies:** coroutine backend (`qemu_coroutine_switch/new/delete`), TLS helpers, Aio context, locks/atomics.
- **Integration role:** Runtime engine for all coroutine-based async control flow.
- **Risks:** Strict invariants (`scheduled` and `caller`) abort on misuse; pool sizing must respect host VMA limits.
- **Study notes:** Linux reads `/proc/sys/vm/max_map_count` to cap pool growth and avoid ENOMEM from excessive VMAs.

## `sources/virtualization-containers/qemu/util/qemu-option.c`
- **Purpose:** Generic key/value option parsing, typing, validation, storage, and conversion between strings/QDict.
- **Key symbols/config:** `QemuOpts`, `QemuOptDesc`, parsers (`get_opt_name_value`, `parse_option_*`), creators (`qemu_opts_create/parse`), converters (`qemu_opts_from_qdict`, `qemu_opts_to_qdict`).
- **Dependencies:** QAPI error system, QObject types, helper parsers (`qemu_strtosz`, bool parser), help-option detection.
- **Integration role:** Backbone of CLI/device/backend option handling across QEMU.
- **Risks:** Flexible repeated keys + reverse lookup can surprise callers; short-form boolean flags are deprecated but still parsed.
- **Study notes:** `opts_accepts_any` mode defers schema validation; location tracking is preserved for better diagnostics.

## `sources/virtualization-containers/qemu/util/qemu-print.c`
- **Purpose:** Unified print helpers routing output to current monitor or stdio.
- **Key symbols/config:** `qemu_vprintf`, `qemu_printf`, `qemu_vfprintf`, `qemu_fprintf`.
- **Dependencies:** monitor API (`monitor_cur`, `monitor_vprintf`), libc stdio.
- **Integration role:** Lets HMP/CLI code print transparently in monitor-attached contexts.
- **Risks:** `qemu_vfprintf(NULL,...)` assumes monitor path; if no monitor it can fail.
- **Study notes:** Tiny wrapper file, but central for user-visible text consistency.

## `sources/virtualization-containers/qemu/util/qemu-progress.c`
- **Purpose:** Progress-reporting utility with enabled/quiet modes and signal-triggered print in quiet mode.
- **Key symbols/config:** `qemu_progress_init/print/end`; `progress_simple_*` vs `progress_dummy_*`; POSIX signal hook (`SIGUSR1`, optional `SIGINFO`).
- **Dependencies:** stdio, POSIX signals/pthread mask when available.
- **Integration role:** Used by long-running tools/operations to report progress without tight coupling.
- **Risks:** Global singleton state is not multi-operation/thread isolated; signal-driven output is platform-conditional.
- **Study notes:** `min_skip` throttles output; `max==0` means absolute progress set, otherwise relative contribution.

## `sources/virtualization-containers/qemu/util/qemu-sockets.c`
- **Purpose:** High-level socket address parsing, connect/listen/datagram setup, and sockaddr↔QAPI conversion across inet/unix/fd/vsock.
- **Key symbols/config:** `socket_parse/connect/listen`, `inet_listen_saddr`, `inet_connect_saddr`, `unix_*_saddr`, `vsock_*`, `socket_sockaddr_to_address`.
- **Dependencies:** QAPI socket structs/visitors, option parser (`inet_opts`), monitor fd passing, platform socket APIs.
- **Integration role:** Primary abstraction layer for network endpoints across chardev, migration, monitor, and services.
- **Risks:** Behavior matrix for ipv4/ipv6 and dual-stack listeners is subtle; UNIX pathname length and abstract/tight Linux semantics can fail unexpectedly.
- **Study notes:** Supports runtime keepalive tuning and optional MPTCP; FD address type validates descriptor is actually a socket.

## `sources/virtualization-containers/qemu/util/qemu-thread-common.h`
- **Purpose:** Shared inline hooks for mutex init/lock/unlock tracing and debug metadata.
- **Key symbols/config:** `qemu_mutex_post_init`, `qemu_mutex_pre_lock/post_lock/pre_unlock`; `CONFIG_DEBUG_MUTEX`.
- **Dependencies:** tracepoints, main-loop BQL helpers (`bql_update_status`, `mutex_is_bql`).
- **Integration role:** Cross-platform consistency layer used by both POSIX and Win32 thread backends.
- **Risks:** Correct BQL status tracking depends on every backend path invoking these hooks correctly.
- **Study notes:** Debug builds record lock file/line owner metadata.

## `sources/virtualization-containers/qemu/util/qemu-thread-posix.c`
- **Purpose:** POSIX implementation of mutex/cond/semaphore/thread APIs plus naming, affinity, and per-thread atexit notifiers.
- **Key symbols/config:** `qemu_mutex_*`, `qemu_cond_*`, `qemu_sem_*`, `qemu_thread_create/join`, `qemu_thread_set/get_name`, affinity getters/setters.
- **Dependencies:** pthreads, signals, bitmap helpers, notifier framework, TSAN annotations, shared hook header.
- **Integration role:** Core threading runtime for non-Windows builds; heavily used by virtually all subsystems.
- **Risks:** Error policy is abort-on-failure; signal-mask setup in thread creation is deliberate and easy to break if modified.
- **Study notes:** Thread start wrapper installs cleanup notifier; timed waits use monotonic clock when supported.

## `sources/virtualization-containers/qemu/util/qemu-thread-win32.c`
- **Purpose:** Windows implementation of QEMU thread/sync APIs, including thread naming via `SetThreadDescription`.
- **Key symbols/config:** `qemu_mutex_*` via SRWLOCK, `qemu_cond_*`, `qemu_sem_*`, `qemu_thread_create/exit/join`, `qemu_thread_get_handle`.
- **Dependencies:** Win32 threading/sync APIs, `_beginthreadex`, notifier lists, shared hook header.
- **Integration role:** Windows counterpart of POSIX threading backend with same exported API surface.
- **Risks:** Handle/TID indirection for joinable threads is subtle; detached/joinable behavior split depends on `QemuThreadData` lifecycle correctness.
- **Study notes:** Supports main-thread and per-thread atexit notifier paths; affinity is currently `-ENOSYS`.

## `sources/virtualization-containers/qemu/util/qemu-timer-common.c`
- **Purpose:** Platform-common initialization globals for host timing base/frequency.
- **Key symbols/config:** `clock_start`, `clock_freq` (Win32), `use_rt_clock` (POSIX), constructor `init_get_clock`.
- **Dependencies:** `get_clock`, `QueryPerformanceFrequency` or `clock_gettime(CLOCK_MONOTONIC)`.
- **Integration role:** Bootstraps timer subsystem’s base calibration before broader timer use.
- **Risks:** Constructor-time fatal exit on Win32 calibration failure.
- **Study notes:** POSIX path detects monotonic support and records startup timestamp.

## `sources/virtualization-containers/qemu/util/qemu-timer.c`
- **Purpose:** Full timer subsystem: clocks, timer lists/groups, scheduling, deadline computation, run loops, and virtual-time advancement.
- **Key symbols/config:** `QEMUClock`, `QEMUTimerList`, `timer_mod_ns`, `timerlist_run_timers`, `qemu_clock_get_ns`, `qemu_init_clocks`, `qemu_clock_enable`.
- **Dependencies:** main-loop/Aio, mutex/event primitives, replay/icount/cpu clock layers, optional `ppoll`, optional `prctl(PR_SET_TIMERSLACK)`.
- **Integration role:** Central event-timing engine for VM execution, host timers, replay determinism, and async subsystems.
- **Risks:** Locking and callback reentrancy are delicate; disabling a clock waits on `timers_done_ev` and can deadlock if called from that clock’s timer callback.
- **Study notes:** Replay mode has special handling for already-expired virtual timers; deadline APIs return `-1` for “no deadline” and use nanosecond precision end-to-end.

