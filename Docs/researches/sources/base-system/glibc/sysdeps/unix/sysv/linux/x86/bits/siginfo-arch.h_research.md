# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/siginfo-arch.h

Source group: `group-003203-1a2f35159897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/a.out.h`
- Purpose: x86-specific gate for legacy `a.out` format support in glibc’s `<a.out.h>` path.
- Important symbols/configuration: `__NO_A_OUT_SUPPORT` is defined on `__x86_64__`, explicitly marking no real `a.out` support there.
- Dependencies: Must be included indirectly via `<a.out.h>` (`__A_OUT_GNU_H__` guard check).
- Integration role: Provides compile-time capability signaling to consumers that branch on `a.out` availability.
- Risks: Direct include hard-fails; code assuming `a.out` on x86-64 will break at compile time.
- Study notes: Check generic `bits/a.out.h` and `<a.out.h>` to see how `__NO_A_OUT_SUPPORT` is consumed.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/environments.h`
- Purpose: Declares POSIX/XBS programming environment availability for x86 ABIs (`m32`, `m64`, `mx32`).
- Important symbols/configuration: `_POSIX_V7_*`, `_POSIX_V6_*`, `_XBS5_*` macros vary by `__WORDSIZE` and `__x86_64__`; build flag helpers like `__ILP32_OFF32_CFLAGS`, `__ILP32_OFFBIG_CFLAGS`, `__LP64_OFF64_CFLAGS`.
- Dependencies: Included from `<unistd.h>` only; depends on `<bits/wordsize.h>` and ABI macros (`__ILP32__`, `__x86_64__`).
- Integration role: Drives `sysconf`/feature-test behavior and documents which data model/off_t combinations are compile-time fixed vs runtime-detectable.
- Risks: Confusing OFF32/OFFBIG variants across x32 vs i386; comments indicate runtime checks for some models, so static assumptions can be wrong.
- Study notes: Cross-read with `sysconf` implementation and LFS feature macros (`_FILE_OFFSET_BITS`, `_LARGEFILE_SOURCE`) for effective behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/epoll.h`
- Purpose: x86-specific epoll constants and packing hint.
- Important symbols/configuration: `EPOLL_CLOEXEC = 02000000`; `__EPOLL_PACKED` attribute macro.
- Dependencies: Must come via `<sys/epoll.h>` (`_SYS_EPOLL_H` guard).
- Integration role: Supplies ABI-correct constants/layout qualifiers used by public epoll structs/APIs.
- Risks: Numeric flag mismatch with kernel ABI would be high impact; packed attribute misuse could affect alignment-sensitive code.
- Study notes: Verify where `__EPOLL_PACKED` is applied in glibc epoll struct definitions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/fcntl.h`
- Purpose: x86 fcntl/open ABI details plus `struct flock` definitions.
- Important symbols/configuration: `__O_LARGEFILE` set to `0` on x86-64; `F_GETLK64/F_SETLK64/F_SETLKW64` aliases on x86-64; `struct flock` switches between `__off_t`/`__off64_t` via `__USE_FILE_OFFSET64`; optional `struct flock64` under `__USE_LARGEFILE64`.
- Dependencies: Included via `<fcntl.h>`; relies on internal base types and includes `<bits/fcntl-linux.h>`.
- Integration role: Ensures file-locking and open flag ABI matches kernel and feature-test macro mode.
- Risks: 32-bit vs 64-bit offset confusion can cause struct-size/layout mismatches and lock syscall incompatibility.
- Study notes: Compare with `bits/fcntl-linux.h` and syscall wrappers to confirm command/value mapping.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/ipctypes.h`
- Purpose: Defines SysV IPC helper type(s) for x86.
- Important symbols/configuration: `__ipc_pid_t` is `int` on `__x86_64__`, `unsigned short int` otherwise.
- Dependencies: Must come through `<sys/ipc.h>`; protected by `_BITS_IPCTYPES_H`.
- Integration role: Stabilizes `shmid_ds`-related field types for architecture ABI compatibility.
- Risks: Width/sign differences across ABIs can break binary compatibility if mirrored incorrectly in user code.
- Study notes: Inspect SysV IPC struct definitions that consume `__ipc_pid_t`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/mman.h`
- Purpose: x86 memory-mapping flags/extensions layered over generic Linux mman declarations.
- Important symbols/configuration: `MAP_32BIT`, `MAP_ABOVE4G`; `SHADOW_STACK_SET_TOKEN` under `__USE_MISC`.
- Dependencies: Must be via `<sys/mman.h>`; includes `<bits/mman-map-flags-generic.h>` and `<bits/mman-linux.h>`.
- Integration role: Adds x86-only map behavior controls and CET/shadow-stack related flag exposure.
- Risks: Arch-specific flags may be unavailable/unsupported on some kernels; misuse can produce `mmap` failures.
- Study notes: Check kernel support history for `MAP_ABOVE4G` and where `SHADOW_STACK_SET_TOKEN` is passed.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/procfs-id.h`
- Purpose: Defines UID/GID scalar types used in procfs ELF process info structures.
- Important symbols/configuration: `__pr_uid_t`/`__pr_gid_t` are 16-bit on 32-bit, 32-bit on 64-bit (`__WORDSIZE` split).
- Dependencies: Must be included via `<sys/procfs.h>`.
- Integration role: Maintains ELF/proc note layout compatibility across ABIs.
- Risks: Type-width mismatch can corrupt parsing/serialization of process info notes.
- Study notes: Compare against `elf_prpsinfo` definition to confirm padding/offset expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/procfs.h`
- Purpose: x86 register-set typing for procfs interfaces.
- Important symbols/configuration: `elf_greg_t` width differs by arch; `ELF_NGREG` computed from `struct user_regs_struct`; `elf_gregset_t` array typedef; FP regset typedefs diverge between 32-bit and 64-bit.
- Dependencies: Requires inclusion via `<sys/procfs.h>` and visibility of kernel `user_*regs_struct` types.
- Integration role: Connects user-space procfs/core-dump tooling to kernel register layouts.
- Risks: Layout drift from kernel `user` structs would break debugger/core tooling assumptions.
- Study notes: Validate where `struct user_regs_struct` is imported and how glibc tracks kernel changes.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/rseq.h`
- Purpose: x86 restartable sequences ABI constant exposure.
- Important symbols/configuration: `RSEQ_SIG` fixed magic `0x53053053`; comments document required UD1 encoding context for x86-32/x86-64.
- Dependencies: Must come from `<sys/rseq.h>`.
- Integration role: Used by user-space rseq critical-section abort handlers to satisfy kernel signature checks.
- Risks: Any signature mismatch causes rseq abort-path validation failures.
- Study notes: Review `sys/rseq.h` and rseq registration paths for how `RSEQ_SIG` is embedded in generated code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/sigcontext.h`
- Purpose: Defines x86 signal context/FPU/XSTATE structures used by signal/ucontext APIs.
- Important symbols/configuration: `FP_XSTATE_MAGIC1/2`; `_fpstate` and `sigcontext` have separate 32-bit and 64-bit layouts; compatibility alias `sigcontext_struct`; `_xsave_hdr`, `_ymmh_state`, `_xstate`.
- Dependencies: Intended via `<signal.h>` or `<sys/ucontext.h>`; includes `<bits/types.h>`.
- Integration role: Core ABI contract for signal frame interpretation, unwinding, crash handling, and low-level runtime tooling.
- Risks: Extremely ABI-sensitive; field order/size errors break signal handling, debuggers, and context restoration.
- Study notes: Correlate with kernel uapi signal frame definitions and glibc ucontext code paths.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/siginfo-arch.h`
- Purpose: x86-architecture adjustment hooks for `siginfo_t` layout.
- Important symbols/configuration: On x32 (`__x86_64__ && __WORDSIZE == 32`), defines `__sigchld_clock_t` with 4-byte alignment, `__SI_ALIGNMENT` (8-byte), and `__SI_CLOCK_T`.
- Dependencies: Consumed by generic `siginfo_t` construction macros.
- Integration role: Fixes alignment to match kernel ABI for `si_utime`/`si_stime` in x32.
- Risks: Compiler attribute handling differences are explicitly noted; incorrect alignment would cause ABI break.
- Study notes: Inspect the generic siginfo template to see exact insertion points for these macros.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/struct_stat.h`
- Purpose: Defines x86 `struct stat` and optional `struct stat64` with feature/ABI-dependent layouts.
- Important symbols/configuration: Large conditional matrix across `__x86_64__`, `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_XOPEN2K8`, `__USE_TIME64_REDIRECTS`; exports `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`, `_STATBUF_ST_NSEC`.
- Dependencies: Included via `<sys/stat.h>` or `<fcntl.h>`; may include `<bits/struct_stat_time64_helper.h>`.
- Integration role: Central file-metadata ABI surface balancing legacy 32-bit layouts with LFS/time64 transitions.
- Risks: Highest-risk area for ABI regressions (padding/order/type width/time fields); mixed macro modes can produce subtle source/binary incompatibilities.
- Study notes: Map each macro combination to actual `sizeof(struct stat)` and offsets; compare with syscall translation/wrapper logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/timesize.h`
- Purpose: Sets compile-time `time_t` bit width policy for x86 variants.
- Important symbols/configuration: `__TIMESIZE` is `64` for x32 (`__x86_64__ && __ILP32__`), otherwise equals `__WORDSIZE`.
- Dependencies: Includes `<bits/wordsize.h>`.
- Integration role: Feeds time-related type and API redirection decisions across glibc.
- Risks: Wrong `__TIMESIZE` propagates broadly into ABI/signature mismatches for time APIs.
- Study notes: Cross-check with time64 redirect headers and `__TIME_T_TYPE` in `typesizes.h`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/typesizes.h`
- Purpose: Architecture-specific base-type mapping for libc/public typedef families on x86.
- Important symbols/configuration: Defines `__*_T_TYPE` macros for core types (`ino_t`, `off_t`, `time_t`, `rlim_t`, etc.); x32 syscall-long overrides (`__SYSCALL_SLONG_TYPE`, `__SYSCALL_ULONG_TYPE`); ABI equality markers like `__OFF_T_MATCHES_OFF64_T`, `__INO_T_MATCHES_INO64_T`, `__STATFS_MATCHES_STATFS64`; `__FD_SETSIZE=1024`.
- Dependencies: Requires inclusion context from `<bits/types.h>` (`_BITS_TYPES_H` guard).
- Integration role: Foundational typing layer used throughout glibc headers to keep user-space ABI aligned with kernel calling conventions.
- Risks: Any wrong macro here cascades across many structs/functions; x32 syscall-width special-casing is a notable sharp edge.
- Study notes: Pair with `<bits/types.h>` expansions to see final concrete typedefs per ABI and verify consistency with struct definitions above.

