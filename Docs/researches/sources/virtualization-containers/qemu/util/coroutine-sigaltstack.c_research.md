# Research: sources/virtualization-containers/qemu/util/coroutine-sigaltstack.c

Source group: `group-037013-abb5ea1400ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/util/aio-posix.c`
- **Purpose:** Core POSIX `AioContext` event-loop backend: fd handler registration, polling/waiting, dispatch, adaptive userspace polling, and backend selection (`poll`/`epoll`/`io_uring`).
- **Important symbols/config:** `AioHandler` lifecycle (`aio_set_fd_handler`, `aio_remove_fd_handler`), poll state (`poll_ns`, `poll_max_ns`, `poll_grow/shrink/weight`, `POLL_IDLE_INTERVAL_NS`), readiness queues (`aio_add_ready_handler`, `aio_dispatch_ready_handlers`), `aio_poll()` fast/slow paths, `ctx->fdmon_ops`, `aio_context_setup/destroy`.
- **Dependencies/integration:** Relies on `lockcnt`+RCU lists, `event_notifier`, BH/timer machinery (`aio_bh_poll`, `timerlistgroup_run_timers`), and fd monitor ops (`fdmon_poll_ops`, `fdmon_epoll_*`, optional `fdmon_io_uring_*`).
- **Risks/study notes:** Concurrency is subtle (deleted-handler deferred free, nested list walks, memory barriers around `notify_me/notified`). Adaptive poll tuning and poll-mode transitions are latency-critical; starvation/idle-handler behavior differs by fd monitor capabilities.

### `sources/virtualization-containers/qemu/util/aio-posix.h`
- **Purpose:** Internal POSIX AIO declarations shared by fd-monitor backends.
- **Important symbols/config:** `struct AioHandler` fields for fd events, poll callbacks, deletion/ready/poll list links, per-handler poll timing; `fdmon_*` APIs and `fdmon_poll_ops`.
- **Dependencies/integration:** Couples `qemu/aio.h` with backend-specific monitors (`epoll`, `io_uring`, fallback poll).
- **Risks/study notes:** Struct layout/fields are cross-file contract; misuse of list membership flags (`node_deleted`, `node_poll`) can break lifecycle guarantees.

### `sources/virtualization-containers/qemu/util/aio-wait.c`
- **Purpose:** Global wait/kick helpers so `AIO_WAIT_WHILE` loops can be interrupted from other activity.
- **Important symbols/config:** `global_aio_wait.num_waiters`, `aio_wait_kick()`, `aio_wait_bh_oneshot()` + stack-local `AioWaitBHData`.
- **Dependencies/integration:** Uses BH scheduling on main `AioContext`; memory ordering comments define producer/waiter synchronization.
- **Risks/study notes:** Relies on correct barrier pairing; stack-local completion object is safe only because wait loop blocks until `done`.

### `sources/virtualization-containers/qemu/util/aio-win32.c`
- **Purpose:** Windows-specific `AioContext` implementation using `select()` + `WaitForMultipleObjects`.
- **Important symbols/config:** Local `AioHandler`, `aio_set_fd_handler` (socket-only), `aio_set_event_notifier`, `aio_prepare/pending/dispatch`, `aio_poll()` notify optimization.
- **Dependencies/integration:** Uses Winsock event selection (`qemu_socket_select_nofail`, `WSAEnumNetworkEvents`), `EventNotifier` handles, BH/timer paths from common async layer.
- **Risks/study notes:** No userspace polling feature parity (poll params rejected); handler deletion during traversal and socket-only assumptions are key behavior differences vs POSIX.

### `sources/virtualization-containers/qemu/util/aiocb.c`
- **Purpose:** Minimal allocator/refcount utilities for `BlockAIOCB`.
- **Important symbols/config:** `qemu_aio_get`, `qemu_aio_ref`, `qemu_aio_unref`; `AIOCBInfo.aiocb_size`.
- **Dependencies/integration:** Used by block drivers’ async request objects.
- **Risks/study notes:** Non-atomic refcount; expected to be used under higher-level serialization.

