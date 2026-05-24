# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sysconf-pthread_stack_min.h

Source group: `group-003060-b70c922ace52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/shmctl.c`
- **Purpose:** Full Linux `shmctl` wrapper with ABI/time64 translation and symbol-version compatibility.
- **Key symbols/config/deps:** `__shmctl64`, `__shmctl`, `shmctl_syscall`, `__IPC_TIME64`, `IPC_CTL_NEED_TRANSLATION`, `__ASSUME_*` feature macros, `versioned_symbol/compat_symbol`, `struct_kernel_shmid64_ds`.
- **Integration/risk/study:** Critical SysV IPC boundary layer; risks are mode/time field truncation and compat command handling (`__IPC_64` masking). Study command-switch paths and old symbol behavior (`GLIBC_2_0`, `GLIBC_2_2`, `GLIBC_2_31`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/shmdt.c`
- **Purpose:** Thin wrapper for `shmdt`.
- **Key symbols/config/deps:** `INLINE_SYSCALL_CALL`, `IPCOP_shmdt`, `__ASSUME_DIRECT_SYSVIPC_SYSCALLS`.
- **Integration/risk/study:** Architecture/kernel-feature dispatch only; low logic risk.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/shmget.c`
- **Purpose:** Thin wrapper for `shmget`.
- **Key symbols/config/deps:** direct syscall vs `ipc` multiplexer; `IPCOP_shmget`.
- **Integration/risk/study:** Straight plumbing; verify argument ordering matches kernel ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/shutdown.c`
- **Purpose:** `shutdown` wrapper with socketcall fallback.
- **Key symbols/config/deps:** `__shutdown`, `SOCKETCALL(shutdown,...)`, `__ASSUME_SHUTDOWN_SYSCALL`, `weak_alias`.
- **Integration/risk/study:** Supports old architectures using `socketcall`; risk is fallback path divergence.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/siglist-compat.h`
- **Purpose:** Builds versioned compatibility signal-name tables.
- **Key symbols/config/deps:** `DEFINE_COMPAT_SIGLIST`, `SHLIB_COMPAT`, `_NSIG` from `bits/signum-generic.h`.
- **Integration/risk/study:** ABI compatibility data; risk if `_NSIG`/version ranges mismatch historical expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/signalfd.c`
- **Purpose:** Implements `signalfd` via `signalfd4`.
- **Key symbols/config/deps:** passes `__NSIG_BYTES`; depends on signal-set layout (`sigsetops.h`).
- **Integration/risk/study:** Correct mask-size passing is key for ABI correctness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigpending.c`
- **Purpose:** `sigpending` wrapper using `rt_sigpending`.
- **Key symbols/config/deps:** `__NSIG_BYTES`.
- **Integration/risk/study:** Simple syscall bridge; correctness tied to signal-set size constant.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigprocmask.c`
- **Purpose:** Public `sigprocmask` routed through pthread-aware mask API.
- **Key symbols/config/deps:** `__pthread_sigmask`, errno mapping from pthread error code.
- **Integration/risk/study:** Ensures NPTL semantics (internal signals); risk if bypassed.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigqueue.c`
- **Purpose:** User-space construction of `siginfo_t` for queued signal delivery.
- **Key symbols/config/deps:** `__sigqueue`, `rt_sigqueueinfo`, sets `si_code=SI_QUEUE`, caller pid/uid.
- **Integration/risk/study:** Clears structure to avoid stack disclosure; security-sensitive pattern.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigreturn.c`
- **Purpose:** Reuses generic `signal/sigreturn.c`; documents syscall is not directly callable.
- **Key symbols/config/deps:** include-only shim.
- **Integration/risk/study:** Pure integration redirect.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigset-cvt-mask.h`
- **Purpose:** Legacy conversion helpers between old `int` mask and `sigset_t`.
- **Key symbols/config/deps:** `sigset_set_old_mask`, `sigset_get_old_mask`, `_SIGSET_NWORDS`.
- **Integration/risk/study:** Compatibility-only; risk is stale assumptions on word count.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigsetops.h`
- **Purpose:** Core low-level `sigset_t` operations/macros for Linux.
- **Key symbols/config/deps:** `__sigmask`, `__sigword`, `__NSIG_WORDS`, `__NSIG_BYTES`, set algebra helpers.
- **Integration/risk/study:** Foundational header used across signal syscalls; off-by-one/word-size bugs here are systemic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigstack.c`
- **Purpose:** Emulates obsolete `sigstack` through `sigaltstack`.
- **Key symbols/config/deps:** maps `sigstack` struct to `stack_t`; warning via `link_warning`.
- **Integration/risk/study:** Intentionally lossy (`ss_size` guessed); known-danger legacy API.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigsuspend.c`
- **Purpose:** Cancellable `sigsuspend` wrapper.
- **Key symbols/config/deps:** `SYSCALL_CANCEL(rt_sigsuspend, ...)`, aliases `__libc_sigsuspend`.
- **Integration/risk/study:** Must be cancellation-safe for pthread behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigtimedwait.c`
- **Purpose:** Time64-aware `sigtimedwait` with fallback and `SI_TKILL` normalization.
- **Key symbols/config/deps:** `__sigtimedwait64`, `__ASSUME_TIME64_SYSCALLS`, ENOSYS/EOVERFLOW paths, 32↔64 timespec conversion.
- **Integration/risk/study:** Subtle Y2038 + errno behavior; check fallback semantics and post-processing of `si_code`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigwait.c`
- **Purpose:** POSIX `sigwait` implemented via `__sigtimedwait`.
- **Key symbols/config/deps:** retries on `EINTR`, returns errno value (not `-1`) per API.
- **Integration/risk/study:** Behavior contract differs from syscall-style wrappers; easy to misuse in callers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sigwaitinfo.c`
- **Purpose:** `sigwaitinfo` thin wrapper over `__sigtimedwait(..., NULL timeout)`.
- **Key symbols/config/deps:** aliasing to `__libc_sigwaitinfo`.
- **Integration/risk/study:** Delegates all complexity to timedwait path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/single-thread.h`
- **Purpose:** Defines fast single-thread detection macro.
- **Key symbols/config/deps:** `SINGLE_THREAD_P`, `THREAD_GETMEM(...multiple_threads)`, optional `SINGLE_THREAD_BY_GLOBAL`.
- **Integration/risk/study:** Performance-critical for cancellation/atomic fast paths; ABI-dependent semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sizes.h`
- **Purpose:** Platform size string metadata.
- **Key symbols/config/deps:** `PTR_SIZE_STR "4"`.
- **Integration/risk/study:** Build/config metadata; indicates 32-bit variant.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/socket-constants-time64.h`
- **Purpose:** Defines old/new `SO_*` constants needed by time64 socket compat code.
- **Key symbols/config/deps:** `COMPAT_SO_RCVTIMEO_{OLD,NEW}`, timestamp variants.
- **Integration/risk/study:** Hardcoded constants guard against older kernel headers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/socket.c`
- **Purpose:** `socket` wrapper with socketcall fallback.
- **Key symbols/config/deps:** `__socket`, `__ASSUME_SOCKET_SYSCALL`, `SOCKETCALL(socket,...)`.
- **Integration/risk/study:** Legacy arch compatibility path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/socketcall.h`
- **Purpose:** Infrastructure macros/constants for multiplexed `socketcall` ABI.
- **Key symbols/config/deps:** `SOCKOP_*`, variadic dispatcher macros, `SOCKETCALL` and cancellable variants.
- **Integration/risk/study:** Shared by many wrappers; vararg macro correctness is critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/socketpair.c`
- **Purpose:** `socketpair` wrapper with fallback.
- **Key symbols/config/deps:** direct syscall vs `SOCKETCALL(socketpair,...)`.
- **Integration/risk/study:** Simple glue; pointer passing (`sv`) correctness matters.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/spawn_int_def.h`
- **Purpose:** Linux-specific spawn internal capability flags.
- **Key symbols/config/deps:** `__SPAWN_SUPPORT_CLOSEFROM 1`.
- **Integration/risk/study:** Enables `/proc/self/fd`-based closefrom implementation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/spawnattr_getcgroup_np.c`
- **Purpose:** Getter for non-portable spawn cgroup attribute.
- **Key symbols/config/deps:** reads `attr->__cgroup`.
- **Integration/risk/study:** Pure struct accessor; no validation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/spawnattr_setcgroup_np.c`
- **Purpose:** Setter for non-portable spawn cgroup attribute.
- **Key symbols/config/deps:** writes `attr->__cgroup`.
- **Integration/risk/study:** API allows raw int; validation deferred to spawn path/kernel.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/spawni.c`
- **Purpose:** Main Linux `posix_spawn{p}` engine using `clone/clone3` + `CLONE_VM|CLONE_VFORK`.
- **Key symbols/config/deps:** `__spawni_child`, `__spawnix`, `maybe_script_execute`, file-action dispatch, `close_range` fallback, pidfd support, signal-safety logic, cancellation disable, `__abort_lock`.
- **Integration/risk/study:** High-risk core process-creation path; sensitive to signal disposition resets, shared-VM error propagation (`args.err`), stack sizing, clone3 fallback behavior, and cgroup/pidfd feature detection.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/speed.c`
- **Purpose:** Termios speed conversion/canonicalization and exported `cf*speed` APIs.
- **Key symbols/config/deps:** `___cbaud_to_speed`, `___speed_to_cbaud`, `___termios2_canonicalize_speeds`, `_TERMIOS_OLD_COMPAT`, symbol versioning.
- **Integration/risk/study:** Complex cross-arch `CBAUD/CBAUDEX` mapping; regressions here affect tty utilities and ABI compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/splice.c`
- **Purpose:** Cancellable `splice` wrapper.
- **Key symbols/config/deps:** `SYSCALL_CANCEL(splice, ...)`.
- **Integration/risk/study:** Minimal logic; cancellation semantics are the key integration aspect.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/startup.h`
- **Purpose:** Static-startup fatal path helper writing constant message then exiting.
- **Key symbols/config/deps:** `_startup_fatal`, `INTERNAL_SYSCALL_CALL(write/exit_group)`, compile-time `__builtin_strlen` check.
- **Integration/risk/study:** Early-boot robustness utility; avoids libc runtime dependencies.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/stat.c`
- **Purpose:** `stat` implemented via `fstatat`.
- **Key symbols/config/deps:** enabled when `!XSTAT_IS_XSTAT64`.
- **Integration/risk/study:** Centralizes path-stat implementation; low risk.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/stat64.c`
- **Purpose:** `stat64`/`stat` time64-aware wrappers and alias wiring.
- **Key symbols/config/deps:** `__stat64_time64`, `__cp_stat64_t64_stat64`, `XSTAT_IS_XSTAT64`, symbol aliases.
- **Integration/risk/study:** ABI bridge for `time_t` transition; overflow/conversion correctness is key.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/stat_t64_cp.c`
- **Purpose:** Converts internal 64-bit-time `struct stat` to legacy `stat64`.
- **Key symbols/config/deps:** `in_time_t_range` checks, `valid_timespec64_to_timespec`, sets `EOVERFLOW`.
- **Integration/risk/study:** Data-loss guardrail for 32-bit `time_t` ABIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/stat_t64_cp.h`
- **Purpose:** Declaration of stat time64 conversion helper.
- **Key symbols/config/deps:** `__cp_stat64_t64_stat64` hidden symbol.
- **Integration/risk/study:** Internal API contract used by `stat64.c`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/statfs.c`
- **Purpose:** `statfs` wrapper using `statfs64` then narrowing fields.
- **Key symbols/config/deps:** overflow checks on block/file counters; `STATFS_IS_STATFS64`.
- **Integration/risk/study:** Prevents silent truncation; sets `EOVERFLOW`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/statfs64.c`
- **Purpose:** `statfs64` direct syscall wrapper with `statfs` fallback.
- **Key symbols/config/deps:** `__NR_statfs64` conditional, aliasing when `STATFS_IS_STATFS64`.
- **Integration/risk/study:** Compatibility shim for kernel syscall availability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/statvfs.c`
- **Purpose:** Implements `statvfs` using `statfs` + conversion helper.
- **Key symbols/config/deps:** `__internal_statvfs`.
- **Integration/risk/study:** Conversion-layer correctness depends on `internal_statvfs`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/statvfs64.c`
- **Purpose:** Implements `statvfs64` using `statfs64`.
- **Key symbols/config/deps:** `__internal_statvfs64`, aliases for `STATFS_IS_STATFS64`.
- **Integration/risk/study:** Same as above with 64-bit structs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/statx.c`
- **Purpose:** `statx` wrapper with fallback emulation when syscall missing.
- **Key symbols/config/deps:** includes `statx_generic.c`; ENOSYS fallback unless `__ASSUME_STATX`.
- **Integration/risk/study:** Preserves behavior on older kernels; fallback completeness is important.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/statx_cp.c`
- **Purpose:** Converts `struct statx` to `stat64` when old stat syscalls unavailable.
- **Key symbols/config/deps:** `__cp_stat64_statx`; manual device-number assembly.
- **Integration/risk/study:** Potential mismatch with kernel `makedev` encoding if assumptions drift.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/statx_cp.h`
- **Purpose:** Declares statx conversion helpers.
- **Key symbols/config/deps:** `__cp_stat64_statx`, `__cp_stat64_t64_statx`.
- **Integration/risk/study:** Internal interface boundary.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/struct_kernel_msqid64_ds.h`
- **Purpose:** Defines kernel-layout-compatible `msqid64_ds` analogue.
- **Key symbols/config/deps:** split high/low time fields.
- **Integration/risk/study:** Used for 32-bit + 64-bit-time translations in SysV message queues.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/struct_kernel_semid64_ds.h`
- **Purpose:** Kernel-layout analogue for `semid64_ds`.
- **Key symbols/config/deps:** time high parts and padding fields.
- **Integration/risk/study:** ABI packing must match kernel exactly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/struct_kernel_shmid64_ds.h`
- **Purpose:** Kernel-layout analogue for `shmid64_ds`.
- **Key symbols/config/deps:** split time fields and padding.
- **Integration/risk/study:** Used by `shmctl` translation code; layout errors are catastrophic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/struct_stat_time64.h`
- **Purpose:** Defines internal `__stat64_t64` when `__TIMESIZE != 64`.
- **Key symbols/config/deps:** includes `bits/struct_stat_time64_helper.h`.
- **Integration/risk/study:** Core type for time64 conversion pipeline.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/symlink.c`
- **Purpose:** `symlink` wrapper with `symlinkat` fallback.
- **Key symbols/config/deps:** `__NR_symlink` conditional; uses `AT_FDCWD`.
- **Integration/risk/study:** Simple compatibility path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sync_file_range.c`
- **Purpose:** Wrapper for `sync_file_range{,2}` variants.
- **Key symbols/config/deps:** syscall-selection macros and 64-bit offset argument macros.
- **Integration/risk/study:** Arch ABI for 64-bit args is subtle; missing final `#else` means build assumes one syscall exists.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/syscall-names.list`
- **Purpose:** Alphabetical canonical syscall-name inventory (current to Linux 6.17).
- **Key symbols/config/deps:** `kernel 6.17` marker; consumed by generation/check tooling.
- **Integration/risk/study:** Ordering and completeness are build-time contract; drift causes tooling failures.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/syscall.c`
- **Purpose:** Generic variadic `syscall(2)` implementation.
- **Key symbols/config/deps:** pulls up to 6 args, uses `INTERNAL_SYSCALL_NCS_CALL`, maps negative errno.
- **Integration/risk/study:** Fundamental escape hatch API; only supports 6 args here (arch may extend via macros).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/syscall_cancel.c`
- **Purpose:** Reference/generic cancellable-syscall bridge with labeled boundaries.
- **Key symbols/config/deps:** `__syscall_cancel_arch_{start,end}` labels, `CANCELED_BITMASK`, `__syscall_do_cancel`.
- **Integration/risk/study:** Marked bootstrap/reference (`#warning`); architecture ports should provide tuned/verified variants.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/syscalls.list`
- **Purpose:** Syscall wrapper generation manifest (file, caller, signature, symbol names, version aliases).
- **Key symbols/config/deps:** entries drive auto-generated wrappers and compat symbol exports.
- **Integration/risk/study:** High leverage metadata; signature mistakes propagate into ABI/API wrappers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sysconf-pthread_stack_min.h`
- **Purpose:** Computes `_SC_THREAD_STACK_MIN` runtime value.
- **Key symbols/config/deps:** uses `GLRO(dl_minsigstacksize)`, `PTHREAD_STACK_MIN`, asserts constants.
- **Integration/risk/study:** Conservative minimum excludes TLS-extra space intentionally.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sysconf-sigstksz.h`
- **Purpose:** Computes `_SC_SIGSTKSZ` based on runtime minimum signal stack.
- **Key symbols/config/deps:** `max(MINSIGSTKSZ, dl_minsigstacksize) * 4`, then max with `SIGSTKSZ`.
- **Integration/risk/study:** Runtime sizing heuristic tied to kernel-provided minimums.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sysconf.c`
- **Purpose:** Linux-specific `sysconf` overrides plus fallback to POSIX generic implementation.
- **Key symbols/config/deps:** special cases for `_SC_ARG_MAX`, signal stack sizes, `/proc` reads, `getrlimit`.
- **Integration/risk/study:** Mixes syscall/procfs-derived values; edge cases include proc parse failure and containerized limits.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sysctl.c`
- **Purpose:** Compatibility stub for removed `sysctl` API.
- **Key symbols/config/deps:** returns `ENOSYS`; compat symbols for old glibc versions.
- **Integration/risk/study:** ABI-preservation without functionality.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sysdep-cancel.h`
- **Purpose:** Linux include bridge for cancellation-related syscall macros.
- **Key symbols/config/deps:** currently just includes `sysdep.h`.
- **Integration/risk/study:** Placeholder hook for arch-specific cancel behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sysdep-vdso.h`
- **Purpose:** vDSO syscall helper macros with ENOSYS fallback and errno handling.
- **Key symbols/config/deps:** `INLINE_VSYSCALL`, `INTERNAL_VSYSCALL`, `GLRO(dl_vdso_*)`.
- **Integration/risk/study:** Performance-critical fast path; must preserve syscall error semantics exactly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sysdep.h`
- **Purpose:** Core Linux syscall/errno/marshalling macro definitions.
- **Key symbols/config/deps:** `INLINE_SYSCALL`, `INTERNAL_SYSCALL_ERROR_P`, `SYSCALL_LL{,64}`, alignment helpers.
- **Integration/risk/study:** Foundational ABI layer; mistakes affect most wrappers across architecture variants.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcdrain.c`
- **Purpose:** `tcdrain` via cancellable `ioctl(TCSBRK,1)`.
- **Key symbols/config/deps:** `SYSCALL_CANCEL(ioctl,...)`.
- **Integration/risk/study:** Uses Linux ioctl semantics for POSIX behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcflow.c`
- **Purpose:** `tcflow` wrapper around `ioctl(TCXONC)`.
- **Key symbols/config/deps:** `__ioctl`.
- **Integration/risk/study:** Thin wrapper, no extra validation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcflush.c`
- **Purpose:** `tcflush` wrapper around `ioctl(TCFLSH)`.
- **Key symbols/config/deps:** `__ioctl`.
- **Integration/risk/study:** Thin wrapper.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcgetattr.c`
- **Purpose:** Fetches termios via `TCGETS2` and converts kernel `termios2` to user `termios`.
- **Key symbols/config/deps:** `___termios2_canonicalize_speeds`, `copy_c_cc`, compat symbol handling for old termios.
- **Integration/risk/study:** Depends on speed canonicalization logic; compatibility struct-size assumptions are important.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcgetpgrp.c`
- **Purpose:** Reuses BSD implementation for `tcgetpgrp`.
- **Key symbols/config/deps:** include redirect to `sysdeps/unix/bsd/tcgetpgrp.c`.
- **Integration/risk/study:** Linux inherits shared BSD logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcsendbrk.c`
- **Purpose:** `tcsendbreak` with optional Linux `TCSBRKP` duration support.
- **Key symbols/config/deps:** `TCSBRK`, optional `TCSBRKP`, returns `EINVAL` if unsupported.
- **Integration/risk/study:** Duration semantics are implementation-defined; fallback is explicit.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcsetattr.c`
- **Purpose:** Converts user `termios` to kernel format and sets via `TCSETS{,2}` variants.
- **Key symbols/config/deps:** canonicalization, static-assert command spacing, `__ASSUME_TERMIOS2`, Alpha-specific guard for `__BOTHER`.
- **Integration/risk/study:** Highly compatibility-sensitive; wrong command selection can break/bug old kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tcsetpgrp.c`
- **Purpose:** Reuses BSD implementation for `tcsetpgrp`.
- **Key symbols/config/deps:** include redirect.
- **Integration/risk/study:** Shared cross-sysdeps implementation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tee.c`
- **Purpose:** Cancellable `tee` wrapper.
- **Key symbols/config/deps:** `SYSCALL_CANCEL(tee, ...)`.
- **Integration/risk/study:** Minimal.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/telldir.c`
- **Purpose:** Returns current DIR stream offset safely.
- **Key symbols/config/deps:** `dirp->filepos` protected by `dirp->lock`.
- **Integration/risk/study:** Thread-safe accessor for directory iteration state.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/termios_arch.h`
- **Purpose:** Linux generic termios architecture constants.
- **Key symbols/config/deps:** `_TERMIOS2_NCCS`, `_HAVE_STRUCT_OLD_TERMIOS`.
- **Integration/risk/study:** Affects struct conversion logic and compatibility compilation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/termios_internals.h`
- **Purpose:** Internal termios helpers and compatibility type setup.
- **Key symbols/config/deps:** `_TERMIOS_OLD_COMPAT`, `copy_c_cc`, `cbaud/cibaud`, declarations for speed conversion.
- **Integration/risk/study:** Shared internal contract used by `tcgetattr/tcsetattr/speed.c`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/test-errno-linux.c`
- **Purpose:** Validates wrappers set correct `errno` on expected failures.
- **Key symbols/config/deps:** `test_wrp*` macros, curated failing syscall cases, tolerant multi-error expectations where kernel behavior varies.
- **Integration/risk/study:** Regression net for syscall wrapper errno semantics across kernels/configs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/thrd_priv.h`
- **Purpose:** C11 threads internal time64 symbol mapping/declarations.
- **Key symbols/config/deps:** aliases when `__TIMESIZE==64`; hidden prototypes otherwise.
- **Integration/risk/study:** Bridges C11 thread APIs with Y2038-capable internals.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/thrd_sleep.c`
- **Purpose:** Implements C11 `thrd_sleep` with time64 support.
- **Key symbols/config/deps:** `__thrd_sleep64` uses `__clock_nanosleep_time64`; return mapping `0/-1/-2`.
- **Integration/risk/study:** API-specific return semantics differ from errno style.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/time-clockid.h`
- **Purpose:** Selects clock source for `time()` emulation.
- **Key symbols/config/deps:** `TIME_CLOCK_GETTIME_CLOCKID CLOCK_REALTIME_COARSE`.
- **Integration/risk/study:** Prefers coarse clock to mimic traditional `time` granularity/perf.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/time.c`
- **Purpose:** `time()` implementation: vDSO/ifunc fast path or `clock_gettime64` fallback.
- **Key symbols/config/deps:** `USE_IFUNC_TIME`, `INLINE_VSYSCALL`, `__time64`, range checks for `time_t`.
- **Integration/risk/study:** Balances performance and Y2038 safety; overflow path sets `EOVERFLOW`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timer_create.c`
- **Purpose:** POSIX timer creation, including full `SIGEV_THREAD` emulation/management.
- **Key symbols/config/deps:** `___timer_create`, helper thread bootstrap, `kernel_timer_to_timerid`, compat symbol blocks.
- **Integration/risk/study:** Complex synchronization/resource management (list tracking, attr copy, helper thread availability).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timer_delete.c`
- **Purpose:** Deletes kernel timer and cleans SIGEV_THREAD bookkeeping.
- **Key symbols/config/deps:** `timer_is_sigev_thread`, active-list unlink, compat aliases.
- **Integration/risk/study:** Must avoid leaks/use-after-free in active timer list.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timer_getoverr.c`
- **Purpose:** `timer_getoverrun` wrapper with timer ID translation and compatibility symbols.
- **Key symbols/config/deps:** `timerid_to_kernel_timer`, `INLINE_SYSCALL_CALL`.
- **Integration/risk/study:** Straight wrapper; compat int-index path for old ABIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timer_gettime.c`
- **Purpose:** `timer_gettime` with time64 syscall fallback and ABI-version logic.
- **Key symbols/config/deps:** `___timer_gettime64`, ENOSYS fallback to 32-bit syscall, `TIMER_T_WAS_INT_COMPAT` branches.
- **Integration/risk/study:** Y2038 and symbol-version complexity; conversion correctness critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timer_routines.c`
- **Purpose:** Runtime infrastructure for `SIGEV_THREAD` timers (helper thread + dispatch).
- **Key symbols/config/deps:** `__timer_active_sigev_thread` list/lock, `timer_helper_thread`, `__timer_start_helper_thread`, fork reset hook.
- **Integration/risk/study:** Concurrency-heavy; races around timer lifetime and signal handling are key risk area.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timer_settime.c`
- **Purpose:** `timer_settime` with time64 support/fallback and ABI compatibility.
- **Key symbols/config/deps:** `___timer_settime64`, range checks for 32-bit fallback, `TIMER_T_WAS_INT_COMPAT` split.
- **Integration/risk/study:** Must preserve semantics across kernel syscall availability and old ABI symbol mappings.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timer_t_was_int_compat.h`
- **Purpose:** Declares whether `timer_t` size transition needs ABI compatibility.
- **Key symbols/config/deps:** `#define TIMER_T_WAS_INT_COMPAT 0`.
- **Integration/risk/study:** Drives conditional code paths in timer wrappers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timerfd_gettime.c`
- **Purpose:** `timerfd_gettime` time64 wrapper/fallback.
- **Key symbols/config/deps:** `__timerfd_gettime64`, ENOSYS fallback to `timerfd_gettime`.
- **Integration/risk/study:** Conversion correctness for timespec fields.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timerfd_settime.c`
- **Purpose:** `timerfd_settime` time64 wrapper/fallback with overflow handling.
- **Key symbols/config/deps:** `need_time64` check, fallback to 32-bit syscall, sets `EOVERFLOW` when needed.
- **Integration/risk/study:** Subtle error behavior for large seconds on older kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/times.c`
- **Purpose:** Implements `times(2)` with Linux-specific ambiguity handling for `-EFAULT`-like returns.
- **Key symbols/config/deps:** manual buffer “touch” workaround, maps return `-1` tick to `0`.
- **Integration/risk/study:** Handles kernel ABI quirks where error encoding overlaps valid `clock_t` values.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timespec_get.c`
- **Purpose:** C23/C11 `timespec_get` with internal time64 path.
- **Key symbols/config/deps:** `clock_from_timebase`, `__timespec_get64`, overflow guard for narrow `time_t`.
- **Integration/risk/study:** Conversion and base-validation path reliability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/timespec_getres.c`
- **Purpose:** Implements `timespec_getres` with time64 plumbing.
- **Key symbols/config/deps:** `__timespec_getres64`, `clock_from_timebase`.
- **Integration/risk/study:** Low complexity; follows same conversion pattern as `timespec_get`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tls-internal.c`
- **Purpose:** Frees per-thread lazily allocated TLS internal buffers.
- **Key symbols/config/deps:** `THREAD_SELF->tls_state.{strsignal_buf,strerror_l_buf}`.
- **Integration/risk/study:** Thread teardown hygiene; avoids TLS-associated leaks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tls-internal.h`
- **Purpose:** Accessors/declarations for Linux TLS internal state.
- **Key symbols/config/deps:** `__glibc_tls_internal()` inline returning `THREAD_SELF->tls_state`.
- **Integration/risk/study:** Internal API used by error/string subsystems.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/truncate.c`
- **Purpose:** `truncate` wrapper for non-`off64`-matched ABIs.
- **Key symbols/config/deps:** uses `truncate64` marshalling when `__NR_truncate` absent.
- **Integration/risk/study:** 32-bit/off_t compatibility path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/truncate64.c`
- **Purpose:** `truncate64` wrapper (and alias to `truncate` when types match).
- **Key symbols/config/deps:** `SYSCALL_LL64` marshalling, `__NR_truncate64` fallback define.
- **Integration/risk/study:** Offset argument ABI correctness is key.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-adjtimex-time64.c`
- **Purpose:** Time64 variant include for adjtimex test.
- **Key symbols/config/deps:** includes `tst-adjtimex.c`.
- **Integration/risk/study:** Build-matrix coverage helper.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-adjtimex.c`
- **Purpose:** Runs clock adjustment test by reusing generic `tst-clock_adjtime.c`.
- **Key symbols/config/deps:** defines `ADJTIME_CALL` as `adjtimex`.
- **Integration/risk/study:** Requires privileged/environment-enabled execution.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-affinity-pid.c`
- **Purpose:** Tests affinity syscalls on parent PID from child process.
- **Key symbols/config/deps:** pipe IPC helpers, `sched_{get,set}affinity`, `tst-skeleton-affinity.c`.
- **Integration/risk/study:** Validates PID-targeted semantics and error transport via IPC.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-affinity-static.c`
- **Purpose:** Static variant wrapper for affinity test.
- **Key symbols/config/deps:** includes `tst-affinity.c`.
- **Integration/risk/study:** Build-configuration coverage.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-affinity.c`
- **Purpose:** Single-thread affinity self-target test.
- **Key symbols/config/deps:** simple adapters for skeleton test harness.
- **Integration/risk/study:** Baseline correctness coverage.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-align-clone-internal.c`
- **Purpose:** Verifies stack alignment for internal clone wrapper.
- **Key symbols/config/deps:** `__clone_internal`, `tst-stack-align`, waits child via `xwaitpid`.
- **Integration/risk/study:** Guards ABI/calling-convention correctness in clone internals.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-align-clone.c`
- **Purpose:** Verifies stack alignment for public `clone`.
- **Key symbols/config/deps:** `_STACK_GROWS_*` handling, `clone`, wait/exit checks.
- **Integration/risk/study:** Similar alignment regression coverage for public API path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clock_adjtime-time64.c`
- **Purpose:** Time64 build variant include for `clock_adjtime` test.
- **Key symbols/config/deps:** includes `tst-clock_adjtime.c`.
- **Integration/risk/study:** Build-matrix coverage.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clock_adjtime.c`
- **Purpose:** Validates that `clock_adjtime`/`adjtimex` offset application changes wall clock.
- **Key symbols/config/deps:** requires `SETTIME_ENV_NAME`, uses support timing helpers.
- **Integration/risk/study:** Privileged/destructive test; guarded by environment check.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clock_gettime-clobber.c`
- **Purpose:** Ensures successful `clock_gettime` does not alter `errno`.
- **Key symbols/config/deps:** iterates many clock IDs.
- **Integration/risk/study:** Detects wrapper-side errno clobber regressions, including vDSO paths.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clone.c`
- **Purpose:** Tests clone error/errno handling and callee-saved register preservation.
- **Key symbols/config/deps:** invalid clone invocations, `TEST_VERIFY` register-value checks.
- **Integration/risk/study:** Protects ABI/register conventions on syscall wrapper entry/exit.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clone2-internal.c`
- **Purpose:** Internal clone test ensuring child PID/TID semantics and parent integrity.
- **Key symbols/config/deps:** `__clone_internal`, pipe exchange of pid/tid, signal mask.
- **Integration/risk/study:** Regression test for BZ #19957 behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clone2.c`
- **Purpose:** Public clone equivalent of pid/tid sanity test.
- **Key symbols/config/deps:** `clone`, stack-growth conditional, pipe/wait assertions.
- **Integration/risk/study:** Confirms wrapper parity with expected kernel semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clone3-internal.c`
- **Purpose:** Ensures CLONE_THREAD path exits thread, not process (`exit` vs `exit_group`).
- **Key symbols/config/deps:** `__clone_internal`, futex wait on `CLONE_CHILD_CLEARTID`, expected status 2.
- **Integration/risk/study:** Concurrency/termination correctness guard for internal clone path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-clone3.c`
- **Purpose:** Public clone variant of CLONE_THREAD termination semantics test.
- **Key symbols/config/deps:** `clone` with thread flags + futex wait.
- **Integration/risk/study:** Catches regressions where thread exit could terminate process.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-copy_file_range-large.c`
- **Purpose:** Exercises large-size `copy_file_range` behavior on FUSE, including 32/64-bit protocol quirks.
- **Key symbols/config/deps:** custom FUSE server callbacks for `FUSE_COPY_FILE_RANGE{,_64}`, cancellation-state variants, kernel-behavior allowances.
- **Integration/risk/study:** High-value regression for bug 33245 and kernel boundary behavior; documents expected clamping edge cases.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-epoll-ioctls.c`
- **Purpose:** Tests Linux epoll parameter ioctls (`EPIOCGPARAMS`/`EPIOCSPARAMS`).
- **Key symbols/config/deps:** `struct epoll_params`, support for unsupported-kernel skip.
- **Integration/risk/study:** Validates new-ish ioctl wrapper usability and round-trip state.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-epoll-time64.c`
- **Purpose:** Time64 variant include for epoll timeout tests.
- **Key symbols/config/deps:** includes `tst-epoll.c`.
- **Integration/risk/study:** Build-matrix coverage.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-epoll.c`
- **Purpose:** Validates epoll wait-family timeout and signal-interruption handling.
- **Key symbols/config/deps:** tests `epoll_wait`, `epoll_pwait`, `epoll_pwait2`; large-timeout EINTR/EOVERFLOW expectations.
- **Integration/risk/study:** Catches timeout conversion issues, especially around time64 and extreme values.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-fallocate-common.c`
- **Purpose:** Shared helpers for fallocate tests with hole-support prerequisite.
- **Key symbols/config/deps:** temp file setup, `do_test_with_offset`, read/write verification.
- **Integration/risk/study:** Reusable harness; assumes filesystem hole support or skips.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-fallocate.c`
- **Purpose:** Basic fallocate smoke test at offset 0.
- **Key symbols/config/deps:** includes common harness.
- **Integration/risk/study:** Minimal baseline behavior check.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-fallocate64.c`
- **Purpose:** `_FILE_OFFSET_BITS=64` fallocate test including >4GiB offset.
- **Key symbols/config/deps:** `UINT32_MAX + 2048` offset path, final file-size validation.
- **Integration/risk/study:** Confirms large-offset correctness for 64-bit file APIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-fanotify.c`
- **Purpose:** Basic `fanotify_init`/`fanotify_mark` runtime test.
- **Key symbols/config/deps:** handles skip cases `ENOSYS`/`EPERM`.
- **Integration/risk/study:** Environment/permission-dependent smoke test.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-fdopendir-o_path.c`
- **Purpose:** Regression test: `fdopendir` must fail on `O_PATH` descriptors.
- **Key symbols/config/deps:** expects `EBADF` for `O_PATH|O_DIRECTORY`.
- **Integration/risk/study:** Verifies semantic correctness for descriptor capability checks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-getauxval.c`
- **Purpose:** Basic `getauxval` correctness test for presence and syscall-equivalent fields.
- **Key symbols/config/deps:** checks nonzero auxv tags and equality of UID/GID values.
- **Integration/risk/study:** Early-process metadata validation; catches auxv parsing regressions.

