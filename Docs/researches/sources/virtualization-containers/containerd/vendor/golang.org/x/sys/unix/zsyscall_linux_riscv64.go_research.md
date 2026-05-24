# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go

Source group: `group-029158-a286ceef2e88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go`
- **Purpose**: Generated Linux/riscv64 syscall shims for `golang.org/x/sys/unix`; provides low-level wrappers used by higher-level Unix helpers.
- **Important symbols/config**: `//go:build linux && riscv64`; wrappers around `Syscall`, `Syscall6`, `RawSyscall`, `RawSyscallNoError`; error normalization via `errnoErr`; string marshalling via `BytePtrFromString`; zero-length slice guard via `_zero`.
- **Notable coverage**: FS/process/network primitives (`Fstatat`, `pread/pwrite`, `socket*`, `recvmsg/sendmsg`, `mmap`), plus riscv-specific `riscvHWProbe` and newer Linux APIs like `MemfdSecret`.
- **Dependencies**: `syscall`, `unsafe`, and package-local types/constants (`Stat_t`, `Rlimit`, `CPUSet`, `RISCVHWProbePairs`, `SYS_*`).
- **Integration role**: Architecture-selected backend for `unix` package; containerd indirectly depends on these wrappers when built for riscv64 Linux.
- **Risks**: Direct pointer/syscall ABI usage is brittle if kernel numbers or struct layouts drift; generated file must not be hand-edited.
- **Study notes**: Compare `EpollWait` here (`SYS_EPOLL_PWAIT`) with other arches to spot ABI/constant differences.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_linux_s390x.go`
- **Purpose**: Generated Linux/s390x syscall bridge layer for `unix`.
- **Important symbols/config**: `//go:build linux && s390x`; same syscall/error scaffolding as other generated files.
- **Notable coverage/differences**: Includes `Lchown`, `Lstat`, `Pause`, `Select`, `Ustat`, `Utime/utimes`, `Alarm`; `Fstatat` maps to `SYS_NEWFSTATAT`; `EpollWait` uses `SYS_EPOLL_WAIT`.
- **Dependencies**: `syscall`, `unsafe`, package-local syscall numbers and struct types.
- **Integration role**: s390x-specific implementation selected at compile time; enables portability of higher-level `unix` APIs.
- **Risks**: Legacy syscalls (`Ustat`, `Pause`, `Alarm`) may have platform-specific behavior/deprecation concerns; ABI correctness depends on regeneration from upstream.
- **Study notes**: Track syscall-name variations (`FSTATAT` vs `NEWFSTATAT`) when debugging cross-arch issues.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go`
- **Purpose**: Generated Linux/sparc64 syscall wrappers.
- **Important symbols/config**: `//go:build linux && sparc64`; standard `Syscall*`/`RawSyscall*` + `errnoErr` pattern.
- **Notable coverage/differences**: Similar to s390x with `Alarm`, `Pause`, `Select`, `futimesat`; `Fstatat` uses `SYS_FSTATAT64`; includes socket layer (`accept4`, `getsockopt`, etc.) and `mmap`.
- **Dependencies**: Same core dependencies/types as other Linux generated syscall files.
- **Integration role**: Provides sparc64 backend under shared `unix` API surface.
- **Risks**: Arch-specific constants (`FSTATAT64`) and struct packing can cause subtle runtime failures if mismatched.
- **Study notes**: Useful comparison target against s390x/riscv64 for syscall constant mapping differences.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_netbsd_386.go`
- **Purpose**: Generated NetBSD/386 syscall layer; very broad API surface (process, FS, sockets, memory, extattrs, time, mount).
- **Important symbols/config**: `//go:build netbsd && 386`; generated with `-l32` (32-bit ABI handling); heavy use of `Syscall9` and split 64-bit argument passing.
- **Notable coverage/differences**: 32-bit-specific offset handling in `Seek`, `pread/pwrite`, `Ftruncate`, `Truncate`, `mmap`; includes `kqueue/kevent`, `sysctl`, extended attributes (`Extattr*` family), `mremapNetBSD`.
- **Dependencies**: `syscall`, `unsafe`, many package-local types (`Statvfs_t`, `Rusage`, `Timespec`, `_Socklen`, etc.).
- **Integration role**: NetBSD 32-bit backend backing most `unix` package operations.
- **Risks**: Highest risk area is 64-bit value splitting/combining on 32-bit ABI; mistakes here produce truncation/offset bugs.
- **Study notes**: Use this file to understand how `x/sys` encodes 64-bit syscall params on 32-bit platforms.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_netbsd_amd64.go`
- **Purpose**: Generated NetBSD/amd64 syscall wrappers with near-parity to NetBSD 386 feature set.
- **Important symbols/config**: `//go:build netbsd && amd64`; no `-l32`, so simpler 64-bit argument passing in many calls.
- **Notable coverage/differences**: Same major families (`Extattr*`, `kqueue`, file/process/network/memory ops), but fewer split-high/low offset manipulations than 386.
- **Dependencies**: Same base dependencies and package-local syscall/types.
- **Integration role**: Primary 64-bit NetBSD backend for `unix` API consumers.
- **Risks**: Functional drift vs other NetBSD arch files can happen during regen/version bumps; still sensitive to syscall number/ABI changes.
- **Study notes**: Best baseline for NetBSD behavior; compare against 386/arm for ABI-shim differences only.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm.go`
- **Purpose**: Generated NetBSD/arm syscall wrappers (32-bit ARM ABI).
- **Important symbols/config**: `//go:build netbsd && arm`, generated with `-l32 -arm`; uses 32-bit split patterns like 386.
- **Notable coverage/differences**: Mirrors NetBSD 386 API set; explicit high/low word handling for 64-bit offsets in `pread/pwrite`, `Seek`, `Truncate`, `Ftruncate`, `mmap`.
- **Dependencies**: `syscall`, `unsafe`, shared `unix` structs/constants.
- **Integration role**: ARM32 backend that keeps higher-level Unix calls source-compatible across NetBSD targets.
- **Risks**: 32-bit offset marshalling and alignment issues are key correctness hazards.
- **Study notes**: Compare directly with NetBSD 386 to validate consistency of 32-bit syscall conventions.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm64.go`
- **Purpose**: Generated NetBSD/arm64 syscall wrappers.
- **Important symbols/config**: `//go:build netbsd && arm64`; 64-bit ABI style like amd64 (simpler than `-l32` variants).
- **Notable coverage/differences**: Same broad syscall families as other NetBSD files (`Extattr*`, `kqueue`, memory management, process/file/socket ops); `Seek`/`pread` style matches 64-bit conventions.
- **Dependencies**: Same package dependency set (`syscall`, `unsafe`, local types/constants).
- **Integration role**: arm64-specific backend selected by build tags, ensuring `unix` package portability on NetBSD arm64.
- **Risks**: Cross-arch parity regressions if regenerated outputs diverge unexpectedly; still unsafe-pointer sensitive by design.
- **Study notes**: Good counterpart to `netbsd_amd64` for checking architecture-neutral behavior under 64-bit NetBSD.

