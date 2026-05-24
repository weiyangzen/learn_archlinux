# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-xsi-strerror_r-strings.c

Source group: `group-003062-d4a309c81037`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-syscall-restart.c`
- **Purpose:** Verifies that a blocking syscall (`pause`) is correctly restarted across `SIGSTOP`/`SIGCONT`, in both single-threaded and multi-threaded child processes.
- **Important symbols/config:** `check_pid`, `child_mt`, `do_test_syscall`; uses `support_process_state_wait` state masks including tracing-stop.
- **Dependencies/integration:** Glibc test support (`support/check.h`, `process_state`, `xthread`, `xfork`), Linux signal and wait APIs.
- **Risks/study notes:** Timing/state races are mitigated via process-state polling; explicit tracing-stop support is critical for running under ptrace-like tools.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-sysconf-iov_max-uapi.c`
- **Purpose:** Exposes kernel UAPI `UIO_MAXIOV` via a helper function.
- **Important symbols/config:** `uio_maxiov_value()`.
- **Dependencies/integration:** Includes `<linux/uio.h>` directly; linked with the main consistency test.
- **Risks/study notes:** Isolated helper avoids header compatibility conflicts in the main test TU.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-sysconf-iov_max.c`
- **Purpose:** Checks consistency of I/O vector max constants and `sysconf` results (bug 22321 coverage).
- **Important symbols/config:** Asserts `_XOPEN_IOV_MAX == 16`, equality of `IOV_MAX`, `UIO_MAXIOV`, `_SC_UIO_MAXIOV`, `_SC_IOV_MAX` to UAPI value.
- **Dependencies/integration:** Calls `uio_maxiov_value` from companion file; uses glibc test driver.
- **Risks/study notes:** Assumes kernel/glibc agreement on `UIO_MAXIOV`; detects ABI/header drift.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-sysvmsg-linux.c`
- **Purpose:** Validates Linux SysV message queue extensions (`IPC_INFO`, `MSG_INFO`, `MSG_STAT`, `MSG_STAT_ANY`).
- **Important symbols/config:** `MSGQ_MODE 0644`, `read_proc_file`, `check_msginfo`, `PREPARE` temp-file key setup via `ftok`.
- **Dependencies/integration:** `/proc/sys/kernel/msg*`, SysV IPC APIs, glibc temp/test support.
- **Risks/study notes:** Kernel-version-sensitive behavior for `MSG_STAT_ANY` is handled heuristically; requires `/proc` availability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-sysvsem-linux.c`
- **Purpose:** Tests Linux SysV semaphore extension reporting/enumeration.
- **Important symbols/config:** `union semun`, `SEM_MODE 0644`, `read_sem_stat`, `check_seminfo`.
- **Dependencies/integration:** Reads `/proc/sys/kernel/sem`; uses `semctl` with `IPC_INFO`, `SEM_INFO`, `SEM_STAT(_ANY)`.
- **Risks/study notes:** Same `*_STAT_ANY` ambiguity handling as msg test; depends on namespace/proc setup and kernel support.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-sysvshm-linux.c`
- **Purpose:** Tests SysV shared memory extension behavior and enumeration.
- **Important symbols/config:** `SHM_MODE 0644`, `read_proc_file` (64-bit parse), `check_shminfo`, page-size-based segment size.
- **Dependencies/integration:** `/proc/sys/kernel/shmall`, `shmmni`; uses `IPC_INFO` and `SHM_STAT(_ANY)`.
- **Risks/study notes:** Explicitly avoids validating `shmmax` due compat clamping complexity; good example of ABI-aware test scoping.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-termios-linux.c`
- **Purpose:** Broad Linux termios regression suite for speed/baud normalization, kernel ioctl representation, and old/new ABI compatibility.
- **Important symbols/config:** `cbaud_table`, `test_speeds`, `check_speeds_*`, `set_speeds`, compat symbol tests (`GLIBC_2_0..2_42`) under `TEST_COMPAT`.
- **Dependencies/integration:** `TCGETS2` raw ioctl (`k_termios.h`), PTY helpers, namespace/root support, compatibility symbol machinery.
- **Risks/study notes:** High complexity and randomized/power-series coverage improve bug finding; assumptions about old/new struct layout are explicit and tested.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-tgkill.c`
- **Purpose:** Smoke-tests `tgkill` PID/TID matching semantics across threads/subprocesses.
- **Important symbols/config:** `signals_delivered`, `expected_signal_tid`, `subprocess_no_tid_match`, `threadfunc`.
- **Dependencies/integration:** `support_isolate_in_subprocess`, `xthread`, `gettid`, signal handling.
- **Risks/study notes:** Ensures wrong PID/TID pairs fail with `ESRCH`; validates delivery targeting in both main thread and worker thread contexts.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-thp-align.c`
- **Purpose:** Verifies PT_LOAD executable mapping alignment to THP size when THP is enabled in `always` mode.
- **Important symbols/config:** `THP_SIZE_MOD_NAME`, `MAX_THP_PAGESIZE`, `get_thp_size`, `get_thp_mode`, `check_align`.
- **Dependencies/integration:** Reads `/sys/kernel/mm/transparent_hugepage/*`, parses `/proc/self/maps`, loads test DSO with `xdlopen`.
- **Risks/study notes:** Strict environment requirements; gracefully marks unsupported when THP mode/size unsuitable.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-thp-size-mod.S`
- **Purpose:** Provides a large text region (32 MiB) in a module to exercise THP alignment checks.
- **Important symbols/config:** Global symbol `thp_size`, `.space 32 * 1024 * 1024`.
- **Dependencies/integration:** Loaded by `tst-thp-align.c` as `tst-thp-size-mod.so`.
- **Risks/study notes:** Pure test fixture; intentionally size-heavy for mapping behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-time-clobber.c`
- **Purpose:** Confirms `time(NULL)` does not modify `errno`.
- **Important symbols/config:** Loop over `original_errno` values 0/1.
- **Dependencies/integration:** Minimal glibc test harness.
- **Risks/study notes:** Tight regression guard for errno-preservation contract.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-timerfd-time64.c`
- **Purpose:** Builds timerfd tests in time64 configuration by including shared test body.
- **Important symbols/config:** `#include "tst-timerfd.c"`.
- **Dependencies/integration:** Compile-time variant hook.
- **Risks/study notes:** No standalone logic; behavior entirely from included source under different ABI macros.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-timerfd.c`
- **Purpose:** Tests basic timerfd timing and large-timeout handling.
- **Important symbols/config:** `timerfd_test`, `timerfd_large_timeout`; checks `EOVERFLOW` vs interrupt behavior on huge timeout.
- **Dependencies/integration:** `timerfd_*` syscalls, `support_timespec_check_in_range`, `support_create_timer`.
- **Risks/study notes:** Large-timeout path is kernel/ABI sensitive; test accepts two expected outcomes.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-ttyname-common.c`
- **Purpose:** Shared framework for ttyname/ttyname_r namespace/chroot stress tests.
- **Important symbols/config:** result comparators (`run_ttyname*`, `eq_*`), `run_chroot_tests`, helpers (`proc_fd_readlink`, `adjust_file_limit`, `touch`).
- **Dependencies/integration:** heavy use of mount ops, `/proc/self/fd`, devpts, bind mounts; included by direct/namespace test drivers.
- **Risks/study notes:** Intentionally manipulates namespace state and relies on directory ordering assumptions in one scenario.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-ttyname-direct.c`
- **Purpose:** Runs ttyname tests in a mount namespace + chroot where `/proc/self/fd` target remains full `/dev/pts/N`.
- **Important symbols/config:** `do_in_chroot_1`, setup of tmpfs/devpts/proc, binds PTY to `/console`.
- **Dependencies/integration:** includes `tst-ttyname-common.c`; uses root and mount namespace support.
- **Risks/study notes:** Requires privileged operations; marks unsupported on environment constraints.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-ttyname-namespace.c`
- **Purpose:** Variant ttyname test where PID/mount namespace layering changes `/proc/self/fd` target shape (basename-like).
- **Important symbols/config:** `do_in_chroot_2`, outer/inner child topology, `PR_SET_CHILD_SUBREAPER`, `unshare(CLONE_NEWNS|CLONE_NEWPID)`.
- **Dependencies/integration:** includes common test file; verifies behavior with nested namespace semantics.
- **Risks/study notes:** Nested container limitations (`EPERM` on proc mount) explicitly treated as unsupported.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-verify-unique-strings.c`
- **Purpose:** Utility comparator/macro for duplicate-string detection in tests.
- **Important symbols/config:** `compare_strings`, `VERIFY_UNIQUE_STRINGS` (qsort wrapper).
- **Dependencies/integration:** Intended for inclusion/reuse by other tests.
- **Risks/study notes:** Side-effectful comparator exits on duplicates; assumes mutable array for sorting.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-xsi-strerror_r-mod.c`
- **Purpose:** Provides XSI-signature `strerror_r` wrapper compiled without `_GNU_SOURCE`.
- **Important symbols/config:** `_DEFAULT_SOURCE`, `xsi_strerror_r`.
- **Dependencies/integration:** Linked into tests that compare XSI behavior under GNU-compiled harness.
- **Risks/study notes:** Split-compilation avoids API macro mode confusion.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-xsi-strerror_r-strings.c`
- **Purpose:** Checks XSI `strerror_r` returns distinct strings per error number.
- **Important symbols/config:** `test_and_return_xsi_strerror_r`, `TEST_STRERROR_VARIANT` macro include of shared string test.
- **Dependencies/integration:** Uses `xsi_strerror_r` from module file and generic `tst-strerror-strings.c`.
- **Risks/study notes:** Validates both known and unknown errno handling (`ret==0` vs positive error code).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ttyname.c`
- **Purpose:** Public `ttyname` wrapper around `__ttyname_r` with per-thread-global reusable buffer.
- **Important symbols/config:** static `ttyname_buf`, `weak_alias` to freeres pointer, fast `tcgetattr` validation.
- **Dependencies/integration:** relies on `__ttyname_r`; integrates with glibc freeres cleanup.
- **Risks/study notes:** Non-reentrant static buffer semantics are intentional; errno mapping done from `__ttyname_r` return code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ttyname.h`
- **Purpose:** Shared helper predicates for ttyname implementation.
- **Important symbols/config:** `is_pty` (major 136..143), `is_mytty` device/inode/mode/rdev equality.
- **Dependencies/integration:** used by `ttyname_r.c`.
- **Risks/study notes:** PTY major-range heuristic is Linux-specific.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ttyname_r.c`
- **Purpose:** Core tty path resolution logic for `ttyname_r`.
- **Important symbols/config:** `__ttyname_r`, `getttyname_r`, `/proc/self/fd` readlink path first, fallback scans `/dev/pts` then `/dev`.
- **Dependencies/integration:** uses `fd_to_filename`, `ttyname.h` helpers, `tcgetattr`/`fstat` validation.
- **Risks/study notes:** Handles `(unreachable)` prefix and mount-namespace mismatch; returns `ENODEV` for verified PTY with undiscoverable pathname.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/tv32-compat.h`
- **Purpose:** Defines 32-bit-timeval compatibility structs and converters for rusage/itimerval.
- **Important symbols/config:** `__itimerval32`, `__rusage32`, `rusage32_to_rusage64`, `rusage64_to_rusage32`.
- **Dependencies/integration:** used by wait/time compatibility paths (e.g., `wait4.c`).
- **Risks/study notes:** Zeroes full output structs to avoid padding garbage leaks; relies on `valid_timeval*` conversion helpers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ualarm.c`
- **Purpose:** Linux sysdeps entry delegating to BSD generic `ualarm` implementation.
- **Important symbols/config:** single include of `sysdeps/unix/bsd/ualarm.c`.
- **Dependencies/integration:** reuse-by-inclusion strategy.
- **Risks/study notes:** Behavior inherited entirely from shared BSD layer.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/umount.c`
- **Purpose:** Implements `umount` as `umount2(...,0)` wrapper.
- **Important symbols/config:** `__umount`, weak alias `umount`.
- **Dependencies/integration:** depends on `__umount2` in companion file.
- **Risks/study notes:** Minimal wrapper; flag handling centralized in `umount2`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/umount2.c`
- **Purpose:** Direct syscall wrapper for `umount2`.
- **Important symbols/config:** `__umount2`, `INLINE_SYSCALL_CALL`, hidden def + weak alias.
- **Dependencies/integration:** low-level mount API entry point for libc and wrappers.
- **Risks/study notes:** Straight syscall path; cancellation behavior not added here.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/unlink.c`
- **Purpose:** Implements `unlink` with syscall fallback strategy.
- **Important symbols/config:** `__unlink`; uses `__NR_unlink` if present else `unlinkat(AT_FDCWD,...)`.
- **Dependencies/integration:** kernel syscall availability macros.
- **Risks/study notes:** Portability shim across architectures/kernels lacking legacy syscall number.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/unlockpt.c`
- **Purpose:** Unlocks PTY slave via `TIOCSPTLCK`.
- **Important symbols/config:** `unlockpt`; maps `ENOTTY` to POSIX-required `EINVAL`.
- **Dependencies/integration:** ioctl layer, termios constants.
- **Risks/study notes:** Explicit errno normalization is the key conformance logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/update-syscall-lists.py`
- **Purpose:** Regenerates arch syscall header and merges syscall name list from kernel headers.
- **Important symbols/config:** CLI args `--cc`, `--lock`, `arch_syscall`, `names_list`; `atomic_replace`; lockfile `lockf`.
- **Dependencies/integration:** `glibcextract`, `glibcsyscalls`; writes autogen `__NR_*` defines and merged `syscall-names.list`.
- **Risks/study notes:** Predictable temp filename mitigated by lock; merge preserves comments/cross-arch names.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/updwtmp.c`
- **Purpose:** Linux-specific wrapper for login `updwtmp` with utmp/wtmp `x` file-name transform.
- **Important symbols/config:** `TRANSFORM_UTMP_FILE_NAME` macro switching `_PATH_UTMP(_x)` / `_PATH_WTMP(_x)` by existence.
- **Dependencies/integration:** includes `<login/updwtmp.c>` to reuse core logic.
- **Risks/study notes:** Runtime file-presence based redirection may affect deployments migrating between file naming conventions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/ustat.c`
- **Purpose:** Compatibility implementation for deprecated `ustat` syscall symbol versions.
- **Important symbols/config:** `__old_ustat`, `DEV_TO_KDEV` narrowing check, `SHLIB_COMPAT(GLIBC_2_0..2_28)`.
- **Dependencies/integration:** only built for old ABI compatibility.
- **Risks/study notes:** Returns `ENOSYS` if syscall absent; strict device truncation check returns `EINVAL`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/utime.c`
- **Purpose:** Implements `utime` via `utimensat` helper and time64 conversion layer.
- **Important symbols/config:** `__utime64`, `__utime` (`__TIMESIZE != 64`), aliasing to `utime`.
- **Dependencies/integration:** calls `__utimensat64_helper`.
- **Risks/study notes:** Converts second-resolution inputs to nanosecond-zero `timespec64`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/utimensat.c`
- **Purpose:** Core utimensat implementation with time64 syscall selection/fallback.
- **Important symbols/config:** `__utimensat64_helper`, `TS_SPECIAL` (`UTIME_NOW/OMIT`), overflow detection and `EOVERFLOW` on missing time64 syscall.
- **Dependencies/integration:** used by `utime`, `utimes`, and direct `utimensat`.
- **Risks/study notes:** Careful compatibility logic for kernels without `utimensat_time64`; handles special `tv_nsec` semantics correctly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/utimes.c`
- **Purpose:** Implements `utimes` atop `__utimensat64_helper`.
- **Important symbols/config:** `__utimes64`, `__utimes` conversion path for non-64-bit timesize.
- **Dependencies/integration:** uses timeval-to-timespec conversion helpers.
- **Risks/study notes:** Conversion validity depends on helper range checks for 32-bit `time_t` ABIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/utmp_file.c`
- **Purpose:** Linux wrapper for utmp file handling with `_PATH_*x` transform logic.
- **Important symbols/config:** same `TRANSFORM_UTMP_FILE_NAME` pattern as `updwtmp.c`.
- **Dependencies/integration:** includes `<login/utmp_file.c>`.
- **Risks/study notes:** Same runtime path-switching behavior/compat concerns.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/versionsort64.c`
- **Purpose:** Implements `versionsort64` via `strverscmp` on `dirent64` names with ABI-versioned symbol handling.
- **Important symbols/config:** `__versionsort64`, conditional aliases/versioned symbols, compat path for old dirent64 layout.
- **Dependencies/integration:** dirent ABI macros and shlib compatibility framework.
- **Risks/study notes:** Symbol-version branching is critical for old binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/vfork.c`
- **Purpose:** Linux sysdeps hook reusing generic POSIX `vfork`.
- **Important symbols/config:** includes `<posix/vfork.c>`.
- **Dependencies/integration:** inherited implementation.
- **Risks/study notes:** No Linux-specific logic in this file.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/vmsplice.c`
- **Purpose:** Cancellable wrapper for `vmsplice`.
- **Important symbols/config:** `vmsplice(...)` calls `SYSCALL_CANCEL`.
- **Dependencies/integration:** cancellation-aware syscall infrastructure.
- **Risks/study notes:** Thread cancellation point semantics intentionally enabled.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/wait3.c`
- **Purpose:** Implements `wait3` on top of `wait4` with time64 bridging.
- **Important symbols/config:** `__wait3_time64`, `__wait3` conversion from `__rusage64` to `rusage`.
- **Dependencies/integration:** relies on `__wait4_time64`.
- **Risks/study notes:** Conversion only when child successfully waited (`ret > 0`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/wait4.c`
- **Purpose:** Main `wait4` implementation handling multiple kernel ABI paths and time32/time64 resource conversion.
- **Important symbols/config:** `__wait4_time64`; direct `wait4` syscall if present else `waitid` emulation; `__ASSUME_WAITID_PID0_P_PGID`.
- **Dependencies/integration:** uses `tv32-compat.h`, cancellation syscalls, `siginfo_t` to synthesize wait status.
- **Risks/study notes:** Complex feature-matrix logic; explicit compile-time error if kernel ABI cannot safely implement semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/waitid.c`
- **Purpose:** Linux `waitid` wrapper.
- **Important symbols/config:** `__waitid`, aliases `waitid` and `__libc_waitid`.
- **Dependencies/integration:** `SYSCALL_CANCEL(waitid, ..., NULL)` leaves rusage arg unused.
- **Risks/study notes:** Straight wrapper; cancellation point semantics included.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/write.c`
- **Purpose:** Cancellable `write` implementation plus internal/public aliasing.
- **Important symbols/config:** `__libc_write`, strong/weak/static aliases for `__write`/`write`.
- **Dependencies/integration:** central write path for libc with cancellation.
- **Risks/study notes:** Alias graph is important for symbol visibility and internal calls.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/write_nocancel.c`
- **Purpose:** Non-cancellable `write` helper for contexts where cancellation is unsafe.
- **Important symbols/config:** `__write_nocancel` uses `INLINE_SYSCALL_CALL`.
- **Dependencies/integration:** used by internals needing not-cancel behavior.
- **Risks/study notes:** Must be used carefully to avoid blocking cancellation unexpectedly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/writev.c`
- **Purpose:** Cancellable `writev` wrapper.
- **Important symbols/config:** `__writev`, weak alias `writev`.
- **Dependencies/integration:** standard vector-write syscall entry.
- **Risks/study notes:** Minimal logic, relies on syscall layer for error semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xmknod.c`
- **Purpose:** Compatibility `__xmknod` interface for old symbol ranges.
- **Important symbols/config:** validates `vers == _MKNOD_VER`, calls `__mknodat(AT_FDCWD,...)`.
- **Dependencies/integration:** only under `SHLIB_COMPAT(GLIBC_2_0..2_33)`.
- **Risks/study notes:** Rejects unknown version with `EINVAL`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xmknodat.c`
- **Purpose:** Compatibility `__xmknodat` with explicit directory fd.
- **Important symbols/config:** same `vers` gate then `__mknodat(fd,...)`.
- **Dependencies/integration:** ABI-compat shim (`GLIBC_2_4..2_33`).
- **Risks/study notes:** Same version-check behavior as `xmknod`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xstat.c`
- **Purpose:** Legacy `__xstat` implementation for ABIs where `xstat` differs from `xstat64`.
- **Important symbols/config:** version switch on `_STAT_VER_*`, syscall-path selection (`stat`, `stat64`, `fstatat64`), overflow check hook.
- **Dependencies/integration:** uses `xstatconv` and `xstatover` under compat guards.
- **Risks/study notes:** ABI- and arch-specific branching is dense; wrong path yields overflow/compat bugs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xstat64.c`
- **Purpose:** Legacy `__xstat64`/`__xstat` compatibility implementation across old/new kernel stat ABIs.
- **Important symbols/config:** `___xstat64`, many syscall feature branches (`stat`, `stat64`, `newfstatat`, `statx`), symbol versioning.
- **Dependencies/integration:** integrates with `xstatconv`, `statx_cp`, shlib compat.
- **Risks/study notes:** Critical bridge for mixed ABI history; includes statx fallback for newer 32-bit-only-time64 kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xstatconv.c`
- **Purpose:** Converts kernel stat layouts into libc `stat`/`stat64` variants and handles overflow checks.
- **Important symbols/config:** `__xstat_conv`, `__xstat64_conv`, `__xstat32_conv`; fills reserved fields, validates narrowing.
- **Dependencies/integration:** called by xstat wrappers.
- **Risks/study notes:** Overflow detection and reserved-field initialization are correctness/security-relevant.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xstatconv.h`
- **Purpose:** Internal declarations for stat conversion helpers.
- **Important symbols/config:** hidden declarations for `__xstat*_conv`.
- **Dependencies/integration:** included by xstat implementation files.
- **Risks/study notes:** Pure interface header; guarded by `STAT_IS_KERNEL_STAT`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xstatover.h`
- **Purpose:** Inline overflow-check helpers for `lseek`, `stat`, `statfs` in mixed-width ABI paths.
- **Important symbols/config:** `lseek_overflow`, `stat_overflow`, `statfs_overflow`.
- **Dependencies/integration:** consumed by wrapper implementations after 64-bit syscalls populate narrower structs.
- **Risks/study notes:** Prevents silent truncation by enforcing `EOVERFLOW`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/xstatver.h`
- **Purpose:** Defines compatibility version constants for xstat/xmknod interfaces.
- **Important symbols/config:** `_STAT_VER_*`, `_MKNOD_VER_*` all set to Linux/kernel variant `0`.
- **Dependencies/integration:** used by compatibility entry points (`xstat*`, `xmknod*`).
- **Risks/study notes:** Tiny but central for ABI version argument validation.

