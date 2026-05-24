# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go

Source group: `group-037158-2decc11d221f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go`
- **Purpose:** Auto-generated Linux/riscv64 syscall shims for `golang.org/x/sys/unix`; exposes Go-callable wrappers around raw kernel syscalls.
- **Important symbols/config:** `//go:build linux && riscv64`; wrappers like `Fallocate`, `EpollWait`, `Splice`, `accept4`, `socket*`, `mmap`, `kexecFileLoad`, and RISC-V-specific `riscvHWProbe`.
- **Dependencies:** Internal syscall helpers (`Syscall`, `Syscall6`, `RawSyscall*`, `errnoErr`, `_zero`, `BytePtrFromString`), `unsafe`, and `SYS_*` constants/types (`Stat_t`, `CPUSet`, etc.).
- **Integration role:** Architecture binding layer used by higher-level `unix` APIs consumed by `runc`; enables cross-arch builds without per-call arch logic in callers.
- **Risks:** Generated file must not be hand-edited; incorrect pointer/slice lifetimes or wrong syscall numbers would break at runtime; subtle semantic differences (`EpollWait` uses `SYS_EPOLL_PWAIT` here) matter for portability.
- **Study notes:** Good reference for Linux/riscv64-specific coverage (`MemfdSecret`, `RISCV_HWPROBE`) and how zero-length slices map to `_zero` sentinel pointers.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_linux_s390x.go`
- **Purpose:** Auto-generated Linux/s390x syscall wrappers.
- **Important symbols/config:** `//go:build linux && s390x`; includes FS/process/time wrappers (`Fstatat`, `Select`, `Ustat`, `Utime`, `Alarm`, `Pause`) and common file ops.
- **Dependencies:** Same unix-package syscall plumbing (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `unsafe`).
- **Integration role:** Supplies s390x ABI-specific syscall entrypoints for `unix` package users (including `runc` code paths that compile on s390x).
- **Risks:** Arch-specific syscall name/number differences (`SYS_NEWFSTATAT`) can drift with upstream changes; generated wrapper set differs from other Linux arches, so feature assumptions can break.
- **Study notes:** Compare against riscv64/sparc64 to spot syscall-surface differences per arch and avoid assuming a uniform Linux wrapper list.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go`
- **Purpose:** Auto-generated Linux/sparc64 syscall adapters.
- **Important symbols/config:** `//go:build linux && sparc64`; includes socket path (`accept4`, `bind`, `connect`, `socket*`, `recvmsg/sendmsg`) plus file/time ops and `Alarm`.
- **Dependencies:** Standard unix generator runtime (`Syscall*`, `RawSyscall*`, `errnoErr`, `_zero`, `unsafe`).
- **Integration role:** Enables `unix` and vendored consumers to compile/run correctly on sparc64 with correct ABI call forms.
- **Risks:** Different constants (`SYS_FSTATAT64`) and availability across arches can cause portability bugs if higher layers assume Linux parity.
- **Study notes:** Useful counterpart to s390x: sparc64 includes fuller socket wrappers in this file, showing generator output is per-arch and not uniform.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_netbsd_386.go`
- **Purpose:** Auto-generated NetBSD/386 syscall wrappers (32-bit ABI path).
- **Important symbols/config:** `//go:build netbsd && 386`; broad syscall surface (process, FS, sockets, kqueue, xattr, mmap, mremap). Uses `Syscall9` and split 64-bit args (`offset`, `length` high/low words) in places like `Fadvise`, `Truncate`, `mmap`.
- **Dependencies:** NetBSD `SYS_*` constants + unix package helpers/types (`Timespec`, `Statvfs_t`, `Rusage`, etc.), `unsafe`.
- **Integration role:** Core compatibility layer for NetBSD 32-bit targets so shared higher-level APIs remain arch-agnostic.
- **Risks:** 32-bit argument packing is easy to get wrong; `Seek` reconstructs 64-bit return from `(r1<<32)|r0`; pointer-heavy wrappers rely on correct struct layouts.
- **Study notes:** Primary example for understanding 32-bit syscall calling conventions in `x/sys/unix`.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_netbsd_amd64.go`
- **Purpose:** Auto-generated NetBSD/amd64 wrappers with largely same API surface as netbsd_386.
- **Important symbols/config:** `//go:build netbsd && amd64`; includes kqueue/extattr/fs/process/socket/time/mmap wrappers.
- **Dependencies:** Same unix internals (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `_zero`, `unsafe`) plus NetBSD syscall constants.
- **Integration role:** 64-bit NetBSD ABI target for vendored `unix`, used by portable callers (including `runc`) without arch branches.
- **Risks:** Signature parity may hide ABI differences vs 32-bit variants; portability bugs appear when code assumes identical syscall marshalling across NetBSD arches.
- **Study notes:** Compare with netbsd_386 to see where 64-bit paths simplify marshalling (`Seek`, `Ftruncate`, `mmap`).

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm.go`
- **Purpose:** Auto-generated NetBSD/arm syscall wrappers (32-bit ARM ABI).
- **Important symbols/config:** `//go:build netbsd && arm`; mirrors large NetBSD wrapper set; uses 32-bit split handling for 64-bit values (`Syscall9` patterns and high/low word passing).
- **Dependencies:** Same generated syscall infrastructure and NetBSD type/constant set.
- **Integration role:** Ensures arm NetBSD builds can use the same high-level `unix` interfaces as other platforms.
- **Risks:** 32-bit ABI marshalling complexity (offset splitting, dual-register returns) is a frequent source of subtle bugs; unsafe-pointer wrappers require exact struct compatibility.
- **Study notes:** Very similar to netbsd_386; good for validating generator consistency across 32-bit NetBSD targets.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm64.go`
- **Purpose:** Auto-generated NetBSD/arm64 syscall bridge.
- **Important symbols/config:** `//go:build netbsd && arm64`; near-parity with netbsd_amd64 syscall surface (kqueue, extattr, FS/process/socket/time/mmap/mremap).
- **Dependencies:** Standard unix generator/runtime helpers and NetBSD syscall constants/types.
- **Integration role:** arm64 NetBSD backend that keeps `unix` API behavior consistent for multi-arch consumers.
- **Risks:** Even with 64-bit ABI, syscall availability/semantics can vary by kernel version; generated files can go stale if vendored `x/sys` isn’t updated.
- **Study notes:** Best paired with netbsd_amd64 for 64-bit NetBSD behavior and with netbsd_arm for spotting 32-bit marshalling differences.

