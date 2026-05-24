# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/close_nocancel_nostatus.c

Source group: `group-003057-508ffbe9a75c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/Implies`
- **Purpose/role:** Declares Linux sysdeps layering: always pull in `nptl`, shared GNU code, and `unix/inet`.
- **Key items/deps:** Tokens `nptl`, `gnu`, `unix/inet` drive sysdeps resolution order.
- **Risks/study notes:** Small but foundational; wrong ordering changes selected implementations across libc.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/Makefile`
- **Purpose/role:** Linux-specific build/test wiring across many glibc subdirs; generates syscall/header artifacts and registers Linux routines/tests.
- **Key items/deps:** `update-syscall-lists`, `sysdeps-linux-python-*`, generated `bits/syscall.h`, many `tests*`, `sysdep_routines`, `sysdep_headers`, time64/rseq/pidfd/openat2/mount/signal/socket test pipelines.
- **Integration/risk:** Central integration hub between kernel UAPI, Python/AWK scripts, and ABI tests; high regression surface if syscall list, generated headers, or conditional subdir blocks diverge.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/Versions`
- **Purpose/role:** Symbol-version map for Linux libc/librt/ld exports.
- **Key items/deps:** Version nodes `GLIBC_2.0`..`GLIBC_2.43`, `GLIBC_PRIVATE`, `TIME64_NON_DEFAULT` blocks, pidfd/spawn/rseq/sched/new termios symbols.
- **Risks/study notes:** ABI-critical; contains suspicious entries (`__pselec64`, duplicate `__nanosleep64`/`__utimes64`) worth verifying against canonical upstream map.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/_G_config.h`
- **Purpose/role:** Linux stdio config toggles for mmap/mremap support.
- **Key items/deps:** `_G_HAVE_MMAP=1`, `_G_HAVE_MREMAP=1`.
- **Risks/study notes:** Small but affects stdio internals and fallback paths.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/____longjmp_chk.c`
- **Purpose/role:** Fortified `longjmp` validator preventing unsafe jump to uninitialized frame.
- **Key items/deps:** `JB_FRAME_ADDRESS`, stack direction macros, `sigaltstack` check, `__fortify_fail`.
- **Risks/study notes:** Security-sensitive control-flow check; alternate-stack bounds logic is subtle and arch-dependent.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/_exit.c`
- **Purpose/role:** `_exit` wrapper uses `exit_group` in a non-returning loop.
- **Key items/deps:** `INLINE_SYSCALL(exit_group)`, optional `ABORT_INSTRUCTION`, aliases `_Exit`.
- **Risks/study notes:** Ensures process-wide termination; loop handles impossible-return kernel anomalies.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/a.out.h`
- **Purpose/role:** Legacy GNU a.out format structures/macros.
- **Key items/deps:** `struct exec`, `nlist`, relocation structs, magic/machine/offset macros.
- **Risks/study notes:** Mostly compatibility legacy; macro-heavy pointer/arithmetic code can be misused easily.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/accept.c`
- **Purpose/role:** `accept` wrapper with cancellation semantics and syscall selection fallback.
- **Key items/deps:** `SYSCALL_CANCEL`, `SOCKETCALL_CANCEL`, `__ASSUME_ACCEPT*` feature macros.
- **Risks/study notes:** Correct cancellation-point behavior is the main contract.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/accept4.c`
- **Purpose/role:** `accept4` wrapper with direct syscall vs socketcall fallback.
- **Key items/deps:** `SYSCALL_CANCEL(accept4)` or `SOCKETCALL_CANCEL`.
- **Risks/study notes:** Flags handling delegated to kernel; cancellation behavior must stay consistent.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/access.c`
- **Purpose/role:** `access` implementation using `access` syscall or `faccessat` fallback.
- **Key items/deps:** `__NR_access` gate, `AT_FDCWD`.
- **Risks/study notes:** Legacy fallback may differ for edge permission semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/adjtime.c`
- **Purpose/role:** `adjtime` via `clock_adjtime` with 64-bit time core and 32-bit wrapper.
- **Key items/deps:** `__adjtime64`, `ADJ_OFFSET_SINGLESHOT`, conversion helpers.
- **Risks/study notes:** Overflow/normalization math is sensitive; validates microseconds/seconds bounds explicitly.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/adjtimex.c`
- **Purpose/role:** `adjtimex`/`ntp_adjtime` wrappers on `__clock_adjtime64` with symbol-version compatibility.
- **Key items/deps:** `___adjtimex64`, `VERSION_adjtimex`, alias/version blocks.
- **Risks/study notes:** ABI mapping is the core risk (multiple exported names/versions).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aio_misc.h`
- **Purpose/role:** Linux overrides for AIO helper thread setup and signal-mask handling.
- **Key items/deps:** `rt_sigprocmask` direct syscalls, detached minimal-stack pthread helpers.
- **Risks/study notes:** Signal-mask transitions are concurrency-sensitive; errors here can leak signals into helper threads.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aio_sigqueue.c`
- **Purpose/role:** Builds `siginfo_t` and sends async I/O completion signal via `rt_sigqueueinfo`.
- **Key items/deps:** `SI_ASYNCIO`, caller PID, `__getuid`, raw syscall.
- **Risks/study notes:** Explicit `memset` avoids stack data leakage into signal payload.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/alphasort64.c`
- **Purpose/role:** Locale-aware dirent64 sorter (`strcoll`) with compat symbol handling.
- **Key items/deps:** `_DIRENT_MATCHES_DIRENT64`, `versioned_symbol`, legacy `__old_dirent64` path.
- **Risks/study notes:** ABI compatibility across dirent layout generations is the main concern.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arch-fd_to_filename.h`
- **Purpose/role:** Defines procfs prefix for fd-to-path conversion helpers.
- **Key items/deps:** `FD_TO_FILENAME_PREFIX "/proc/self/fd/"`.
- **Risks/study notes:** Assumes procfs semantics/availability for fallback behaviors.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arch-fork.h`
- **Purpose/role:** Linux `arch_fork` helper using `clone` variants with fork-like flags.
- **Key items/deps:** `CLONE_CHILD_SETTID|CLONE_CHILD_CLEARTID|SIGCHLD`, multiple `__ASSUME_CLONE_*` calling conventions.
- **Risks/study notes:** ABI-variant correctness is critical; wrong argument order breaks process creation.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bind.c`
- **Purpose/role:** `bind` syscall/socketcall wrapper.
- **Key items/deps:** `__ASSUME_BIND_SYSCALL`, `SOCKETCALL`.
- **Risks/study notes:** Legacy socketcall path remains for old kernels/ABIs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/brk.c`
- **Purpose/role:** Implements `brk`, tracks global `__curbrk`.
- **Key items/deps:** `__brk_call`, weak alias `___brk_addr` for old toolchain/runtime quirks.
- **Risks/study notes:** Heap break contract is ancient and fragile; comparison-based error detection depends on kernel behavior.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/brk_call.h`
- **Purpose/role:** Inline kernel `brk` syscall invocation helper.
- **Key items/deps:** `INTERNAL_SYSCALL_CALL(brk, addr)`.
- **Risks/study notes:** Serves as low-level primitive reused in loader early allocation paths.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/cfsetspeed.c`
- **Purpose/role:** Linux `cfsetspeed` implementation with new symbol version and old-termios compat.
- **Key items/deps:** `___speed_to_cbaud`, `CBAUD/CIBAUD/IBSHIFT`, `GLIBC_2_42`, `_TERMIOS_OLD_COMPAT`.
- **Risks/study notes:** Bitfield encoding compatibility across termios generations is key.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/check_native.c`
- **Purpose/role:** Determines whether specific interfaces are “native” (not tunnel types) via netlink `RTM_GETLINK`.
- **Key items/deps:** NETLINK_ROUTE socket, `RTM_NEWLINK`, `ARPHRD_TUNNEL*`, nocancel I/O helpers.
- **Risks/study notes:** Netlink parsing must reject truncated/mismatched messages; graceful early-return behavior is intentional.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/check_pf.c`
- **Purpose/role:** Discovers IPv4/IPv6 availability and collects `in6addrinfo` via netlink, with cache.
- **Key items/deps:** `RTM_GETADDR`, `cached_data` refcounting, `__nscd_get_nl_timestamp`, locks/atomics.
- **Risks/study notes:** Complex shared cache lifecycle (lock + refcount + cancellation cleanup) is high-risk for leaks/UAF if changed.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/chmod.c`
- **Purpose/role:** `chmod` wrapper with `fchmodat` fallback.
- **Key items/deps:** `__NR_chmod`, `AT_FDCWD`.
- **Risks/study notes:** Minimal wrapper; behavior tied to kernel syscall set.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/chown.c`
- **Purpose/role:** `chown` wrapper with `fchownat` fallback.
- **Key items/deps:** `__NR_chown`, `AT_FDCWD`.
- **Risks/study notes:** Snippet shows `groups` identifier typo in syscall call (likely should be `group`); if present in source, this is a compile-breaking defect.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clock.c`
- **Purpose/role:** Implements ISO `clock()` using `CLOCK_PROCESS_CPUTIME_ID`.
- **Key items/deps:** `__clock_gettime64`, static assert `CLOCKS_PER_SEC==1000000`.
- **Risks/study notes:** Conversion arithmetic may overflow `clock_t` on long runtimes; standard allows wrap.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clock_adjtime.c`
- **Purpose/role:** `clock_adjtime` time64-first wrapper with ENOSYS fallback to 32-bit syscall.
- **Key items/deps:** `__clock_adjtime64`, `valid_timex*` conversions, `ADJ_SETOFFSET` overflow guard.
- **Risks/study notes:** Time64 fallback correctness and overflow signaling (`EOVERFLOW`) are critical for 32-bit ABIs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clock_getcpuclockid.c`
- **Purpose/role:** Computes process CPU clock ID and validates via `clock_getres`.
- **Key items/deps:** `make_process_cpuclock`, `clock_getres_time64` fallback.
- **Risks/study notes:** Returns `ESRCH` for invalid pid via kernel `EINVAL` mapping; subtle API contract.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clock_getres.c`
- **Purpose/role:** `clock_getres` with vDSO fast paths and time64 fallback.
- **Key items/deps:** `INLINE_VSYSCALL`, `__clock_getres64`, conversion helpers, compat symbols (librt->libc move).
- **Risks/study notes:** Multi-path resolution (vDSO/syscall/time32) can drift if one path diverges semantically.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clock_gettime.c`
- **Purpose/role:** `clock_gettime` with vDSO probing, time64 syscall, and 32-bit fallback.
- **Key items/deps:** `GLRO(dl_vdso_clock_gettime64/gettime)`, overflow checks for 32-bit `time_t`.
- **Risks/study notes:** Critical hot path; must preserve exact errno/overflow behavior and monotonic performance.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clock_nanosleep.c`
- **Purpose/role:** `clock_nanosleep` wrapper returning positive errno-style status per API.
- **Key items/deps:** cancellation syscall macros, CPU-clock handling (`PROCESS_CLOCK` remap), time64/32 fallback.
- **Risks/study notes:** Distinct return convention (not `-1/errno`) is easy to break; `rem` handling only for relative sleeps.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clock_settime.c`
- **Purpose/role:** `clock_settime` with nanosecond validation and time64 fallback.
- **Key items/deps:** `valid_nanoseconds`, `clock_settime64` then `clock_settime`.
- **Risks/study notes:** Correct `EINVAL`/`EOVERFLOW` mapping is ABI-visible.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clone-internal.c`
- **Purpose/role:** Internal abstraction over `clone3`/`clone`, including fallback mapping.
- **Key items/deps:** `struct clone_args` layout static asserts, stack growth adjustments, `__clone3_internal` probe cache.
- **Risks/study notes:** Highly ABI-sensitive; struct size/field offsets and stack direction logic must match kernel expectations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clone-pidfd-support.c`
- **Purpose/role:** Runtime probe for full pidfd usability (specifically `waitid(P_PIDFD)` support).
- **Key items/deps:** atomic cached state, `waitid` direct syscall with `INT_MAX`.
- **Risks/study notes:** Heuristic depends on kernel errno distinction (`EBADF` vs `EINVAL`).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clone3.c`
- **Purpose/role:** Placeholder translation unit.
- **Key items/deps:** No symbols; build-graph anchor.
- **Risks/study notes:** Exists to satisfy sysdeps/Makefile expectations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/clone3.h`
- **Purpose/role:** Userspace definition of Linux `clone3` flags and `struct clone_args`.
- **Key items/deps:** `CLONE_CLEAR_SIGHAND`, `CLONE_INTO_CGROUP`, aligned 64-bit fields.
- **Risks/study notes:** Field ordering/size are kernel ABI contract; extension-safe by size argument.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/close.c`
- **Purpose/role:** Cancellable `close`.
- **Key items/deps:** `SYSCALL_CANCEL(close)`, aliases `__libc_close`, `close`.
- **Risks/study notes:** Cancellation point behavior differs from nocancel variants below.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/close_nocancel.c`
- **Purpose/role:** Non-cancellable `close` helper.
- **Key items/deps:** `INLINE_SYSCALL_CALL(close)`.
- **Risks/study notes:** Used in cleanup/error paths where cancellation must not interrupt resource release.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/close_nocancel_nostatus.c`
- **Purpose/role:** Fire-and-forget close (no errno/status propagation).
- **Key items/deps:** `INTERNAL_SYSCALL_CALL(close)`.
- **Risks/study notes:** Useful for best-effort cleanup; callers must not depend on close result.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/closedir.c`
- **Purpose/role:** Closes DIR stream, frees memory, closes fd nocancel.
- **Key items/deps:** `dirstream.h`, `__libc_lock_fini`, `__close_nocancel`.
- **Risks/study notes:** Explicitly unsynchronized against concurrent DIR use; documented UB by caller.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/closefrom_fallback.c`
- **Purpose/role:** `closefrom` fallback by scanning `/proc/self/fd` when `close_range` unavailable.
- **Key items/deps:** `FD_TO_FILENAME_PREFIX`, `getdents64`, optional EMFILE/ENFILE recovery loop.
- **Risks/study notes:** Procfs dependency; repeated rewind/scan logic is robust but can be expensive. Variable shadowing (`ret`) is readability risk.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/cmsg_nxthdr.c`
- **Purpose/role:** Safer `CMSG_NXTHDR` traversal with explicit malformed-header checks.
- **Key items/deps:** `__CMSG_PADDING`, `CMSG_ALIGN`, bounds arithmetic.
- **Risks/study notes:** Defensive overflow/bounds logic prevents OOB reads from attacker-controlled ancillary data.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/cnd_timedwait.c`
- **Purpose/role:** C11 `cnd_timedwait` -> pthread cond timedwait bridge with time64 wrapper.
- **Key items/deps:** `__pthread_cond_timedwait64`, `thrd_err_map`, symbol compat to old libpthread.
- **Risks/study notes:** Error-code mapping to C11 `thrd_*` values is behavior-critical.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/configure`
- **Purpose/role:** Generated configure fragment enforcing Linux headers/minimum kernel policy and install safety checks.
- **Key items/deps:** checks for `linux/version.h >= 3.2.0`, computes `__LINUX_KERNEL_VERSION`, symlink checks in `${prefix}/include`, `HAVE_INLINED_SYSCALLS`.
- **Risks/study notes:** Generated file; edit `configure.ac` instead. Policy failures here block build early by design.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/configure.ac`
- **Purpose/role:** Autoconf source for Linux sysdeps configure logic.
- **Key items/deps:** `LIBC_LINUX_VERSION` macro, minimum kernel negotiation, `/usr/local` sanity warning/error, `use_ldconfig=yes`.
- **Risks/study notes:** Source of truth for generated `configure`; changes must preserve macro quoting and shell arithmetic correctness.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/connect.c`
- **Purpose/role:** Cancellable `connect` wrapper with socketcall fallback.
- **Key items/deps:** `SYSCALL_CANCEL` vs `SOCKETCALL_CANCEL`, aliases `connect`/`__connect`.
- **Risks/study notes:** Internal hidden aliasing supports internal calls bypassing PLT.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/convert_scm_timestamps.c`
- **Purpose/role:** On 32-bit time ABIs, appends converted 64-bit socket timestamp cmsg.
- **Key items/deps:** parses SCM control headers, handles `COMPAT_SO_TIMESTAMP*`, uses `MSG_CTRUNC` on insufficient space.
- **Risks/study notes:** Control-buffer mutation is delicate; must keep cmsg alignment/length invariants.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/copy_file_range.c`
- **Purpose/role:** Cancellable direct wrapper for `copy_file_range`.
- **Key items/deps:** `SYSCALL_CANCEL(copy_file_range, ...)`.
- **Risks/study notes:** No emulation fallback; ENOSYS behavior left to caller.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/creat.c`
- **Purpose/role:** `creat` for non-LFS-off_t-matching configurations.
- **Key items/deps:** uses `creat` syscall if available, else `__open` fallback.
- **Risks/study notes:** Compiled out when `off_t` already matches `off64_t`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/creat64.c`
- **Purpose/role:** LFS `creat64`.
- **Key items/deps:** syscall `creat` when safe, otherwise `__open64(...|O_LARGEFILE)`, aliasing to `creat` if types match.
- **Risks/study notes:** Ensures large-file correctness on mixed ABIs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/default-sched.h`
- **Purpose/role:** Fills default pthread scheduling policy/params lazily via syscalls.
- **Key items/deps:** `sched_getscheduler`, `sched_getparam`, `ATTR_FLAG_*`.
- **Risks/study notes:** Used during thread-attr initialization; no explicit syscall error handling here.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/device-nrs.h`
- **Purpose/role:** Device major/minor constants/macros used in libc heuristics (e.g., tty detection).
- **Key items/deps:** `/dev/null`, `/dev/full`, tty major range 136–143, `__gnu_dev_major`.
- **Risks/study notes:** Hardcoded numbers assume Linux device conventions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dirfd.c`
- **Purpose/role:** Returns underlying fd from `DIR*`.
- **Key items/deps:** accesses `dirp->fd`, weak alias `dirfd`.
- **Risks/study notes:** Thin accessor; relies on internal `dirstream` layout.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dirstream.h`
- **Purpose/role:** Defines internal `struct __dirstream`.
- **Key items/deps:** fd/lock/buffer offsets/filepos/errcode; `long double` alignment for dirent data.
- **Risks/study notes:** Internal ABI across dirent codepaths; alignment rationale is important for 32-bit correctness.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-affinity.h`
- **Purpose/role:** Dynamic-loader affinity/getcpu syscall helpers.
- **Key items/deps:** `_dl_getcpu`, `_dl_getaffinity`, `_dl_setaffinity` using internal syscalls.
- **Risks/study notes:** Loader uses raw syscalls (no libc wrappers) during early/runtime-sensitive phases.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-diagnostics-kernel.c`
- **Purpose/role:** Emits kernel/auxv diagnostics from ld.so.
- **Key items/deps:** `GLRO(dl_auxv)` iteration, `uname`, diagnostic print helpers.
- **Risks/study notes:** Debug output fidelity matters for support tooling; not performance-critical.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-early_allocate.c`
- **Purpose/role:** Early allocator for dynamic loader before full malloc readiness.
- **Key items/deps:** prefers `brk`/`sbrk`, falls back to anonymous `mmap`, uses `__curbrk`.
- **Risks/study notes:** Startup-critical; must tolerate ASLR/PIE edge cases and kernel quirks.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-execstack.c`
- **Purpose/role:** Marks stack executable for loader when required.
- **Key items/deps:** page-align from `stack_endp`, `mprotect` with grow flags, sets `dl_stack_prot_flags`.
- **Risks/study notes:** Security-sensitive (W^X implications); should only be triggered by explicit executable-stack needs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-execve.h`
- **Purpose/role:** rtld-local `execve` wrapper returning negative errno.
- **Key items/deps:** `-INTERNAL_SYSCALL_CALL(execve,...)`.
- **Risks/study notes:** Different return convention than libc wrappers; only for loader internals.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-extra_tls.h`
- **Purpose/role:** Computes extra TLS size/alignment for rseq area and records offset.
- **Key items/deps:** tunable `glibc.pthread.rseq`, `_rseq_size/_rseq_align/_rseq_offset`, `RSEQ_*` constants.
- **Risks/study notes:** TLS layout correctness is critical for ABI and rseq behavior, even when rseq disabled.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-fxstatat64.c`
- **Purpose/role:** Reuses `fxstatat64.c` implementation in rtld context.
- **Key items/deps:** single include redirection.
- **Risks/study notes:** Build-time code sharing; rtld constraints apply.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-getcwd.c`
- **Purpose/role:** Reuses `getcwd.c` for rtld.
- **Key items/deps:** include-based reuse.
- **Risks/study notes:** Keeps loader and libc behavior aligned.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-map-segment-align.c`
- **Purpose/role:** Chooses larger PT_LOAD alignment to improve THP eligibility.
- **Key items/deps:** tunable `glibc.elf.thp`, `__get_thp_mode/__get_thp_size`, checks non-writable large aligned segments.
- **Risks/study notes:** Startup perf optimization; wrong heuristics can increase memory waste or mapping failures.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-map-segment-align.h`
- **Purpose/role:** Declaration/default macro for `_dl_map_segment_align`.
- **Key items/deps:** `DL_MAP_DEFAULT_THP_PAGESIZE`.
- **Risks/study notes:** Interface shim for arch overrides.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-openat64.c`
- **Purpose/role:** rtld-local `openat64` helper.
- **Key items/deps:** asserts no mode-needed flags, invokes `openat` with `O_LARGEFILE`.
- **Risks/study notes:** Assertion implies caller contract; misuse will abort in debug builds.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-opendir.c`
- **Purpose/role:** Reuses `opendir.c` in loader.
- **Key items/deps:** include-based linkage.
- **Risks/study notes:** Ensures consistent directory opening semantics in rtld tools like `pldd`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-origin.c`
- **Purpose/role:** Determines `$ORIGIN` and canonicalizes fd paths for loader.
- **Key items/deps:** `/proc/self/exe` readlink path extraction, fallback `LD_ORIGIN_PATH`, `/proc/self/fd` canonicalization.
- **Risks/study notes:** Procfs dependency; returns `(char*)-1` sentinel in some failure paths, so callers must handle non-NULL/non-path sentinel semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-osinfo.h`
- **Purpose/role:** Initializes stack/pointer guards from kernel randomness.
- **Key items/deps:** masks one byte in stack canary, pulls second word for pointer guard, endian-aware logic.
- **Risks/study notes:** Security-critical early entropy consumption path.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-parse_auxv.h`
- **Purpose/role:** Parses auxv into table and seeds loader globals (pagesize, hwcaps, secure mode, rseq metadata).
- **Key items/deps:** `AT_*` keys through `AT_MINSIGSTKSZ`, `GLRO` assignments, `_rseq_size/_rseq_align` defaults.
- **Risks/study notes:** Early-process bootstrap core; errors here cascade through loader behavior and tunables.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-rseq-symbols.S`
- **Purpose/role:** Defines public/hidden rseq metadata symbols (`__rseq_size`, `__rseq_offset`) with writable aliases for rtld init.
- **Key items/deps:** section `.data.rel.ro`, width-dependent offset size, symbol alias set.
- **Risks/study notes:** Copy-relocation timing and visibility semantics are subtle and ABI-sensitive.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-sbrk.c`
- **Purpose/role:** Reuses generic `sbrk` with hidden `__curbrk` in loader.
- **Key items/deps:** include `misc/sbrk.c`.
- **Risks/study notes:** Keeps rtld heap break tracking internal.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-sysdep.c`
- **Purpose/role:** Main Linux dynamic-loader startup glue: parse argv/env/auxv, init tunables/hwcap, secure fd checks, diagnostics.
- **Key items/deps:** `_dl_sysdep_start`, `_dl_parse_auxv`, `__tunables_init`, `__brk`, `_dl_show_auxv`, many `GLRO` globals.
- **Risks/study notes:** Highest criticality startup path; ordering constraints are strict (security mode, tunables, memory init).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-sysdep.h`
- **Purpose/role:** Linux extension of generic dl sysdep settings.
- **Key items/deps:** sets `NEED_DL_SYSINFO_DSO=1`.
- **Risks/study notes:** Enables vDSO map handling for unwind/symbol use across architectures.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-vdso-setup.c`
- **Purpose/role:** Declares/storage-defines rtld/libc vDSO function pointers under multiple compile modes.
- **Key items/deps:** `HAVE_*_VSYSCALL` feature macros, `RELRO` handling.
- **Risks/study notes:** Build-mode conditionality is easy to break; pointer zero-init assumptions are intentional.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-vdso-setup.h`
- **Purpose/role:** Runtime initializer that resolves vDSO symbols into global pointers.
- **Key items/deps:** `dl_vdso_vsym(...)` per supported function.
- **Risks/study notes:** Missing/renamed symbols must degrade gracefully to NULL.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-vdso.h`
- **Purpose/role:** Generic helper to resolve symbols from vDSO link map with version matching.
- **Key items/deps:** defaults `VDSO_NAME/HASH`, weak symbol lookup via `dl_lookup_symbol_x`.
- **Risks/study notes:** Version/hash mismatch yields silent fallback to syscalls; correctness depends on arch-provided identifiers.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-write.c`
- **Purpose/role:** rtld write wrapper returning negative errno on failure.
- **Key items/deps:** `INTERNAL_SYSCALL_CALL(write)` and manual error translation.
- **Risks/study notes:** Used in loader diagnostics/errors where libc I/O is unavailable.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dl-writev.h`
- **Purpose/role:** rtld inline writev best-effort emitter (private-errno-safe constraints).
- **Key items/deps:** raw `INTERNAL_SYSCALL_CALL(writev)`.
- **Risks/study notes:** Intentionally ignores/reporting errors less strictly; consumers must tolerate drops.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/dup2.c`
- **Purpose/role:** `dup2` wrapper with `dup3` fallback.
- **Key items/deps:** `__NR_dup2` gate, degenerate `fd==fd2` validation via `fcntl(F_GETFL)`.
- **Risks/study notes:** Fallback preserves historical `dup2` semantics including valid-self-dup case.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/epoll_create.c`
- **Purpose/role:** `epoll_create` wrapper, emulates via `epoll_create1(0)` where needed.
- **Key items/deps:** checks `size>0` for old API contract.
- **Risks/study notes:** Error behavior must match legacy API despite newer syscall backend.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/epoll_pwait.c`
- **Purpose/role:** Cancellable `epoll_pwait` wrapper passing explicit sigset size.
- **Key items/deps:** `SYSCALL_CANCEL(epoll_pwait,...,__NSIG_BYTES)`.
- **Risks/study notes:** Sigmask-size argument correctness is ABI-sensitive.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/epoll_pwait2.c`
- **Purpose/role:** `epoll_pwait2` time64 wrapper with 32-bit conversion layer.
- **Key items/deps:** `__epoll_pwait2_time64`, `valid_timespec_to_timespec64`.
- **Risks/study notes:** Kernel only supports time64 syscall; conversion path must preserve NULL timeout semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/epoll_wait.c`
- **Purpose/role:** `epoll_wait` wrapper with fallback to `epoll_pwait(...,NULL)`.
- **Key items/deps:** direct syscall when available.
- **Risks/study notes:** Maintains cancellation behavior across both paths.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/errlist-compat-data.h`
- **Purpose/role:** Instantiates legacy `sys_errlist/sys_nerr` compatibility versions.
- **Key items/deps:** `DEFINE_COMPAT_ERRLIST` for GLIBC 2.0/2.1/2.3/2.4/2.12 ranges.
- **Risks/study notes:** Old ABI baggage; wrong counts break old binaries expecting exact symbol sizes.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/errlist-compat.h`
- **Purpose/role:** Macros to generate compat symbols for error list/size variables.
- **Key items/deps:** assembler vs C variants, `compat_symbol`, aliasing conventions.
- **Risks/study notes:** Preprocessor-heavy ABI plumbing; easy to misread or misuse.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/errqueue.h`
- **Purpose/role:** Linux extended socket error queue definitions.
- **Key items/deps:** `sock_extended_err`, `SO_EE_ORIGIN_*`, offender accessor macro.
- **Risks/study notes:** `SO_EE_OFFENDER` macro expression appears malformed in snippet (casts object instead of pointer arithmetic); verify upstream correctness.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/eventfd_read.c`
- **Purpose/role:** Convenience helper reading full `eventfd_t`.
- **Key items/deps:** `__read` and size equality check.
- **Risks/study notes:** Short read treated as error; caller gets `-1` with existing errno semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/eventfd_write.c`
- **Purpose/role:** Convenience helper writing full `eventfd_t`.
- **Key items/deps:** `__write` size equality check.
- **Risks/study notes:** Same short-write handling as read helper.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/execveat.c`
- **Purpose/role:** Direct libc wrapper for `execveat`.
- **Key items/deps:** passes `argv/envp` as `&argv[0]/&envp[0]` to avoid macro coercion issues.
- **Risks/study notes:** Thin syscall veneer; behavior entirely kernel-defined.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/faccessat.c`
- **Purpose/role:** `faccessat` with `faccessat2` first, rich fallback emulation for flags.
- **Key items/deps:** `AT_SYMLINK_NOFOLLOW`, `AT_EACCESS`, `__fstatat64_time64`, uid/gid/group checks.
- **Risks/study notes:** Permission emulation logic is subtle; security-sensitive (`AT_EACCESS` + secure mode paths).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fallocate.c`
- **Purpose/role:** non-64-bit-off_t `fallocate`.
- **Key items/deps:** cancellable syscall with `SYSCALL_LL` split args.
- **Risks/study notes:** Built only when needed by ABI.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fallocate64.c`
- **Purpose/role:** `fallocate64` wrapper.
- **Key items/deps:** `SYSCALL_LL64`, optional alias to `fallocate`.
- **Risks/study notes:** Standard LFS wrapper; no emulation fallback.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fanotify_mark.c`
- **Purpose/role:** `fanotify_mark` wrapper with versioned export option.
- **Key items/deps:** 64-bit mask syscall packing, `VERSION_fanotify_mark`.
- **Risks/study notes:** Symbol-version gating enables ABI transition flexibility.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fatal-prepare.h`
- **Purpose/role:** Defines fatal-path prep hook disabling thread cancellation.
- **Key items/deps:** `FATAL_PREPARE -> __pthread_setcancelstate(PTHREAD_CANCEL_DISABLE, NULL)`.
- **Risks/study notes:** Prevents assert/fatal I/O from becoming cancellation points.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fchmodat.c`
- **Purpose/role:** `fchmodat` with `fchmodat2` fast path and O_PATH+/proc fallback for `AT_SYMLINK_NOFOLLOW`.
- **Key items/deps:** `__openat_nocancel(O_PATH|O_NOFOLLOW)`, `__fstatat64_time64`, `fd_to_filename`, `/proc` dependency.
- **Risks/study notes:** Fallback intentionally rejects symlink-mode changes and maps missing `/proc` to `EOPNOTSUPP`; nuanced kernel/filesystem behavior handling.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fcntl.c`
- **Purpose/role:** `fcntl` (non-off64-matching ABIs) with cancellation handling and OFD-lock structure translation.
- **Key items/deps:** `F_SETLKW*` cancellation path, `F_OFD_*` conversion `flock <-> flock64`, compat symbol for pre-2.28 behavior.
- **Risks/study notes:** ABI/semantic minefield; lock struct conversion and legacy compatibility are high-risk changes.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fcntl64.c`
- **Purpose/role:** Core `fcntl64` implementation with selective cancellation entrypoints.
- **Key items/deps:** `__libc_fcntl64`, `__fcntl64_nocancel_adjusted`, alias webs (`fcntl64`, `fcntl`, `__fcntl_time64`).
- **Risks/study notes:** Extensive aliasing across ABIs; must keep symbol graph consistent.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fcntl_nocancel.c`
- **Purpose/role:** Non-cancellable `fcntl64` helpers.
- **Key items/deps:** adjusts `F_GETOWN` via `F_GETOWN_EX` translation, otherwise raw syscall.
- **Risks/study notes:** `F_GETOWN` sign semantics for process-vs-pgrp are preserved manually.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fdatasync.c`
- **Purpose/role:** Cancellable `fdatasync`.
- **Key items/deps:** `SYSCALL_CANCEL(fdatasync)`.
- **Risks/study notes:** Straight wrapper; cancellation semantics are primary value add.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fdopendir.c`
- **Purpose/role:** Validates fd and wraps it as `DIR*`.
- **Key items/deps:** `fstat64_time64`, `fcntl(F_GETFL)`, rejects `O_PATH` and write-only fds, `__alloc_dir`.
- **Risks/study notes:** Defensive checks prevent subtle runtime breakage with non-directory/non-readable descriptors.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/features-time64.h`
- **Purpose/role:** Feature-test logic for `_TIME_BITS` and time64 redirect machinery.
- **Key items/deps:** enforces `_TIME_BITS=64` requires `_FILE_OFFSET_BITS=64`, defines `__USE_TIME_BITS64` / `__USE_TIME64_REDIRECTS`.
- **Risks/study notes:** User-visible compile-time policy; mismatch triggers hard errors by design.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fexecve.c`
- **Purpose/role:** Executes program from fd via `execveat(AT_EMPTY_PATH)` with `/proc/self/fd` fallback.
- **Key items/deps:** validates args, probes `ENOSYS`, `fd_to_filename`, `/proc` mount detection.
- **Risks/study notes:** Fallback reliability depends on procfs; maps missing procfs to `ENOSYS`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/filter-nr-syscalls.awk`
- **Purpose/role:** Filters preprocessor output to derive syscall names from `__NR_*`.
- **Key items/deps:** skips reserved/pseudo/range macros; emits normalized names.
- **Risks/study notes:** Build tooling correctness directly affects generated syscall macro lists/tests.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fixup-asm-unistd.h`
- **Purpose/role:** Hook for arch-specific alias fixes for irregular `asm/unistd.h` syscall names.
- **Key items/deps:** default file intentionally empty.
- **Risks/study notes:** Architectures needing fixups must override; otherwise syscall-name consistency tests can fail.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fpathconf.c`
- **Purpose/role:** Linux-specific `fpathconf` cases backed by `fstatfs`, falling back to POSIX generic logic.
- **Key items/deps:** `_PC_LINK_MAX`, `_PC_FILESIZEBITS`, `_PC_2_SYMLINKS`, `_PC_CHOWN_RESTRICTED`, helper conversions.
- **Risks/study notes:** Filesystem-dependent interpretation; fallback path preserves broader POSIX defaults.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstat.c`
- **Purpose/role:** `fstat` wrapper (non-xstat64 ABI) implemented via `fstatat(...,AT_EMPTY_PATH)`.
- **Key items/deps:** fd validity check.
- **Risks/study notes:** Delegating to fstatat centralizes semantics and time64 handling.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstat64.c`
- **Purpose/role:** Primary `fstat64_time64` backend with multiple kABI branches and conversions.
- **Key items/deps:** `XSTAT_IS_XSTAT64`, `FSTATAT_USE_STATX`, kernel struct conversions, aliasing to `fstat` when appropriate.
- **Risks/study notes:** Very high complexity due to per-arch syscall/stat layout matrix.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstatat.c`
- **Purpose/role:** Non-xstat64 `fstatat` wrapper converting from internal 64-bit stat.
- **Key items/deps:** range checks (`ino/off/blkcnt/time`), `EOVERFLOW` handling, struct field copy.
- **Risks/study notes:** Overflow checks protect old ABIs from silent truncation.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstatat64.c`
- **Purpose/role:** Core `fstatat64_time64` implementation using `statx` or legacy syscalls by ABI.
- **Key items/deps:** `fstatat64_time64_statx/stat`, `__ASSUME_STATX`, numerous conversion paths.
- **Risks/study notes:** Another high-risk compatibility nexus; one of the most architecture-fragmented files in this batch.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstatfs.c`
- **Purpose/role:** Non-`statfs64` ABI wrapper converting `statfs64 -> statfs`.
- **Key items/deps:** overflow checks for block/file counts.
- **Risks/study notes:** Correct overflow signaling (`EOVERFLOW`) is essential for legacy callers.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstatfs64.c`
- **Purpose/role:** `fstatfs64` direct wrapper with optional aliasing to `fstatfs`.
- **Key items/deps:** `__NR_fstatfs64` fallback to `fstatfs`.
- **Risks/study notes:** Thin wrapper; ABI aliasing must match `STATFS_IS_STATFS64`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstatvfs.c`
- **Purpose/role:** Non-`statfs64` `fstatvfs` via `fstatfs` + internal conversion.
- **Key items/deps:** `__internal_statvfs`.
- **Risks/study notes:** Depends on lower `statfs` correctness and conversion rules.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fstatvfs64.c`
- **Purpose/role:** `fstatvfs64` via `fstatfs64` + conversion.
- **Key items/deps:** `__internal_statvfs64`, aliases when 64-bit structs are native.
- **Risks/study notes:** Straight conversion layer; mostly ABI glue.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fsync.c`
- **Purpose/role:** Cancellable `fsync`.
- **Key items/deps:** `SYSCALL_CANCEL(fsync)`.
- **Risks/study notes:** No emulation; kernel semantics preserved.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/ftime.c`
- **Purpose/role:** Deprecated `ftime` implemented via `clock_gettime64`.
- **Key items/deps:** converts ns->ms, 32-bit overflow check.
- **Risks/study notes:** Legacy API shim; timezone/dst fields fixed to zero.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/ftruncate.c`
- **Purpose/role:** non-off64 `ftruncate` with syscall selection.
- **Key items/deps:** `ftruncate` or `ftruncate64` with argument packing.
- **Risks/study notes:** ABI-specific build inclusion.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/ftruncate64.c`
- **Purpose/role:** `ftruncate64` wrapper.
- **Key items/deps:** `__NR_ftruncate64` fallback macro, `SYSCALL_LL64`.
- **Risks/study notes:** Minimal wrapper; aliasing to `ftruncate` when types match.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/futimens.c`
- **Purpose/role:** `futimens` via shared `utimensat64` helper.
- **Key items/deps:** fd validity check, timespec64 conversion wrapper.
- **Risks/study notes:** Relies on helper for normalization/ENOSYS handling; this layer stays thin.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/futimes.c`
- **Purpose/role:** `futimes` implemented by converting timeval->timespec and delegating to `utimensat64` helper.
- **Key items/deps:** `timeval64_to_timespec64`, 32-bit wrapper conversions.
- **Risks/study notes:** Precision truncation (usec->nsec exact scaling) straightforward; semantics tied to helper.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/futimesat.c`
- **Purpose/role:** `futimesat` with timeval->timespec conversion and `utimensat64` delegation.
- **Key items/deps:** takes dirfd+path variants, time64 wrapper.
- **Risks/study notes:** Legacy API retained via shared modern backend.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fxstat.c`
- **Purpose/role:** Legacy `__fxstat` versioned entrypoint for old stat ABI variants.
- **Key items/deps:** `_STAT_VER_*` switch, direct kernel/stat64 paths, `__xstat32_conv`.
- **Risks/study notes:** Strictly compatibility code; easy to regress old binaries if touched.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fxstat64.c`
- **Purpose/role:** Legacy `__fxstat64` compatibility entrypoint over mixed kABI/statx backends.
- **Key items/deps:** `___fxstat64`, versioned/compat symbols (`GLIBC_2_1`/`2_2`), statx conversion path.
- **Risks/study notes:** Another ABI-compat hotspot with many arch branches.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/fxstatat.c`
- **Purpose/role:** Legacy `__fxstatat` compatibility wrapper for `fstatat64`.
- **Key items/deps:** `_STAT_VER_KERNEL`, `__xstat32_conv`, arch split by `STAT_IS_KERNEL_STAT`.
- **Risks/study notes:** Compatibility-only but still security-relevant for bounds/overflow behavior in old structs.

