# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go

Source group: `group-035039-d100d48b6bc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go`

- **Purpose**: Auto-generated Linux+riscv64 syscall glue for `golang.org/x/sys/unix`; maps Go helpers to raw kernel syscalls.
- **Important symbols/config**: Build tag `linux && riscv64`; wrappers like `Fallocate`, `EpollWait`, `pread/pwrite`, socket ops, `mmap`, `kexecFileLoad`; riscv-specific `riscvHWProbe`; modern Linux call `MemfdSecret`.
- **Dependencies**: `syscall`, `unsafe`, plus package-local syscall constants/types (`SYS_*`, `Stat_t`, `EpollEvent`, `_Socklen`, `CPUSet`, `RISCVHWProbePairs`, `errnoErr`, `_zero`).
- **Integration role**: Low-level backend used by higher-level `unix` APIs; vendored in Podman test tooling to keep syscall behavior stable across architectures.
- **Risks**: `unsafe.Pointer` buffer/address handling; architecture-specific syscall numbers/ABI; generated file must be regenerated (not hand-edited); subtle behavior differences (`EpollWait` uses `SYS_EPOLL_PWAIT` here).
- **Study notes**: Compare with other Linux arch files to spot ABI deltas (`Fstatat` syscall name, epoll variant, availability of `riscvHWProbe`).

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_s390x.go`

- **Purpose**: Auto-generated Linux+s390x syscall wrapper layer.
- **Important symbols/config**: Build tag `linux && s390x`; includes `Lchown`, `Lstat`, `Pause`, `Renameat`, `Select`, `Ustat`, `futimesat`, `Utime`, `Alarm`.
- **Dependencies**: Same core pattern (`syscall`, `unsafe`, package-local constants/types/helpers).
- **Integration role**: Architecture implementation of the same `unix` API surface, enabling code to compile/run on s390x without conditionals in callers.
- **Risks**: Legacy syscall coverage (`Ustat`, `futimesat`, `Utime`) can vary by kernel support; pointer and string conversions via `BytePtrFromString`; syscall-name mismatch risk when kernel/API evolves.
- **Study notes**: Notable differences vs riscv64/sparc64: `EpollWait` uses `SYS_EPOLL_WAIT`, `Fstatat` uses `SYS_NEWFSTATAT`, and includes `Alarm`.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go`

- **Purpose**: Auto-generated Linux+sparc64 syscall bindings.
- **Important symbols/config**: Build tag `linux && sparc64`; broad file/network/syscall coverage; includes `accept4`/socket APIs, `Shutdown`, `mmap`, `futimesat`, `Utime`, `Alarm`.
- **Dependencies**: `syscall`, `unsafe`, plus internal syscall constants and struct types.
- **Integration role**: Supplies sparc64-specific syscall entrypoints under the shared `unix` package used by vendored tools/tests.
- **Risks**: ABI-specific syscall selection (`Fstatat` via `SYS_FSTATAT64`), and reliance on generated code consistency across archs.
- **Study notes**: Similar to s390x overall; key delta is syscall constant choices (`FSTATAT64`) and inclusion/exclusion of some wrappers compared with riscv64.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_netbsd_386.go`

- **Purpose**: Auto-generated NetBSD+386 syscall shim (32-bit ABI).
- **Important symbols/config**: Build tag `netbsd && 386`; very broad syscall set (file/process/net/memory/extattr/kqueue). 32-bit handling uses split 64-bit args and `Syscall9` in places (`Fadvise`, `mmap`, `Seek`, `Truncate`, `Ftruncate`).
- **Dependencies**: `syscall`, `unsafe`, package-local NetBSD constants/types/helpers.
- **Integration role**: NetBSD 32-bit backend for `unix`; keeps higher-level callers architecture-agnostic.
- **Risks**: Highest complexity from 64-bit argument packing/unpacking on 32-bit ABI; easy source of subtle offset bugs; heavy `unsafe` and raw pointer calls.
- **Study notes**: Use this file as reference for how `x/sys/unix` encodes 64-bit offsets on 32-bit NetBSD and where `RawSyscall` vs `Syscall` is chosen.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_netbsd_amd64.go`

- **Purpose**: Auto-generated NetBSD+amd64 syscall wrappers.
- **Important symbols/config**: Build tag `netbsd && amd64`; largely same API surface as `netbsd_386` but with simpler 64-bit argument passing (`Seek`, `Ftruncate`, `mmap` patterns differ from 32-bit).
- **Dependencies**: Same shared runtime deps (`syscall`, `unsafe`, package-local symbols).
- **Integration role**: Primary 64-bit NetBSD implementation for the vendored `unix` package.
- **Risks**: Generated-code drift across arch variants can introduce behavior skew; extattr/sysctl/ioctl paths are sensitive to structure/layout correctness.
- **Study notes**: Best comparison pair with `netbsd_386` to understand ABI-driven codegen differences without API-surface changes.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm.go`

- **Purpose**: Auto-generated NetBSD+arm syscall glue (32-bit ARM ABI).
- **Important symbols/config**: Build tag `netbsd && arm`; same broad syscall families as other NetBSD files; 32-bit split-offset logic appears in `Fadvise`, `pread/pwrite`, `Seek`, `Truncate`, `mmap`.
- **Dependencies**: `syscall`, `unsafe`, and package-local syscall constants/types/helpers.
- **Integration role**: Enables the shared `unix` interface on NetBSD ARM targets.
- **Risks**: 32-bit offset handling complexity and potential endian/word-order assumptions; pointer-heavy wrappers around kernel interfaces.
- **Study notes**: Compare directly with `netbsd_arm64` for identical logical APIs but different calling conventions.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm64.go`

- **Purpose**: Auto-generated NetBSD+arm64 syscall wrapper file.
- **Important symbols/config**: Build tag `netbsd && arm64`; same functional coverage as other NetBSD variants with 64-bit-style argument passing (no 32-bit split juggling in key paths).
- **Dependencies**: `syscall`, `unsafe`, plus package-local constants/types/utilities.
- **Integration role**: arm64 backend of vendored `x/sys/unix`, keeping Podman test tooling portable.
- **Risks**: Same general unsafe/raw-syscall risks; potential divergence if regenerated from a different upstream `x/sys` version than sibling arch files.
- **Study notes**: Treat this as the cleaner reference for NetBSD call signatures, then map back to 32-bit variants to understand compatibility shims.

