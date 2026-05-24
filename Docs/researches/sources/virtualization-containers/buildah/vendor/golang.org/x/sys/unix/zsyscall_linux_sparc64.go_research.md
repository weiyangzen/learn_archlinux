# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go

Source group: `group-028123-6c52eccaed55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go`
- **Purpose:** Auto-generated Linux/riscv64 syscall veneer for `golang.org/x/sys/unix`; exposes low-level wrappers used by higher-level Unix APIs.
- **Important symbols/config:** `//go:build linux && riscv64`; generated via `mksyscall.go` from `syscall_linux*.go`; wrappers like `Fallocate`, `EpollWait`, `pread/pwrite`, `socket*`, `mmap`, `riscvHWProbe`.
- **Dependencies:** `syscall`, `unsafe`, package-local helpers/constants (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `_zero`, `SYS_*`, structs like `Stat_t`, `Msghdr`, `CPUSet`).
- **Integration role:** Architecture-specific backend for shared Unix package surface; build tags ensure this file is selected only on Linux riscv64.
- **Risks:** ABI correctness is entirely generator-driven; pointer handling via `unsafe`; string conversion fails on embedded NUL; syscall semantic drift across kernel versions (notably `SYS_RISCV_HWPROBE`, `SYS_MEMFD_SECRET`).
- **Study notes:** Notable arch choice: `EpollWait` uses `SYS_EPOLL_PWAIT` rather than `SYS_EPOLL_WAIT`; includes riscv-only hardware probe entrypoint.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_s390x.go`
- **Purpose:** Auto-generated Linux/s390x syscall wrappers for the same Unix package layer.
- **Important symbols/config:** `//go:build linux && s390x`; includes Linux FS/socket/process/time wrappers plus legacy-ish calls (`Ustat`, `Utime`, `Alarm`, `Pause`).
- **Dependencies:** Same syscall plumbing as other generated files (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `unsafe` structs).
- **Integration role:** Supplies s390x-compatible syscall numbers/signatures while keeping cross-platform API stable.
- **Risks:** Arch-specific syscall naming differences (`Fstatat` uses `SYS_NEWFSTATAT`); legacy syscalls may be kernel-dependent; generated file should not be hand-edited.
- **Study notes:** Compared with riscv64, this file includes `Lstat/Stat` and alarm-related wrappers and uses `SYS_EPOLL_WAIT` for `EpollWait`.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go`
- **Purpose:** Auto-generated Linux/sparc64 syscall binding layer.
- **Important symbols/config:** `//go:build linux && sparc64`; includes FS/socket/process/memory/time primitives; has `Alarm`, `Pause`, `Shutdown`.
- **Dependencies:** Standard generated syscall toolkit (`syscall`, `unsafe`, `SYS_*`, `errnoErr`, `BytePtrFromString`, `_zero`).
- **Integration role:** Platform dispatch target for Unix operations on Linux sparc64.
- **Risks:** Syscall-ID variance (`Fstatat` uses `SYS_FSTATAT64`); subtle behavior differences across old/new kernel ABIs; unsafe pointer lifetimes must remain call-bounded.
- **Study notes:** Very close to s390x, but syscall selector constants differ in key places (`FSTATAT64` vs `NEWFSTATAT`).

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_netbsd_386.go`
- **Purpose:** Auto-generated NetBSD/i386 syscall wrappers, including broad BSD API coverage (kqueue, extattr, vnode ops, process creds, mmap, etc.).
- **Important symbols/config:** `//go:build netbsd && 386`; generated with `-l32` (32-bit ABI handling); many wrappers split 64-bit args across two registers/slots (`Seek`, `Ftruncate`, `Truncate`, `mmap`, `pread/pwrite`, `Fadvise` via `Syscall9`).
- **Dependencies:** NetBSD syscall constants and shared helpers (`BytePtrFromString`, `errnoErr`, `RawSyscall*`, `Syscall*`, `unsafe`).
- **Integration role:** Implements the Unix package contract for 32-bit NetBSD, especially for tools needing filesystem/process/socket primitives on that target.
- **Risks:** 32-bit argument packing is error-prone and architecture-specific; many privileged calls (mount/time/uid/chroot) can fail by policy; generated code drift can break low-level correctness silently.
- **Study notes:** Good reference for how x/sys handles 64-bit values on 32-bit kernels (explicit hi/lo argument placement).

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_netbsd_amd64.go`
- **Purpose:** Auto-generated NetBSD/amd64 syscall veneer with similar API breadth as i386.
- **Important symbols/config:** `//go:build netbsd && amd64`; no `-l32`, so 64-bit params are passed directly more often (`Seek`, `Truncate`, `Ftruncate`, `mmap` still via `Syscall9` signature style).
- **Dependencies:** Same core runtime/syscall helpers and NetBSD `SYS_*` namespace.
- **Integration role:** 64-bit NetBSD backend for all higher-level unix package functions.
- **Risks:** Mismatch risk remains around generated calling conventions; extensive `unsafe` use; extattr and fs metadata calls are platform-feature sensitive.
- **Study notes:** Compare with i386 to understand which wrappers simplify when moving from 32-bit to 64-bit ABI.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm.go`
- **Purpose:** Auto-generated NetBSD/arm syscall layer; function set largely mirrors NetBSD i386/amd64 files.
- **Important symbols/config:** `//go:build netbsd && arm`; generated with `-l32 -arm`; explicit split handling for 64-bit offsets/lengths (`Seek`, `Ftruncate`, `Truncate`, `pread/pwrite`, `mmap`, `Fadvise`).
- **Dependencies:** Standard x/sys syscall wrappers/helpers with NetBSD constants and `unsafe` pointers.
- **Integration role:** Enables the same unix package API on 32-bit ARM NetBSD with ABI-correct calling sequences.
- **Risks:** 32-bit marshalling complexity; potential endianness/ABI subtleties; behavior of privileged syscalls depends on runtime permissions and kernel config.
- **Study notes:** Structurally near-identical to i386; useful for confirming generator’s cross-arch 32-bit strategy consistency.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm64.go`
- **Purpose:** Auto-generated NetBSD/arm64 syscall wrappers for the Unix package.
- **Important symbols/config:** `//go:build netbsd && arm64`; 64-bit ABI variant of the same broad syscall catalog (socket, fs, process, extattr, mmap, kqueue, time).
- **Dependencies:** `syscall` + `unsafe` + package-local syscall utility functions/constants.
- **Integration role:** Arm64-selected implementation unit for NetBSD in this vendored `x/sys/unix`.
- **Risks:** Generated code must track kernel ABI; unsafe pointer conversions and nullable slice/string behavior are correctness-critical.
- **Study notes:** Compare to NetBSD amd64 for mostly equivalent 64-bit calling style; key differences should mainly be syscall numbers and potential arch-specific kernel behavior, not API shape.