### `sources/virtualization-containers/qemu/util/async.c`
- **Purpose:** Core async framework: BH scheduling/execution, timeout computation, `AioContext` lifecycle, notifier semantics, coroutine scheduling into AIO contexts.
- **Important symbols/config:** BH flags (`BH_PENDING/SCHEDULED/DELETED/ONESHOT/IDLE`), `aio_bh_poll`, `aio_compute_timeout`, `aio_notify/aio_notify_accept`, `aio_context_new/finalize`, `aio_co_schedule/aio_co_enter`.
- **Dependencies/integration:** Glib `GSource` hooks (`prepare/check/dispatch/finalize`), thread pool + optional Linux AIO, timerlistgroup, event notifier, coroutine core/TLS.
- **Risks/study notes:** Heavy memory-ordering contracts (`notify_me/notified`, atomic list moves); BH leak at finalize aborts intentionally. This file is central for reasoning about cross-thread wakeups and coroutine handoff safety.

### `sources/virtualization-containers/qemu/util/base64.c`
- **Purpose:** Safe base64 decode wrapper with QEMU-style errors.
- **Important symbols/config:** `qbase64_decode`, allowed charset includes `=\n`, explicit NUL-termination/embedded-NUL checks.
- **Dependencies/integration:** GLib `g_base64_decode`, QAPI `Error`.
- **Risks/study notes:** `in_len` API uses sentinel `-1` via `size_t`; callers must pass correctly to avoid confusion.

### `sources/virtualization-containers/qemu/util/bitmap.c`
- **Purpose:** Generic bitmap operations (set logic, atomic variants, counting, endian conversion, shifted copies).
- **Important symbols/config:** `slow_bitmap_*` helpers, `bitmap_set/clear`, `bitmap_test_and_clear(_atomic)`, `bitmap_find_next_zero_area`, `bitmap_copy_with_{src,dst}_offset`.
- **Dependencies/integration:** `bitops`, `atomic`, endian helpers; broadly reused by subsystems needing bitset state.
- **Risks/study notes:** Correct masking of partial last word is critical; atomic vs non-atomic APIs have different ordering/visibility guarantees.

### `sources/virtualization-containers/qemu/util/bitops.c`
- **Purpose:** Bit scanning primitives (`find_next_bit/zero_bit`, `find_last_bit`).
- **Important symbols/config:** Word-chunk scanning with `ctzl/clzl`, offset/size masking logic.
- **Dependencies/integration:** Backend for bitmap and many feature masks.
- **Risks/study notes:** Boundary handling for partial words and offsets is the main correctness hotspot.

### `sources/virtualization-containers/qemu/util/block-helpers.c`
- **Purpose:** Validation helper for block-size properties.
- **Important symbols/config:** `check_block_size()` enforces power-of-two and `[MIN_BLOCK_SIZE, MAX_BLOCK_SIZE]`.
- **Dependencies/integration:** QAPI error reporting; used by block option parsing/validation.
- **Risks/study notes:** `0` is treated as “unset”, not invalid.

### `sources/virtualization-containers/qemu/util/block-helpers.h`
- **Purpose:** Constants and prototype for block-size validation.
- **Important symbols/config:** `MIN_BLOCK_SIZE=512`, `MAX_BLOCK_SIZE=2*MiB`, string forms for UI/messages.
- **Dependencies/integration:** Pulls `qemu/units.h` for `MiB`.
- **Risks/study notes:** Limits encode policy; changing them affects CLI/API compatibility.

### `sources/virtualization-containers/qemu/util/buffer.c`
- **Purpose:** Dynamic byte buffer utility with growth/shrink heuristics.
- **Important symbols/config:** `buffer_reserve/append/advance/reset/move`, capacity policy (`pow2ceil`, min sizes), exponential-smoothed `avg_size` shrink logic.
- **Dependencies/integration:** Used by I/O/data-path components; emits tracepoints on resize/move/free.
- **Risks/study notes:** `buffer_append` assumes prior reserve; shrink policy is intentionally conservative to avoid realloc churn.

