# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go

Source group: `group-035862-349cb0136b72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go`
- **Purpose:** Generated Linux/riscv64 syscall wrappers for `golang.org/x/sys/unix`; translates Go calls to raw kernel syscalls with `errno` mapping.
- **Important symbols/config:** Build tag `linux && riscv64`; generation command includes `syscall_linux_riscv64.go`. Notable wrappers include `EpollWait` via `SYS_EPOLL_PWAIT`, `MemfdSecret`, `kexecFileLoad`, and RISC-V-specific `riscvHWProbe`.
- **Dependencies:** `syscall`, `unsafe`, plus package-local helpers/types (`Syscall*`, `RawSyscall*`, `errnoErr`, `_zero`, `BytePtrFromString`, `Stat_t`, `CPUSet`, `RISCVHWProbePairs`).
- **Integration role:** Architecture-specific backend under `unix` package; higher-level Podman/container stack uses portable `unix.*` APIs while this file provides riscv64 ABI binding.
- **Risks:** Do-not-edit generated file; pointer and slice-to-pointer conversions must stay ABI-correct; kernel feature/syscall availability varies (`MEMFD_SECRET`, `RISCV_HWPROBE` may return `ENOSYS`).
- **Study notes:** Compare with other Linux arch files to spot syscall-number/name drift (`Fstatat` uses `SYS_FSTATAT`; epoll uses `EPOLL_PWAIT` here).

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_s390x.go`
- **Purpose:** Generated Linux/s390x syscall glue for `unix` package.
- **Important symbols/config:** Build tag `linux && s390x`; generation includes `syscall_linux_alarm.go`. Includes `Alarm`, `Pause`, `Lchown/Lstat/Stat`, `Ustat`, `futimesat`, `Utime/utimes`.
- **Dependencies:** Same syscall plumbing (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `unsafe` pointer casts).
- **Integration role:** Supplies s390x-specific syscall ABI layer so common unix APIs compile/run on IBM Z Linux.
- **Risks:** Legacy/less-common syscalls (`USTAT`, `FUTIMESAT`, `UTIME`) can be kernel-policy sensitive; generated wrappers can diverge from modern preferred interfaces.
- **Study notes:** `EpollWait` uses `SYS_EPOLL_WAIT` (not `EPOLL_PWAIT` as in riscv64). `Fstatat` uses `SYS_NEWFSTATAT`.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go`
- **Purpose:** Generated Linux/sparc64 syscall wrappers.
- **Important symbols/config:** Build tag `linux && sparc64`; generation includes alarm file. Has `Alarm`, `Pause`, `Listen/Shutdown`, socket family wrappers, and `Fstatat` via `SYS_FSTATAT64`.
- **Dependencies:** Standard `syscall`/`unsafe` and package-local syscall helpers/types.
- **Integration role:** Maintains portability for sparc64 targets in vendored `x/sys/unix`.
- **Risks:** Sparc64-specific syscall names (`FSTATAT64`) can differ from other arch expectations; rare architecture means regressions may go unnoticed.
- **Study notes:** Function set is close to s390x but includes network helpers like `accept4`; lacks riscv-only probing APIs.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_netbsd_386.go`
- **Purpose:** Generated NetBSD/386 syscall bindings (32-bit ABI path).
- **Important symbols/config:** Build tag `netbsd && 386`; generation uses `-l32`. Broad syscall surface: process, fs, sockets, kqueue, extattr, mmap/mremap, time APIs.
- **Dependencies:** `syscall`, `unsafe`, plus internal helpers (`Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `errnoErr`, `BytePtrFromString`).
- **Integration role:** Full unix syscall backend for NetBSD 32-bit x86 builds.
- **Risks:** 64-bit argument splitting on 32-bit ABI (`Fadvise`, `Ftruncate`, `Truncate`, `mmap`, `Seek` high/low recomposition) is error-prone; generated code must stay synchronized with NetBSD syscall conventions.
- **Study notes:** `Seek` reconstructs `int64` from two return registers; many wrappers use `Syscall9` specifically for 64-bit offset handling on 32-bit.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_netbsd_amd64.go`
- **Purpose:** Generated NetBSD/amd64 syscall backend.
- **Important symbols/config:** Build tag `netbsd && amd64`; similar API surface to NetBSD 386 (kqueue/extattr/fs/process/socket/mmap).
- **Dependencies:** Same low-level syscall helpers and pointer/string conversion utilities.
- **Integration role:** Primary 64-bit NetBSD syscall implementation used by `unix` package consumers.
- **Risks:** Despite 64-bit ABI, still uses architecture-specific calling forms (`mmap` through `Syscall9`); behavior differences vs Linux wrappers can surprise cross-platform code.
- **Study notes:** Compared to 386, many 64-bit split patterns simplify (e.g., `Seek` single-return path), but function parity is largely maintained.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm.go`
- **Purpose:** Generated NetBSD/arm syscall layer (32-bit ARM ABI).
- **Important symbols/config:** Build tag `netbsd && arm`; generation flags include `-l32 -arm`. Same broad syscall family as other NetBSD files.
- **Dependencies:** Standard `syscall`/`unsafe` and package-local syscall/error helpers.
- **Integration role:** Enables ARM NetBSD targets to use common `unix` APIs without per-call manual assembly.
- **Risks:** Same 32-bit offset-splitting hazards as 386 (`Fadvise`, `Ftruncate`, `Truncate`, `pread/pwrite`, `Seek`, `mmap`); subtle ABI bugs can be architecture-only.
- **Study notes:** Structurally near-identical to NetBSD 386; useful to diff these two when debugging 32-bit NetBSD regressions.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm64.go`
- **Purpose:** Generated NetBSD/arm64 syscall wrappers.
- **Important symbols/config:** Build tag `netbsd && arm64`; same syscall coverage pattern as NetBSD amd64.
- **Dependencies:** `syscall`, `unsafe`, and unix package internals (`errnoErr`, syscall trampolines, byte-pointer conversion).
- **Integration role:** arm64 NetBSD ABI binding for vendored `x/sys/unix`; keeps higher-level code architecture-agnostic.
- **Risks:** Architecture-specific syscall ABI conventions still apply (e.g., `mmap` call shape), and generated vendored code may lag upstream fixes.
- **Study notes:** Behaviorally closer to NetBSD amd64 than to 32-bit variants; fewer explicit high/low 64-bit argument splits.



