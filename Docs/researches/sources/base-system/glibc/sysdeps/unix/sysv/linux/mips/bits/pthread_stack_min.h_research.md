# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/pthread_stack_min.h

Source group: `group-003115-56c69822083d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/epoll.h`
- Purpose: MIPS-specific `epoll_create1` flag constants exposed through `<sys/epoll.h>`.
- Important symbols/configuration: `EPOLL_CLOEXEC = 02000000` (octal), with enum+macro self-alias pattern.
- Dependencies: Guarded by `_SYS_EPOLL_H`; intended include path is `<sys/epoll.h>`.
- Integration role: Keeps userspace constant values ABI-aligned with Linux/MIPS syscall interface.
- Risks/study notes: Octal literals are easy to misread; this file intentionally only defines create-time flags, not event masks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/errno.h`
- Purpose: MIPS/Linux errno bridge header with compatibility fallbacks.
- Important symbols/configuration: Includes `<linux/errno.h>` then conditionally defines `ENOTSUP`, `ECANCELED`, `EOWNERDEAD`, `ENOTRECOVERABLE`, `ERFKILL`, `EHWPOISON`.
- Dependencies: Requires `_ERRNO_H`; depends on kernel UAPI errno list.
- Integration role: Stabilizes errno availability across older kernel header versions.
- Risks/study notes: Numeric fallbacks must match kernel ABI; mixing non-glibc headers could cause conflicting defines.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/eventfd.h`
- Purpose: MIPS constants for `eventfd` creation flags.
- Important symbols/configuration: `EFD_SEMAPHORE`, `EFD_CLOEXEC`, `EFD_NONBLOCK`.
- Dependencies: `_SYS_EVENTFD_H` include guard policy via `<sys/eventfd.h>`.
- Integration role: Provides userspace-visible flag values used by `eventfd`/`eventfd2`.
- Risks/study notes: CLOEXEC/NONBLOCK values are shared patterns across fd-creating APIs; keep consistent with socket/epoll/signalfd/timerfd constants.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/fcntl.h`
- Purpose: MIPS ABI-specific `O_*`, `F_*`, and `struct flock` layout definitions.
- Important symbols/configuration: `O_*` bitmasks, `__O_LARGEFILE` ABI gating, `F_GETLK/F_SETLK/F_SETLKW` remapping under `__USE_FILE_OFFSET64`, `F_*64` command values, `struct flock`/`flock64`.
- Dependencies: `<sgidefs.h>` (`_MIPS_SIM`, `_ABI64`), type macros (`__off_t`, `__off64_t`, `__pid_t`), then `<bits/fcntl-linux.h>`.
- Integration role: Critical ABI contract for file locking command numbers and struct sizes on o32/n32/n64.
- Risks/study notes: High regression risk if field order/padding changes; 32/64-bit offsets and `_MIPS_SIM` branches must match kernel expectations exactly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/inotify.h`
- Purpose: MIPS constants for `inotify_init1` flags.
- Important symbols/configuration: `IN_CLOEXEC`, `IN_NONBLOCK`.
- Dependencies: Must be reached via `<sys/inotify.h>` (`_SYS_INOTIFY_H`).
- Integration role: Supplies architecture-correct fd flag bits at API boundary.
- Risks/study notes: Small header but ABI-sensitive; incorrect values break runtime behavior rather than compile-time checks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/ioctl-types.h`
- Purpose: Pre-termios ioctl-related structure and constant definitions for Linux/MIPS.
- Important symbols/configuration: `struct winsize`, modem line bits (`TIOCM_*`), line disciplines (`N_TTY`..`N_HCI`).
- Dependencies: Includes `<asm/ioctls.h>`; requires `<sys/ioctl.h>` inclusion path.
- Integration role: Complements ioctl number definitions with userspace data structures and legacy symbolic constants.
- Risks/study notes: Line discipline constants are historical/kernel-facing; portability across non-Linux targets is low.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/mman.h`
- Purpose: MIPS/Linux-specific `mmap` flag surface.
- Important symbols/configuration: Linux-only `MAP_*` values (`MAP_NORESERVE`, `MAP_STACK`, `MAP_HUGETLB`, `MAP_FIXED_NOREPLACE`), `__MAP_ANONYMOUS`, `MAP_RENAME` alias.
- Dependencies: Included via `<sys/mman.h>`, then imports `<bits/mman-linux.h>`.
- Integration role: Defines arch-specific flag bits while deferring generic POSIX/Linux pieces to shared header.
- Risks/study notes: Flag collisions or drift vs kernel UAPI are dangerous; `MAP_RENAME` compatibility alias reflects legacy behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/poll.h`
- Purpose: Event bit definitions for `poll` on MIPS/Linux.
- Important symbols/configuration: Base bits (`POLLIN`, `POLLOUT`, `POLLERR`...), X/Open extensions (`POLLRDNORM`...), GNU extensions (`POLLMSG`, `POLLRDHUP`).
- Dependencies: Feature-test macros (`__USE_XOPEN`, `__USE_GNU`), include via `<sys/poll.h>`.
- Integration role: Standardizes event masks used by `poll` and related wrappers.
- Risks/study notes: Feature macro gating can hide constants unexpectedly; code should not assume GNU bits exist without `_GNU_SOURCE`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/procfs.h`
- Purpose: MIPS ELF register type definitions for `<sys/procfs.h>`.
- Important symbols/configuration: `ELF_NGREG=45`, `ELF_NFPREG=33`, `elf_greg_t` width branch for `_ABIN32`, `elf_gregset_t`, `elf_fpregset_t`.
- Dependencies: `<sgidefs.h>` for ABI selection.
- Integration role: Used by debuggers/core-dump and procfs interfaces needing register-set shape compatibility.
- Risks/study notes: Register count/type mismatches can corrupt ptrace/procfs tooling assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/pthread_stack_min.h`
- Purpose: Defines architecture minimum thread stack size.
- Important symbols/configuration: `PTHREAD_STACK_MIN = 131072` (128 KiB), with comment tied to 64k pages.
- Dependencies: None in-file.
- Integration role: Bounds `pthread_attr_setstacksize` validation for MIPS glibc.
- Risks/study notes: Too-small values cause runtime thread failures; value reflects architecture/page-size constraints more than app preferences.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/resource.h`
- Purpose: MIPS resource-limit enums/types/structs and GNU `prlimit` declarations.
- Important symbols/configuration: `enum __rlimit_resource`, ABI-specific `RLIM_INFINITY`, `rlim_t`/`rlim64_t`, `struct rlimit{,64}`, `enum __rusage_who`, `PRIO_*`, conditional `prlimit` redirection.
- Dependencies: `<bits/types.h>`, timeval/rusage structs, feature macros (`__USE_GNU`, `__USE_FILE_OFFSET64`, `_MIPS_SIM`).
- Integration role: Core `<sys/resource.h>` ABI surface for limits, priorities, and usage reporting.
- Risks/study notes: O32/N32/N64 infinity semantics differ; wrong offset/time64 redirection breaks ABI and syscall argument width.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/rseq.h`
- Purpose: Defines MIPS `RSEQ_SIG` abort signature for restartable sequences.
- Important symbols/configuration: `RSEQ_SIG` value selected by ISA mode (`__nanomips__`, `__mips_micromips`, `__mips__`) and endianness.
- Dependencies: Include via `<sys/rseq.h>`; relies on compiler ISA macros.
- Integration role: Ensures user code and kernel rseq machinery agree on abort-handler signature bytes.
- Risks/study notes: Endianness/ISA encoding mistakes are subtle and catastrophic for rseq correctness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/shmlba.h`
- Purpose: Exposes System V shared-memory low-boundary alignment multiple.
- Important symbols/configuration: `SHMLBA = 0x40000`.
- Dependencies: Must be included via `<sys/shm.h>`.
- Integration role: Guides attachment address alignment for `shmat`.
- Risks/study notes: Hardcoded boundary affects performance/correctness of fixed-address shared-memory mappings.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/sigaction.h`
- Purpose: MIPS layout and flags for `struct sigaction` and `sigprocmask` constants.
- Important symbols/configuration: `struct sigaction` field order (`sa_flags` first, handler union optional, `sa_mask`, `sa_restorer`, optional reserve), `SA_*` flags, `SIG_BLOCK/UNBLOCK/SETMASK`.
- Dependencies: `<signal.h>` include path; feature macros for exposing union/flags.
- Integration role: ABI-critical signal handler registration contract between libc and kernel.
- Risks/study notes: Field order differs from many architectures; comments note historical kernel flag-value bugs, so cross-version assumptions need care.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/sigcontext.h`
- Purpose: Defines MIPS `struct sigcontext` used in signal/ucontext paths.
- Important symbols/configuration: Separate layouts for `_ABIO32` vs others; DSP-era field changes (`hi1/lo1/...`); register arrays and FP state.
- Dependencies: `<sgidefs.h>`, included from `<signal.h>` or `<sys/ucontext.h>`.
- Integration role: Used for signal frame interpretation, low-level unwinding, and context restoration.
- Risks/study notes: Kernel-version and ABI layout changes are explicitly documented; tooling must not assume one universal layout.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/siginfo-arch.h`
- Purpose: MIPS-specific `siginfo_t` layout/value adjustments.
- Important symbols/configuration: `__SI_ERRNO_THEN_CODE = 0`, `__SI_ASYNCIO_AFTER_SIGIO = 0`.
- Dependencies: Consumed by generic siginfo construction logic.
- Integration role: Flips generic assumptions to match MIPS kernel ABI quirks.
- Risks/study notes: Small but high impact; wrong ordering breaks `si_code`/`si_errno` interpretation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/signalfd.h`
- Purpose: MIPS constants for `signalfd` flags.
- Important symbols/configuration: `SFD_CLOEXEC`, `SFD_NONBLOCK`.
- Dependencies: Include through `<sys/signalfd.h>`.
- Integration role: Aligns userspace signalfd creation flags with kernel fd semantics.
- Risks/study notes: Same bit pattern family as other fd-creating APIs; consistency matters for shared helper code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/signum-arch.h`
- Purpose: MIPS signal-number mapping overrides/additions.
- Important symbols/configuration: Reassigned numbers for many standard signals (`SIGBUS=10`, `SIGCHLD=18`, etc.), aliases (`SIGIO`, `SIGCLD`), realtime range `__SIGRTMIN=32`..`__SIGRTMAX=127`.
- Dependencies: Requires `<signal.h>`.
- Integration role: Defines numeric signal ABI for MIPS, affecting `kill`, handlers, wait status, and proc interfaces.
- Risks/study notes: Non-portable numeric assumptions are common bug source; MIPS high `SIGRTMAX` drives special wait-status logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/socket-constants.h`
- Purpose: MIPS-specific socket option level/option numbers, including time64 transition handling.
- Important symbols/configuration: `SOL_SOCKET=65535`, `SO_*` option numbers; old/new timeout/timestamp constants selected via `__TIMESIZE` and `__USE_TIME64_REDIRECTS`.
- Dependencies: `<sys/socket.h>` inclusion, time-size macros.
- Integration role: Connects libc socket APIs to kernel `setsockopt/getsockopt` numeric ABI, especially for 32-bit time migration.
- Risks/study notes: Mis-selection between `_OLD`/`_NEW` timestamp options causes silent runtime incompatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/socket_type.h`
- Purpose: MIPS values for `enum __socket_type` and socket creation flags.
- Important symbols/configuration: `SOCK_DGRAM..SOCK_PACKET`, plus `SOCK_CLOEXEC` and `SOCK_NONBLOCK` as OR-able flags.
- Dependencies: Include via `<sys/socket.h>`.
- Integration role: Defines `type` argument values for `socket/socketpair` on this architecture.
- Risks/study notes: `SOCK_*` numeric values vary by architecture; hardcoding non-glibc constants in apps is risky.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/statfs.h`
- Purpose: MIPS `struct statfs` and optional `statfs64` layout.
- Important symbols/configuration: File-offset-dependent block count fields, Linux extras (`f_fsid`, `f_namelen`, `f_flags`), `_STATFS_F_NAMELEN`.
- Dependencies: `<bits/types.h>` and feature macros (`__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`).
- Integration role: Filesystem statistics ABI for `statfs` syscalls/wrappers.
- Risks/study notes: Structure packing/type width differences can break binary compatibility across ABIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/struct_stat.h`
- Purpose: Main MIPS `struct stat`/`stat64` definitions with ABI-, LFS-, and time64-dependent layouts.
- Important symbols/configuration: Large conditional matrix across `_MIPS_SIM`, `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_TIME64_REDIRECTS`, `__USE_XOPEN2K8`; defines `st_atim/st_mtim/st_ctim` or legacy sec+nsec fields; compatibility markers `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`.
- Dependencies: `<sgidefs.h>`, shared helper `<bits/struct_stat_time64_helper.h>` when redirected.
- Integration role: One of the most ABI-sensitive libc headers; governs `stat/fstat/lstat` data model exposure.
- Risks/study notes: Very high risk for silent ABI breakage; any field/padding mismatch impacts virtually all filesystem metadata consumers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/termios-c_cc.h`
- Purpose: MIPS terminal control-character index constants (`c_cc[]`).
- Important symbols/configuration: `VINTR..VEOL` indices, legacy aliases `VSWTC/VSWTCH`.
- Dependencies: Included through `<termios.h>`.
- Integration role: Maps termios special-character semantics to array positions.
- Risks/study notes: Index mismatches alter terminal behavior in hard-to-debug ways; not all historical controls are supported (`VDSUSP` commented out).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/termios-c_lflag.h`
- Purpose: MIPS local-mode (`c_lflag`) bit definitions.
- Important symbols/configuration: Core bits `ISIG`, `ICANON`, `ECHO` family, `TOSTOP`, plus misc-gated bits (`ECHOCTL`, `PENDIN`, `EXTPROC`) and alias `ITOSTOP`.
- Dependencies: `<termios.h>` and feature-test macros.
- Integration role: Used by `tcgetattr/tcsetattr` for canonical mode, echo, job control behavior.
- Risks/study notes: Octal bitmasks and feature gating can cause portability mistakes across libc implementations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/termios-tcflow.h`
- Purpose: `tcsetattr` action constants on MIPS.
- Important symbols/configuration: `TCSANOW=0x540e`, `TCSADRAIN=0x540f`, `TCSAFLUSH=0x5410` mapped to ioctl semantics.
- Dependencies: `<termios.h>`.
- Integration role: Provides control-mode timing behavior for terminal attribute updates.
- Risks/study notes: Values tie directly to kernel ioctl command space; wrong numbers break runtime terminal control.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/timerfd.h`
- Purpose: MIPS `timerfd_create` flags.
- Important symbols/configuration: `TFD_CLOEXEC`, `TFD_NONBLOCK`.
- Dependencies: Include path enforcement via `<sys/timerfd.h>`.
- Integration role: Part of consistent fd-creation flag ABI across Linux facilities.
- Risks/study notes: Simple header, but wrong constants lead to descriptor-leak/blocking bugs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/timesize.h`
- Purpose: Defines build-time default `time_t` bit width for Linux/MIPS.
- Important symbols/configuration: `__TIMESIZE = __WORDSIZE`.
- Dependencies: `<bits/wordsize.h>`.
- Integration role: Central switch for exposing old/new time-related ABI constants and redirects.
- Risks/study notes: Time64 transition behavior in other headers depends on this macro.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/typesizes.h`
- Purpose: Canonical mapping of internal `__*_T_TYPE` macros to concrete base types for MIPS.
- Important symbols/configuration: Defines underlying types for device/inode/off/rlim/time/etc.; LP64 match macros (`__OFF_T_MATCHES_OFF64_T`, etc.); `__STATFS_MATCHES_STATFS64`; `__FD_SETSIZE=1024`.
- Dependencies: Included through `<bits/types.h>`.
- Integration role: Foundation header that shapes almost all public typedefs and ABI decisions in glibc.
- Risks/study notes: Changes ripple widely; mismatch with kernel ABI or other headers creates systemic type/size inconsistencies.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/waitstatus.h`
- Purpose: MIPS-specific wait status decoding/encoding macros and inlines.
- Important symbols/configuration: `__WEXITSTATUS`, `__WTERMSIG`, custom inline `__WIFSIGNALED` and `__WIFSTOPPED`, `__W_CONTINUED=0xffff`, `__WCOREFLAG=0x80`.
- Dependencies: Requires `<sys/wait.h>` or `<stdlib.h>` context; optionally `WCONTINUED`.
- Integration role: Adapts generic wait semantics for MIPS peculiarity (`SIGRTMAX=127` colliding with usual stop code handling).
- Risks/study notes: The special handling of literal status `0x7f` is crucial; generic assumptions from other architectures are incorrect here.