### `sources/virtualization-containers/qemu/util/bufferiszero.c`
- **Purpose:** Fast “all-zero buffer” detection with architecture-specific acceleration.
- **Important symbols/config:** size-split fast paths (`<256`, `>=256`), sample precheck (`buffer_is_zero_sample3`), runtime accel selection (`best_accel`, `accel_table`).
- **Dependencies/integration:** Includes generated/host-specific `host/bufferiszero.c.inc`, CPU feature probing.
- **Risks/study notes:** Must handle unaligned ends safely; accel fallback testing path (`test_buffer_is_zero_next_accel`) is useful for verification.

### `sources/virtualization-containers/qemu/util/cacheflush.c`
- **Purpose:** Detect cache-line sizes and provide cross-arch instruction/data cache flush routine for JIT/self-modifying code paths.
- **Important symbols/config:** global line sizes/log2 values, constructor `init_cache_info`, arch-specific `flush_idcache_range`.
- **Dependencies/integration:** OS probes (`sysconf/sysctl/GetLogicalProcessorInformation`), auxv/arch regs (`CTR_EL0`), host atomics/bitops.
- **Risks/study notes:** Flush correctness is architecture-sensitive; fallback assumptions (e.g., 64-byte lines) trade portability vs precision.

### `sources/virtualization-containers/qemu/util/chardev_open.c`
- **Purpose:** Robustly open/validate character device nodes.
- **Important symbols/config:** `open_cdev_internal` checks `S_ISCHR` and optional `st_rdev`; fallback `/dev/char/major:minor` path.
- **Dependencies/integration:** Used where secure device-node matching is required.
- **Risks/study notes:** Assumes udev-managed `/dev/char` for robust fallback.

### `sources/virtualization-containers/qemu/util/compatfd.c`
- **Purpose:** Compatibility layer for `signalfd` where unavailable.
- **Important symbols/config:** `qemu_signalfd()` prefers native `signalfd`, else spawns detached `sigwait` thread writing `qemu_signalfd_siginfo` to pipe.
- **Dependencies/integration:** Threading + pipe I/O; consumed by signal handling paths expecting fd semantics.
- **Risks/study notes:** Compatibility mode creates background thread lifecycle tied to process; write failures terminate helper thread.

### `sources/virtualization-containers/qemu/util/coroutine-sigaltstack.c`
- **Purpose:** Coroutine backend that bootstraps coroutine stacks via `sigaltstack` + `SIGUSR2` trampoline.
- **Important symbols/config:** `CoroutineSigAltStack`, per-thread `CoroutineThreadState`, `coroutine_trampoline/bootstrap`, `qemu_coroutine_switch` via `sigsetjmp/siglongjmp`.
- **Dependencies/integration:** pthread TLS key/cleanup, stack alloc helpers, coroutine core API.
- **Risks/study notes:** Process-global signal handler manipulation protected by mutex; delicate signal-mask/altstack sequencing makes this backend high-risk to modify.

### `sources/virtualization-containers/qemu/util/coroutine-ucontext.c`
- **Purpose:** Coroutine backend using `ucontext` for stack creation and `sigsetjmp/siglongjmp` for fast switching.
- **Important symbols/config:** `CoroutineUContext`, TLS `current/leader`, sanitizer/TSan fiber hooks, `coroutine_trampoline`, noinline `qemu_coroutine_switch`.
- **Dependencies/integration:** Optional ASan/TSan/Valgrind/SafeStack integrations; shared coroutine API contract.
- **Risks/study notes:** Sanitizer fiber transitions must stay paired; compiler optimization constraints (noinline/always_inline) are correctness-related, not cosmetic.

