# Research: sources/base-system/glibc/include/sys/single_threaded.h

Source group: `group-002342-3dbd1d424ba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/include/sys/auxv.h`
- Purpose: internal wrapper for aux vector APIs; re-exports public header and adds libc-private entry points under `!_ISOMAC`.
- Symbols/config: `__getauxval` hidden alias of `getauxval`; `__getauxval2(type,result)` returns `_Bool` and avoids `errno`.
- Dependencies/integration: includes `<misc/sys/auxv.h>`; used by libc internals that need low-overhead auxv probing.
- Risks/study notes: `__getauxval2`’s “no errno” contract is behaviorally important when auditing error paths.

## `sources/base-system/glibc/include/sys/bitypes.h`
- Purpose: thin forwarding header.
- Symbols/config: no local symbols; just include.
- Dependencies/integration: includes `<resolv/sys/bitypes.h>`.
- Risks/study notes: low risk; architecture/type width behavior lives in the included resolver header.

## `sources/base-system/glibc/include/sys/cdefs.h`
- Purpose: libc-internal cdefs customization layer on top of public cdefs.
- Symbols/config: enforces 2-arg `_Static_assert` in C; neutralizes `__nonnull` for libc build; declares `__chk_fail`; adjusts long-double redirect macros for `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`; fortify redirect remapping in shared libc; defines `__attribute_optimization_barrier__`.
- Dependencies/integration: includes `<misc/sys/cdefs.h>`; tightly coupled with hidden symbol/redirect machinery (`__GI_*`, ldbl redirects, fortify).
- Risks/study notes: macro-order-sensitive; mistakes can silently change ABI binding, inlining, or FORTIFY behavior.

## `sources/base-system/glibc/include/sys/dir.h`
- Purpose: forwarding wrapper for directory legacy header.
- Symbols/config: none local.
- Dependencies/integration: includes `<misc/sys/dir.h>`.
- Risks/study notes: compatibility shim only.

## `sources/base-system/glibc/include/sys/epoll.h`
- Purpose: internal epoll declarations with time64 handling.
- Symbols/config: hidden `epoll_pwait`; `__epoll_pwait2_time64` maps to `epoll_pwait2` when `__TIMESIZE==64`, else explicit prototype with `__timespec64`.
- Dependencies/integration: `#include_next <sys/epoll.h>`; used by Y2038 compatibility paths.
- Risks/study notes: watch timesize branches and nullability (`__nonnull((2))`) assumptions.

## `sources/base-system/glibc/include/sys/errno.h`
- Purpose: forwarding wrapper for errno internals.
- Symbols/config: none local.
- Dependencies/integration: includes `<stdlib/sys/errno.h>`.
- Risks/study notes: behavior defined elsewhere.

## `sources/base-system/glibc/include/sys/fcntl.h`
- Purpose: forwarding wrapper for fcntl internals.
- Symbols/config: none local.
- Dependencies/integration: includes `<io/sys/fcntl.h>`.
- Risks/study notes: mostly include indirection.

## `sources/base-system/glibc/include/sys/file.h`
- Purpose: wrapper plus internal flock prototype.
- Symbols/config: declares `__flock`.
- Dependencies/integration: includes `<misc/sys/file.h>`; internal call site for locking wrappers.
- Risks/study notes: ensure internal callers use `__flock` vs public `flock` as intended.

## `sources/base-system/glibc/include/sys/gmon.h`
- Purpose: profiling (`gmon`) internal interfaces.
- Symbols/config: `__write_profiling`, `write_profiling`, hidden global `_gmonparam`.
- Dependencies/integration: includes `<gmon/sys/gmon.h>`; ties runtime profiling state/output.
- Risks/study notes: global state exposure means ordering/thread-safety concerns in profiling paths.

## `sources/base-system/glibc/include/sys/gmon_out.h`
- Purpose: forwarding wrapper for gmon output format declarations.
- Symbols/config: none local.
- Dependencies/integration: includes `<gmon/sys/gmon_out.h>`.
- Risks/study notes: format compatibility governed upstream.

