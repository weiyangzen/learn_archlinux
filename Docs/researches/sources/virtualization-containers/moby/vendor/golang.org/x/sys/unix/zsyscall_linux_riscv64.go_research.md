# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go

Source group: `group-034315-3e3e7434f7d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go`
- **Purpose:** Generated Linux `riscv64` syscall shims for `golang.org/x/sys/unix`; exposes low-level wrappers used by higher-level unix APIs.
- **Important symbols/config:** `//go:build linux && riscv64`; generated via `mksyscall.go`; wrappers like `Fstatat`, `EpollWait`, `mmap`, `accept4`, `sendmsg`, `riscvHWProbe`, `MemfdSecret`.
- **Dependencies:** `syscall`, `unsafe`, package-local helpers/constants (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `_zero`, syscall numbers).
- **Integration role:** Architecture-specific backend so portable unix package calls dispatch to correct Linux RISC-V syscall ABI.
- **Risks:** heavy `unsafe.Pointer` use; subtle behavior differences (e.g., `EpollWait` uses `SYS_EPOLL_PWAIT` here); generated file must not be hand-edited.
- **Study notes:** Compare with other Linux arch files for syscall-number/name differences and arch-only additions (`riscvHWProbe`).

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_linux_s390x.go`
- **Purpose:** Generated Linux `s390x` syscall wrappers for the same unix package surface.
- **Important symbols/config:** `//go:build linux && s390x`; includes `Alarm`, `Pause`, `Ustat`, `futimesat`, `Utime`; `Fstatat` uses `SYS_NEWFSTATAT`; `EpollWait` uses `SYS_EPOLL_WAIT`.
- **Dependencies:** same syscall/unsafe/helper stack as other generated unix backends.
- **Integration role:** Enables s390x builds to keep the same Go API while binding to s390x syscall ABI.
- **Risks:** legacy/less-common syscalls (`Ustat`, `Utime`) can drift in kernel support expectations; pointer-based socket/file structs require exact layout compatibility.
- **Study notes:** Good reference for historical syscall compatibility in x/sys Linux backends.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go`
- **Purpose:** Generated Linux `sparc64` syscall layer for unix package operations.
- **Important symbols/config:** `//go:build linux && sparc64`; includes `Alarm`, `Pause`, `accept4`, socket ops, file/stat/time wrappers; `Fstatat` uses `SYS_FSTATAT64`.
- **Dependencies:** identical pattern (`syscall`, `unsafe`, `Syscall*` helpers, errno conversion).
- **Integration role:** Provides sparc64-specific ABI bindings behind common unix API methods.
- **Risks:** 64-bit stat syscall variant (`FSTATAT64`) and legacy calls can differ from newer Linux arch conventions; generated code obscures intent unless compared with templates.
- **Study notes:** Compare against s390x/riscv64 to see how each arch maps “same” Go function names to different syscall constants.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_netbsd_386.go`
- **Purpose:** Generated NetBSD `386` syscall bindings; very broad coverage (process, fs, sockets, kqueue, mmap, extattrs, time).
- **Important symbols/config:** `//go:build netbsd && 386`; generated with `-l32`; many 64-bit args split across words (`Ftruncate`, `Truncate`, `Seek`, `mmap`) via `Syscall6/9`.
- **Dependencies:** `syscall`, `unsafe`, internal wrappers/helpers/types (`RawSockaddrAny`, `Timespec`, `Rlimit`, etc.).
- **Integration role:** Core portability layer for NetBSD/i386 in vendored x/sys used transitively by Moby components that rely on unix primitives.
- **Risks:** 32-bit argument packing is error-prone; wrong high/low word handling can silently corrupt offsets/sizes; extensive `unsafe` pointer marshalling.
- **Study notes:** This file is key for understanding x/sys’s 32-bit ABI strategy (`-l32`) vs 64-bit NetBSD targets.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_netbsd_amd64.go`
- **Purpose:** Generated NetBSD `amd64` syscall wrappers with nearly the same API surface as netbsd_386.
- **Important symbols/config:** `//go:build netbsd && amd64`; no `-l32`; simpler 64-bit argument passing in many calls (`Seek`, `Truncate`, `Ftruncate`, `mmap` forms differ from 386).
- **Dependencies:** same syscall/unsafe/helpers and unix package struct types.
- **Integration role:** Primary 64-bit NetBSD backend, mirroring higher-level unix API contracts.
- **Risks:** behavioral parity must be maintained across arch files despite different call signatures; drift between generated files can cause target-specific bugs.
- **Study notes:** Use as baseline when auditing 386/arm variants for packed-argument correctness.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm.go`
- **Purpose:** Generated NetBSD `arm` syscall binding set, functionally similar to `netbsd_386`.
- **Important symbols/config:** `//go:build netbsd && arm`; generated with `-l32 -arm`; many 64-bit values split (`pread/pwrite`, `Seek`, `Ftruncate`, `Truncate`, `mmap`).
- **Dependencies:** same low-level syscall glue (`syscall`, `unsafe`, errno and pointer helpers).
- **Integration role:** NetBSD ARM portability shim so shared unix package code compiles/runs unchanged.
- **Risks:** 32-bit split-argument ABI plus endianness/word-order expectations are a common failure point; architecture-specific regressions are hard to catch without arm CI.
- **Study notes:** Compare line-by-line with netbsd_386 to spot generator differences attributable to `-arm`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm64.go`
- **Purpose:** Generated NetBSD `arm64` syscall wrappers, parallel to `netbsd_amd64`.
- **Important symbols/config:** `//go:build netbsd && arm64`; no `-l32`; broad syscall surface (fs/process/socket/memory/extattr/kqueue/time).
- **Dependencies:** same package-level syscall machinery and `unsafe` marshalling.
- **Integration role:** 64-bit ARM NetBSD backend used by unix abstractions in vendored x/sys.
- **Risks:** maintaining consistency with other NetBSD arch files; pointer/struct ABI assumptions still critical despite simpler 64-bit calling.
- **Study notes:** Good target for verifying cross-arch consistency with amd64 and ensuring no missing wrappers after generator updates.