### `sources/virtualization-containers/qemu/util/coroutine-wasm.c`
- **Purpose:** Emscripten fiber-based coroutine backend.
- **Important symbols/config:** `CoroutineEmscripten` with native + asyncify stacks, `emscripten_fiber_init/swap`, TLS `current/leader`.
- **Dependencies/integration:** WASM runtime fiber API.
- **Risks/study notes:** Leader fiber initialization-from-current-context is one-time and required for correct main-context switching.

### `sources/virtualization-containers/qemu/util/coroutine-windows.c`
- **Purpose:** Windows fiber coroutine backend.
- **Important symbols/config:** `CoroutineWin32`, `CreateFiber/SwitchToFiber/DeleteFiber`, TLS `leader/current`, noinline switch.
- **Dependencies/integration:** Win32 fiber APIs.
- **Risks/study notes:** Thread must be converted (`ConvertThreadToFiber`) before participation; switching assumptions mirror other backends’ caller/callee contract.

### `sources/virtualization-containers/qemu/util/cpuinfo-aarch64.c`
- **Purpose:** Runtime host feature detection for AArch64 and cache in global `cpuinfo`.
- **Important symbols/config:** detects `LSE/LSE2/AES/PMULL/BTI` via auxv/sysctl/OpenBSD sysctl; constructor `cpuinfo_init`.
- **Dependencies/integration:** `host/cpuinfo.h` capability flags consumed by optimized code paths.
- **Risks/study notes:** Multi-OS detection matrix; unknown sysctl keys on older kernels are expected and handled.

### `sources/virtualization-containers/qemu/util/cpuinfo-i386.c`
- **Purpose:** x86 host feature detection via CPUID/XGETBV.
- **Important symbols/config:** flags for SSE2/OSXSAVE/MOVBE/POPCNT/PCLMUL/AES/AVX*/BMI*/GFNI/LZCNT and atomic 16-byte move guarantees.
- **Dependencies/integration:** `qemu/cpuid.h`, `host/cpuinfo.h`; informs dispatch of vectorized/atomic-sensitive routines.
- **Risks/study notes:** AVX/AVX512 gated by OSXSAVE+XCR0 checks; vendor-specific atomicity logic is subtle and easy to regress.

### `sources/virtualization-containers/qemu/util/cpuinfo-loongarch.c`
- **Purpose:** LoongArch feature discovery from auxv.
- **Important symbols/config:** sets `CPUINFO_LSX` and `CPUINFO_LASX`.
- **Dependencies/integration:** `AT_HWCAP` + `<asm/hwcap.h>`.
- **Risks/study notes:** Straightforward; mostly a platform capability bridge.

### `sources/virtualization-containers/qemu/util/cpuinfo-ppc.c`
- **Purpose:** PPC host feature detection with version and vector/crypto capability mapping.
- **Important symbols/config:** monotonic arch version flags (`V2_06`..`V3_1`), `ISEL`, `ALTIVEC/VSX/CRYPTO`.
- **Dependencies/integration:** auxv fields `AT_HWCAP/HWCAP2`.
- **Risks/study notes:** Version implication chain must remain consistent with PPC ISA guarantees.

### `sources/virtualization-containers/qemu/util/cpuinfo-riscv.c`
- **Purpose:** RISC-V host feature probing (compile-time, hwprobe syscall, SIGILL fallback), plus vector length caching.
- **Important symbols/config:** `CPUINFO_ZBA/ZBB/ZBS/ZICOND/ZVE64X`, `riscv_lg2_vlenb`, `sigill_handler` PC skip.
- **Dependencies/integration:** optional `riscv_hwprobe` syscall, signal handling, inline probe instructions.
- **Risks/study notes:** SIGILL probing is invasive and OS-ABI specific; handler must correctly advance PC to avoid loops/crashes.

