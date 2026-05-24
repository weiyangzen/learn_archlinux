# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/kernel-posix-cpu-timers.h

Source group: `group-003058-eab502e918b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/fxstatat64.c`
- **Purpose/Integration:** Legacy `__fxstatat64` compatibility entrypoint for `fstatat64`-style ABIs.
- **Key symbols/config:** `LIB_COMPAT(GLIBC_2_4..2_33)`, `XSTAT_IS_XSTAT64`, `_STAT_VER_*`, syscall selection among `newfstatat`/`fstatat64`/`statx`.
- **Dependencies:** `kernel_stat.h`, `xstatconv.h`, `statx_cp.h`, `sysdep.h`, `shlib-compat.h`.
- **Risks/Study notes:** Behavior depends heavily on arch syscall availability; wrong `vers` yields `EINVAL`; conversion paths can overflow/format-shift.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/gai_sigqueue.c`
- **Purpose/Integration:** Sends async resolver notification signals (`SI_ASYNCNL`) to caller PID.
- **Key symbols/config:** `__gai_sigqueue`, manual `siginfo_t` fill, `rt_sigqueueinfo`.
- **Dependencies:** `gai_misc.h`, `sysdep.h`, syscall layer.
- **Risks/Study notes:** Security-conscious zeroing avoids stack leakage; PID/UID correctness is critical for signal provenance.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/gen-syscall-h.awk`
- **Purpose/Integration:** Build-time generator for `SYS_*` macros and `__GLIBC_LINUX_VERSION_CODE`.
- **Key symbols/config:** `emit`, `fatal`, `kernel X.Y` directive, strict sorted syscall names.
- **Dependencies:** AWK runtime; consumed by libc header generation.
- **Risks/Study notes:** Fails hard on malformed or unsorted input; ordering discipline is part of ABI reproducibility.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/gentempfd.c`
- **Purpose/Integration:** Creates anonymous temp file descriptor using `O_TMPFILE`.
- **Key symbols/config:** `__gen_tempfd`, `P_tmpdir` fallback to `"/tmp"` on `ENOENT`.
- **Dependencies:** `__open`, `fcntl` flags, `errno`, `P_tmpdir`.
- **Risks/Study notes:** Depends on FS `O_TMPFILE` support; fallback only handles missing path, not unsupported flag.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getclktck.c`
- **Purpose/Integration:** Returns ticks-per-second for `times()` consumers.
- **Key symbols/config:** `__getclktck`, `GLRO(dl_clktck) ?: SYSTEM_CLK_TCK`.
- **Dependencies:** dynamic loader globals via `ldsodefs.h`.
- **Risks/Study notes:** Fallback default `100` may be approximate if loader init data unavailable/unset.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getcpu.c`
- **Purpose/Integration:** Wrapper for `getcpu(2)` with vDSO fast path.
- **Key symbols/config:** `HAVE_GETCPU_VSYSCALL`, `INLINE_VSYSCALL` vs direct syscall.
- **Dependencies:** `sysdep-vdso.h`, syscall macros.
- **Risks/Study notes:** Returns kernel errors directly; NUMA/node pointer handling remains caller responsibility.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getcwd.c`
- **Purpose/Integration:** Linux `getcwd` with syscall first, POSIX generic fallback.
- **Key symbols/config:** `NO_ALLOCATION` for rtld, inline syscall `getcwd`, `__getcwd_generic`.
- **Dependencies:** `sysdeps/posix/getcwd.c`, memory allocators, errno/assert logic.
- **Risks/Study notes:** Handles non-absolute syscall outputs and long paths via fallback; careful allocation/free paths to avoid leaks.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getdents.c`
- **Purpose/Integration:** Non-LFS `__getdents` by repacking kernel `dirent64` to `dirent`.
- **Key symbols/config:** overflow checks on inode/offset narrowing; `__lseek64` rewind on partial success.
- **Dependencies:** `getdents64` syscall, struct layout math, `memmove`.
- **Risks/Study notes:** ABI conversion is fragile; overflow handling intentionally returns partial entries then rewinds.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getdents64.c`
- **Purpose/Integration:** Thin LFS wrapper over `getdents64`.
- **Key symbols/config:** clamps `nbytes` to `INT_MAX`.
- **Dependencies:** syscall layer, `dirent.h`.
- **Risks/Study notes:** Length truncation is deliberate kernel ABI compatibility behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getdirentries.c`
- **Purpose/Integration:** BSD-style `getdirentries` compatibility using `__getdents`.
- **Key symbols/config:** captures current offset with `__lseek`; writes `*basep` on success.
- **Dependencies:** `__getdents`, `unistd`.
- **Risks/Study notes:** Disabled when native `dirent` matches `dirent64`; offset semantics depend on underlying FS behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getdirentries64.c`
- **Purpose/Integration:** 64-bit offset variant built on `__getdents64`.
- **Key symbols/config:** `getdirentries64`, optional alias to `getdirentries`.
- **Dependencies:** `__lseek64`, `dirent`.
- **Risks/Study notes:** Compatibility aliasing depends on `_DIRENT_MATCHES_DIRENT64`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getdtsz.c`
- **Purpose/Integration:** Linux-specific constant setup for POSIX `getdtablesize` logic.
- **Key symbols/config:** `OPEN_MAX 256` then includes shared POSIX implementation.
- **Dependencies:** `sysdeps/posix/getdtsz.c`.
- **Risks/Study notes:** Hardcoded baseline may not reflect runtime limits; higher limits handled elsewhere (`getrlimit`).

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getentropy.c`
- **Purpose/Integration:** Implements `getentropy` via `getrandom`.
- **Key symbols/config:** enforces max 256 bytes (`EIO`), retries on `EINTR`, no cancellation point.
- **Dependencies:** `getrandom` syscall wrapper and errno.
- **Risks/Study notes:** Treats zero-byte read as `EIO`; blocks during early boot entropy starvation.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/gethostid.c`
- **Purpose/Integration:** `gethostid`/`sethostid` via `/etc/hostid` fallback to hostname->IPv4 heuristic.
- **Key symbols/config:** `HOSTIDFILE`, secure-mode restriction, NSS lookup loop with scratch buffer.
- **Dependencies:** nocancel I/O, resolver (`__gethostbyname_r`), passwd/network headers.
- **Risks/Study notes:** Heuristic hostid is weak/non-unique; secure mode forbids mutation; legacy API semantics.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getipv4sourcefilter.c`
- **Purpose/Integration:** IPv4 multicast source-filter query wrapper.
- **Key symbols/config:** builds `ip_msfilter`, `IP_MSFILTER_SIZE(*numsrc)`, `__getsockopt`.
- **Dependencies:** socket APIs, scratch buffer allocator.
- **Risks/Study notes:** Caller-provided `numsrc` doubles as input/output capacity; truncation copying is intentional.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getitimer.c`
- **Purpose/Integration:** time64-aware `getitimer` implementation on Linux/32 paths.
- **Key symbols/config:** `__getitimer64`, `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64`, conversion helpers.
- **Dependencies:** `tv32-compat.h`, syscall layer.
- **Risks/Study notes:** Conversion correctness is crucial near time range boundaries.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getloadavg.c`
- **Purpose/Integration:** Implements `getloadavg` via `sysinfo.loads`.
- **Key symbols/config:** `SI_LOAD_SHIFT` scaling, clamped `nelem`.
- **Dependencies:** `__sysinfo`, `array_length`.
- **Risks/Study notes:** Returns at most 3 values; no `/proc` parsing fallback here.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getlogin.c`
- **Purpose/Integration:** `getlogin` prefers `/proc/self/loginuid` path, then fd0/utmp fallback.
- **Key symbols/config:** includes generic unix implementation as `getlogin_fd0`.
- **Dependencies:** `__getlogin_r_loginuid` from companion file.
- **Risks/Study notes:** Returned static buffer is non-thread-safe by standard `getlogin` contract.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getlogin_r.c`
- **Purpose/Integration:** Reentrant login-name lookup with loginuid-first policy.
- **Key symbols/config:** `__getlogin_r_loginuid`, parsing `/proc/self/loginuid`, NSS `__getpwuid_r` with growable buffer.
- **Dependencies:** nocancel I/O, `scratch_buffer`, pwd/NSS.
- **Risks/Study notes:** Sentinel `uid_t -1` triggers fallback; careful error mapping (`ENOENT`, `ERANGE`, `EINVAL`).

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getpagesize.c`
- **Purpose/Integration:** Returns runtime loader-provided page size.
- **Key symbols/config:** `GLRO(dl_pagesize)` assertion.
- **Dependencies:** `ldsodefs.h`.
- **Risks/Study notes:** Assumes loader initialized value nonzero; assert indicates startup invariant.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getpeername.c`
- **Purpose/Integration:** `getpeername` wrapper with socketcall fallback for old ABIs.
- **Key symbols/config:** `__ASSUME_GETPEERNAME_SYSCALL`, `SOCKETCALL`.
- **Dependencies:** socket syscall compat layer.
- **Risks/Study notes:** Behavior diverges by architecture/kernel syscall model.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getpriority.c`
- **Purpose/Integration:** Converts Linux biased syscall return to POSIX priority.
- **Key symbols/config:** `PZERO 20`, `res = PZERO - res`.
- **Dependencies:** `getpriority` syscall wrapper.
- **Risks/Study notes:** Must preserve errno semantics where syscall can legitimately return negative priorities.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getpt.c`
- **Purpose/Integration:** Opens PTY master (`/dev/ptmx`) and exposes `posix_openpt`/`getpt`.
- **Key symbols/config:** `_PATH_DEVPTMX`, `O_RDWR` in `__getpt`.
- **Dependencies:** `__open`, paths constants.
- **Risks/Study notes:** Leaves permission/ownership setup to `grantpt`/kernel devpts policy.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getrandom-internal.h`
- **Purpose/Integration:** Declares internal getrandom state lifecycle hooks.
- **Key symbols/config:** early init, fork reset, thread-state release APIs.
- **Dependencies:** `pthreadP.h` (internal thread struct).
- **Risks/Study notes:** Interfaces tie randomness implementation to thread/fork internals.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getrandom.c`
- **Purpose/Integration:** Main `getrandom` implementation with optional vDSO acceleration and syscall fallback.
- **Key symbols/config:** per-thread opaque state pool, reservation bit for reentrancy, fork/thread cleanup hooks, cancellable/nocancel variants.
- **Dependencies:** vDSO pointers from loader, mmap/locks/signals/TLS internals.
- **Risks/Study notes:** Complex concurrency/fork-safety barriers; subtle state-list invariants; fallback paths for `EAGAIN` and missing vDSO are critical.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getrlimit.c`
- **Purpose/Integration:** 32-bit `rlim_t` getrlimit compatibility layer.
- **Key symbols/config:** prefers `ugetrlimit`; symbol versioning for old broken `RLIM_INFINITY`.
- **Dependencies:** `shlib-compat.h`, syscall macros.
- **Risks/Study notes:** ABI-compat behavior differs across symbol versions and old kernels.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getrlimit64.c`
- **Purpose/Integration:** `getrlimit64` via `prlimit64`, plus alias/version glue.
- **Key symbols/config:** `__RLIM_T_MATCHES_RLIM64_T`, compat mapping for older `getrlimit64`.
- **Dependencies:** shlib compatibility and resource types.
- **Risks/Study notes:** Legacy compatibility branch rewrites infinity semantics (`RLIM64_INFINITY >> 1`).

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getrusage.c`
- **Purpose/Integration:** time64-safe `getrusage` wrappers.
- **Key symbols/config:** `__getrusage64`, conditional conversion from `__rusage32`.
- **Dependencies:** `tv32-compat.h`.
- **Risks/Study notes:** Conversion path must remain consistent with kernel struct evolution.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getsockname.c`
- **Purpose/Integration:** `getsockname` wrapper with possible socketcall fallback.
- **Key symbols/config:** `__ASSUME_GETSOCKNAME_SYSCALL`.
- **Dependencies:** socket compat layer.
- **Risks/Study notes:** Legacy arch behavior hinges on socketcall multiplexer.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getsockopt.c`
- **Purpose/Integration:** `getsockopt` wrapper with time64 compatibility fallback for `SOL_SOCKET` timeout/timestamp options.
- **Key symbols/config:** `getsockopt32`, `COMPAT_SO_*` option remapping on `ENOPROTOOPT`.
- **Dependencies:** `socket-constants-time64.h`, timeval conversion helpers.
- **Risks/Study notes:** Truncation semantics intentionally follow POSIX; fallback only for known options.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getsourcefilter.c`
- **Purpose/Integration:** Generic multicast source-filter query (`getsourcefilter`).
- **Key symbols/config:** protocol-level mapping `sol_map`, helper `__get_sol`, `GROUP_FILTER_SIZE`.
- **Dependencies:** many protocol sockaddr headers, `__getsockopt`, scratch buffer.
- **Risks/Study notes:** Socket-level inference by sockaddr size/family can be ambiguous; returns `EINVAL` when no mapping.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getsourcefilter.h`
- **Purpose/Integration:** Internal prototype for `__get_sol`.
- **Key symbols/config:** `attribute_hidden` declaration.
- **Dependencies:** used by source-filter implementations/tests.
- **Risks/Study notes:** Small header but central to solver reuse.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/getsysstats.c`
- **Purpose/Integration:** Implements `get_nprocs*`, `get_phys_pages`, `get_avphys_pages`.
- **Key symbols/config:** layered CPU counting (`sysfs` -> `/proc/stat` -> `sched_getaffinity`), safe line reader, `sysinfo_mempages` overflow-avoid math.
- **Dependencies:** nocancel I/O, sysinfo syscall, CPU set macros.
- **Risks/Study notes:** Conservative fallback to `2` CPUs when uncertain (for atomic safety assumptions); parser robustness matters.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/gettimeofday.c`
- **Purpose/Integration:** `gettimeofday` with vDSO/ifunc path or clock_gettime64-based fallback.
- **Key symbols/config:** `USE_IFUNC_GETTIMEOFDAY`, timezone-zeroing behavior, time64 conversions.
- **Dependencies:** vdso loader hooks, time conversion helpers.
- **Risks/Study notes:** ABI differences by build mode (`SHARED`, timesize); timezone pointer is legacy and always zero-filled.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/glibcsyscalls.py`
- **Purpose/Integration:** Tooling for syscall list extraction/validation/queries across architectures.
- **Key symbols/config:** `SyscallNamesList`, pseudo-syscall regex filters, arch header discovery, CLI subcommands.
- **Dependencies:** `glibcextract`, kernel headers/macros, filesystem walk.
- **Risks/Study notes:** Strict parser catches ordering/syntax bugs; error string formatting has minor typo patterns but functional intent is clear.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/glob-lstat-compat.c`
- **Purpose/Integration:** Older `glob` variant avoiding `gl_lstat` callback use under `GLOB_ALTDIRFUNC`.
- **Key symbols/config:** macro-reconfigured include of `posix/glob.c`, compat symbol export windows.
- **Dependencies:** `kernel_stat.h`, `shlib-compat.h`.
- **Risks/Study notes:** Macro-based code generation is brittle; symbol-version gating determines runtime behavior on old binaries.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/glob.c`
- **Purpose/Integration:** Main Linux glob build using stat/lstat64 wiring.
- **Key symbols/config:** maps `GLOB_LSTAT`/`GLOB_STAT64` before including shared `glob.c`; aliases for `glob64` when types match.
- **Dependencies:** `kernel_stat.h`, shared POSIX glob core.
- **Risks/Study notes:** Behavior mostly driven by macro composition and `XSTAT_IS_XSTAT64`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/glob64-lstat-compat.c`
- **Purpose/Integration:** 64-bit glob compatibility variant without `gl_lstat` callback path.
- **Key symbols/config:** activated only when `!XSTAT_IS_XSTAT64`; custom `dirent64`, `glob64_t` mappings.
- **Dependencies:** `posix/glob.c`, shlib compat.
- **Risks/Study notes:** Highly conditional legacy surface; easy to regress with macro drift.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/glob64-time64.c`
- **Purpose/Integration:** Time64-specific `glob64` implementation for 32-bit `time_t` ABIs.
- **Key symbols/config:** remaps stat types/functions to `__stat64_t64` and `__fstatat64_time64`.
- **Dependencies:** shared glob core, time64 stat wrappers.
- **Risks/Study notes:** Ensures Y2038-safe stat timestamps in glob traversal.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/glob64.c`
- **Purpose/Integration:** Native `glob64` implementation on systems where `stat`/`stat64` differ.
- **Key symbols/config:** conditionally builds from shared glob core; symbol versioning around `GLIBC_2_27`.
- **Dependencies:** dirent64/readdir64 and stat64 wrappers.
- **Risks/Study notes:** ABI exposure varies by `GLOB_NO_OLD_VERSION`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/globfree.c`
- **Purpose/Integration:** Linux-specific `globfree` wiring and `globfree64` alias when types match.
- **Key symbols/config:** includes shared `globfree.c`, weak alias export.
- **Dependencies:** `kernel_stat.h`, shared globfree core.
- **Risks/Study notes:** Mostly symbol/ABI plumbing.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/globfree64-time64.c`
- **Purpose/Integration:** Frees allocations for time64 glob64 variant.
- **Key symbols/config:** `glob_t` remapped to `glob64_time64_t`; hidden def export.
- **Dependencies:** shared `globfree.c`.
- **Risks/Study notes:** Must stay in lockstep with allocator behavior of `glob64-time64.c`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/globfree64.c`
- **Purpose/Integration:** `globfree64` implementation when `glob` and `glob64` differ.
- **Key symbols/config:** macro remap to `glob64_t`, `stat64`.
- **Dependencies:** shared globfree core.
- **Risks/Study notes:** Conditional build prevents duplicate symbols on unified ABIs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/grantpt.c`
- **Purpose/Integration:** `grantpt` Linux check-only implementation (kernel/devpts owns permissions).
- **Key symbols/config:** validates PTY master via `ioctl(TIOCGPTN)`, maps `ENOTTY` to `EINVAL`.
- **Dependencies:** ioctl/termios.
- **Risks/Study notes:** Does not actively chmod/chown; relies on system PTY policy.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/hugepages.c`
- **Purpose/Integration:** Reads transparent and explicit hugepage configuration helpers.
- **Key symbols/config:** `__get_thp_size`, `__get_thp_mode`, `__get_hugepage_config`, directory scan of `/sys/kernel/mm/hugepages`.
- **Dependencies:** nocancel I/O, `getdents64`, mmap flags encoding (`MAP_HUGE_SHIFT`).
- **Risks/Study notes:** String-format parsing is kernel-file-format sensitive; rtld excludes heavier paths.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/if_index.c`
- **Purpose/Integration:** Implements `if_nametoindex`, `if_indextoname`, `if_nameindex`, and free helper.
- **Key symbols/config:** ioctl fast paths plus netlink dump for enumeration.
- **Dependencies:** `netlinkaccess.h`, socket/ioctl, memory alloc.
- **Risks/Study notes:** Netlink sequencing checks protect against stale messages; memory cleanup on partial failures is essential.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/ifaddrs.c`
- **Purpose/Integration:** Core Linux `getifaddrs/freeifaddrs` via netlink (`RTM_GETLINK` + `RTM_GETADDR`).
- **Key symbols/config:** `ifaddrs_storage` packed allocation, link-index mapping, retry on `NLM_F_DUMP_INTR` via `-EAGAIN`.
- **Dependencies:** netlink helpers, scratch buffers, address-family parsing.
- **Risks/Study notes:** Very stateful parser; interface changes during dump are handled by retry loop.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/ifreq.c`
- **Purpose/Integration:** Internal helper to fetch interface list via `SIOCGIFCONF`.
- **Key symbols/config:** dynamic buffer sizing, optional external socket FD use.
- **Dependencies:** `ifreq.h`, ioctl/socket helpers.
- **Risks/Study notes:** Best-effort sizing can race interface churn; returns empty list on failures without hard errors here.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/inotify_init.c`
- **Purpose/Integration:** `inotify_init` wrapper, with fallback to `inotify_init1(0)` if needed.
- **Key symbols/config:** compile-time `__NR_inotify_init` check.
- **Dependencies:** syscall layer.
- **Risks/Study notes:** Fallback keeps semantics but depends on presence of newer syscall.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/internal-ioctl.h`
- **Purpose/Integration:** Arch hook point for ioctl customization.
- **Key symbols/config:** default `__ioctl_arch` returns `false` (no override).
- **Dependencies:** included by generic `ioctl.c`.
- **Risks/Study notes:** Arch ports can intercept request handling; default path is direct syscall.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/internal-signals.h`
- **Purpose/Integration:** Internal signal constants/utilities for pthread/cancellation/setxid/timers.
- **Key symbols/config:** `SIGCANCEL`, `SIGSETXID`, reserved RT signals, full-mask helpers via `rt_sigprocmask`.
- **Dependencies:** `internal-sigset.h`, signal/sysdep internals.
- **Risks/Study notes:** Internal signals must be excluded from user masks in many paths; wrong handling can break cancellation/setxid.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/internal-sigset.h`
- **Purpose/Integration:** Internal sigset type and bitwise operations.
- **Key symbols/config:** `internal_sig*` helpers (`add/del/member/and/or/empty/fill`).
- **Dependencies:** `sigsetops.h` constants/macros.
- **Risks/Study notes:** Mirrors kernel-sized signal set, enabling low-level syscalls without public API constraints.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/internal-stat.h`
- **Purpose/Integration:** Internal stat feature-selection macros.
- **Key symbols/config:** computes `FSTATAT_USE_STATX` from word size/time32/syscall availability.
- **Dependencies:** stat conversion headers and syscall macros.
- **Risks/Study notes:** Central policy switch for stat backend choice on tricky ABIs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/internal_statvfs.c`
- **Purpose/Integration:** Converts `statfs{,64}` kernel data to `statvfs{,64}` structures.
- **Key symbols/config:** fills fields, derives `f_favail`, maps `f_flag` via `ST_VALID` xor, handles fsid packing.
- **Dependencies:** kernel statfs headers, statvfs structs.
- **Risks/Study notes:** `f_favail` is acknowledged heuristic; fsid truncation may occur on size mismatch.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/internal_statvfs.h`
- **Purpose/Integration:** Internal prototypes for statvfs conversion helpers.
- **Key symbols/config:** hidden declarations for `__internal_statvfs{,64}`.
- **Dependencies:** statvfs/statfs types.
- **Risks/Study notes:** Contract boundary between syscall collectors and conversion logic.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/ioctl.c`
- **Purpose/Integration:** Generic libc `ioctl` implementation with varargs extraction.
- **Key symbols/config:** optional `__ioctl_arch` override; otherwise `INTERNAL_SYSCALL_CALL(ioctl)`.
- **Dependencies:** `internal-ioctl.h`, syscall macros.
- **Risks/Study notes:** Correct errno translation from internal syscall conventions is critical.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/ipc_ops.h`
- **Purpose/Integration:** Numeric opcodes for old `ipc` syscall multiplexer.
- **Key symbols/config:** `IPCOP_*` constants for sem/msg/shm operations.
- **Dependencies:** used by SysV IPC wrappers.
- **Risks/Study notes:** ABI constants must match kernel exactly.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/ipc_priv.h`
- **Purpose/Integration:** SysV IPC ABI compatibility definitions/macros.
- **Key symbols/config:** `__IPC_64`, old `ipc_perm`, argument shims, `__IPC_TIME64`, translation flags.
- **Dependencies:** `kernel-features.h`, `ipc_ops.h`, `sys/ipc.h`.
- **Risks/Study notes:** Handles old ABI quirks, including endianness/padding-sensitive mode field translation.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/isatty.c`
- **Purpose/Integration:** Implements `isatty` via `ioctl(TCGETS2)` probe.
- **Key symbols/config:** no parsing; success of ioctl indicates terminal.
- **Dependencies:** `termios_internals.h`.
- **Risks/Study notes:** Depends on termios2 ioctl mapping compatibility.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/isatty_nostatus.c`
- **Purpose/Integration:** Internal `isatty` variant preserving errno.
- **Key symbols/config:** uses `INTERNAL_SYSCALL_CALL`.
- **Dependencies:** termios internals and syscall layer.
- **Risks/Study notes:** Useful in contexts where status checks must not clobber prior errno.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/k_termios.h`
- **Purpose/Integration:** Defines kernel-facing `termios2` struct and ioctl compatibility mappings.
- **Key symbols/config:** `TCGETS2/TCSETS2` fallback/remap logic (notably Alpha hack).
- **Dependencies:** `termios_arch.h`, kernel feature macros.
- **Risks/Study notes:** Structure layout must match kernel ABI exactly per arch.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/kernel-features.h`
- **Purpose/Integration:** Compile-time kernel feature assumption matrix.
- **Key symbols/config:** many `__ASSUME_*` macros gated by `__LINUX_KERNEL_VERSION` and ABI sizes.
- **Dependencies:** consumed widely across sysdeps wrappers.
- **Risks/Study notes:** Incorrect assumptions can silently pick wrong syscall path or fallback behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/kernel-posix-cpu-timers.h`
- **Purpose/Integration:** Encodes/decodes Linux CPU-clock `clockid_t` bit layout.
- **Key symbols/config:** `CPUCLOCK_*` macros and `make_process/thread_cpuclock`.
- **Dependencies:** clock/timer wrappers.
- **Risks/Study notes:** Bit math correctness is essential for pid/tid targeting.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/kernel-posix-timers.h`
- **Purpose/Integration:** Internal POSIX timer infrastructure and SIGEV_THREAD representation.
- **Key symbols/config:** helper-thread globals, timer-id encoding (negative pointer-tag scheme), compat arrays for old `timer_t` ABI.
- **Dependencies:** pthread internals, signal/timer APIs.
- **Risks/Study notes:** ID encoding relies on pointer alignment and signed representation assumptions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/kernel_sigaction.h`
- **Purpose/Integration:** Defines kernel ABI `sigaction` struct and restorer hooks.
- **Key symbols/config:** `HAS_SA_RESTORER`, `SET/RESET_SA_RESTORER` extension points.
- **Dependencies:** used by `libc_sigaction.c` and arch overrides.
- **Risks/Study notes:** Mismatch with kernel struct breaks signal delivery ABI.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/kernel_stat.h`
- **Purpose/Integration:** Global stat ABI assumptions for Linux sysdeps.
- **Key symbols/config:** `XSTAT_IS_XSTAT64=1`, `STAT_IS_KERNEL_STAT=1`, `STATFS_IS_STATFS64` linkage.
- **Dependencies:** stat-family wrappers and glob/statvfs builders.
- **Risks/Study notes:** Central compile-time switch impacting many compatibility branches.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/kstat_cp.h`
- **Purpose/Integration:** Empty extension hook for arch-specific stat copy conversions.
- **Key symbols/config:** intentionally blank default.
- **Dependencies:** included by internal stat conversion headers.
- **Risks/Study notes:** Ports needing conversion must override; absence implies direct-compatible layout.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lchown.c`
- **Purpose/Integration:** `lchown` wrapper; direct syscall or `fchownat(..., AT_SYMLINK_NOFOLLOW)` fallback.
- **Key symbols/config:** compile-time `__NR_lchown` selection.
- **Dependencies:** `unistd`, `fcntl`, syscall macros.
- **Risks/Study notes:** Symlink semantics preserved via `AT_SYMLINK_NOFOLLOW` fallback.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/ldsodefs.h`
- **Purpose/Integration:** Linux overlay enabling `HAVE_AUX_VECTOR` before including generic loader defs.
- **Key symbols/config:** thin preprocessor wrapper.
- **Dependencies:** included throughout loader-aware sysdeps.
- **Risks/Study notes:** Tiny but important for auxv-driven feature detection/vDSO setup.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/libc-vdso.h`
- **Purpose/Integration:** Defines `VDSO_IFUNC_RET` adjustment hook (default identity).
- **Key symbols/config:** macro used in IFUNC resolver return path.
- **Dependencies:** archs may override for ABI (e.g., ELFv1 descriptors).
- **Risks/Study notes:** Needed for correct vDSO function pointer form on special ABIs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/libc_fatal.c`
- **Purpose/Integration:** Linux fatal-report write path using raw `writev` retries.
- **Key symbols/config:** `writev_for_fatal` loops on `EINTR`, then includes POSIX core fatal logic.
- **Dependencies:** internal syscall macros, `sys/uio.h`.
- **Risks/Study notes:** Designed to work in catastrophic contexts; avoids stdio dependencies.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/libc_sigaction.c`
- **Purpose/Integration:** Core `__libc_sigaction` syscall wrapper translating between libc and kernel structs.
- **Key symbols/config:** `kernel_sigaction`, `SET/RESET_SA_RESTORER`, `STUB` for SPARC sigsetsize quirk.
- **Dependencies:** syscall layer, signal headers.
- **Risks/Study notes:** Signal ABI translation is architecture-sensitive; mask-size comment highlights longstanding kernel/userspace size tension.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/librt-compat.c`
- **Purpose/Integration:** Pulls removed `librt` symbol versions into libc compatibility surface.
- **Key symbols/config:** placeholder symbol version for timer ABI transition (`GLIBC_2_3_3`).
- **Dependencies:** `rt/librt-compat.c`, timer compatibility macros.
- **Risks/Study notes:** Pure ABI-compat glue for old binaries.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/link.c`
- **Purpose/Integration:** `link` wrapper with `linkat` fallback.
- **Key symbols/config:** `__NR_link` compile-time switch.
- **Dependencies:** syscall layer, `AT_FDCWD`.
- **Risks/Study notes:** Preserves classic semantics across kernels lacking old syscall entry.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/linux_fsinfo.h`
- **Purpose/Integration:** In-tree copy of FS magic/link-limit constants to avoid kernel header clashes.
- **Key symbols/config:** many `*_SUPER_MAGIC` and `*_LINK_MAX` defines.
- **Dependencies:** used by filesystem-related libc logic/tests.
- **Risks/Study notes:** Must be updated as kernel adds filesystems; stale values can affect feature detection/reporting.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/listen.c`
- **Purpose/Integration:** `listen` wrapper with socketcall fallback.
- **Key symbols/config:** `__ASSUME_LISTEN_SYSCALL`; alias `__listen`.
- **Dependencies:** socketcall compat.
- **Risks/Study notes:** Old-ABI support only; modern kernels take direct syscall path.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/local-setxid.h`
- **Purpose/Integration:** Macros for local-thread-only effective UID/GID changes.
- **Key symbols/config:** choose `setresuid32/setresgid32` vs non-32 variants.
- **Dependencies:** syscall macros.
- **Risks/Study notes:** Used in threaded setxid orchestration; only local change, not full process-wide sync.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lseek.c`
- **Purpose/Integration:** 32-bit `off_t` `lseek` wrapper with overflow detection.
- **Key symbols/config:** `_llseek` path if available; `lseek_overflow` returns `EOVERFLOW`.
- **Dependencies:** syscall macros, type conversions.
- **Risks/Study notes:** Prevents silent truncation from 64-bit kernel result to 32-bit API.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lseek64.c`
- **Purpose/Integration:** 64-bit `lseek64` wrapper plus alias/symbol compatibility.
- **Key symbols/config:** `_llseek` fallback handling; `llseek` compat symbol exports.
- **Dependencies:** shlib compat, syscall layer.
- **Risks/Study notes:** Extensive aliasing must stay consistent to avoid ABI symbol regressions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lstat.c`
- **Purpose/Integration:** Non-xstat64 `lstat` implemented via `fstatat(..., AT_SYMLINK_NOFOLLOW)`.
- **Key symbols/config:** compiled only when `!XSTAT_IS_XSTAT64`.
- **Dependencies:** `__fstatat`, `AT_FDCWD`.
- **Risks/Study notes:** Small adapter for legacy ABI split.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lstat64.c`
- **Purpose/Integration:** `lstat64`/time64 wrappers via `__fstatat64_time64`.
- **Key symbols/config:** `__lstat64_time64`, conversion `__cp_stat64_t64_stat64`, aliases to `lstat` on unified ABIs.
- **Dependencies:** stat/time conversion helpers.
- **Risks/Study notes:** Y2038-safe conversion path; multiple alias layers.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lutimes.c`
- **Purpose/Integration:** `lutimes` implemented through `utimensat` helper with symlink nofollow.
- **Key symbols/config:** timeval64<->timespec64 conversion, `AT_SYMLINK_NOFOLLOW`.
- **Dependencies:** time conversion helpers, `__utimensat64_helper`.
- **Risks/Study notes:** Maintains symlink semantics; timesize wrapper can raise range issues.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lxstat.c`
- **Purpose/Integration:** Legacy `__lxstat` compatibility dispatcher for non-xstat64 ABIs.
- **Key symbols/config:** `_STAT_VER_KERNEL`/default switch, `fstatat64`/`lstat`/`lstat64` with conversion.
- **Dependencies:** `xstatconv.h`, overflow helpers, shlib compat.
- **Risks/Study notes:** Versioned behavior is ABI-sensitive; wrong `vers`/arch assumptions yield `EINVAL`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/lxstat64.c`
- **Purpose/Integration:** `__lxstat64` compatibility dispatcher across diverse kernel stat interfaces.
- **Key symbols/config:** syscall matrix (`lstat`, `lstat64`, `newfstatat`, `statx`), symbol versioning (`GLIBC_2_1/2_2`).
- **Dependencies:** `xstatconv`, `statx_cp`, shlib compat.
- **Risks/Study notes:** Complex per-arch branching; correctness hinges on compile-time syscall feature macros.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/machine-sp.h`
- **Purpose/Integration:** Returns current stack pointer from `CURRENT_STACK_FRAME`.
- **Key symbols/config:** inline `__thread_stack_pointer`.
- **Dependencies:** `stackinfo.h`.
- **Risks/Study notes:** Low-level primitive used by runtime internals; arch macro must be accurate.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/malloc-sysdep.h`
- **Purpose/Integration:** Linux-specific malloc policy helper for heap shrinking decisions.
- **Key symbols/config:** `check_may_shrink_heap` checks secure mode and `/proc/sys/vm/overcommit_memory == 2`; `HAVE_MREMAP`.
- **Dependencies:** nocancel file I/O and glibc secure flag.
- **Risks/Study notes:** Caches decision statically; procfs absence leaves default behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mkdir.c`
- **Purpose/Integration:** `mkdir` wrapper with `mkdirat` fallback.
- **Key symbols/config:** `__NR_mkdir` check.
- **Dependencies:** syscall layer, `AT_FDCWD`.
- **Risks/Study notes:** Straightforward compatibility bridge.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mknodat.c`
- **Purpose/Integration:** `mknodat` wrapper validating 64-bit `dev_t` to 32-bit kernel device encoding.
- **Key symbols/config:** truncation check `k_dev != dev` -> `EINVAL`.
- **Dependencies:** syscall wrapper.
- **Risks/Study notes:** Explicitly rejects device numbers not representable in kernel ABI format.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mlock2.c`
- **Purpose/Integration:** `mlock2` wrapper with fallback semantics to `mlock`.
- **Key symbols/config:** if no `__ASSUME_MLOCK2`: `flags==0` uses `mlock`; missing syscall with nonzero flags -> `EINVAL`.
- **Dependencies:** `sys/mman.h`, syscall macros.
- **Risks/Study notes:** Intentionally maps `ENOSYS` to API-level invalid-flag behavior for compatibility.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mmap.c`
- **Purpose/Integration:** 32-bit `off_t` mmap wrapper with page-unit offset validation.
- **Key symbols/config:** `MMAP_OFF_LOW_MASK`, `mmap2` vs `mmap`, optional `MMAP_ADJUST_OFFSET`.
- **Dependencies:** `mmap_internal.h`, syscall macros.
- **Risks/Study notes:** Rejects unaligned offsets early; architecture overrides may alter offset interpretation.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mmap64.c`
- **Purpose/Integration:** `mmap64` wrapper with strict offset masking and unified aliasing when `off_t==off64_t`.
- **Key symbols/config:** `MMAP_OFF_MASK` combines high/low constraints, `MMAP_PREPARE` hook.
- **Dependencies:** `mmap_internal.h`, syscall wrappers, shlib aliases.
- **Risks/Study notes:** Prevents silent offset truncation especially with `mmap2` page-shifted ABI.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mmap_call.h`
- **Purpose/Integration:** Macro indirection for mmap syscall invocation forms.
- **Key symbols/config:** `MMAP_CALL`, `MMAP_CALL_INTERNAL`.
- **Dependencies:** `sysdep` syscall macro set.
- **Risks/Study notes:** Central hook for arch/platform specialization of mmap call ABI.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mmap_internal.h`
- **Purpose/Integration:** Shared mmap constants/runtime page-unit handling.
- **Key symbols/config:** `MMAP2_PAGE_UNIT`, runtime `page_unit` when unknown, alignment mask macros.
- **Dependencies:** `mmap_call.h`, `__getpagesize` when needed.
- **Risks/Study notes:** Runtime page-unit path supports multi-page-size arch quirks.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_close.c`
- **Purpose/Integration:** `mq_close` implemented as plain `close` syscall on mqueue descriptor.
- **Key symbols/config:** versioned symbol moved into libc (`GLIBC_2_34`) with librt compat export.
- **Dependencies:** shlib compat.
- **Risks/Study notes:** Symbol migration (librt -> libc) is the main integration concern.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_getattr.c`
- **Purpose/Integration:** `mq_getattr` delegates to `mq_setattr(..., NULL, out)`.
- **Key symbols/config:** versioned/hidden symbol plumbing.
- **Dependencies:** `mq_setattr` wrapper.
- **Risks/Study notes:** Semantic simplicity; ABI versioning remains important.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_notify.c`
- **Purpose/Integration:** `mq_notify` implementation, including full SIGEV_THREAD emulation using netlink + helper thread.
- **Key symbols/config:** `notify_data` cookie, `NOTIFY_*` codes, one-time netlink init, barrier sync with spawned callback thread.
- **Dependencies:** pthread internals, sockets/netlink, nocancel ops, signal masking helpers.
- **Risks/Study notes:** Concurrency-heavy; thread creation failures are mostly silent to caller by design constraints; fork reinit path exists.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_open.c`
- **Purpose/Integration:** `mq_open` wrapper validates POSIX name format and forwards to syscall.
- **Key symbols/config:** requires leading `/`, strips it for kernel call; fortified `___mq_open_2` hard-fails bad variadic use.
- **Dependencies:** varargs, fortify, shlib compat.
- **Risks/Study notes:** API misuse detection via fortify; strict name rule maps to `EINVAL`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_receive.c`
- **Purpose/Integration:** `mq_receive` convenience wrapper over `__mq_timedreceive(..., NULL)`.
- **Key symbols/config:** symbol version migration to libc.
- **Dependencies:** timedreceive implementation.
- **Risks/Study notes:** Thin layer; timeout/cancellation semantics inherited from timed variant.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_send.c`
- **Purpose/Integration:** `mq_send` convenience wrapper over `__mq_timedsend(..., NULL)`.
- **Key symbols/config:** versioned symbol mapping.
- **Dependencies:** timed send path.
- **Risks/Study notes:** Behavior/cancellation inherited from timed syscall wrapper.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_setattr.c`
- **Purpose/Integration:** Direct wrapper for `mq_getsetattr` syscall.
- **Key symbols/config:** `__mq_setattr` versioned in libc and compat-exported.
- **Dependencies:** syscall layer, shlib compatibility.
- **Risks/Study notes:** Kernel ABI coupling is direct and simple.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_timedreceive.c`
- **Purpose/Integration:** Time64-aware cancellable timed mqueue receive.
- **Key symbols/config:** `___mq_timedreceive_time64`, `__ASSUME_TIME64_SYSCALLS`, ENOSYS fallback, overflow detection for large `tv_sec`.
- **Dependencies:** cancellation syscall bridge, time conversion helpers, symbol versioning.
- **Risks/Study notes:** Correctly distinguishes true syscall failure vs missing time64 syscall; returns `EOVERFLOW` in unsupported large-time cases.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_timedsend.c`
- **Purpose/Integration:** Time64-aware cancellable timed mqueue send.
- **Key symbols/config:** same pattern as timedreceive (`*_time64`, fallback to 32-bit timespec).
- **Dependencies:** cancellation/syscall wrappers and time conversion utilities.
- **Risks/Study notes:** Y2038 behavior hinges on overflow and ENOSYS fallback logic.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mq_unlink.c`
- **Purpose/Integration:** `mq_unlink` wrapper with name validation and errno normalization.
- **Key symbols/config:** requires leading `/`; maps kernel `EPERM` to POSIX `EACCES`.
- **Dependencies:** internal syscall + error translation macros.
- **Risks/Study notes:** Subtle errno mapping ensures standards conformance.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mremap-failure.h`
- **Purpose/Integration:** Test-support helper mapping `mremap` `EINVAL` failures to `EXIT_UNSUPPORTED`.
- **Key symbols/config:** `mremap_failure_exit`.
- **Dependencies:** test framework `support/check.h`.
- **Risks/Study notes:** Distinguishes unsupported kernel behavior from generic test failure.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mremap.c`
- **Purpose/Integration:** libc `mremap` wrapper with varargs handling for optional new address.
- **Key symbols/config:** validates allowed flags (`MREMAP_KNOWN_BITS`), extracts `new_addr` only when required.
- **Dependencies:** syscall layer, `sys/mman.h`.
- **Risks/Study notes:** Unknown flag rejection prevents undefined kernel interactions; varargs contract must match caller flags.