## `sources/base-system/glibc/include/sys/ioctl.h`
- Purpose: wrapper plus internal ioctl entry.
- Symbols/config: declares hidden `__ioctl(fd, request, ...)`.
- Dependencies/integration: includes `<misc/sys/ioctl.h>`; internal syscall/cancellation layering.
- Risks/study notes: varargs correctness and request-type width are key audit points.

## `sources/base-system/glibc/include/sys/ipc.h`
- Purpose: forwarding wrapper for SysV IPC base types.
- Symbols/config: none local.
- Dependencies/integration: includes `<sysvipc/sys/ipc.h>`.
- Risks/study notes: IPC ABI details external.

## `sources/base-system/glibc/include/sys/mman.h`
- Purpose: internal mmap-family declarations and rtld hook.
- Symbols/config: hidden `__mmap`, `__mmap64`, `__munmap`, `__mprotect`, `__madvise`, Linux-specific `__mremap`; includes `<dl-mman.h>` in rtld.
- Dependencies/integration: includes `<misc/sys/mman.h>`; central to libc and loader memory management.
- Risks/study notes: high-impact ABI/cancellation/offset-width surface; rtld path is especially sensitive.

## `sources/base-system/glibc/include/sys/msg.h`
- Purpose: forward to next `sys/msg.h`.
- Symbols/config: none local.
- Dependencies/integration: `#include_next`.
- Risks/study notes: include ordering matters in multi-layer header stacks.

## `sources/base-system/glibc/include/sys/param.h`
- Purpose: forwarding wrapper for system parameters/macros.
- Symbols/config: none local.
- Dependencies/integration: includes `<misc/sys/param.h>`.
- Risks/study notes: macro namespace collisions are typical concern, not shown here.

## `sources/base-system/glibc/include/sys/poll.h`
- Purpose: internal poll/ppoll declarations with time64 adaptation.
- Symbols/config: hidden `__poll`, hidden `ppoll`; `__ppoll64` macro alias when 64-bit time, otherwise explicit `__ppoll64` with `__timespec64`; `__ppoll64_chk` mapping.
- Dependencies/integration: includes `<io/sys/poll.h>` plus timespec64 support headers.
- Risks/study notes: check fortify `_chk` wiring and timesize split for Y2038 correctness.

## `sources/base-system/glibc/include/sys/prctl.h`
- Purpose: internal prctl wrapper and fallback constants.
- Symbols/config: defines `PR_SET_VMA`/`PR_SET_VMA_ANON_NAME` if absent; hidden `__prctl`.
- Dependencies/integration: `#include_next <sys/prctl.h>`; Linux-specific process-control feature gating.
- Risks/study notes: fallback constants prevent kernel-header drift breakage but can mask older-kernel runtime behavior differences.

## `sources/base-system/glibc/include/sys/profil.h`
- Purpose: internal profiling control declaration.
- Symbols/config: `__sprofil`.
- Dependencies/integration: includes `<gmon/sys/profil.h>`.
- Risks/study notes: legacy API; verify timeval handling and caller expectations.

## `sources/base-system/glibc/include/sys/queue.h`
- Purpose: forwarding wrapper for BSD queue macros.
- Symbols/config: none local.
- Dependencies/integration: includes `<misc/sys/queue.h>`.
- Risks/study notes: macro-heavy API; compatibility risk is in included file.

## `sources/base-system/glibc/include/sys/random.h`
- Purpose: internal getrandom declaration.
- Symbols/config: hidden `__getrandom(buffer,length,flags)` with `__wur`.
- Dependencies/integration: includes `<stdlib/sys/random.h>`.
- Risks/study notes: non-blocking/entropy semantics and flag propagation are important for callers.