### `sources/virtualization-containers/qemu/util/crc-ccitt.c`
- **Purpose:** CRC16-CCITT lookup tables and incremental update functions.
- **Important symbols/config:** `crc_ccitt_table`, `crc_ccitt_false_table`, `crc_ccitt`, `crc_ccitt_false`.
- **Dependencies/integration:** Generic checksum utility used by protocol/storage code.
- **Risks/study notes:** Table constants are correctness-critical; algorithm variants must not be mixed.

### `sources/virtualization-containers/qemu/util/crc32.c`
- **Purpose:** Export canonical CRC-32 lookup table (reversed poly `0xEDB88320`).
- **Important symbols/config:** `crc32_table[256]`.
- **Dependencies/integration:** Shared by CRC32 routines elsewhere.
- **Risks/study notes:** Data-only file; accidental edits silently corrupt checksums.

### `sources/virtualization-containers/qemu/util/crc32c.c`
- **Purpose:** CRC32C (Castagnoli) table and compute helpers, including iovec accumulation.
- **Important symbols/config:** `crc32c_table`, `crc32c`, `iov_crc32c`.
- **Dependencies/integration:** Used where CRC32C is required (storage/network formats).
- **Risks/study notes:** Complement (`^0xffffffff`) handling across chunked updates is intentional; easy place for off-by-one XOR mistakes.

### `sources/virtualization-containers/qemu/util/cutils.c`
- **Purpose:** Broad utility layer: string helpers, robust numeric parsing, size parsing/formatting, path relocation, executable directory discovery, misc encoders.
- **Important symbols/config:** `qemu_strto*` wrappers, `parse_uint`, `qemu_strtosz*`, `size_to_str/freq_to_str`, `qemu_init_exec_dir`, `get_relocated_path`.
- **Dependencies/integration:** Core helper dependency for CLI parsing, config loading, platform path handling.
- **Risks/study notes:** Parsing semantics are intentionally strict and nuanced (fractional size rules, negative handling, overflow behavior); relocation logic depends on `CONFIG_PREFIX/BINDIR` invariants.

### `sources/virtualization-containers/qemu/util/datadir.c`
- **Purpose:** Firmware/keymap/DTB search-path management and lookup.
- **Important symbols/config:** static `data_dir[]`, `qemu_find_file`, `qemu_add_data_dir`, default path initialization via `get_relocated_path`.
- **Dependencies/integration:** Consumed by machine/device setup when loading BIOS/DTB/keymaps.
- **Risks/study notes:** Fixed-size directory list (16 entries) silently ignores extras; search order affects runtime behavior.

### `sources/virtualization-containers/qemu/util/dbus.c`
- **Purpose:** Small helper to fetch queued D-Bus owners for a service name.
- **Important symbols/config:** `qemu_dbus_get_queued_owners`, sync proxy call to `org.freedesktop.DBus.ListQueuedOwners`.
- **Dependencies/integration:** GLib GDBus and QAPI `Error`.
- **Risks/study notes:** Handles `NAME_HAS_NO_OWNER` specially (returns empty list), other DBus failures propagate detailed error.

### `sources/virtualization-containers/qemu/util/defer-call.c`
- **Purpose:** Thread-local deferred-call batching API for coalescing repeated `(fn, opaque)` calls within begin/end scopes.
- **Important symbols/config:** `defer_call`, `defer_call_begin`, `defer_call_end`, per-thread `nesting_level` and `GArray` dedup by raw struct compare.
- **Dependencies/integration:** TLS via coroutine-TLS macros; thread-exit cleanup via notifier.
- **Risks/study notes:** Caller must keep `opaque` alive until flush; dedup is pointer-equality only (no semantic merge).

### `sources/virtualization-containers/qemu/util/drm.c`
- **Purpose:** Open DRM render node, optionally auto-discovering first `/dev/dri/renderD*`.
- **Important symbols/config:** `qemu_drm_rendernode_open`, nonblocking CLOEXEC open, `fstat` type check.
- **Dependencies/integration:** Used by graphics/virgl paths needing render node fd.
- **Risks/study notes:** Discovery chooses first matching node; no GPU capability ranking/filtering here.

