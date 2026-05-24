# Research: sources/base-system/glibc/sysdeps/posix/sysconf-pthread_stack_min.h

Source group: `group-002847-6bba727ec961`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/posix/Subdirs`
- **Purpose/Integration:** Declares `login` as a POSIX sysdeps subdirectory to include in build traversal.
- **Key config:** Single token `login`; acts as make/build wiring, not runtime logic.
- **Risk/Study note:** Misordering or removal would silently drop POSIX login-related overrides.

## `sources/base-system/glibc/sysdeps/posix/alarm.c`
- **Purpose/Integration:** Implements `alarm(3)` via `__setitimer(ITIMER_REAL, ...)`.
- **Key symbols/deps:** `alarm`, `__setitimer`, `itimerval`, `SIGALRM`, `libc_hidden_def`.
- **Risks/notes:** Rounds microseconds to nearest second; returns `0` on setitimer failure (no distinct error return beyond `errno` side check).

## `sources/base-system/glibc/sysdeps/posix/clock.c`
- **Purpose/Integration:** Implements `clock()` as user+system CPU ticks from `__times`.
- **Key symbols/deps:** `clock`, `struct tms`, `__times`.
- **Risks/notes:** Returns raw tick units (not seconds); caller must divide by `CLOCKS_PER_SEC` semantics elsewhere.

## `sources/base-system/glibc/sysdeps/posix/clock_getres.c`
- **Purpose/Integration:** Generic fallback `clock_getres`, mainly for `CLOCK_REALTIME`.
- **Key symbols/deps:** `__clock_getres`, `realtime_getres`, `__sysconf(_SC_CLK_TCK)`, symbol versioning (`GLIBC_2_17`, compat for `GLIBC_2_2`).
- **Risks/notes:** Unsupported clocks return `EINVAL`; realtime resolution derived from ticks, not hardware-specific nanosecond capability.

## `sources/base-system/glibc/sysdeps/posix/ctermid.c`
- **Purpose/Integration:** Returns controlling terminal path, hardcoded `/dev/tty`.
- **Key symbols/deps:** `ctermid`, `L_ctermid`, `strcpy`.
- **Risks/notes:** Returns non-const pointer to string literal when `s==NULL` per POSIX convention; caller must not modify.

## `sources/base-system/glibc/sysdeps/posix/cuserid.c`
- **Purpose/Integration:** Legacy `cuserid` using effective UID lookup.
- **Key symbols/deps:** `__getpwuid_r`, `__geteuid`, `NSS_BUFLEN_PASSWD`, `L_cuserid`.
- **Risks/notes:** Obsolescent API; returns empty string on lookup failure; truncates username to `L_cuserid-1`.

## `sources/base-system/glibc/sysdeps/posix/dl-fileid.h`
- **Purpose/Integration:** Dynamic linker helper for file identity comparison.
- **Key symbols/deps:** `struct r_file_id {dev, ino}`, `_dl_get_file_id`, `_dl_file_id_match_p`, `__fstat64_time64`.
- **Risks/notes:** Identity assumes `(st_dev, st_ino)` uniqueness (POSIX model; corner cases on unusual FS layers).

## `sources/base-system/glibc/sysdeps/posix/dup.c`
- **Purpose/Integration:** Implements `dup` through `fcntl(F_DUPFD,0)`.
- **Key symbols/deps:** `__dup`, `__fcntl`, weak alias to `dup`.
- **Risks/notes:** Semantics fully delegated to `fcntl`; no extra validation.

## `sources/base-system/glibc/sysdeps/posix/dup2.c`
- **Purpose/Integration:** Generic `dup2` fallback.
- **Key symbols/deps:** `__dup2`, `fcntl(F_GETFL/F_DUPFD)`, `close(fd2)`.
- **Risks/notes:** Explicitly non-atomic close+dup sequence; race hazard vs kernel `dup2` syscall behavior.

## `sources/base-system/glibc/sysdeps/posix/euidaccess.c`
- **Purpose/Integration:** Access check using effective IDs (`euidaccess`/`eaccess`).
- **Key symbols/deps:** `__stat64_time64`, `__geteuid/__getegid`, `group_member`, mode-bit checks.
- **Risks/notes:** No ACL support (`XXX`); may diverge from full kernel permission logic on ACL/capabilities filesystems.

## `sources/base-system/glibc/sysdeps/posix/flock.c`
- **Purpose/Integration:** Emulates BSD `flock` via POSIX `fcntl` record locks.
- **Key symbols/deps:** `__flock`, `F_SETLK/F_SETLKW`, `LOCK_SH/EX/UN/NB`.
- **Risks/notes:** BSD `flock` semantics differ from `fcntl` locks on some systems (lock scope/interactions).

## `sources/base-system/glibc/sysdeps/posix/fpathconf.c`
- **Purpose/Integration:** Generic `fpathconf` implementation for many `_PC_*` names.
- **Key symbols/deps:** `__fpathconf`, `__fstatvfs64`, `__fstat64_time64`, compile-time macros (`PATH_MAX`, etc.).
- **Risks/notes:** Several values are heuristic/placeholder (`-1`, `32`, `XXX unclear` comments); behavior depends heavily on platform overrides.

## `sources/base-system/glibc/sysdeps/posix/gai_strerror-strs.h`
- **Purpose/Integration:** Central table of `getaddrinfo` error code→message entries via `_S` macro expansion.
- **Key symbols/deps:** `EAI_*` constants, `N_()` translation markers.
- **Risks/notes:** Shared header-driven table generation; line-order stability matters due to `__LINE__`-based offsets in consumer.

## `sources/base-system/glibc/sysdeps/posix/gai_strerror.c`
- **Purpose/Integration:** `gai_strerror` implementation using compact generated string blob and index table.
- **Key symbols/deps:** `msgstr_t` union, `msgidx[]`, `_()` localization, include of `gai_strerror-strs.h`.
- **Risks/notes:** Linear search by code (small table so acceptable); unknown codes map to `"Unknown error"`.

## `sources/base-system/glibc/sysdeps/posix/getcwd.c`
- **Purpose/Integration:** Robust generic `getcwd` fallback (with/without `openat` strategy).
- **Key symbols/deps:** `__getcwd_generic`, `__openat64`, `__readdir64`, `__fstatat64_time64`, dynamic buffer growth.
- **Risks/notes:** Complex error/race handling for renamed/removed dirs; multiple platform paths; security/perf sensitive core path routine.

## `sources/base-system/glibc/sysdeps/posix/getdtsz.c`
- **Purpose/Integration:** `getdtablesize` via `getrlimit(RLIMIT_NOFILE)`.
- **Key symbols/deps:** `__getrlimit`, `OPEN_MAX`.
- **Risks/notes:** On failure returns `OPEN_MAX`, which can be less precise than runtime limit.

## `sources/base-system/glibc/sysdeps/posix/gethostname.c`
- **Purpose/Integration:** `gethostname` wrapper around `uname`.
- **Key symbols/deps:** `__uname`, `struct utsname`, `ENAMETOOLONG`.
- **Risks/notes:** Copies partial name when buffer short and returns `-1`; caller may get non-NUL-terminated data if `len==0`.

## `sources/base-system/glibc/sysdeps/posix/getpagesize.c`
- **Purpose/Integration:** `getpagesize` via `sysconf(_SC_PAGESIZE)`.
- **Key symbols/deps:** `__getpagesize`, `__sysconf`.
- **Risks/notes:** Pure forwarding; depends on `sysconf` correctness.

## `sources/base-system/glibc/sysdeps/posix/isatty.c`
- **Purpose/Integration:** `isatty` implemented by attempting `tcgetattr`.
- **Key symbols/deps:** `__isatty`, `__tcgetattr`, `termios`.
- **Risks/notes:** Simplified test; error source hidden behind boolean return.

## `sources/base-system/glibc/sysdeps/posix/isfdtype.c`
- **Purpose/Integration:** Checks fd file type from `st_mode & S_IFMT`.
- **Key symbols/deps:** `isfdtype`, `__fstat64_time64`.
- **Risks/notes:** Intentionally preserves caller `errno`; may surprise code expecting `errno` from failed probe.

## `sources/base-system/glibc/sysdeps/posix/killpg.c`
- **Purpose/Integration:** `killpg` convenience wrapper around negative PID to `kill`.
- **Key symbols/deps:** `killpg`, `__kill`, `EINVAL` for negative pgrp.
- **Risks/notes:** `pgrp==0` maps to current process group via `__kill(-0,sig)` semantics.

## `sources/base-system/glibc/sysdeps/posix/libc_fatal.c`
- **Purpose/Integration:** Fatal reporting path (`__libc_message_impl`, `__libc_fatal`) writes message, stores abort buffer, then aborts.
- **Key symbols/deps:** `writev`, `__mmap`, `__abort_msg`, `atomic_exchange_acquire`, `setvmaname`, `abort`.
- **Risks/notes:** Critical crash-path code; must avoid allocation/IO failure cascades while preserving diagnostics.

## `sources/base-system/glibc/sysdeps/posix/mkfifo.c`
- **Purpose/Integration:** `mkfifo` via `mknod(...|S_IFIFO)`.
- **Key symbols/deps:** `mkfifo`, `__mknod`.
- **Risks/notes:** Delegates permission/mask handling to kernel.

## `sources/base-system/glibc/sysdeps/posix/mkfifoat.c`
- **Purpose/Integration:** `mkfifoat` via `mknodat(...|S_IFIFO)`.
- **Key symbols/deps:** `mkfifoat`, `__mknodat`.
- **Risks/notes:** Relative path resolution tied to directory FD semantics.

## `sources/base-system/glibc/sysdeps/posix/nice.c`
- **Purpose/Integration:** Implements `nice(incr)` with `getpriority/setpriority`.
- **Key symbols/deps:** `__getpriority`, `__setpriority`, errno-save/restore.
- **Risks/notes:** Maps `EACCES` to `EPERM` for compatibility; `getpriority==-1` requires errno disambiguation.

## `sources/base-system/glibc/sysdeps/posix/open64.c`
- **Purpose/Integration:** LFS wrapper adding `O_LARGEFILE` and varargs mode handling.
- **Key symbols/deps:** `__libc_open64`, `__OPEN_NEEDS_MODE`, `__libc_open`.
- **Risks/notes:** Cancellation semantics delegated to `__libc_open`; flag mangling must stay ABI-consistent.

## `sources/base-system/glibc/sysdeps/posix/pathconf.c`
- **Purpose/Integration:** Generic `pathconf` counterpart to `fpathconf`.
- **Key symbols/deps:** `__pathconf`, `__statvfs64`, `__stat64_time64`.
- **Risks/notes:** Same heuristic/placeholder limits and ENOSYS fallbacks; empty path explicitly `ENOENT`.

## `sources/base-system/glibc/sysdeps/posix/pause.c`
- **Purpose/Integration:** `pause` implemented as `sigsuspend` with current mask.
- **Key symbols/deps:** `__libc_pause`, `__sigprocmask`, `__sigsuspend`.
- **Risks/notes:** Cancellation point behavior intentionally inherited from `sigsuspend`.

## `sources/base-system/glibc/sysdeps/posix/posix_fallocate.c`
- **Purpose/Integration:** Userspace fallback for `posix_fallocate`.
- **Key symbols/deps:** `__fstat64_time64`, `__fstatfs64`, `__pread/__pwrite`, `__ftruncate`.
- **Risks/notes:** Explicitly racy and imperfect; expensive sparse-block probing/writing, especially on network FS.

## `sources/base-system/glibc/sysdeps/posix/posix_fallocate64.c`
- **Purpose/Integration:** 64-bit offset fallback plus symbol-version compatibility glue.
- **Key symbols/deps:** `__posix_fallocate64_l64`, `__libc_pread64/__libc_pwrite64`, `versioned_symbol/compat_symbol`.
- **Risks/notes:** Same race/perf limits as 32-bit variant; 32-bit ABI compatibility path increases maintenance complexity.

## `sources/base-system/glibc/sysdeps/posix/pread.c`
- **Purpose/Integration:** Generic `pread` emulation with `lseek+read+lseek`.
- **Key symbols/deps:** `__libc_pread`, `__libc_lseek`, `__libc_read`.
- **Risks/notes:** Not thread-safe (shared file offset race), documented in file.

## `sources/base-system/glibc/sysdeps/posix/pread64.c`
- **Purpose/Integration:** 64-bit offset version of `pread` emulation.
- **Key symbols/deps:** `__libc_pread64`, `__libc_lseek64`.
- **Risks/notes:** Same non-thread-safe offset race.

## `sources/base-system/glibc/sysdeps/posix/preadv.c`
- **Purpose/Integration:** Defines `preadv` via shared `preadv_common.c` when `off_t!=off64_t`.
- **Key symbols/deps:** macro wiring `PREADV/PREAD/OFF_T`.
- **Risks/notes:** Behavior inherited from common fallback (temporary mapped buffer, extra copy).

## `sources/base-system/glibc/sysdeps/posix/preadv2.c`
- **Purpose/Integration:** Generic `preadv2` fallback.
- **Key symbols/deps:** `preadv2`, `flags` gate, `__readv`, `preadv`.
- **Risks/notes:** Only supports `flags==0`; otherwise `ENOTSUP` (not full Linux `RWF_*` semantics).

## `sources/base-system/glibc/sysdeps/posix/preadv64.c`
- **Purpose/Integration:** LFS `preadv64` using shared common implementation.
- **Key symbols/deps:** macros, aliasing to `preadv` when `off_t==off64_t`.
- **Risks/notes:** Extra-copy fallback path; aliasing must match ABI width config.

## `sources/base-system/glibc/sysdeps/posix/preadv64v2.c`
- **Purpose/Integration:** Generic 64-bit `preadv2` fallback.
- **Key symbols/deps:** `preadv64v2`, `__readv`, `preadv64`, optional alias to `preadv2`.
- **Risks/notes:** Rejects all nonzero flags (`ENOTSUP`).

## `sources/base-system/glibc/sysdeps/posix/preadv_common.c`
- **Purpose/Integration:** Base fallback algorithm for `preadv/preadv64`.
- **Key symbols/deps:** computes total length, `__mmap` temp buffer, `PREAD`, `memcpy`.
- **Risks/notes:** Temporary buffer + copy overhead; `__munmap(buffer, bytes)` uses post-read `bytes` variable, so correctness depends on current bookkeeping.

## `sources/base-system/glibc/sysdeps/posix/profil.c`
- **Purpose/Integration:** `profil` sampling support using `SIGPROF` and `ITIMER_PROF`.
- **Key symbols/deps:** `__profil`, `profil_count`, machine-specific `profil-counter.h`, `__setitimer`, `__libc_sigaction`.
- **Risks/notes:** Signal-handler-driven global state; nontrivial thread/rtld behavior; enables/disables profiling with saved handler/timer.

## `sources/base-system/glibc/sysdeps/posix/pwrite.c`
- **Purpose/Integration:** Generic `pwrite` emulation with `lseek+write+restore`.
- **Key symbols/deps:** `__libc_pwrite`, `__libc_lseek`, `__libc_write`.
- **Risks/notes:** Not thread-safe due to shared file offset mutation.

## `sources/base-system/glibc/sysdeps/posix/pwrite64.c`
- **Purpose/Integration:** 64-bit `pwrite` emulation.
- **Key symbols/deps:** `__libc_pwrite64`, `__libc_lseek64`.
- **Risks/notes:** Same non-thread-safe issue.

## `sources/base-system/glibc/sysdeps/posix/pwritev.c`
- **Purpose/Integration:** Defines `pwritev` via shared `pwritev_common.c` when needed.
- **Key symbols/deps:** macro mapping to `PWRITEV/PWRITE/OFF_T`.
- **Risks/notes:** Inherits common fallback overhead.

## `sources/base-system/glibc/sysdeps/posix/pwritev2.c`
- **Purpose/Integration:** Generic `pwritev2` fallback.
- **Key symbols/deps:** `pwritev2`, `flags` validation, `__writev`, `pwritev`.
- **Risks/notes:** No flag support beyond zero (`ENOTSUP`).

## `sources/base-system/glibc/sysdeps/posix/pwritev64.c`
- **Purpose/Integration:** LFS `pwritev64` via common file and aliasing.
- **Key symbols/deps:** macros, strong alias to `pwritev` on matching type widths.
- **Risks/notes:** Fallback copy/mmap costs.

## `sources/base-system/glibc/sysdeps/posix/pwritev64v2.c`
- **Purpose/Integration:** Generic 64-bit `pwritev2` fallback.
- **Key symbols/deps:** `pwritev64v2`, `__writev`, `pwritev64`, alias to `pwritev2`.
- **Risks/notes:** Nonzero flags unsupported (`ENOTSUP`).

## `sources/base-system/glibc/sysdeps/posix/pwritev_common.c`
- **Purpose/Integration:** Base fallback algorithm for `pwritev/pwritev64`.
- **Key symbols/deps:** length summation, `__mmap` temp buffer, `__mempcpy`, `PWRITE`.
- **Risks/notes:** Extra allocation+copy; comment in code questions chunked-write fallback strategy.

## `sources/base-system/glibc/sysdeps/posix/raise.c`
- **Purpose/Integration:** `raise` sends signal to calling thread via pthread API.
- **Key symbols/deps:** `__pthread_kill`, `__pthread_self`, alias `gsignal`.
- **Risks/notes:** Converts pthread error code into `errno` and `-1`.

## `sources/base-system/glibc/sysdeps/posix/readv.c`
- **Purpose/Integration:** Fallback `readv` using one contiguous scratch buffer.
- **Key symbols/deps:** `__readv`, `scratch_buffer`, `__read`, `memcpy`.
- **Risks/notes:** Double-copy path; large iovec totals can allocate large memory.

## `sources/base-system/glibc/sysdeps/posix/remove.c`
- **Purpose/Integration:** ANSI `remove` (file or dir): try `unlink`, then `rmdir`.
- **Key symbols/deps:** `__unlink`, `__rmdir`, `IS_NO_DIRECTORY_ERROR`.
- **Risks/notes:** Error heuristic depends on `EPERM` convention; platform macro may alter behavior.

## `sources/base-system/glibc/sysdeps/posix/rename.c`
- **Purpose/Integration:** Old POSIX fallback rename via `link+unlink`.
- **Key symbols/deps:** `__link`, `__unlink`, EEXIST handling.
- **Risks/notes:** Non-atomic and race-prone vs real `rename(2)`; cross-filesystem behavior differs.

## `sources/base-system/glibc/sysdeps/posix/sigblock.c`
- **Purpose/Integration:** BSD-compat `sigblock` wrapper around `sigprocmask`.
- **Key symbols/deps:** `sigset_set_old_mask`, `sigset_get_old_mask`, `__sigprocmask`.
- **Risks/notes:** Old int-mask API limited to legacy signal-mask width conventions.

## `sources/base-system/glibc/sysdeps/posix/sigignore.c`
- **Purpose/Integration:** `sigignore(sig)` via `sigaction(SIG_IGN)`.
- **Key symbols/deps:** `struct sigaction`, `__sigaction`, `__sigemptyset`.
- **Risks/notes:** Straightforward wrapper; signal validity checking delegated.

## `sources/base-system/glibc/sysdeps/posix/sigintr.c`
- **Purpose/Integration:** `siginterrupt` toggles restart behavior for one signal.
- **Key symbols/deps:** global `_sigintr` (from `signal.c`), `SA_RESTART`, `__sigaction`.
- **Risks/notes:** Returns `ENOSYS` if `SA_RESTART` unavailable; shared global mask is integration coupling.

## `sources/base-system/glibc/sysdeps/posix/signal.c`
- **Purpose/Integration:** BSD-style `signal/bsd_signal/ssignal`.
- **Key symbols/deps:** `__bsd_signal`, `_sigintr`, `is_internal_signal`, `__sigaction`.
- **Risks/notes:** Rejects internal signals and invalid handlers; behavior of restart depends on `_sigintr` state.

## `sources/base-system/glibc/sysdeps/posix/sigpause.c`
- **Purpose/Integration:** Supports BSD and XPG `sigpause` variants through internal `__sigpause`.
- **Key symbols/deps:** `sigset_set_old_mask`, `sigdelset`, `__sigsuspend`, weak/strong aliases.
- **Risks/notes:** ABI compatibility complexity: multiple symbol variants and semantics.

## `sources/base-system/glibc/sysdeps/posix/sigset.c`
- **Purpose/Integration:** System V `sigset` API (`SIG_HOLD` behavior + handler set/unset).
- **Key symbols/deps:** `sigaddset`, `__sigprocmask`, `__sigaction`, `SIG_HOLD`.
- **Risks/notes:** Legacy interface with nuanced return semantics (prior handler vs `SIG_HOLD`).

## `sources/base-system/glibc/sysdeps/posix/sigsetmask.c`
- **Purpose/Integration:** BSD `sigsetmask` wrapper to replace signal mask.
- **Key symbols/deps:** `sigset_set_old_mask`, `__sigprocmask(SIG_SETMASK)`.
- **Risks/notes:** Int-mask conversion limitations as with `sigblock`.

## `sources/base-system/glibc/sysdeps/posix/sigsuspend.c`
- **Purpose/Integration:** Generic `sigsuspend` fallback.
- **Key symbols/deps:** `sigprocmask(SIG_SETMASK)`, `pause()`, restore old mask.
- **Risks/notes:** Not atomic (mask change + `pause` race window); this is weaker than kernel `sigsuspend(2)` semantics.

## `sources/base-system/glibc/sysdeps/posix/sigwait.c`
- **Purpose/Integration:** Intended legacy `sigwait` implementation via temporary handlers + `sigsuspend`.
- **Key symbols/deps:** `do_sigwait`, `ignore_signal`, saved `sigaction` array.
- **Risks/notes:** **File appears corrupted/inconsistent** (`__sigwait` returns `do_sigitid(...)`, undefined identifiers). Also documented as non-thread-safe; real pthread builds should override.

## `sources/base-system/glibc/sysdeps/posix/sleep.c`
- **Purpose/Integration:** `sleep` built on `nanosleep`, handling large unsigned values in chunks.
- **Key symbols/deps:** `__sleep`, `__nanosleep`, `MIN`.
- **Risks/notes:** Returns remaining whole seconds on interruption; preserves caller `errno` on success.

## `sources/base-system/glibc/sysdeps/posix/sprofil.c`
- **Purpose/Integration:** Multi-region statistical profiling (`sprofil`) with binary-search region mapping.
- **Key symbols/deps:** `struct prof_info/region`, `profil_count`, `add_region`, `SIGPROF`, `ITIMER_PROF`.
- **Risks/notes:** Complex global mutable state and signal-handler interactions; overlap normalization and overflow-region logic are subtle.

## `sources/base-system/glibc/sysdeps/posix/sysconf-pthread_stack_min.h`
- **Purpose/Integration:** Inline helper for `_SC_THREAD_STACK_MIN`.
- **Key symbols/deps:** `__get_pthread_stack_min`, `PTHREAD_STACK_MIN`.
- **Risks/notes:** Compile-time constant only; returns `-1` when macro unavailable.

## `sources/base-system/glibc/sysdeps/posix/sysconf.c`
- **Purpose/Integration:** Main `sysconf` dispatcher for extensive `_SC_*` set.
- **Key symbols/deps:** massive switch, helpers (`__getdtablesize`, `__get_nprocs`, etc.), macros from `posix-conf-vars.h`/`posix-envs.def`, optional `__sysconf_check_spec`.
- **Risks/notes:** High ABI-contract surface; many compile-time feature gates and fallback `-1/0` values must match standards/arch overrides exactly.

## `sources/base-system/glibc/sysdeps/posix/system.c`
- **Purpose/Integration:** Thread-safe `system()` via `posix_spawn("/bin/sh -c -- line")` and `waitpid`.
- **Key symbols/deps:** signal disposition refcount+lock, cancellation cleanup handler, `__posix_spawnattr_*`, `__sigprocmask`.
- **Risks/notes:** Concurrency/cancellation-critical; restores SIGINT/SIGQUIT globally with reference counting, easy area for subtle regressions.

## `sources/base-system/glibc/sysdeps/posix/sysv_signal.c`
- **Purpose/Integration:** SysV-style `sysv_signal` semantics.
- **Key symbols/deps:** `__sysv_signal`, `sigaction` flags (`SA_ONESHOT`, `SA_NOMASK`, `SA_INTERRUPT`, no `SA_RESTART`).
- **Risks/notes:** Legacy semantics differ from BSD `signal`; compatibility wrappers define absent flags as `0`.

## `sources/base-system/glibc/sysdeps/posix/tempname.c`
- **Purpose/Integration:** Core temporary-name generation (`__gen_tempname` and helpers) for file/dir/nocreate modes.
- **Key symbols/deps:** `try_tempname_len`, `getrandom(GRND_NONBLOCK)` fallback RNG mixing, base62 template fill, `__open`/`__mkdir`/`__lstat64_time64`.
- **Risks/notes:** Security-sensitive path; randomness fallback is intentionally weaker; retry bounds (`TMP_MAX` / `62^3`) and template validation are key.

## `sources/base-system/glibc/sysdeps/posix/truncate.c`
- **Purpose/Integration:** `truncate(path,len)` via open + `ftruncate`.
- **Key symbols/deps:** `__open(O_WRONLY|O_TRUNC?)`, `__ftruncate`, `__close`.
- **Risks/notes:** Uses fd-based path; saves/restores errno around close; behavior depends on underlying open permissions.

## `sources/base-system/glibc/sysdeps/posix/ttyname.c`
- **Purpose/Integration:** Non-reentrant `ttyname` by scanning `/dev` for matching device/inode.
- **Key symbols/deps:** global `__ttyname` and static buffer, `__opendir/__readdir`, `stat/fstat`, `__isatty`.
- **Risks/notes:** Not thread-safe (global mutable storage); full `/dev` scan can be slow and racy on dynamic device trees.

## `sources/base-system/glibc/sysdeps/posix/ttyname_r.c`
- **Purpose/Integration:** Reentrant `ttyname_r` variant using caller buffer.
- **Key symbols/deps:** `__ttyname_r`, internal `getttyname_r`, `/dev` scan, `ERANGE/ENOTTY`.
- **Risks/notes:** Still scan-based and race-prone with device churn, but avoids global buffer races.

## `sources/base-system/glibc/sysdeps/posix/ulimit.c`
- **Purpose/Integration:** Legacy `ulimit` multiplexer over `RLIMIT_FSIZE` and `_SC_OPEN_MAX`.
- **Key symbols/deps:** `__ulimit`, `__getrlimit/__setrlimit`, varargs command decoding.
- **Risks/notes:** Historical API quirks (512-byte units, command set); overflow/`RLIM_INFINITY` mapping is compatibility-sensitive.

## `sources/base-system/glibc/sysdeps/posix/usleep.c`
- **Purpose/Integration:** Implements BSD `usleep` via `nanosleep`.
- **Key symbols/deps:** `usleep`, `struct timespec`, `__nanosleep`.
- **Risks/notes:** Cancellation point via nanosleep; no loop for EINTR remainder (caller sees interruption).

## `sources/base-system/glibc/sysdeps/posix/utime.c`
- **Purpose/Integration:** `utime` wrapper converting `utimbuf` to `timeval[2]`, then calling `__utimes`.
- **Key symbols/deps:** `utime`, `__utimes`, `struct utimbuf/timeval`.
- **Risks/notes:** In this generic pair, mutual delegation with `utimes.c` can recurse unless a platform-specific syscall-backed override is selected by sysdeps order.

## `sources/base-system/glibc/sysdeps/posix/utimes.c`
- **Purpose/Integration:** `__utimes/utimes` wrapper converting `timeval` to `utimbuf`, then calling `utime`.
- **Key symbols/deps:** `__utimes`, weak alias `utimes`, conversion by truncating microseconds to seconds.
- **Risks/notes:** Same recursion hazard with generic `utime.c` if no lower-level implementation overrides one side.

## `sources/base-system/glibc/sysdeps/posix/writev.c`
- **Purpose/Integration:** Fallback `writev` using contiguous scratch buffer then `write`.
- **Key symbols/deps:** `__writev`, `scratch_buffer`, `__mempcpy`, `__write`.
- **Risks/notes:** Extra copy and large temporary allocation; partial-write semantics rely on underlying single `write`.

## `sources/base-system/glibc/sysdeps/posix/writev_nocancel.c`
- **Purpose/Integration:** Non-cancel variant of `writev` via macro remap/include trick.
- **Key symbols/deps:** `__writev_nocancel`, `__write_nocancel`, includes `writev.c`.
- **Risks/notes:** Preprocessor reuse pattern reduces duplication but can hide behavior differences during review/debugging.

