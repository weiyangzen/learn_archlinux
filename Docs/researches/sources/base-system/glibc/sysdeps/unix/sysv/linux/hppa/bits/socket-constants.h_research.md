# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/socket-constants.h

Source group: `group-003091-7eafc9f923a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [bits/cloexec.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/cloexec.h)
- Purpose: HPPA-local definition of internal close-on-exec open flag.
- Important symbols/configuration: `__O_CLOEXEC = 010000000` (octal).
- Dependencies: consumed by other HPPA `bits/*` headers that expose `*_CLOEXEC`.
- Integration role: single source for CLOEXEC bit value consistency on this arch.
- Risks/study notes: octal literal reuse must match kernel UAPI; drift would break atomic CLOEXEC behavior.

### [bits/epoll.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/epoll.h)
- Purpose: arch-specific `epoll_create1` flag definitions.
- Important symbols/configuration: `EPOLL_CLOEXEC = 010000000`, enum+macro self-alias pattern.
- Dependencies: guarded by `_SYS_EPOLL_H`; included via `<sys/epoll.h>`.
- Integration role: glibc user ABI constant mapping for HPPA epoll calls.
- Risks/study notes: direct include is intentionally blocked; keep parity with `O_CLOEXEC` semantics.

### [bits/errno.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/errno.h)
- Purpose: Linux/HPPA errno constant bridge.
- Important symbols/configuration: pulls `<linux/errno.h>` and backfills `ENOTSUP`, `ECANCELED`, `EOWNERDEAD`, `ENOTRECOVERABLE`, `ERFKILL`, `EHWPOISON` if missing.
- Dependencies: requires `<errno.h>` include path.
- Integration role: compatibility layer for older kernel headers while preserving expected libc errno namespace.
- Risks/study notes: fallback numeric values are ABI-visible; wrong values would break error handling portability.

### [bits/eventfd.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/eventfd.h)
- Purpose: eventfd creation/behavior flags for HPPA.
- Important symbols/configuration: `EFD_SEMAPHORE=1`, `EFD_CLOEXEC=010000000`, `EFD_NONBLOCK=00200000`.
- Dependencies: `_SYS_EVENTFD_H` guard; used through `<sys/eventfd.h>`.
- Integration role: maps userspace constants to kernel syscall flags.
- Risks/study notes: `NONBLOCK` bit must match this arch’s fcntl/socket conventions.

### [bits/fcntl.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/fcntl.h)
- Purpose: core HPPA file control/open constants and lock structs.
- Important symbols/configuration: `O_*`/`__O_*` values (including `__O_CLOEXEC`, `__O_TMPFILE`), `F_*` lock commands, `struct flock`/`flock64` layout gates on `__USE_FILE_OFFSET64` and `__USE_LARGEFILE64`.
- Dependencies: includes `<bits/fcntl-linux.h>` for shared Linux declarations.
- Integration role: foundational ABI for `open`, `fcntl`, record locking, large-file behavior.
- Risks/study notes: struct layout and flag values are high-risk ABI surfaces; especially file-offset and 32/64 split behavior.

### [bits/inotify.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/inotify.h)
- Purpose: `inotify_init1` flag constants.
- Important symbols/configuration: `IN_CLOEXEC=010000000`, `IN_NONBLOCK=000200000`.
- Dependencies: `_SYS_INOTIFY_H` guard, included via `<sys/inotify.h>`.
- Integration role: userspace-to-kernel flag mapping for inotify fd creation.
- Risks/study notes: nonblock constant differs from some other APIs by encoding style; accidental substitution is easy.

### [bits/ioctls.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/ioctls.h)
- Purpose: ioctl request numbers for HPPA, with termios compatibility overrides.
- Important symbols/configuration: includes `<asm/ioctls.h>`, then redefines `TCGETS/TCSETS/TCSETSW/TCSETSF` using `_IOR/_IOW` with `char[36]`.
- Dependencies: `<linux/sockios.h>` plus ioctl encoding macros.
- Integration role: reconciles kernel/user struct mismatch for terminal ioctls on this arch.
- Risks/study notes: hard-coded payload size (`36`) is ABI-critical; mismatch causes corrupted ioctl interactions.

### [bits/ipc-perm.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/ipc-perm.h)
- Purpose: HPPA `struct ipc_perm` layout for SysV IPC.
- Important symbols/configuration: key/uid/gid/mode/seq fields with explicit pads and reserved 64-bit slots.
- Dependencies: exposed via `<sys/ipc.h>`.
- Integration role: shared memory/message queue/semaphore permission metadata ABI.
- Risks/study notes: padding/reserved fields preserve kernel/libc ABI alignment; must not be reordered.

### [bits/mman.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/mman.h)
- Purpose: HPPA memory-mapping constants and overrides.
- Important symbols/configuration: Linux-specific `MAP_*` set, `MAP_FIXED_NOREPLACE`, then overrides `MAP_TYPE=0x2b`, `MAP_FIXED=0x04`, `MS_*` flags.
- Dependencies: includes `<bits/mman-linux.h>`.
- Integration role: defines mmap/msync contract seen by user code on HPPA.
- Risks/study notes: unusual `MAP_TYPE` mask is arch-sensitive; generic assumptions from x86 can fail.

### [bits/procfs.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/procfs.h)
- Purpose: register-set type definitions for `<sys/procfs.h>`.
- Important symbols/configuration: `elf_greg_t`, `ELF_NGREG=80`, `elf_fpreg_t` as `double`, `ELF_NFPREG=32`.
- Dependencies: `_SYS_PROCFS_H` include discipline.
- Integration role: core type ABI for debugger/core-dump/procfs register views.
- Risks/study notes: regset sizes are ABI contracts; comment notes growth headroom beyond current need.

### [bits/shmlba.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/shmlba.h)
- Purpose: shared-memory low-boundary alignment constant.
- Important symbols/configuration: `SHMLBA = 0x1000`.
- Dependencies: only valid via `<sys/shm.h>`.
- Integration role: guides attach alignment for SysV shared memory.
- Risks/study notes: page/alignment assumptions are arch-dependent; wrong value impacts attach validity/perf.

### [bits/sigaction.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/sigaction.h)
- Purpose: HPPA `struct sigaction` shape plus signal mask operation constants.
- Important symbols/configuration: handler union under POSIX feature macros, conditional reserved int for 64-bit wordsize, `sa_flags` bits (`SA_SIGINFO`, `SA_RESTART`, etc.), `SIG_BLOCK/UNBLOCK/SETMASK`.
- Dependencies: `<bits/wordsize.h>`, `<signal.h>` feature macro matrix.
- Integration role: central signal-handler ABI and feature exposure control.
- Risks/study notes: layout depends on feature macros and wordsize; binary compatibility-sensitive.

### [bits/signalfd.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/signalfd.h)
- Purpose: signalfd creation flags.
- Important symbols/configuration: `SFD_CLOEXEC=010000000`, `SFD_NONBLOCK=00200000`.
- Dependencies: `_SYS_SIGNALFD_H` guard through `<sys/signalfd.h>`.
- Integration role: fd-based signal consumption setup constants.
- Risks/study notes: should stay consistent with fd flag bit assignments across APIs.

### [bits/signum-arch.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/signum-arch.h)
- Purpose: HPPA-specific signal number map and realtime bounds.
- Important symbols/configuration: explicit numbering (`SIGBUS=10`, `SIGSYS=31`, etc.), aliases (`SIGIO`, `SIGIOT`, `SIGCLD`), `__SIGRTMIN=32`, `__SIGRTMAX=64`.
- Dependencies: included via `<signal.h>`.
- Integration role: architecture signal ABI namespace used by libc and applications.
- Risks/study notes: file documents historical renumbering (kernel 3.17/glibc 2.21); hard-coded numbers are migration-sensitive.

### [bits/socket-constants.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/socket-constants.h)
- Purpose: HPPA socket option constant values, including time64 transition handling.
- Important symbols/configuration: `SOL_SOCKET`, `SO_*` numeric set; conditional old/new timeout/timestamp options based on `__TIMESIZE` and `__USE_TIME64_REDIRECTS`.
- Dependencies: `<sys/socket.h>` inclusion context and time-size macros.
- Integration role: stabilizes socket ABI while allowing libc redirection to time64-safe option numbers.
- Risks/study notes: mixing old/new `SO_*TIME*` constants can break kernel ABI on 32-bit time configurations.

### [bits/socket_type.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/socket_type.h)
- Purpose: HPPA socket type enum and atomic type flags.
- Important symbols/configuration: `SOCK_STREAM..SOCK_PACKET`, plus `SOCK_CLOEXEC=010000000`, `SOCK_NONBLOCK=0x40000000`.
- Dependencies: `<sys/socket.h>` include path.
- Integration role: canonical type values for `socket/socketpair` arguments on this arch.
- Risks/study notes: high-bit `SOCK_NONBLOCK` requires careful signed/unsigned handling in wrappers.

### [bits/struct_stat.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/struct_stat.h)
- Purpose: HPPA definitions of `struct stat` and `struct stat64`.
- Important symbols/configuration: multiple ABI branches for `__USE_TIME64_REDIRECTS`, `__USE_FILE_OFFSET64`, `__USE_XOPEN2K8`; timestamp representation switch; compatibility macros `_STATBUF_ST_*`.
- Dependencies: `<bits/endian.h>`, `<bits/wordsize.h>`, optional `<bits/struct_stat_time64_helper.h>`.
- Integration role: critical filesystem metadata ABI boundary across legacy, LFS, and time64 modes.
- Risks/study notes: this is a major compatibility hotspot; field order/size drift causes silent binary breakage.

### [bits/timerfd.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/timerfd.h)
- Purpose: `timerfd_create` flag definitions.
- Important symbols/configuration: `TFD_CLOEXEC=010000000`, `TFD_NONBLOCK=000200000`.
- Dependencies: exposed only through `<sys/timerfd.h>`.
- Integration role: fd-based timer creation behavior control.
- Risks/study notes: same caution as inotify/signalfd regarding distinct nonblock encodings.

### [bits/timesize.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/timesize.h)
- Purpose: declares default ABI `time_t` bit width for HPPA build.
- Important symbols/configuration: `__TIMESIZE = __WORDSIZE`.
- Dependencies: `<bits/wordsize.h>`.
- Integration role: controls many time64 conditionals across libc headers.
- Risks/study notes: with HPPA `__WORDSIZE=32`, default ABI is 32-bit `time_t`; redirects are required for Y2038-safe APIs.

### [bits/typesizes.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/typesizes.h)
- Purpose: maps internal base types to public `*_t` underlying representations.
- Important symbols/configuration: `__DEV_T_TYPE`, `__OFF_T_TYPE`, `__TIME_T_TYPE`, syscall long types, compatibility flags (`__RLIM_T_MATCHES_RLIM64_T=0`, etc.), `__FD_SETSIZE=1024`.
- Dependencies: used by `<bits/types.h>` via `<sys/types.h>`.
- Integration role: foundational ABI typing contract for nearly all libc interfaces.
- Risks/study notes: any change cascades broadly; especially 32/64 mismatches and timeval/time64 compatibility flags.

### [bits/wordsize.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/wordsize.h)
- Purpose: declares HPPA word-size model and related compatibility toggles.
- Important symbols/configuration: `__WORDSIZE=32`, `__WORDSIZE_TIME64_COMPAT32=1`, `__WORDSIZE32_SIZE_ULONG=0`, `__WORDSIZE32_PTRDIFF_LONG=0`.
- Dependencies: imported by many `bits/*` headers.
- Integration role: root architecture configuration influencing layout, type widths, and time64 policy.
- Risks/study notes: this header is a top-level ABI pivot; incorrect values would invalidate large portions of libc headers.