## `sources/base-system/glibc/include/sys/resource.h`
- Purpose: internal resource-limit/usage APIs with full time64 bridge logic.
- Symbols/config: defines `struct __rusage64` when needed; `rusage64_to_rusage` converter zeroes output then converts fields; hidden/internal declarations for priority/rlimit/rusage/wait3/wait4 time64 variants.
- Dependencies/integration: includes `<resource/sys/resource.h>`, `<time.h>`, `<string.h>`; linked to wait/resource syscall wrappers and Y2038 paths.
- Risks/study notes: one of the densest compatibility headers; careful with field width unions, conversion validity (`valid_timeval64_to_timeval`), and C++-driven prototype duplication rationale.

## `sources/base-system/glibc/include/sys/select.h`
- Purpose: internal select/pselect declarations with time64 multiplexing.
- Symbols/config: hidden `__fdelt_chk`, hidden `__select`; `__pselect64`/`__select64` aliases on 64-bit time, else explicit `__pselect64`, `__pselect32`, `__select32`, `__select64` variants.
- Dependencies/integration: includes `<misc/sys/select.h>`, `bits/select-decl.h`, and 64-bit time structs.
- Risks/study notes: dual 32/64 entry points are easy to misuse; verify which path each architecture compiles.

## `sources/base-system/glibc/include/sys/sem.h`
- Purpose: forward to next SysV semaphore header.
- Symbols/config: none local.
- Dependencies/integration: `#include_next <sys/sem.h>`.
- Risks/study notes: include-layer dependency only.

## `sources/base-system/glibc/include/sys/sendfile.h`
- Purpose: sendfile wrapper plus internal symbol alias.
- Symbols/config: declares hidden `__sendfile64` via `__typeof(sendfile64)`.
- Dependencies/integration: includes `<io/sys/sendfile.h>`.
- Risks/study notes: large-file semantics depend on `sendfile64` ABI consistency.

## `sources/base-system/glibc/include/sys/shm.h`
- Purpose: forward to next SysV shared memory header.
- Symbols/config: none local.
- Dependencies/integration: `#include_next <sys/shm.h>`.
- Risks/study notes: minimal local logic.

## `sources/base-system/glibc/include/sys/signal.h`
- Purpose: forwarding wrapper for signal interfaces.
- Symbols/config: none local.
- Dependencies/integration: includes `<signal/sys/signal.h>`.
- Risks/study notes: signal semantics defined elsewhere.

## `sources/base-system/glibc/include/sys/single_threaded.h`
- Purpose: internal aliasing for single-threaded fast-path indicator.
- Symbols/config: hidden alias `__libc_single_threaded_internal` -> `__libc_single_threaded`; macro remap when not shared libc.
- Dependencies/integration: includes `<misc/sys/single_threaded.h>`; used to optimize locking/cancellation decisions.
- Risks/study notes: symbol alias differences between shared/non-shared builds can affect optimization assumptions.

## `sources/base-system/glibc/include/sys/socket.h`
- Purpose: major internal socket API declaration hub.
- Symbols/config: many internal entry points (`__socket`, `__connect`, `__send`, `__recv`, `__sendmsg`, `__recvmsg`, `__setsockopt`, accept variants, time64 recvmsg/recvmmsg mapping, `SA_LEN` handling, timestamp conversion helper).
- Dependencies/integration: includes `<socket/sys/socket.h>`; central integration point for cancellation behavior, hidden PLT-bypass calls, GNU extensions (`__sendmmsg`), and time64 compatibility.
- Risks/study notes: high-risk surface due to varargs, cancellation points, ABI versioning, and duplicated declarations; notable duplicate `__libc_sendto` declaration indicates maintenance complexity.

## `sources/base-system/glibc/include/sys/stat.h`
- Purpose: internal stat-family declarations with range checks and time64/versioned entry points.
- Symbols/config: inline range helpers (`in_ino_t_range`, `in_off_t_range`, `in_blkcnt_t_range`); `__stat*`/`__fstat*`/`__lstat*`/`__fstatat*`; hidden `__stat64_time64` family; chmod/mkdir/mknod and legacy `__xstat*`/`__fxstat*` interfaces.
- Dependencies/integration: includes `<io/sys/stat.h>`, `<xstatver.h>`, 64-bit stat/time structs, `stdbool.h`; used across libc and rtld with hidden symbol conditions.
- Risks/study notes: complex ABI layering (legacy xstat + time64 + hidden visibility); prime area for subtle regressions.

