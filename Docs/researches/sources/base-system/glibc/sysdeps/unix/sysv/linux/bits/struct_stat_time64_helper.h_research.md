# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/struct_stat_time64_helper.h

Source group: `group-003084-c8ed1e15e314`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/a.out.h`
- **Purpose:** Marks Linux/glibc target as not supporting legacy `a.out`.
- **Key symbols:** `__NO_A_OUT_SUPPORT`.
- **Dependencies/gating:** Hard include guard requires `<a.out.h>`.
- **Integration role:** Lets higher-level code disable `a.out` paths at compile time.
- **Risks/study notes:** Any code expecting `a.out` support must branch on `__NO_A_OUT_SUPPORT`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/cloexec.h`
- **Purpose:** Defines Linux close-on-exec open-flag bit.
- **Key symbols:** `__O_CLOEXEC` (`02000000`).
- **Dependencies/gating:** Pulled by other headers (not standalone API).
- **Integration role:** Shared constant reused by `fcntl`, `epoll`, `eventfd`, `inotify`, `timerfd`, etc.
- **Risks/study notes:** ABI-sensitive numeric constant; mismatches break syscall flag behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/dirent.h`
- **Purpose:** Defines Linux `struct dirent`/`dirent64` layouts and feature macros.
- **Key symbols:** `struct dirent`, `struct dirent64`, `_DIRENT_MATCHES_DIRENT64`, `_DIRENT_HAVE_*`.
- **Dependencies/gating:** Requires `<dirent.h>`; controlled by `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`.
- **Integration role:** ABI contract for `readdir` family and directory entry parsing.
- **Risks/study notes:** Fixed `d_name[256]` and offset/inode width switches matter for portability and binary compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/dirent_ext.h`
- **Purpose:** GNU/Linux extension declaration for `getdents64`.
- **Key symbols:** `getdents64(int, void*, size_t)`.
- **Dependencies/gating:** Requires `<dirent.h>`; exposed under `__USE_GNU`.
- **Integration role:** Low-level raw directory-entry reader under libc/public APIs.
- **Risks/study notes:** Buffer format is kernel ABI-facing; callers must parse records correctly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/epoll.h`
- **Purpose:** Defines `epoll_create1` flag constants.
- **Key symbols:** `EPOLL_CLOEXEC`.
- **Dependencies/gating:** Requires `<sys/epoll.h>`.
- **Integration role:** Syncs epoll fd-creation semantics with Linux fd flag space.
- **Risks/study notes:** Uses shared CLOEXEC bit; ABI must match kernel.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/errno.h`
- **Purpose:** Linux errno mapping/completion layer.
- **Key symbols:** Includes `<linux/errno.h>`; fallback defines `ENOTSUP`, `ECANCELED`, `EOWNERDEAD`, `ENOTRECOVERABLE`, `ERFKILL`, `EHWPOISON`.
- **Dependencies/gating:** Requires `<errno.h>`.
- **Integration role:** Stabilizes userspace errno availability across kernel header versions.
- **Risks/study notes:** Numeric fallbacks are compatibility-critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/eventfd.h`
- **Purpose:** Defines `eventfd` flags.
- **Key symbols:** `EFD_SEMAPHORE`, `EFD_CLOEXEC`, `EFD_NONBLOCK`.
- **Dependencies/gating:** Requires `<sys/eventfd.h>`.
- **Integration role:** Public constants for eventfd creation semantics.
- **Risks/study notes:** Numeric alignment with kernel syscall API is essential.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/fcntl-linux-fortify.h`
- **Purpose:** Fortify wrapper for `openat2`.
- **Key symbols:** `openat2` fortified inline, `__openat2_alias`, `__openat2_invalid_size`.
- **Dependencies/gating:** Requires `<fcntl.h>`, `__USE_GNU`, fortify machinery.
- **Integration role:** Compile-time/runtime diagnostics for invalid `usize > sizeof(struct open_how)`.
- **Risks/study notes:** Toolchain-dependent behavior (`clang` vs non-clang fortify paths).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/fcntl-linux.h`
- **Purpose:** Core Linux `fcntl/open` flags, commands, structs, and GNU extensions.
- **Key symbols:** `O_*`, `F_*`, `LOCK_*`, `DN_*`, `F_SEAL_*`, `RWH_*`, `struct file_handle`, `openat2` declaration, `readahead/splice/vmsplice/tee/fallocate`.
- **Dependencies/gating:** Requires `<fcntl.h>`; many branches on `__USE_*`, time/file-offset macros; includes `bits/cloexec.h`, `bits/openat2.h`.
- **Integration role:** Central ABI-facing flag/command namespace for file descriptor and filesystem syscalls.
- **Risks/study notes:** Extremely ABI-sensitive; many feature-test and 32/64-bit redirection edges.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/fcntl.h`
- **Purpose:** Generic Linux ABI `struct flock` definitions plus shared include.
- **Key symbols:** `struct flock`, `struct flock64`, `__O_LARGEFILE` on 64-bit.
- **Dependencies/gating:** Requires `<fcntl.h>`; includes `<bits/fcntl-linux.h>`.
- **Integration role:** Per-ABI lock struct layout layer preceding generic flag definitions.
- **Risks/study notes:** Layout differs with `_FILE_OFFSET_BITS`/LFS; lock syscall interop depends on it.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/in.h`
- **Purpose:** Linux IP/IPv6 socket option constants and related structs.
- **Key symbols:** `IP_*`, `IPV6_*`, `SOL_IP`, `SOL_IPV6`, `struct ip_opts`, `struct in_pktinfo`.
- **Dependencies/gating:** Requires `<netinet/in.h>`; conditional kernel-IPv6 ABI reuse via `__USE_KERNEL_IPV6_DEFS`.
- **Integration role:** Defines getsockopt/setsockopt numeric API surface.
- **Risks/study notes:** Duplicate/legacy macros and kernel-header coexistence can cause subtle API overlap.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/initspin.h`
- **Purpose:** Stub indicating no thread spin-init support in this layer.
- **Key symbols:** Comment-only marker.
- **Dependencies/gating:** None beyond include path use.
- **Integration role:** Placeholder for sysdeps hook.
- **Risks/study notes:** Signals that real behavior must come from other threading components.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/inotify.h`
- **Purpose:** Defines `inotify_init1` flags.
- **Key symbols:** `IN_CLOEXEC`, `IN_NONBLOCK`.
- **Dependencies/gating:** Requires `<sys/inotify.h>`.
- **Integration role:** Aligns inotify fd flags with generic fd creation semantics.
- **Risks/study notes:** Constant correctness affects security/nonblocking behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/ioctl-types.h`
- **Purpose:** Legacy ioctl-related types/constants (`winsize`, line disciplines, modem bits).
- **Key symbols:** `struct winsize`, `TIOCM_*`, `N_*` discipline constants.
- **Dependencies/gating:** Requires `<sys/ioctl.h>`; includes `<asm/ioctls.h>`.
- **Integration role:** Userland struct/constant definitions for ioctl consumers.
- **Risks/study notes:** Kernel header coupling; legacy line-discipline values are ABI-fixed.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/ioctls.h`
- **Purpose:** Imports Linux ioctl command values.
- **Key symbols:** Kernel ioctl namespaces from `<asm/ioctls.h>`, `<linux/sockios.h>`.
- **Dependencies/gating:** Requires `<sys/ioctl.h>`.
- **Integration role:** Bridges glibc API to kernel ioctl number definitions.
- **Risks/study notes:** Namespace pollution/compat from kernel headers is a known concern.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/ipc-perm.h`
- **Purpose:** Defines `struct ipc_perm` for SysV IPC metadata.
- **Key symbols:** `struct ipc_perm` fields (`uid/gid/mode/seq`, reserved words).
- **Dependencies/gating:** Requires `<sys/ipc.h>`.
- **Integration role:** Layout mirrors kernel `ipc64_perm` enough for direct syscall ABI.
- **Risks/study notes:** POSIX `mode_t` choice intentionally diverges from old 16-bit padding assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/local_lim.h`
- **Purpose:** Linux system limit macros and thread-related minima/maxima.
- **Key symbols:** cleanup around `NR_OPEN/LINK_MAX/OPEN_MAX/ARG_MAX`, `PTHREAD_KEYS_MAX`, `AIO_PRIO_DELTA_MAX`, `HOST_NAME_MAX`, etc.
- **Dependencies/gating:** Includes `<linux/limits.h>` and `bits/pthread_stack_min-dynamic.h`.
- **Integration role:** Supplies `<limits.h>`-adjacent constants while avoiding bad kernel namespace leakage.
- **Risks/study notes:** Some values are implementation choices; runtime limits may differ.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/mman-linux.h`
- **Purpose:** Core Linux mmap/mprotect/madvise/msync/mlock constants.
- **Key symbols:** `PROT_*`, `MAP_*`, hugepage encodings, `MADV_*`, `MCL_*`.
- **Dependencies/gating:** Requires `<sys/mman.h>`; includes `bits/mman-shared.h`.
- **Integration role:** Main VM flag namespace backing `mmap` family APIs.
- **Risks/study notes:** Flag values and availability vary by kernel; some are GNU-only.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/mman-map-flags-generic.h`
- **Purpose:** Generic Linux MAP flag subset for architectures using asm-generic values.
- **Key symbols:** `MAP_GROWSDOWN`, `MAP_HUGETLB`, `MAP_FIXED_NOREPLACE`, etc.
- **Dependencies/gating:** Requires `<sys/mman.h>`.
- **Integration role:** Architecture-neutral MAP extension definitions.
- **Risks/study notes:** Must be replaced/overridden on arches with divergent uapi values.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/mman-shared.h`
- **Purpose:** Non-arch-specific GNU mman extensions and function declarations.
- **Key symbols:** `MREMAP_*`, `MFD_*`, `MLOCK_ONFAULT`, `PKEY_*`, `memfd_create`, `mlock2`, `pkey_*`, `mseal`.
- **Dependencies/gating:** Requires `<sys/mman.h>`; `__USE_GNU`.
- **Integration role:** Exposes Linux advanced memory-management APIs through glibc.
- **Risks/study notes:** Kernel support varies; callers need feature probing/error handling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/mman.h`
- **Purpose:** Generic Linux `mman` aggregator.
- **Key symbols:** includes `mman-map-flags-generic.h` + `mman-linux.h`.
- **Dependencies/gating:** Requires `<sys/mman.h>`.
- **Integration role:** Default per-arch include path when no arch-specific override is needed.
- **Risks/study notes:** Wrong use on non-generic arches would misdefine flags.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/mman_ext.h`
- **Purpose:** Linux-specific extra `sys/mman.h` declarations.
- **Key symbols:** `process_madvise`, `process_mrelease`.
- **Dependencies/gating:** Requires `<sys/mman.h>`, `__USE_GNU`.
- **Integration role:** Exposes pidfd/process-scoped memory management syscalls.
- **Risks/study notes:** Semantics depend on kernel capabilities and permissions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/mqueue.h`
- **Purpose:** POSIX message queue base types/layout.
- **Key symbols:** `mqd_t`, `struct mq_attr`.
- **Dependencies/gating:** Requires `<mqueue.h>`; includes `<bits/types.h>`.
- **Integration role:** ABI struct/type contract for `mq_*` APIs.
- **Risks/study notes:** Reserved padding preserves ABI stability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/msq.h`
- **Purpose:** SysV message queue types/constants and misc extensions.
- **Key symbols:** `msgqnum_t`, `msglen_t`, `MSG_NOERROR`, `MSG_EXCEPT`, `MSG_COPY`, `MSG_STAT*`, `struct msginfo`.
- **Dependencies/gating:** Requires `<sys/msg.h>`; includes struct definitions from `bits/types`.
- **Integration role:** Completes SysV message queue API surface.
- **Risks/study notes:** `__USE_MISC`/`__USE_GNU` gating controls visibility and portability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/openat2.h`
- **Purpose:** `openat2` argument struct and path-resolution flags.
- **Key symbols:** `struct open_how` fallback, `RESOLVE_*`.
- **Dependencies/gating:** Requires `<fcntl.h>`; avoids redefining when kernel header already provided.
- **Integration role:** Shared definition used by `openat2` declaration/wrapper in `fcntl`.
- **Risks/study notes:** Kernel/user header version skew handled via `__glibc_has_open_how`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/param.h`
- **Purpose:** Legacy Unix parameter constants for Linux.
- **Key symbols:** `MAXSYMLINKS`, `NOFILE`, `NCARGS`; includes `linux/limits.h`/`linux/param.h`.
- **Dependencies/gating:** Requires `<sys/param.h>`.
- **Integration role:** Compatibility layer for older code expecting BSD/System V-style macros.
- **Risks/study notes:** Comments note some values are intentionally approximate/legacy.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/poll.h`
- **Purpose:** Poll event bit constants.
- **Key symbols:** `POLLIN/POLLOUT/...`, XOPEN variants, GNU `POLLRDHUP` etc.
- **Dependencies/gating:** Requires `<sys/poll.h>`, feature-test macros.
- **Integration role:** Numeric contract for `poll`/`ppoll` event masks.
- **Risks/study notes:** Extension bits are Linux/GNU-specific.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/posix_opt.h`
- **Purpose:** Compile-time POSIX/XOPEN option support declarations for Linux/glibc.
- **Key symbols:** Many `_POSIX_*`, `_XOPEN_*`, `_LFS*` capability macros.
- **Dependencies/gating:** Internal header guard.
- **Integration role:** Drives feature-test behavior and application capability checks.
- **Risks/study notes:** Some options marked runtime-dependent (`0`) or unsupported (`-1`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/procfs-extra.h`
- **Purpose:** Placeholder for extra `sys/procfs.h` defs on generic Linux.
- **Key symbols:** none besides include guard/error policy.
- **Dependencies/gating:** Requires `<sys/procfs.h>`.
- **Integration role:** Hook point for arch/platform additions.
- **Risks/study notes:** Empty on purpose; architecture files carry substantive content.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/procfs-id.h`
- **Purpose:** Defines `pr_uid/pr_gid` underlying types for procfs psinfo.
- **Key symbols:** `__pr_uid_t`, `__pr_gid_t` as `unsigned int`.
- **Dependencies/gating:** Requires `<sys/procfs.h>`.
- **Integration role:** Normalizes procfs struct field types across generic Linux.
- **Risks/study notes:** ABI type widths must match ELF/proc tooling expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/procfs-prregset.h`
- **Purpose:** Typedefs for procfs register set aliases.
- **Key symbols:** `__prgregset_t`, `__prfpregset_t`.
- **Dependencies/gating:** Requires `<sys/procfs.h>`, depends on `elf_gregset_t/elf_fpregset_t`.
- **Integration role:** Bridges ELF register types into procfs naming.
- **Risks/study notes:** Arch ELF register type definitions are authoritative.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/procfs.h`
- **Purpose:** Enforces that each architecture supplies its own procfs definition.
- **Key symbols:** compile-time `#error`.
- **Dependencies/gating:** N/A.
- **Integration role:** Prevents accidental use of incomplete generic procfs ABI.
- **Risks/study notes:** Build break is intentional safety net.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/pthread_stack_min-dynamic.h`
- **Purpose:** Defines `PTHREAD_STACK_MIN` as dynamic (`sysconf`) when configured.
- **Key symbols:** `PTHREAD_STACK_MIN`, `__SC_THREAD_STACK_MIN_VALUE`.
- **Dependencies/gating:** `__USE_DYNAMIC_STACK_SIZE`; otherwise includes static `pthread_stack_min.h`.
- **Integration role:** Allows runtime-tunable minimum stack size exposure.
- **Risks/study notes:** Macro expands to function call in dynamic mode (not constant expression).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/pthread_stack_min.h`
- **Purpose:** Static fallback `PTHREAD_STACK_MIN`.
- **Key symbols:** `PTHREAD_STACK_MIN 16384`.
- **Dependencies/gating:** Included when dynamic mode disabled.
- **Integration role:** Baseline minimum thread stack for APIs and checks.
- **Risks/study notes:** Value is policy choice; actual safe stack may need to be larger.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/ptrace-shared.h`
- **Purpose:** Linux ptrace options/events/aux structs and `ptrace` declaration.
- **Key symbols:** `PTRACE_O_*`, `PTRACE_EVENT_*`, syscall-info structs, seccomp metadata structs.
- **Dependencies/gating:** Requires `<sys/ptrace.h>`, depends on `enum __ptrace_request`.
- **Integration role:** Shared non-arch ptrace ABI layer for debuggers/tracers.
- **Risks/study notes:** Debugger correctness depends on exact enum/struct layouts.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/resource.h`
- **Purpose:** Resource limit enums/types/structs and GNU `prlimit` APIs.
- **Key symbols:** `RLIMIT_*`, `RLIM_INFINITY`, `struct rlimit{,64}`, `RUSAGE_*`, `PRIO_*`.
- **Dependencies/gating:** Requires `<sys/resource.h>`; file-offset and LFS conditionals.
- **Integration role:** User-facing ABI for limits, usage accounting, priority classes.
- **Risks/study notes:** 32/64-bit redirect logic is subtle; wrong type width breaks syscalls.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/rseq.h`
- **Purpose:** Stub rseq architecture header with documentation.
- **Key symbols:** none defined here (notably no `RSEQ_SIG`).
- **Dependencies/gating:** Requires `<sys/rseq.h>`.
- **Integration role:** Forces arch-specific files to provide required signature details.
- **Risks/study notes:** Incomplete generic file; architecture must supply executable signature constant.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/sched.h`
- **Purpose:** Scheduling policies/flags, clone flags, GNU scheduling APIs.
- **Key symbols:** `SCHED_*`, `SCHED_FLAG_*`, `CLONE_*`, `struct sched_attr`, `clone/unshare/setns/sched_getattr`.
- **Dependencies/gating:** Requires `<sched.h>`; many `__USE_GNU` branches; optional include of `linux/sched/types.h`.
- **Integration role:** Exposes Linux-specific process/thread scheduling and namespace controls.
- **Risks/study notes:** Clone flag misuse is high-risk; ABI and privilege semantics are kernel-dependent.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/sem.h`
- **Purpose:** SysV semaphore constants/types and semctl notes.
- **Key symbols:** `SEM_UNDO`, `GET*`/`SET*`, `_SEM_SEMUN_UNDEFINED`, `SEM_STAT*`, `struct seminfo`.
- **Dependencies/gating:** Requires `<sys/sem.h>`, includes time-size and semid structs.
- **Integration role:** Defines command namespace and compatibility behavior for SysV semaphores.
- **Risks/study notes:** User must define `union semun`; historical portability trap.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/semaphore.h`
- **Purpose:** POSIX `sem_t` storage layout and `SEM_FAILED`.
- **Key symbols:** `__SIZEOF_SEM_T` (32 on 64-bit, 16 on 32-bit), `sem_t` union.
- **Dependencies/gating:** Requires `<semaphore.h>`.
- **Integration role:** ABI representation used by `sem_*` functions.
- **Risks/study notes:** Opaque storage size/alignment must remain stable.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/shm.h`
- **Purpose:** SysV shared memory constants/types and misc info structs.
- **Key symbols:** `SHM_*` flags/commands, hugepage encodings, `shmatt_t`, `struct shminfo`, `struct shm_info`.
- **Dependencies/gating:** Requires `<sys/shm.h>`; includes `bits/shmlba.h` and shmid structs.
- **Integration role:** Complete Linux SysV SHM public constant/type layer.
- **Risks/study notes:** Hugepage flags encode log2 sizes in bitfield; callers must understand kernel support.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/shmlba.h`
- **Purpose:** Defines SHM attach alignment boundary.
- **Key symbols:** `SHMLBA (__getpagesize())`, `__getpagesize` declaration.
- **Dependencies/gating:** Requires `<sys/shm.h>`.
- **Integration role:** Provides attach-address rounding semantics used by SHM_RND.
- **Risks/study notes:** Runtime page size dependency means not a compile-time constant.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/sigaction.h`
- **Purpose:** Linux `struct sigaction` and signal-action flags.
- **Key symbols:** `struct sigaction`, `SA_*`, `SIG_BLOCK/UNBLOCK/SETMASK`.
- **Dependencies/gating:** Requires `<signal.h>` and feature-test macros.
- **Integration role:** Core signal-handler ABI contract.
- **Risks/study notes:** `sa_handler` vs `sa_sigaction` union semantics depend on `SA_SIGINFO`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/sigcontext.h`
- **Purpose:** Imports kernel `sigcontext` definitions and compatibility aliasing.
- **Key symbols:** `sigcontext_struct` alias logic; includes `<asm/sigcontext.h>`.
- **Dependencies/gating:** Requires `<signal.h>` or `<sys/ucontext.h>`.
- **Integration role:** Low-level context structure bridge for signal/ucontext paths.
- **Risks/study notes:** Kernel-header cleanup for `NULL` indicates fragile historical interface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/sigevent-consts.h`
- **Purpose:** `sigevent.sigev_notify` constants.
- **Key symbols:** `SIGEV_SIGNAL`, `SIGEV_NONE`, `SIGEV_THREAD`, Linux `SIGEV_THREAD_ID`.
- **Dependencies/gating:** Requires `<signal.h>` or `<aio.h>`.
- **Integration role:** Shared constants for POSIX timers/AIO notification modes.
- **Risks/study notes:** `SIGEV_THREAD_ID` is Linux extension; non-portable.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/siginfo-arch.h`
- **Purpose:** Arch adjustment hook for `siginfo_t`.
- **Key symbols:** none (explicitly no adjustments).
- **Dependencies/gating:** included by siginfo constants layer.
- **Integration role:** Extension point for architectures with special siginfo layout/ordering.
- **Risks/study notes:** Empty by design for this generic target.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/siginfo-consts-arch.h`
- **Purpose:** Arch-specific extra `siginfo` constants hook.
- **Key symbols:** none for this target.
- **Dependencies/gating:** Included under GNU path.
- **Integration role:** Keeps generic constants separate from arch add-ons.
- **Risks/study notes:** Empty here; arch ports can extend.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/siginfo-consts.h`
- **Purpose:** Defines `si_code` namespaces for many signal classes.
- **Key symbols:** `SI_*`, `ILL_*`, `FPE_*`, `SEGV_*`, `BUS_*`, `TRAP_*`, `CLD_*`, `POLL_*`, GNU `SYS_*`.
- **Dependencies/gating:** Requires `<signal.h>`; includes arch hooks; feature-test conditional blocks.
- **Integration role:** Standardized reason codes for robust signal diagnostics/handling.
- **Risks/study notes:** Some code values/order are architecture-sensitive (`__SI_ASYNCIO_AFTER_SIGIO`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/signal_ext.h`
- **Purpose:** Linux signal API extensions.
- **Key symbols:** `tgkill`.
- **Dependencies/gating:** Requires `<signal.h>`, `__USE_GNU`.
- **Integration role:** Thread-group-aware targeted signal sending.
- **Risks/study notes:** TID/TGID correctness required to avoid `ESRCH` or wrong-target signaling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/signalfd.h`
- **Purpose:** Defines `signalfd` creation flags.
- **Key symbols:** `SFD_CLOEXEC`, `SFD_NONBLOCK`.
- **Dependencies/gating:** Requires `<sys/signalfd.h>`.
- **Integration role:** Part of fd-based signal handling API surface.
- **Risks/study notes:** Same flag bits as other fd-creating syscalls; ABI consistency required.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/signum-arch.h`
- **Purpose:** Linux signal number assignments/additions for most arches.
- **Key symbols:** `SIGSTKFLT`, `SIGPWR`, historical aliases (`SIGIO`, `SIGCLD`), RT bounds `__SIGRTMIN/MAX`.
- **Dependencies/gating:** Requires `<signal.h>`.
- **Integration role:** Numeric signal map used by libc signal APIs.
- **Risks/study notes:** Signal numbers are ABI; arch variants may differ outside this generic file.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/sigstack.h`
- **Purpose:** Default alternate signal stack size constants.
- **Key symbols:** `MINSIGSTKSZ 2048`, `SIGSTKSZ 8192`.
- **Dependencies/gating:** Requires `<signal.h>` or `<sys/ucontext.h>`.
- **Integration role:** Baseline sizing for `sigaltstack` users.
- **Risks/study notes:** Can be overridden dynamically via `sigstksz.h` path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/sigstksz.h`
- **Purpose:** Optional dynamic definition of `SIGSTKSZ`/`MINSIGSTKSZ`.
- **Key symbols:** maps to `sysconf(_SC_SIGSTKSZ)` when dynamic stack-size mode enabled.
- **Dependencies/gating:** Requires `<signal.h>`, `__USE_DYNAMIC_STACK_SIZE`.
- **Integration role:** Runtime-aware stack sizing for signal handlers.
- **Risks/study notes:** Converts compile-time constants into runtime expressions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/socket-constants.h`
- **Purpose:** Architecture/time-size-dependent socket option numbers.
- **Key symbols:** `SO_*` base constants, old/new time64-sensitive `SO_RCVTIMEO`, `SO_TIMESTAMP*`.
- **Dependencies/gating:** Requires `<sys/socket.h>`, `bits/timesize.h`, `__USE_TIME64_REDIRECTS`.
- **Integration role:** Ensures correct socket option numbers across Y2038 ABI modes.
- **Risks/study notes:** Incorrect old/new selection causes kernel `EINVAL`/misinterpreted options.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/socket.h`
- **Purpose:** Core Linux socket types, families, msghdr/cmsghdr, message flags, ancillary APIs.
- **Key symbols:** `socklen_t`, `PF_*/AF_*`, `SOL_*`, `sockaddr*`, `MSG_*`, `SCM_*`, `struct ucred`, CMSG macros, `__cmsg_nxthdr`.
- **Dependencies/gating:** Requires `<sys/socket.h>` and several internal bits headers; misc/GNU branches.
- **Integration role:** Central socket ABI layer for virtually all networking APIs.
- **Risks/study notes:** CMSG parsing and alignment are error-prone; this file provides defensive inline checks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/socket_type.h`
- **Purpose:** Defines `enum __socket_type` and socket-type flags.
- **Key symbols:** `SOCK_STREAM/DGRAM/...`, `SOCK_CLOEXEC`, `SOCK_NONBLOCK`.
- **Dependencies/gating:** Requires `<sys/socket.h>`.
- **Integration role:** Canonical `type` argument values for `socket/socketpair`.
- **Risks/study notes:** Flag bits overlap fd flags by design; ABI consistency with kernel mandatory.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/spawn_ext.h`
- **Purpose:** Linux spawn extensions including pidfd and cgroup attributes.
- **Key symbols:** `posix_spawnattr_getcgroup_np`, `posix_spawnattr_setcgroup_np`, `pidfd_spawn`, `pidfd_spawnp`.
- **Dependencies/gating:** Requires `<spawn.h>`, `__USE_MISC`.
- **Integration role:** Extends POSIX spawn to Linux process-management features.
- **Risks/study notes:** Non-portable `_np` and pidfd APIs; cancellation-point behavior documented.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/ss_flags.h`
- **Purpose:** `stack_t.ss_flags` values for alternate signal stack state.
- **Key symbols:** `SS_ONSTACK`, `SS_DISABLE`.
- **Dependencies/gating:** Requires `<signal.h>` or `<sys/ucontext.h>`.
- **Integration role:** Shared constants for `sigaltstack` introspection/control.
- **Risks/study notes:** Simple enum, but semantics are critical for signal-safety code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/stat.h`
- **Purpose:** File mode/type bit definitions and stat-related macros.
- **Key symbols:** `__S_IF*`, `__S_I*`, `UTIME_NOW/UTIME_OMIT`, includes `bits/struct_stat.h`.
- **Dependencies/gating:** Requires `<sys/stat.h>` or `<fcntl.h>`.
- **Integration role:** Defines file type/protection encoding used with `struct stat`.
- **Risks/study notes:** POSIX object test macros intentionally evaluate to zero but enforce type usage.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/statfs.h`
- **Purpose:** `struct statfs`/`statfs64` definitions.
- **Key symbols:** block/file counters with 32/64 selection, `_STATFS_F_*` member-presence macros.
- **Dependencies/gating:** Requires `<sys/statfs.h>`, file-offset/LFS macros.
- **Integration role:** Filesystem statistics ABI layout.
- **Risks/study notes:** Field widths vary by compile mode; cross-ABI serialization must be careful.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/statvfs.h`
- **Purpose:** `struct statvfs`/`statvfs64` and mount flag constants.
- **Key symbols:** `ST_RDONLY`, `ST_NOSUID`, GNU `ST_*` extensions, optional `_STATVFSBUF_F_UNUSED`.
- **Dependencies/gating:** Requires `<sys/statvfs.h>`; file-offset and GNU feature branches.
- **Integration role:** POSIX filesystem-capability/statistics layer.
- **Risks/study notes:** Flags should track `<sys/mount.h>`; mismatch can confuse mount-option logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/statx.h`
- **Purpose:** `statx` bridging: use kernel `<linux/stat.h>` when available, then generic fallback.
- **Key symbols:** `__statx_defined`, `__statx_timestamp_defined` when kernel header provides `STATX_TYPE`.
- **Dependencies/gating:** Requires `<sys/stat.h>`, `__has_include`.
- **Integration role:** Harmonizes new statx interface exposure across kernel/header versions.
- **Risks/study notes:** Dual-source definition path may differ by toolchain header set.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/stdio_lim.h`
- **Purpose:** stdio-specific limit definitions.
- **Key symbols:** `FILENAME_MAX 4096`.
- **Dependencies/gating:** Requires `<stdio.h>`.
- **Integration role:** Supplies Linux-specific filename length assumption for stdio macros.
- **Risks/study notes:** `FILENAME_MAX` is not a hard filesystem guarantee.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/struct_stat.h`
- **Purpose:** Defines `struct stat`/`stat64` with ABI-conditional field packing.
- **Key symbols:** `__field64` macro logic, timestamp layout variants, `_STATBUF_*` presence macros.
- **Dependencies/gating:** Requires `<sys/stat.h>` or `<fcntl.h>`, endian/wordsize/file-offset macros.
- **Integration role:** Primary file metadata struct contract across glibc/kernel ABIs.
- **Risks/study notes:** Complex packing/alignment logic is high-risk for binary compatibility regressions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/struct_stat_time64_helper.h`
- **Purpose:** Reusable field block for internal 64-bit-time stat struct definitions.
- **Key symbols:** common stat fields + timespec or explicit `__time64_t`/nsec packing macros.
- **Dependencies/gating:** consumed by internal struct definitions, sensitive to `__USE_XOPEN2K8` and endianness.
- **Integration role:** Avoids duplication in time64 transition structures.
- **Risks/study notes:** Timestamp packing differs by endian/namespace rules; easy place for subtle ABI bugs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-c_cc.h`
- **Purpose:** `termios.c_cc` index constants.
- **Key symbols:** `VINTR`..`VEOL2`.
- **Dependencies/gating:** Requires `<termios.h>`.
- **Integration role:** Maps control character array slots to semantic names.
- **Risks/study notes:** Numeric indices must match kernel tty ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-c_cflag.h`
- **Purpose:** `termios.c_cflag` bit masks.
- **Key symbols:** `CSIZE/CS5-8`, `CSTOPB`, `PARENB`, `CRTSCTS`, `CMSPAR`.
- **Dependencies/gating:** Requires `<termios.h>`; some under `__USE_MISC`.
- **Integration role:** Serial/tty control mode configuration constants.
- **Risks/study notes:** Non-POSIX extensions are common in Linux serial code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-c_iflag.h`
- **Purpose:** `termios.c_iflag` input-mode bits.
- **Key symbols:** `IGNBRK`, `ICRNL`, `IXON`, `IUTF8`, etc.
- **Dependencies/gating:** Requires `<termios.h>`.
- **Integration role:** Input processing behavior for tty line discipline.
- **Risks/study notes:** Includes non-POSIX Linux behaviors (`IUCLC`, `IMAXBEL`, `IUTF8`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-c_lflag.h`
- **Purpose:** `termios.c_lflag` local-mode bits.
- **Key symbols:** `ISIG`, `ICANON`, `ECHO*`, `IEXTEN`, `EXTPROC`, etc.
- **Dependencies/gating:** Requires `<termios.h>`; misc/xopen conditionals.
- **Integration role:** Canonical/raw mode and local tty behavior control.
- **Risks/study notes:** Feature-macro gating affects visibility of legacy flags.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-c_oflag.h`
- **Purpose:** `termios.c_oflag` output-mode bits and delay classes.
- **Key symbols:** `OPOST`, `ONLCR`, `TABDLY`, `CRDLY`, `XTABS`, etc.
- **Dependencies/gating:** Requires `<termios.h>`, `__USE_MISC`/`__USE_XOPEN` branches.
- **Integration role:** Output transformation and terminal timing behavior.
- **Risks/study notes:** Many delay flags are legacy but preserved for compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-cbaud.h`
- **Purpose:** Baud-rate mask constants and extended baud enumerants.
- **Key symbols:** `CBAUD`, `CBAUDEX`, `__BOTHER`, `__B57600`..`__B4000000`.
- **Dependencies/gating:** Requires `<termios.h>`; some under `__USE_MISC`.
- **Integration role:** Supports standard and high-rate serial configuration.
- **Risks/study notes:** `BOTHER`/extended rates may require modern kernel/driver support.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-misc.h`
- **Purpose:** Placeholder for platform-specific termios extras.
- **Key symbols:** none.
- **Dependencies/gating:** Requires `<termios.h>`.
- **Integration role:** Extension hook.
- **Risks/study notes:** Empty here; arch-specific files may populate.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-struct.h`
- **Purpose:** Defines Linux `struct termios` layout.
- **Key symbols:** `NCCS 32`, `c_iflag/c_oflag/c_cflag/c_lflag`, `c_line`, `c_cc`, `c_ispeed/c_ospeed`.
- **Dependencies/gating:** Requires `<termios.h>`.
- **Integration role:** ABI struct for tty configuration syscalls/wrappers.
- **Risks/study notes:** Union-based speed fields expose compatibility aliases.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios-tcflow.h`
- **Purpose:** `tcsetattr` action constants.
- **Key symbols:** `TCSANOW`, `TCSADRAIN`, `TCSAFLUSH`.
- **Dependencies/gating:** Requires `<termios.h>`.
- **Integration role:** Shared control constants for terminal attribute application timing.
- **Risks/study notes:** Small, stable API surface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/termios.h`
- **Purpose:** Aggregates Linux termios types, structs, and control/baud macros.
- **Key symbols:** `cc_t`, `speed_t`, `tcflag_t`, includes all `termios-*` fragments, `TC*` constants.
- **Dependencies/gating:** Requires `<termios.h>`, feature macro branches for extra baud symbols.
- **Integration role:** Main Linux termios definition root.
- **Risks/study notes:** Composition order matters; each included fragment contributes ABI constants.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/time.h`
- **Purpose:** Linux time constants, clock IDs, and GNU `clock_adjtime`.
- **Key symbols:** `CLOCKS_PER_SEC`, `CLK_TCK`, `CLOCK_*`, `TIMER_ABSTIME`, `clock_adjtime`.
- **Dependencies/gating:** Includes `bits/types.h`, `bits/timex.h`; many POSIX/GNU/time64 branches.
- **Integration role:** Core time API constant namespace shared by `time.h` users.
- **Risks/study notes:** `CLK_TCK` uses runtime `sysconf`; time64 redirections affect symbol binding.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/timerfd.h`
- **Purpose:** Defines `timerfd_create` flags.
- **Key symbols:** `TFD_CLOEXEC`, `TFD_NONBLOCK`.
- **Dependencies/gating:** Requires `<sys/timerfd.h>`.
- **Integration role:** fd-based timer creation flag namespace.
- **Risks/study notes:** Must align with fd flag ABI bits.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/timex.h`
- **Purpose:** NTP/clock-tuning `struct timex` and mode/status constants.
- **Key symbols:** `struct timex`, `ADJ_*`, `MOD_*`, `STA_*`.
- **Dependencies/gating:** includes timeval/types; conditional 64-bit-time-aware struct layout.
- **Integration role:** Used by `adjtimex/clock_adjtime` interfaces.
- **Risks/study notes:** Layout diverges for time64-on-32-bit configurations; critical ABI boundary.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/typesizes.h`
- **Purpose:** Defines underlying base types for libc typedefs in generic Linux ABI.
- **Key symbols:** `__*_T_TYPE` macros, match markers (`__OFF_T_MATCHES_OFF64_T`, etc.), `__FD_SETSIZE`.
- **Dependencies/gating:** Requires `<bits/types.h>`; strongly tied to `__WORDSIZE`/`__TIMESIZE`.
- **Integration role:** Foundation for all public type widths and large-file/time64 transitions.
- **Risks/study notes:** One of the highest-impact ABI files; mistakes propagate everywhere.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/uio-ext.h`
- **Purpose:** Linux `sys/uio.h` extensions.
- **Key symbols:** `process_vm_readv`, `process_vm_writev`, `RWF_*` flags.
- **Dependencies/gating:** Requires `<sys/uio.h>`.
- **Integration role:** Cross-process memory I/O and per-I/O behavior flags.
- **Risks/study notes:** `RWF_*` support is kernel/filesystem-dependent; callers should handle `EINVAL`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/uio_lim.h`
- **Purpose:** Defines `__IOV_MAX` implementation limit.
- **Key symbols:** `__IOV_MAX 1024`.
- **Dependencies/gating:** internal header guard.
- **Integration role:** Upper bound used by readv/writev-related interfaces.
- **Risks/study notes:** Kernel may differ; libc may emulate larger vector operations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/unistd_ext.h`
- **Purpose:** Linux `<unistd.h>` extensions.
- **Key symbols:** `gettid`, `CLOSE_RANGE_UNSHARE`, `CLOSE_RANGE_CLOEXEC`.
- **Dependencies/gating:** Requires `<unistd.h>`, `__USE_GNU`; optional include of `linux/close_range.h`.
- **Integration role:** Exposes Linux thread-id and close_range flag semantics.
- **Risks/study notes:** TID lifetime/reuse caveats documented; direct TID manipulation can be unsafe with pthread abstractions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/utsname.h`
- **Purpose:** UTS name field length policy for Linux.
- **Key symbols:** `_UTSNAME_LENGTH 65`, `_UTSNAME_DOMAIN_LENGTH`.
- **Dependencies/gating:** Requires `<sys/utsname.h>`.
- **Integration role:** Shapes `struct utsname` field sizes in public API.
- **Risks/study notes:** Fixed-width strings; consumers must not assume dynamic lengths.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/waitflags.h`
- **Purpose:** Wait API option bit definitions.
- **Key symbols:** `WNOHANG`, `WUNTRACED`, `WSTOPPED`, `WEXITED`, `WCONTINUED`, `WNOWAIT`, `__W*` Linux internals.
- **Dependencies/gating:** Requires `<sys/wait.h>` or `<stdlib.h>`, XOPEN feature macros.
- **Integration role:** Controls behavior of `waitpid`/`waitid` and Linux-specific wait modes.
- **Risks/study notes:** `__WALL/__WCLONE` are Linux-specific and easy to misuse outside tracer/container contexts.