### `sources/virtualization-containers/qemu/util/envlist.c`
- **Purpose:** Mutable environment variable list abstraction with conversion to `environ`-style array.
- **Important symbols/config:** `envlist_create/free/setenv/unsetenv/to_environ`, internal `QLIST` with count.
- **Dependencies/integration:** Used by process spawning/configuration flows.
- **Risks/study notes:** `unsetenv` key match uses prefix length only (no explicit `'='` boundary check), which can remove unintended keys sharing prefix.

### `sources/virtualization-containers/qemu/util/error-report.c`
- **Purpose:** User-visible reporting pipeline (error/warn/info), location stack handling, monitor vs stderr routing, glib log integration.
- **Important symbols/config:** `vreport`, `error_report/warn_report/info_report`, `loc_*` APIs, timestamp and guest-name toggles.
- **Dependencies/integration:** Integrates with HMP/QMP monitor behavior and global glib log handler.
- **Risks/study notes:** Output destination changes under QMP (`stderr` fallback) are intentional; location stack misuse can produce misleading diagnostics.

### `sources/virtualization-containers/qemu/util/error.c`
- **Purpose:** QAPI `Error` object creation, propagation, formatting, fatal/abort semantics.
- **Important symbols/config:** `error_set*`, `error_propagate*`, `error_report_err`, globals `error_abort`/`error_fatal`, hint support.
- **Dependencies/integration:** Core error plumbing for nearly all subsystems.
- **Risks/study notes:** `errp` contract (`*errp == NULL` precondition) is strict; special sinks (`error_abort`, `error_fatal`) change control flow (abort/exit).

### `sources/virtualization-containers/qemu/util/event.c`
- **Purpose:** Cross-platform event primitive with reset/set/wait semantics, optimized via futex when available.
- **Important symbols/config:** state machine `EV_SET/EV_FREE/EV_BUSY`, `qemu_event_set/reset/wait`, futex vs pthread paths.
- **Dependencies/integration:** Foundation primitive for thread synchronization elsewhere.
- **Risks/study notes:** Correctness depends on documented memory barriers and allowed transitions; futex and non-futex semantics intentionally differ internally but preserve external contract.

### `sources/virtualization-containers/qemu/util/event_notifier-posix.c`
- **Purpose:** POSIX event notifier abstraction over `eventfd` with pipe fallback.
- **Important symbols/config:** `event_notifier_init(_fd)/cleanup/get_fd/set/test_and_clear`.
- **Dependencies/integration:** Used by AIO wakeups and cross-thread notifications.
- **Risks/study notes:** Nonblocking semantics treat `EAGAIN` on set as benign; fallback path must maintain both pipe ends and cleanup ordering.

### `sources/virtualization-containers/qemu/util/event_notifier-win32.c`
- **Purpose:** Windows event notifier implementation via manual-reset event objects.
- **Important symbols/config:** `CreateEvent`, `SetEvent`, `WaitForSingleObject` + `ResetEvent`.
- **Dependencies/integration:** Windows AIO/event-loop notification backend.
- **Risks/study notes:** Simpler than POSIX backend; correctness depends on manual-reset behavior and explicit clear in `test_and_clear`.

### `sources/virtualization-containers/qemu/util/fdmon-epoll.c`
- **Purpose:** `epoll` fd-monitor backend and dynamic upgrade path from poll backend.
- **Important symbols/config:** `EPOLL_ENABLE_THRESHOLD`, `fdmon_epoll_try_upgrade`, `fdmon_epoll_update/wait/disable`, `fdmon_epoll_ops`.
- **Dependencies/integration:** Plugged into `AioContext.fdmon_ops`; interacts with handler list under `list_lock`.
- **Risks/study notes:** Upgrade requires lock-state preconditions (`qemu_lockcnt_dec_if_lock`); epoll_ctl failure downgrades backend, so callers must tolerate backend switching at runtime.