## `sources/base-system/glibc/include/sys/statfs.h`
- Purpose: internal statfs declarations.
- Symbols/config: hidden `__statfs`, `__fstatfs`; `__statfs64`/`__fstatfs64`.
- Dependencies/integration: includes `<io/sys/statfs.h>`.
- Risks/study notes: 32/64 struct split needs consistent call-site pairing.

## `sources/base-system/glibc/include/sys/statvfs.h`
- Purpose: internal statvfs64 declarations and hidden public wrappers.
- Symbols/config: `__statvfs64`, `__fstatvfs64`; hidden `statvfs`/`fstatvfs`.
- Dependencies/integration: includes `<io/sys/statvfs.h>`.
- Risks/study notes: visibility attributes affect internal PLT usage/perf.

## `sources/base-system/glibc/include/sys/sysinfo.h`
- Purpose: internal system-info helpers for CPU/memory/process limits.
- Symbols/config: hidden `__get_nprocs_conf`, `__get_nprocs`, `__get_phys_pages`, `__get_avphys_pages`; hidden `__get_child_max`.
- Dependencies/integration: `#include_next <sys/sysinfo.h>`; used by sysconf-like internals.
- Risks/study notes: values are environment/kernel dependent; callers must handle dynamic changes.

## `sources/base-system/glibc/include/sys/syslog.h`
- Purpose: syslog internal declarations with ldbl/fortify support.
- Symbols/config: hidden-ldbl `syslog` and `__syslog_chk`; `__vsyslog_internal(pri,fmt,ap,mode_flags)` with printf-format attribute; notes mode flags shared with `__v*printf_internal`.
- Dependencies/integration: includes `<misc/sys/syslog.h>` and `bits/syslog-decl.h`; tied to libio formatting internals.
- Risks/study notes: format/security paths depend on correct `_chk` and mode flag semantics.

## `sources/base-system/glibc/include/sys/sysmacros.h`
- Purpose: internal dev_t major/minor/makedev declaration/inline plumbing.
- Symbols/config: sets `__SYSMACROS_NEED_IMPLEMENTATION` under `!_ISOMAC`; hidden `gnu_dev_*`; redefines declaration/implementation templates and optionally emits extern inlines.
- Dependencies/integration: includes `<misc/sys/sysmacros.h>`; wrapper guard `_SYS_SYSMACROS_H_WRAPPER`.
- Risks/study notes: macro metaprogramming is fragile; inline-vs-extern behavior depends on `__USE_EXTERN_INLINES`.

## `sources/base-system/glibc/include/sys/termios.h`
- Purpose: forwarding wrapper for termios.
- Symbols/config: none local.
- Dependencies/integration: includes `<termios/sys/termios.h>`.
- Risks/study notes: minimal local behavior.

## `sources/base-system/glibc/include/sys/time.h`
- Purpose: internal time/syscall interfaces with partial time64 support.
- Symbols/config: `__gettimeofday`, `__settimezone`, `__adjtime`; `__adjtime64` alias/prototype by `__TIMESIZE`; `__getitimer`, `__setitimer`, `__utimes`, `__futimes`.
- Dependencies/integration: includes `<time/sys/time.h>` and `struct___timeval64.h`; used in libc time wrappers.
- Risks/study notes: mixed hidden/visible attrs and time-size branching require careful consistency checks.

## `sources/base-system/glibc/include/sys/timeb.h`
- Purpose: timeb/ftime compatibility with 64-bit time adaptation.
- Symbols/config: `__timeb64`/`__ftime64` macro aliases on 64-bit time; else declares hidden `__ftime64(struct __timeb64*)`.
- Dependencies/integration: includes `<time/sys/timeb.h>` and `struct___timeb64.h` when needed.
- Risks/study notes: legacy API; ensure callers don’t mix old struct layout with new entry points.

