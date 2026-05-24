# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netlink_assert_response.c

Source group: `group-003059-2d3d9bad56fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/msgctl.c`
Purpose: SysV message-queue control wrapper with ABI/time64 translation and symbol-version compatibility.  
Key symbols/config/deps: `__msgctl64`, `__msgctl`, `msgctl_syscall`, `IPC_CTL_NEED_TRANSLATION`, `__IPC_TIME64`, `__ASSUME_SYSVIPC_BROKEN_MODE_T`, `versioned_symbol`/`compat_symbol`, kernel/glibc struct converters.  
Integration/risks/study: Core SysV IPC boundary layer; highest risk is struct layout/time field/mode-bit mismatch across kernels and old GLIBC symbols.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/msgget.c`
Purpose: `msgget` syscall wrapper for creating/looking up SysV message queues.  
Key symbols/config/deps: `INLINE_SYSCALL_CALL`, `__ASSUME_DIRECT_SYSVIPC_SYSCALLS`, fallback `ipc` multiplexer with `IPCOP_msgget`.  
Integration/risks/study: Thin syscall shim; risk is only architecture feature-macro path selection.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/msgrcv.c`
Purpose: Cancellation-aware `msgrcv` wrapper.  
Key symbols/config/deps: `__libc_msgrcv`, `SYSCALL_CANCEL`, `MSGRCV_ARGS`, direct syscall vs `ipc` fallback.  
Integration/risks/study: Part of pthread-cancellation behavior for blocking IPC; check argument packing on legacy `ipc` path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/msgsnd.c`
Purpose: Cancellation-aware `msgsnd` wrapper.  
Key symbols/config/deps: `__libc_msgsnd`, `SYSCALL_CANCEL`, direct syscall vs `ipc` multiplexer path.  
Integration/risks/study: Blocking send cancellation point; risk is legacy-ABI argument ordering.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/msync.c`
Purpose: Linux `msync` wrapper as cancellation point.  
Key symbols/config/deps: `msync`, `SYSCALL_CANCEL`.  
Integration/risks/study: Minimal shim; behavior/risk mostly kernel-defined flag semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mtx_timedlock.c`
Purpose: C11 `mtx_timedlock` implementation layered on pthread timed mutex lock with time64 handling.  
Key symbols/config/deps: `__mtx_timedlock64`, `___mtx_timedlock`, `thrd_err_map`, `__pthread_mutex_timedlock64`, symbol versioning (`GLIBC_2_34`, compat for old libpthread).  
Integration/risks/study: Bridges C11 threads and pthread ABI; risk is error-code mapping and timesize conversion accuracy.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/nanosleep.c`
Purpose: `nanosleep` via `__clock_nanosleep_time64` and errno mapping.  
Key symbols/config/deps: `__nanosleep64`, `__nanosleep`, `valid_timespec*_to_*` helpers, EINTR remainder conversion.  
Integration/risks/study: Standard sleep path with Y2038 support; ensure remainder handling only on `EINTR`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/netlink_assert_response.c`
Purpose: Defensive validator for `recvmsg` results on internal netlink sockets; aborts on unexpected descriptor/error patterns.  
Key symbols/config/deps: `__netlink_assert_response`, `get_address_family`, `__getsockname`, `__fcntl`, `__libc_fatal`.  
Integration/risks/study: Hard-fail integrity guard for glibc netlink internals; false positives can terminate process if fd misuse leaks in.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/netlinkaccess.h`
Purpose: Internal netlink handle/result structs and API declarations.  
Key symbols/config/deps: `netlink_handle`, `netlink_res`, `__netlink_open/request/close/free_handle`, `__netlink_assert_response`.  
Integration/risks/study: Shared contract header for internal netlink consumers; struct/field consistency is critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/not-cancel.h`
Purpose: Declarations/inlines for non-cancellable syscall variants used in sensitive internal paths.  
Key symbols/config/deps: `__open*_nocancel`, `__read_nocancel`, `__close_nocancel_nostatus`, `__getrandom_nocancel*`, `__poll_infinity_nocancel`, hidden prototypes.  
Integration/risks/study: Prevents deadlocks/cancellation hazards in libc internals; misuse can bypass expected cancellation semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/not-errno.h`
Purpose: Internal syscall helper that returns error code directly without touching `errno`.  
Key symbols/config/deps: `__kill_noerrno`, `INTERNAL_SYSCALL_*` macros.  
Integration/risks/study: Useful in low-level/signal paths; callers must not assume POSIX `-1`/`errno` convention.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/nscd_setup_thread.c`
Purpose: nscd worker-thread setup using `set_tid_address` optimization when NPTL is detected.  
Key symbols/config/deps: `setup_thread`, `confstr(_CS_GNU_LIBPTHREAD_VERSION)`, `INTERNAL_SYSCALL_CALL(set_tid_address)`.  
Integration/risks/study: nscd-specific fast-path; relies on “threads never terminate” assumption, so fragile outside intended daemon model.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ntp_gettime.c`
Purpose: Legacy-compatible `ntp_gettime` implementation without fully exposing newer `tai` field.  
Key symbols/config/deps: `__ntp_gettime64`, `__ntp_gettime`, `__clock_adjtime64`, `struct __timex64`.  
Integration/risks/study: Preserves historical ABI behavior; important nuance is partial field propagation for compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ntp_gettimex.c`
Purpose: Extended `ntp_gettimex` implementation including `tai` and reserved fields.  
Key symbols/config/deps: `__ntp_gettimex64`, `__ntp_gettimex`, `valid_ntptimeval64_to_ntptimeval`.  
Integration/risks/study: Preferred richer variant; reserved fields are explicitly zeroed for ABI cleanliness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/old_termios.h`
Purpose: Default mapping for systems without special legacy termios struct.  
Key symbols/config/deps: `_HAVE_STRUCT_OLD_TERMIOS 0`, `OLD_NCCS`, `old_termios_t`.  
Integration/risks/study: Compatibility header baseline; architecture overrides may replace this behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/olddirent.h`
Purpose: Declares legacy dirent64 layout and old readdir/scandir interfaces for symbol compatibility.  
Key symbols/config/deps: `struct __old_dirent64`, `__old_readdir64`, `__old_readdir64_r`, `__old_scandir64`.  
Integration/risks/study: Supports GLIBC 2.1-era ABI; risk is inode-size/record-layout truncation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/oldglob.c`
Purpose: Builds old `glob64` compatibility implementation against legacy dirent API.  
Key symbols/config/deps: macro remapping to old dirent/readdir symbols, includes `posix/glob.c`, `compat_symbol(glob64, GLIBC_2_1)`.  
Integration/risks/study: Compatibility-only path; tightly macro-driven, easy to break with structural refactors.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/open.c`
Purpose: Non-LFS `open` implemented via `openat(AT_FDCWD, ...)` with cancellation support.  
Key symbols/config/deps: `__libc_open`, varargs mode extraction, `__OPEN_NEEDS_MODE`, `SYSCALL_CANCEL(openat)`.  
Integration/risks/study: Unified modern open path; must keep varargs/mode handling exact.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/open64.c`
Purpose: LFS `open64` wrapper adding `O_LARGEFILE` and aliasing depending on `off_t` width.  
Key symbols/config/deps: `__libc_open64`, alias matrix (`open64/open/__open*`), shlib compat hooks.  
Integration/risks/study: Central for large-file ABI; alias/version edges are key regression surface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/open64_nocancel.c`
Purpose: Non-cancellable LFS open wrapper.  
Key symbols/config/deps: `__open64_nocancel`, `INLINE_SYSCALL_CALL(openat...)`, optional alias to `__open_nocancel`.  
Integration/risks/study: Used in internals needing cancellation suppression; mode varargs correctness still required.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/open_by_handle_at.c`
Purpose: Cancellation-aware wrapper for `open_by_handle_at`.  
Key symbols/config/deps: `open_by_handle_at`, `SYSCALL_CANCEL`.  
Integration/risks/study: Thin syscall export; semantics/security mainly kernel-side.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/open_nocancel.c`
Purpose: Non-LFS non-cancellable `open` wrapper.  
Key symbols/config/deps: `__open_nocancel`, conditional on `!__OFF_T_MATCHES_OFF64_T`, `INLINE_SYSCALL_CALL(openat...)`.  
Integration/risks/study: Internal helper for libc subsystems that cannot tolerate cancellation points.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/openat.c`
Purpose: Non-LFS `openat` wrapper with cancellation semantics.  
Key symbols/config/deps: `__libc_openat`, varargs `mode_t`, weak aliases `openat/__openat`.  
Integration/risks/study: Standard fd-relative open path; varargs type handling is a frequent portability pitfall.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/openat2.c`
Purpose: Wrapper for Linux `openat2` syscall.  
Key symbols/config/deps: `__openat2`, `struct open_how`, `SYSCALL_CANCEL`, weak alias `openat2`.  
Integration/risks/study: Exposes newer extensible open API; caller must provide correct `usize`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/openat64.c`
Purpose: LFS `openat64` wrapper (`O_LARGEFILE`) plus alias coalescing when types match.  
Key symbols/config/deps: `__libc_openat64`, aliasing to `openat` under `__OFF_T_MATCHES_OFF64_T`.  
Integration/risks/study: Critical for off_t ABI consistency.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/openat64_nocancel.c`
Purpose: Non-cancellable LFS `openat64`.  
Key symbols/config/deps: `__openat64_nocancel`, alias to `__openat_nocancel` when off_t matches.  
Integration/risks/study: Internal deterministic I/O path; same varargs risks as other open wrappers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/openat_nocancel.c`
Purpose: Non-cancellable non-LFS `openat`.  
Key symbols/config/deps: `__openat_nocancel`, `INLINE_SYSCALL_CALL(openat...)`.  
Integration/risks/study: Used by directory/procfs helpers and other non-cancellable flows.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/opendir.c`
Purpose: Implements `opendir`/`__opendirat` and directory stream allocation logic.  
Key symbols/config/deps: `opendir_tail`, `__alloc_dir`, non-cancellable open/close/fstat/fcntl helpers, `O_DIRECTORY|O_CLOEXEC`, blocksize-based buffer sizing.  
Integration/risks/study: Core DIR stream initializer; risks include fd leaks, bogus `st_blksize`, and directory race assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pathconf.c`
Purpose: Linux-specific `pathconf` answers using `statfs` filesystem type heuristics plus POSIX fallback.  
Key symbols/config/deps: `__pathconf`, `__statfs_link_max/filesize_max/symlinks/chown_restricted`, ext2/3/4 disambiguation via `/sys` and mount parsing.  
Integration/risks/study: Integrates FS magic maps with generic POSIX code; heuristic drift and `/proc`/`/sys` availability are main risk areas.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pathconf.h`
Purpose: Shared declarations for Linux `pathconf`/`fpathconf` statfs helper functions.  
Key symbols/config/deps: externs for `__statfs_*` helpers, `struct statfs`.  
Integration/risks/study: Interface glue; keep signatures synchronized with both callers and definitions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/paths.h`
Purpose: Defines canonical filesystem path macros (`_PATH_*`).  
Key symbols/config/deps: `_PATH_DEFPATH`, `_PATH_MOUNTED`, device/tmp/run paths, etc.  
Integration/risks/study: Widely included constants; changes have broad behavioral fallout.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pause.c`
Purpose: `pause` implementation with fallback to `ppoll` when `__NR_pause` absent.  
Key symbols/config/deps: `__libc_pause`, `SYSCALL_CANCEL`.  
Integration/risks/study: Cancellation point wrapper; semantics should always surface `EINTR`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/personality.c`
Purpose: Wrapper for `personality` syscall with historical kernel compatibility handling.  
Key symbols/config/deps: `PERSONALITY_TRUNCATE_ARGUMENT`, `INTERNAL_SYSCALL_CALL`, error-bit reinterpretation on 32-bit quirks.  
Integration/risks/study: Correctness depends on nuanced kernel-era behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pidfd_getpid.c`
Purpose: `pidfd_getpid` API with ioctl fast-path and `/proc/self/fdinfo` fallback parser.  
Key symbols/config/deps: `PIDFD_GET_INFO`, `struct pidfd_info`, `parse_fdinfo`, `__libc_procutils_read_file`, nuanced errno mapping (`EBADF/EREMOTE/ESRCH`).  
Integration/risks/study: Bridges new kernel API and old-kernel fallback; parser robustness and procfs assumptions are key risks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pidfd_spawn.c`
Purpose: `pidfd_spawn` front-end to internal spawn engine returning a pidfd.  
Key symbols/config/deps: `__spawni`, `SPAWN_XFLAGS_RET_PIDFD`.  
Integration/risks/study: Thin API surface; behavior lives in spawn internals.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pidfd_spawnp.c`
Purpose: `pidfd_spawnp` variant with `PATH` search plus pidfd return.  
Key symbols/config/deps: `__spawni`, `SPAWN_XFLAGS_USE_PATH | SPAWN_XFLAGS_RET_PIDFD`.  
Integration/risks/study: Same spawn core; adds path-resolution semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pipe.c`
Purpose: Implements `pipe` through `pipe2(...,0)`.  
Key symbols/config/deps: `__pipe`, `INLINE_SYSCALL_CALL(pipe2)`, alias `pipe`.  
Integration/risks/study: Minimal wrapper; relies on kernel `pipe2` availability in this sysdeps path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pkey_get.c`
Purpose: Generic stub for `pkey_get` when architecture support is absent.  
Key symbols/config/deps: returns `-1` with `ENOSYS`.  
Integration/risks/study: Intentional feature absence indicator.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pkey_mprotect.c`
Purpose: `pkey_mprotect` wrapper with `pkey==-1` mapped to plain `mprotect`.  
Key symbols/config/deps: `__pkey_mprotect`, `__mprotect`, `INLINE_SYSCALL_CALL(pkey_mprotect)`.  
Integration/risks/study: Cleanly handles equivalence case; otherwise direct kernel dependency.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pkey_set.c`
Purpose: Generic stub for `pkey_set` on unsupported targets.  
Key symbols/config/deps: `__pkey_set` sets `ENOSYS`.  
Integration/risks/study: Feature probe behavior only.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/poll.c`
Purpose: `poll` wrapper with fallback emulation via `ppoll` timeout conversion.  
Key symbols/config/deps: `__poll`, `SYSCALL_CANCEL`, optional `__NR_poll` path.  
Integration/risks/study: Compatibility path must preserve timeout semantics across conversions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/posix_fadvise.c`
Purpose: 32-bit `off_t` `posix_fadvise` implementation handling architecture-specific syscall ABIs.  
Key symbols/config/deps: `INTERNAL_SYSCALL_CALL(fadvise64/_64)`, `__ALIGNMENT_ARG`, `SYSCALL_LL`, multiple macro-gated call conventions.  
Integration/risks/study: High ABI complexity across arches (arm/mips/etc.); argument ordering bugs are the key risk.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/posix_fadvise64.c`
Purpose: `posix_fadvise64` implementation plus historical symbol-version compatibility for `len` type change.  
Key symbols/config/deps: `__posix_fadvise64_l64`, compat `__posix_fadvise64_l32`, `versioned_symbol/compat_symbol`.  
Integration/risks/study: Maintains ABI across POSIX TC1 transition; verify symbol mapping on 32-bit.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/posix_fallocate.c`
Purpose: `posix_fallocate` using kernel `fallocate` with POSIX fallback on `EOPNOTSUPP`.  
Key symbols/config/deps: includes `sysdeps/posix/posix_fallocate.c` as `internal_fallocate`.  
Integration/risks/study: Hybrid fast/portable path; fallback correctness matters on filesystems without native support.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/posix_fallocate64.c`
Purpose: 64-bit-offset `posix_fallocate` variant with same kernel/fallback strategy.  
Key symbols/config/deps: `__posix_fallocate64_l64`, `internal_fallocate64`, `SYSCALL_LL64`.  
Integration/risks/study: Same as above with LFS ABI focus.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/posix_madvise.c`
Purpose: `posix_madvise` wrapper with explicit semantic exception for `POSIX_MADV_DONTNEED`.  
Key symbols/config/deps: bypasses kernel `MADV_DONTNEED` mismatch by returning success without syscall.  
Integration/risks/study: Standards-vs-kernel semantic compromise; important for callers expecting strict POSIX behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ppoll.c`
Purpose: time64-capable `ppoll` implementation with old-kernel fallback and conversion.  
Key symbols/config/deps: `__ppoll64`, `ppoll`, `ppoll_time64`, `__ASSUME_TIME64_SYSCALLS`, `in_int32_t_range`.  
Integration/risks/study: Y2038 boundary handling is central risk surface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ppoll_chk.c`
Purpose: Fortify wrappers validating `fds` buffer length before delegating to `ppoll`.  
Key symbols/config/deps: `__ppoll64_chk`, `__ppoll_chk`, `__chk_fail`.  
Integration/risks/study: Hardening layer; prevents buffer overrun misuse in fortified builds.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pread.c`
Purpose: non-LFS `pread` wrapper via `pread64` syscall argument packing.  
Key symbols/config/deps: `__libc_pread`, `SYSCALL_LL_PRW`, aliases/compat symbols.  
Integration/risks/study: ABI glue for 32-bit `off_t` builds.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pread64.c`
Purpose: LFS `pread64` wrapper and alias unification when `off_t==off64_t`.  
Key symbols/config/deps: `__libc_pread64`, `SYSCALL_LL64_PRW`, compat symbols for older libpthread ABI.  
Integration/risks/study: Core random-read API shim with extensive symbol compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pread64_nocancel.c`
Purpose: Non-cancellable `pread64` helper for internal use.  
Key symbols/config/deps: `__pread64_nocancel`, `INLINE_SYSCALL_CALL`.  
Integration/risks/study: Used in cancellation-sensitive internals; direct syscall path only.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/preadv.c`
Purpose: non-LFS `preadv` wrapper with `ENOSYS` fallback to atomic emulation.  
Key symbols/config/deps: direct syscall path or `preadv_common.c` replacement (`PREAD=__pread`).  
Integration/risks/study: Ensures availability on old kernels; fallback atomicity/perf tradeoffs matter.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/preadv2.c`
Purpose: non-LFS `preadv2` wrapper with constrained fallback when syscall missing.  
Key symbols/config/deps: rejects nonzero `flags` with `ENOTSUP`, uses `__readv`/`preadv` emulation for `flags==0`.  
Integration/risks/study: Explicitly documents un-emulatable RWF semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/preadv64.c`
Purpose: LFS `preadv64` with optional fallback emulation path.  
Key symbols/config/deps: `__ASSUME_PREADV`, `preadv_common.c` with `PREAD=__pread64`, alias to `pread` when types match.  
Integration/risks/study: Same compatibility story in 64-bit offset space.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/preadv64v2.c`
Purpose: LFS `preadv2` wrapper with fallback policy identical to non-LFS variant.  
Key symbols/config/deps: `preadv64v2`, nonzero-flags `ENOTSUP`, fallback to `__readv`/`preadv64`.  
Integration/risks/study: Maintains API on older kernels without faking unsupported flags.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/prlimit.c`
Purpose: 32-bit `rlimit` wrapper over `prlimit64`, including conversion and overflow handling.  
Key symbols/config/deps: `prlimit`, `RLIM_INFINITY`/`RLIM64_INFINITY` translation, `EOVERFLOW` policy on readback truncation.  
Integration/risks/study: Important edge-case semantics when limits exceed 32-bit range.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/prlimit64.c`
Purpose: direct `prlimit64` wrapper with optional symbol versioning and alias to `prlimit` when types match.  
Key symbols/config/deps: `__prlimit64`, `versioned_symbol` or `strong_alias`.  
Integration/risks/study: Primary modern interface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/process_vm_readv.c`
Purpose: direct wrapper for `process_vm_readv`.  
Key symbols/config/deps: `INLINE_SYSCALL_CALL(process_vm_readv)`.  
Integration/risks/study: Linux-specific cross-process memory read API surface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/process_vm_writev.c`
Purpose: direct wrapper for `process_vm_writev`.  
Key symbols/config/deps: `INLINE_SYSCALL_CALL(process_vm_writev)`.  
Integration/risks/study: Linux-specific cross-process memory write API.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/procutils.c`
Purpose: Internal procfs/sysfs line-reader utility using non-cancellable I/O and callback parsing.  
Key symbols/config/deps: `__libc_procutils_read_file`, `next_line`, `PROCUTILS_MAX_LINE_LEN`, `__open64_nocancel`/`__read_nocancel`.  
Integration/risks/study: Shared parser utility (e.g., pidfd fallback); fixed line buffer means long lines are skipped/treated specially.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/procutils.h`
Purpose: procutils callback typedef, max-line constant, and read-file API declaration.  
Key symbols/config/deps: `procutils_closure_t`, `PROCUTILS_MAX_LINE_LEN`, `__libc_procutils_read_file`.  
Integration/risks/study: Contract for simple line-based parsers over procfs/sysfs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/prof-freq.c`
Purpose: Returns profiling clock frequency from dynamic loader global state.  
Key symbols/config/deps: `__profile_frequency`, `GLRO(dl_clktck)`.  
Integration/risks/study: Profiling support helper; depends on initialized loader runtime globals.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/profil-counter.h`
Purpose: Signal handler helper for statistical profiling that samples PC from signal context.  
Key symbols/config/deps: `__profil_counter`, `profil_count`, `sigcontext_get_pc`, anti-sibcall inline asm barrier.  
Integration/risks/study: Low-level signal-context correctness is critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/profil.c`
Purpose: Linux uses generic POSIX `profil` implementation because Linux syscall exists but is not implemented.  
Key symbols/config/deps: includes `sysdeps/posix/profil.c`.  
Integration/risks/study: Delegation file; behavior tracked in shared POSIX code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pselect.c`
Purpose: time64-capable `pselect` with fallback to 32-bit path when needed.  
Key symbols/config/deps: `__pselect64`, `pselect64_syscall`, `__pselect32`, packed sigmask+size array for syscall ABI.  
Integration/risks/study: Subtle syscall argument ABI and Y2038 fallback logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pselect32.c`
Purpose: 32-bit-time fallback helper for `pselect`.  
Key symbols/config/deps: `__pselect32`, timespec64->timespec conversion, raw `pselect6` call with sigmask-size pair.  
Integration/risks/study: Fallback-only code path; must match kernel ABI exactly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ptrace.c`
Purpose: Variadic `ptrace` wrapper handling legacy read-requests that return data via pointed argument.  
Key symbols/config/deps: request parsing, temporary `ret`, special-case `request 1..3`, `INLINE_SYSCALL`.  
Integration/risks/study: Old ptrace API quirks and errno semantics make this easy to mis-handle.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ptsname.c`
Purpose: `ptsname`/`ptsname_r` implementation using `TIOCGPTN` and `/dev/pts/<n>` formatting.  
Key symbols/config/deps: static buffer for `ptsname`, `__ptsname_r`, `_itoa_word`, errno preservation.  
Integration/risks/study: Thread-unsafe static buffer in `ptsname` by design; `ptsname_r` is safe path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pwrite.c`
Purpose: non-LFS `pwrite` via `pwrite64` syscall packing.  
Key symbols/config/deps: `__libc_pwrite`, `SYSCALL_LL_PRW`, aliases/compat symbols.  
Integration/risks/study: Mirrors pread ABI concerns.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pwrite64.c`
Purpose: LFS `pwrite64` wrapper and alias/symbol compatibility matrix.  
Key symbols/config/deps: `__libc_pwrite64`, `SYSCALL_LL64_PRW`, GLIBC compatibility symbols.  
Integration/risks/study: Core random-write ABI surface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pwritev.c`
Purpose: non-LFS `pwritev` with syscall-or-emulation fallback.  
Key symbols/config/deps: optional `__ASSUME_PREADV`, fallback include `pwritev_common.c` using `__pwrite`.  
Integration/risks/study: Old-kernel compatibility and atomicity assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pwritev2.c`
Purpose: non-LFS `pwritev2` wrapper with limited fallback only for `flags==0`.  
Key symbols/config/deps: `ENOTSUP` for un-emulatable flags, fallback to `__writev`/`pwritev`.  
Integration/risks/study: Explicit semantic limitation preserves correctness over fake emulation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pwritev64.c`
Purpose: LFS `pwritev64` wrapper with optional emulation.  
Key symbols/config/deps: `pwritev_common.c` with `PWRITE=__pwrite64`, alias to `pwritev` when types match.  
Integration/risks/study: Same compatibility behaviors in 64-bit offset domain.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/pwritev64v2.c`
Purpose: LFS `pwritev2` with fallback policy matching non-LFS variant.  
Key symbols/config/deps: `pwritev64v2`, `ENOTSUP` on nonzero flags, fallback to `__writev`/`pwritev64`.  
Integration/risks/study: Kernel feature probing without unsafe semantic emulation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/read.c`
Purpose: Cancellation-aware `read` wrapper and internal/public alias wiring.  
Key symbols/config/deps: `__libc_read`, `__read`, `read`, `SYSCALL_CANCEL`.  
Integration/risks/study: Foundational I/O primitive; alias visibility is important for libc internals.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/read_nocancel.c`
Purpose: Non-cancellable `read` internal helper.  
Key symbols/config/deps: `__read_nocancel`, `INLINE_SYSCALL_CALL`.  
Integration/risks/study: Used where cancellation must not occur (startup/teardown/internal state code).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readahead.c`
Purpose: Wrapper for `readahead` syscall with offset ABI packing.  
Key symbols/config/deps: `__readahead`, `__ALIGNMENT_ARG`, `SYSCALL_LL64`.  
Integration/risks/study: Mostly architecture calling-convention correctness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readdir.c`
Purpose: non-LFS `readdir` implementation using `getdents`, with ENOENT-as-EOF handling for deleted dirs.  
Key symbols/config/deps: `__readdir_unlocked`, `__readdir`, `DIR` buffer state fields.  
Integration/risks/study: Directory stream state machine; tricky errno preservation and concurrent directory mutation behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readdir64.c`
Purpose: LFS `readdir64` plus extensive old ABI compatibility conversion (`__old_readdir64`).  
Key symbols/config/deps: `__getdents64`, locking, `_DIRENT_MATCHES_DIRENT64`, compat symbol sections and struct conversion logic.  
Integration/risks/study: High complexity compatibility hotspot (inode overflow, struct rewriting, symbol versioning).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readdir64_r.c`
Purpose: Reentrant LFS directory read (`readdir64_r`) with compat old-format adapter.  
Key symbols/config/deps: `__readdir64_r`, size checks vs `NAME_MAX`, `dirp->errcode`, old ABI translator `__old_readdir64_r`.  
Integration/risks/study: Deprecated API but maintained; long-name and overflow handling are sensitive.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readdir_r.c`
Purpose: Reentrant non-LFS `readdir_r` implementation for builds where dirent types differ.  
Key symbols/config/deps: loops over `__readdir_unlocked`, reclen/name bounds checks, `dirp->errcode`.  
Integration/risks/study: Legacy/deprecated API compatibility path; same long-name caveats.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readlink.c`
Purpose: `readlink` wrapper with fallback to `readlinkat` when direct syscall absent.  
Key symbols/config/deps: `__readlink`, `AT_FDCWD`.  
Integration/risks/study: Straight syscall portability shim.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readonly-area-fallback.c`
Purpose: Fallback checker that inspects `/proc/self/maps` to decide if memory area is fully read-only.  
Key symbols/config/deps: `__readonly_area_fallback`, map parsing, error enum outcomes (`procfs inaccessible/open fail/writable/noerror`).  
Integration/risks/study: Security-hardening support path; parser robustness and `/proc` accessibility assumptions matter.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/readv.c`
Purpose: Cancellation-aware `readv` wrapper.  
Key symbols/config/deps: `__readv`, `SYSCALL_CANCEL`, weak alias `readv`.  
Integration/risks/study: Basic vectored-I/O syscall bridge.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/reboot.c`
Purpose: `reboot` wrapper passing Linux magic constants expected by kernel syscall ABI.  
Key symbols/config/deps: constants `0xfee1dead` and `672274793`, `INLINE_SYSCALL`.  
Integration/risks/study: Privileged operation wrapper; constant correctness is essential.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/recv.c`
Purpose: `recv` wrapper with direct syscall, `recvfrom`, or socketcall fallback paths.  
Key symbols/config/deps: `__libc_recv`, `SYSCALL_CANCEL`, `SOCKETCALL_CANCEL`, feature macros.  
Integration/risks/study: Maintains compatibility across kernel/socketcall eras.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/recvfrom.c`
Purpose: `recvfrom` wrapper with socketcall fallback.  
Key symbols/config/deps: `__libc_recvfrom`, `__SOCKADDR_ARG`, cancellation-aware calls.  
Integration/risks/study: Standard datagram receive bridge.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/recvmmsg.c`
Purpose: `recvmmsg` with time64 syscall, old-kernel fallback, and SCM timestamp conversion on 32-bit time builds.  
Key symbols/config/deps: `__recvmmsg64`, `recvmmsg_syscall`, `__convert_scm_timestamps`.  
Integration/risks/study: Complex due to timeout mutability/time width and ancillary timestamp normalization.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/recvmsg.c`
Purpose: `recvmsg` wrapper with optional socketcall path and timestamp ancillary conversion for 32-bit time.  
Key symbols/config/deps: `__libc_recvmsg64`, `__recvmsg_syscall`, `__convert_scm_timestamps`.  
Integration/risks/study: Ancillary-data compatibility is the key subtlety.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/remove.c`
Purpose: Linux-specialized include of generic `remove` behavior with directory-error test macro.  
Key symbols/config/deps: `IS_NO_DIRECTORY_ERROR errno != EISDIR`, includes `sysdeps/posix/remove.c`.  
Integration/risks/study: Delegation file adjusting platform error interpretation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/rename.c`
Purpose: `rename` wrapper choosing best available syscall (`rename`, `renameat`, or `renameat2` flags=0).  
Key symbols/config/deps: syscall feature macros and `AT_FDCWD`.  
Integration/risks/study: Portability shim across kernel feature sets.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/renameat.c`
Purpose: `renameat` wrapper, fallback to `renameat2(...,0)`.  
Key symbols/config/deps: `__renameat`, hidden def + weak alias.  
Integration/risks/study: Intermediate API used by `renameat2` fallback logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/renameat2.c`
Purpose: `renameat2` wrapper with graceful fallback behavior when only `renameat` exists.  
Key symbols/config/deps: `__renameat2`, flag-aware fallback, maps missing-kernel support for flags to `EINVAL`.  
Integration/risks/study: Correct errno behavior for unsupported flags is the main compatibility point.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/rewinddir.c`
Purpose: Implements `rewinddir` by seeking directory fd to start and resetting DIR buffer state.  
Key symbols/config/deps: `__rewinddir`, `__lseek`, lock usage, state fields reset.  
Integration/risks/study: Simple but state-reset correctness is essential for subsequent reads.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/rmdir.c`
Purpose: `rmdir` wrapper with fallback to `unlinkat(..., AT_REMOVEDIR)`.  
Key symbols/config/deps: `__rmdir`, syscall feature macro branch.  
Integration/risks/study: Standard portability shim.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/rseq-internal.h`
Purpose: Internal Restartable Sequences API/state definitions and registration helper logic.  
Key symbols/config/deps: `struct rseq_area`, `_rseq_align/_rseq_size/_rseq_offset`, `RSEQ_SELF`, `rseq_register_current_thread`, `RSEQ_SIG`.  
Integration/risks/study: Performance-critical concurrency substrate; TLS offsets/feature-size gating and kernel registration behavior are high-risk.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sa_len.c`
Purpose: Enables Linux-specific protocol-family headers and reuses shared `socket/sa_len.c`.  
Key symbols/config/deps: `HAVE_NET*` macros, include delegation.  
Integration/risks/study: Compile-time feature plumbing.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/safe-fatal.h`
Purpose: Immediate non-blocking fatal termination helper (self `SIGKILL`) to avoid deadlock-prone crash paths.  
Key symbols/config/deps: `__safe_fatal`, raw `INTERNAL_SYSCALL_CALL(getpid/kill)`.  
Integration/risks/study: Used in fail-hard contexts where normal error reporting is unsafe.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/scandir64.c`
Purpose: `scandir64` implementation plus old ABI compatibility variant.  
Key symbols/config/deps: `__scandir64`, `__scandir64_tail`, compat `__old_scandir64`, cleanup handlers, qsort path.  
Integration/risks/study: Memory-management and cancellation cleanup correctness are key risks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sched_getaffinity.c`
Purpose: `sched_getaffinity` implementation with modern/legacy symbol versions.  
Key symbols/config/deps: `__sched_getaffinity_new`, zero-filling beyond kernel-returned bytes, old `GLIBC_2_3_3` compat shim.  
Integration/risks/study: ABI evolution around cpuset size handling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sched_getattr.c`
Purpose: Thin wrapper for `sched_getattr`.  
Key symbols/config/deps: `sched_getattr`, `INLINE_SYSCALL_CALL`.  
Integration/risks/study: Direct API exposure; kernel defines semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sched_getcpu.c`
Purpose: Fast `sched_getcpu` using rseq `cpu_id` when available, fallback to vsyscall/syscall `getcpu`.  
Key symbols/config/deps: `RSEQ_GETMEM_ONCE(cpu_id)`, `vsyscall_sched_getcpu`, `HAVE_GETCPU_VSYSCALL`.  
Integration/risks/study: Performance path depends on correct rseq registration/state.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sched_rr_gi.c`
Purpose: time64-aware `sched_rr_get_interval` with old-kernel fallback conversion.  
Key symbols/config/deps: `__sched_rr_get_interval64`, `__NR_sched_rr_get_interval_time64`, overflow checks for 32-bit `time_t`.  
Integration/risks/study: Y2038-safe interval retrieval.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sched_setaffinity.c`
Purpose: `sched_setaffinity` implementation with symbol version compat for old fixed cpuset size API.  
Key symbols/config/deps: `__sched_setaffinity_new`, old wrapper uses size `128`.  
Integration/risks/study: ABI compatibility preserved while exposing size-explicit interface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sched_setattr.c`
Purpose: Thin wrapper for `sched_setattr`.  
Key symbols/config/deps: `sched_setattr`, `INLINE_SYSCALL_CALL`.  
Integration/risks/study: Direct API bridge.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/seekdir.c`
Purpose: `seekdir` implementation resetting DIR buffer and file position via `lseek`.  
Key symbols/config/deps: uses `dirp->lock`, `__lseek`, updates `size/offset/filepos`.  
Integration/risks/study: Must keep DIR internal state coherent with kernel offset.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/select.c`
Purpose: `select` implementation normalized onto `pselect6_time64`/`pselect6`/`_newselect` with timeout normalization and conversion.  
Key symbols/config/deps: `__select64`, timeval->timespec conversions, `__ASSUME_TIME64_SYSCALLS`, `__ASSUME_PSELECT`.  
Integration/risks/study: Complex timeout normalization and fallback behavior; Y2038/overflow handling is critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/semctl.c`
Purpose: SysV semaphore control wrapper with varargs handling, time64 struct translation, mode-bit quirks, and rich symbol compatibility.  
Key symbols/config/deps: `__semctl64`, `__semctl`, `semctl_syscall`, `union semun*`, `__IPC_TIME64`, `__ASSUME_SYSVIPC_BROKEN_MODE_T`, compat symbols (`GLIBC_2_0/2_2/2_31`).  
Integration/risks/study: Very high ABI complexity; varargs command dispatch and struct conversions are primary regression points.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/semget.c`
Purpose: `semget` syscall wrapper with direct vs multiplexer path.  
Key symbols/config/deps: `IPCOP_semget`, `__ASSUME_DIRECT_SYSVIPC_SYSCALLS`.  
Integration/risks/study: Thin SysV IPC entrypoint.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/semop.c`
Purpose: `semop` convenience wrapper calling `__semtimedop(..., NULL)`.  
Key symbols/config/deps: depends on `semtimedop` implementation.  
Integration/risks/study: Keeps one core implementation for both APIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/semtimedop.c`
Purpose: `semtimedop` with time64 syscall path, legacy fallback, and Y2038 overflow handling.  
Key symbols/config/deps: `__semtimedop64`, `semtimedop_syscall`, `IPCOP_semtimedop`, `in_int32_t_range`.  
Integration/risks/study: Time conversion and syscall multiplexing are the key complexity areas.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/send.c`
Purpose: `send` wrapper with direct syscall / `sendto` / socketcall fallback.  
Key symbols/config/deps: `__libc_send`, cancellation-aware paths.  
Integration/risks/study: Socketcall-era compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sendfile.c`
Purpose: non-LFS `sendfile` wrapper with `sendfile64` fallback and offset conversion/update.  
Key symbols/config/deps: `sendfile`, range checks on `offset+count`, fallback to `__NR_sendfile64`.  
Integration/risks/study: Offset overflow and pointer update correctness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sendfile64.c`
Purpose: LFS `sendfile64` thin wrapper (or alias to `sendfile` when types match).  
Key symbols/config/deps: `INLINE_SYSCALL_CALL(sendfile64)`, syscall macro fallback define.  
Integration/risks/study: Straightforward syscall bridge.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sendmmsg.c`
Purpose: `sendmmsg` wrapper with direct syscall vs socketcall fallback.  
Key symbols/config/deps: `__sendmmsg`, alias to `__sendmmsg64` on 32-bit timesize builds.  
Integration/risks/study: Batched send performance API, compatibility maintained.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sendmsg.c`
Purpose: `sendmsg` compatibility wrapper with syscall/socketcall split.  
Key symbols/config/deps: `__libc_sendmsg`, weak aliases including `__sendmsg64` aliasing on 32-bit.  
Integration/risks/study: Standard message-send bridge.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sendto.c`
Purpose: `sendto` wrapper with socketcall fallback.  
Key symbols/config/deps: `__libc_sendto`, `__CONST_SOCKADDR_ARG`.  
Integration/risks/study: Datagram send compatibility layer.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/set-freeres-os.h`
Purpose: Declares Linux-specific free-resources hooks invoked by global freeres cleanup.  
Key symbols/config/deps: `__check_pf_freemem`, `__ttyname_freemem_ptr`, macro `call_freeres_os_funcs`.  
Integration/risks/study: Shutdown/memory-debug cleanup integration points.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setegid.c`
Purpose: `setegid` wrapper using setxid syscall path with input validation.  
Key symbols/config/deps: rejects `~0`, `INLINE_SETXID_SYSCALL(setresgid32/setresgid, -1,gid,-1)`.  
Integration/risks/study: Security-critical credential transition helper.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/seteuid.c`
Purpose: `seteuid` wrapper using setxid path with invalid-id guard.  
Key symbols/config/deps: `INLINE_SETXID_SYSCALL(setresuid32/setresuid, -1,uid,-1)`.  
Integration/risks/study: Same credential-change safety considerations as `setegid`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setgid.c`
Purpose: `setgid` wrapper choosing `setgid32` vs `setgid`.  
Key symbols/config/deps: `__setgid`, `INLINE_SETXID_SYSCALL`.  
Integration/risks/study: Core privilege API wrapper.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setgroups.c`
Purpose: `setgroups` wrapper with setxid machinery.  
Key symbols/config/deps: `setgroups32` vs `setgroups`.  
Integration/risks/study: Supplementary group state change; privilege-sensitive.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sethostid.c`
Purpose: Builds `sethostid` by reusing `gethostid.c` with `SET_PROCEDURE` define.  
Key symbols/config/deps: compile-time include pattern.  
Integration/risks/study: Shared code path for get/set hostid behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setipv4sourcefilter.c`
Purpose: Implements IPv4 source filter setter by constructing `ip_msfilter` and calling `setsockopt`.  
Key symbols/config/deps: `IP_MSFILTER_SIZE`, `scratch_buffer`, `SOL_IP/IP_MSFILTER`.  
Integration/risks/study: Variable-sized struct packing and `numsrc` memory sizing are key correctness points.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setitimer.c`
Purpose: time64-aware `setitimer` with conversion for kernels using 32-bit timeval ABI.  
Key symbols/config/deps: `__setitimer64`, `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64`, `__itimerval32` conversions and overflow checks.  
Integration/risks/study: Y2038 handling for interval timers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setregid.c`
Purpose: `setregid` wrapper (`setregid32` fallback logic).  
Key symbols/config/deps: `__setregid`, `INLINE_SETXID_SYSCALL`.  
Integration/risks/study: Credential-transition wrapper.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setresgid.c`
Purpose: `setresgid` wrapper.  
Key symbols/config/deps: `__setresgid`, `setresgid32` vs `setresgid`, hidden def.  
Integration/risks/study: Security-critical uid/gid API layer.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setresuid.c`
Purpose: `setresuid` wrapper.  
Key symbols/config/deps: `__setresuid`, `setresuid32` vs `setresuid`, hidden def.  
Integration/risks/study: Same credential management sensitivity.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setreuid.c`
Purpose: `setreuid` wrapper.  
Key symbols/config/deps: `__setreuid`, `setreuid32` vs `setreuid`.  
Integration/risks/study: Credential-switch syscall mapping.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setrlimit.c`
Purpose: 32-bit `setrlimit` wrapper implemented via `prlimit64`, with old symbol compatibility.  
Key symbols/config/deps: `__setrlimit`, infinity conversions, `compat_symbol/versioned_symbol` for `GLIBC_2_0/2_2`.  
Integration/risks/study: Historical RLIMIT ABI quirks; compatibility path matters for old binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setrlimit64.c`
Purpose: `setrlimit64` direct wrapper over `prlimit64`, with aliasing when rlim types match.  
Key symbols/config/deps: `__setrlimit64`, optional versioning (`USE_VERSIONED_RLIMIT`), strong/weak aliases.  
Integration/risks/study: Modern limit-setting entrypoint.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setsockopt.c`
Purpose: `setsockopt` wrapper with time64 socket option fallback conversion for old kernels.  
Key symbols/config/deps: `__setsockopt`, `setsockopt32`, `COMPAT_SO_*_NEW/OLD`, timeval64->timeval32 conversion, socketcall fallback.  
Integration/risks/study: Subtle compatibility logic for timeout/timestamp options; incorrect fallback can break app time semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setsourcefilter.c`
Purpose: Generic multicast source filter setter for IPv4/IPv6 using `group_filter`.  
Key symbols/config/deps: `GROUP_FILTER_SIZE`, `scratch_buffer`, `__get_sol` from `getsourcefilter.h`, `MCAST_MSFILTER`.  
Integration/risks/study: Family-dependent socket level selection and variable-size struct assembly are key.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/settimeofday.c`
Purpose: `settimeofday` time64 implementation delegating to `clock_settime64`, with obsolete timezone compatibility behavior.  
Key symbols/config/deps: `__settimeofday64`, `__settimezone`, `timeval64_to_timespec64`.  
Integration/risks/study: Preserves legacy `tz` semantics while using modern clock API.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/settimezone.c`
Purpose: Obsolete `settimezone` syscall wrapper; returns `ENOSYS` if syscall unavailable.  
Key symbols/config/deps: `__settimezone`, conditional `__NR_settimeofday`.  
Integration/risks/study: Legacy-only path, retained for compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setuid.c`
Purpose: `setuid` wrapper with `setuid32` selection.  
Key symbols/config/deps: `__setuid`, `INLINE_SETXID_SYSCALL`.  
Integration/risks/study: Privilege boundary API.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setvmaname.c`
Purpose: Internal support for naming anonymous VMAs (`PR_SET_VMA_ANON_NAME`) with tunable-controlled enablement and auto-disable on unsupported kernels.  
Key symbols/config/deps: `__is_decorate_maps_enabled`, `__set_vma_name`, tunable `glibc.mem.decorate_maps`, atomic state cache.  
Integration/risks/study: Optional diagnostics/observability feature; must avoid repeated failing syscalls on unsupported kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/setvmaname.h`
Purpose: Internal/public split header for VMA naming helper APIs and max name length constant.  
Key symbols/config/deps: `ANON_VMA_NAME_MAX_LEN`, hidden internal declarations, non-libc inline `prctl` fallback.  
Integration/risks/study: Interface boundary between libc internals and external consumers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/shlib-versions`
Purpose: Declares Linux sysdeps shared-library soname versions for `libc`/`libm`.  
Key symbols/config/deps: `libc=6`, `libm=6`.  
Integration/risks/study: Build/link ABI baseline; changing values is ecosystem-breaking.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/shmat.c`
Purpose: `shmat` wrapper with direct syscall or old `ipc` multiplexer fallback (including out-pointer return pattern).  
Key symbols/config/deps: `shmat`, `IPCOP_shmat`, internal error decoding for multiplexer path.  
Integration/risks/study: SysV shared-memory attach ABI compatibility; pointer return via `ipc` path is easy to mishandle.