## `sources/base-system/glibc/include/sys/times.h`
- Purpose: wrapper plus internal `times` prototype.
- Symbols/config: declares `__times(struct tms*)`.
- Dependencies/integration: includes `<posix/sys/times.h>`.
- Risks/study notes: low complexity; clock tick interpretation handled elsewhere.

## `sources/base-system/glibc/include/sys/ttychars.h`
- Purpose: forwarding wrapper.
- Symbols/config: none local.
- Dependencies/integration: includes `<termios/sys/ttychars.h>`.
- Risks/study notes: compatibility include only.

## `sources/base-system/glibc/include/sys/types.h`
- Purpose: forwarding wrapper for core POSIX types.
- Symbols/config: none local.
- Dependencies/integration: includes `<posix/sys/types.h>`.
- Risks/study notes: type-width behavior external.

## `sources/base-system/glibc/include/sys/uio.h`
- Purpose: internal vectored I/O declarations.
- Symbols/config: hidden `__readv`, `__writev`; hidden prototypes for `preadv/preadv64/pwritev/pwritev64` to support p*v2 implementations.
- Dependencies/integration: includes `<misc/sys/uio.h>`.
- Risks/study notes: cancellation/offset-width and iovec count validation are key call-site concerns.

## `sources/base-system/glibc/include/sys/un.h`
- Purpose: UNIX-domain socket helper declaration.
- Symbols/config: `__sockaddr_un_set(addr, pathname)` sets concrete pathname only; returns `-1` on overlong paths.
- Dependencies/integration: includes `<socket/sys/un.h>`; used by internal AF_UNIX setup logic.
- Risks/study notes: explicitly excludes abstract namespace; caller must pass full `sizeof(struct sockaddr_un)` length.

## `sources/base-system/glibc/include/sys/unistd.h`
- Purpose: forwarding wrapper for unistd internals.
- Symbols/config: none local.
- Dependencies/integration: includes `<posix/sys/unistd.h>`.
- Risks/study notes: no local logic.

## `sources/base-system/glibc/include/sys/utsname.h`
- Purpose: internal uname declaration/visibility control.
- Symbols/config: declares `__uname`; hidden `uname` and `__uname`; rtld-specific hidden redeclaration.
- Dependencies/integration: includes `<posix/sys/utsname.h>`; used in libc and rtld contexts.
- Risks/study notes: dual declarations for rtld can be easy to misread but enforce visibility/linking constraints.

## `sources/base-system/glibc/include/sys/vfs.h`
- Purpose: forwarding wrapper for vfs/statfs-style declarations.
- Symbols/config: none local.
- Dependencies/integration: includes `<io/sys/vfs.h>`.
- Risks/study notes: behavior external.

## `sources/base-system/glibc/include/sys/vlimit.h`
- Purpose: forwarding wrapper for legacy vlimit interfaces.
- Symbols/config: none local.
- Dependencies/integration: includes `<resource/sys/vlimit.h>`.
- Risks/study notes: legacy compatibility only.

## `sources/base-system/glibc/include/sys/wait.h`
- Purpose: internal wait-family declarations.
- Symbols/config: hidden `__waitpid`, `__wait4`; declarations for `__waitid`, `__wait`, `__wait3`, `__libc_wait`.
- Dependencies/integration: includes `<posix/sys/wait.h>`; integrated with resource/time64 logic in related headers.
- Risks/study notes: wait APIs cross-cut signal/reaping semantics; hidden vs public entry points matter for cancellation and ABI.

## `sources/base-system/glibc/include/sys/xattr.h`
- Purpose: forwarding wrapper for extended attributes.
- Symbols/config: none local.
- Dependencies/integration: includes `<misc/sys/xattr.h>`.
- Risks/study notes: xattr namespace/flags semantics defined in included header and kernel interface.

