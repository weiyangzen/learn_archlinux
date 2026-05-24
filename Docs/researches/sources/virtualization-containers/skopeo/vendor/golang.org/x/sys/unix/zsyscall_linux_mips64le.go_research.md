# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go

Source group: `group-037644-0466b19ed909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux.go`
- **Purpose:** Linux-wide generated syscall bridge layer for `golang.org/x/sys/unix`; exposes many low-level wrappers (fs, process, mount, keyring, namespaces, memory, pidfd, xattr, timers, etc.).
- **Important symbols/config:** `Syscall/RawSyscall/Syscall6`, `errnoErr`, `BytePtrFromString`, `_zero`, and build tag `linux`. Includes newer interfaces like `openat2`, `mountSetattr`, `Pidfd*`, `Cachestat`, `Mseal`.
- **Dependencies:** `syscall`, `unsafe`, plus many structs/types defined elsewhere in `unix` package (`Timespec`, `Rusage`, `OpenHow`, `MountAttr`, etc.).
- **Integration role:** Core implementation backend used by higher-level `unix` helpers; centralizes errno translation and pointer marshalling for vendored Skopeo builds.
- **Risks:** Generated file (manual edits get lost); unsafe pointer/slice marshalling; kernel-version-dependent syscalls may return `ENOSYS`; architecture-specific behavior is deferred to per-arch files.
- **Study notes:** Read together with `syscall_linux*.go` (declarations) and type definitions; group by syscall families to understand container-relevant paths (`mount`, `setns`, `pidfd`, `xattr`, `statx`).

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_386.go`
- **Purpose:** 32-bit x86 Linux implementations for selected syscall wrappers.
- **Important symbols/config:** Build tag `linux && 386`; uses 32-bit syscall variants (`*_32`, `*64` entrypoints like `SYS_FSTAT64`, `SYS_TRUNCATE64`), and explicit hi/lo splitting for `int64`.
- **Dependencies:** Same runtime helpers (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `unsafe`).
- **Integration role:** Ensures `unix` API compatibility when building for legacy 386 targets.
- **Risks:** Argument packing for 64-bit values is easy to get wrong conceptually; ABI is materially different from amd64, especially for offsets and ownership syscalls.
- **Study notes:** Compare with amd64 file to spot 32-bit syscall-number/packing differences.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_amd64.go`
- **Purpose:** amd64-specific syscall wrapper implementations.
- **Important symbols/config:** Build tag `linux && amd64`; direct 64-bit argument passing; includes socket primitives (`socket`, `bind`, `connect`, `recvmsg`), `MemfdSecret`, `kexecFileLoad`.
- **Dependencies:** `syscall`, `unsafe`, shared helper functions in package.
- **Integration role:** Primary path for most modern Linux container hosts (x86_64), including networking and filesystem wrappers used by higher-level code.
- **Risks:** Kernel feature drift (`MEMFD_SECRET`, `KEXEC_FILE_LOAD`) can produce `ENOSYS`/permission errors; unsafe buffer passing remains critical.
- **Study notes:** This is the baseline to compare against other arches when debugging cross-arch behavior.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_arm.go`
- **Purpose:** 32-bit ARM syscall wrappers.
- **Important symbols/config:** Build tag `linux && arm`; many 64-bit args split; includes ARM-specific `armSyncFileRange`; uses 32-bit UID/GID syscalls (`*_32`).
- **Dependencies:** Same helper/runtime set and `unsafe` marshalling.
- **Integration role:** Supports ARMv7/container edge devices with compatible `unix` APIs.
- **Risks:** 64-bit argument alignment/order conventions are architecture-sensitive; subtle mismatch risk versus arm64 behavior.
- **Study notes:** Check differences in `pread/pwrite/truncate` argument placement versus 386/mips.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_arm64.go`
- **Purpose:** arm64 syscall wrapper implementations.
- **Important symbols/config:** Build tag `linux && arm64`; mostly 64-bit direct passing; `EpollWait` maps to `SYS_EPOLL_PWAIT`; includes `MemfdSecret`.
- **Dependencies:** Shared package syscall helpers and structs.
- **Integration role:** Main backend for ARM64 container nodes (common in cloud/edge).
- **Risks:** Syscall-number/semantic differences from amd64 (e.g., epoll entrypoint choice) can affect low-level debugging assumptions.
- **Study notes:** Compare `EpollWait`, `getrlimit` naming, and socket wrappers with amd64 for parity checks.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_loong64.go`
- **Purpose:** loong64 syscall wrappers for Linux.
- **Important symbols/config:** Build tag `linux && loong64`; includes common fs/network/process wrappers; `EpollWait` via `SYS_EPOLL_PWAIT`.
- **Dependencies:** Same `syscall`/`unsafe` and package helper machinery.
- **Integration role:** Extends `unix` package portability to LoongArch builds in vendored Skopeo.
- **Risks:** Less common target may receive less runtime coverage; kernel/userspace combinations can expose untested edges.
- **Study notes:** Validate availability of less-common syscalls (`kexecFileLoad`, `Listen`, `Statfs`) in target kernels.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_mips.go`
- **Purpose:** 32-bit big-endian MIPS syscall wrappers.
- **Important symbols/config:** Build tag `linux && mips`; endian-sensitive hi/lo ordering for 64-bit args/results; uses `Syscall9` for some calls (`Fadvise`, `SyncFileRange`) due ABI conventions.
- **Dependencies:** Standard `unix` syscall helper stack.
- **Integration role:** Enables MIPS O32 compatibility for the same public `unix` APIs.
- **Risks:** Highest packing/endianness complexity among listed files; easy source of cross-arch data corruption bugs if assumptions leak into higher layers.
- **Study notes:** Compare with `mipsle` and `mips64*` to understand byte-order and calling-convention differences.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64.go`
- **Purpose:** MIPS64 (big-endian) wrappers.
- **Important symbols/config:** Build tag `linux && mips64`; mostly direct 64-bit passing; contains both exported wrappers and lower-case `fstat/fstatat/lstat/stat` using internal `stat_t`.
- **Dependencies:** Shared syscall helper functions and internal type mappings.
- **Integration role:** Provides MIPS64 ABI-specific stat/socket/fs behavior while preserving package-level API.
- **Risks:** Dual `Stat_t`/`stat_t` mapping can be confusing; incorrect assumptions about which struct is filled can break metadata handling.
- **Study notes:** Trace how lower-case helpers are converted to exported `Stat_t` paths elsewhere in package.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go`
- **Purpose:** MIPS64 little-endian wrappers.
- **Important symbols/config:** Build tag `linux && mips64le`; similar surface to mips64 with internal lower-case stat helpers and standard 64-bit syscall argument flow.
- **Dependencies:** Same package syscall abstractions and `unsafe` conversions.
- **Integration role:** LE variant of MIPS64 portability layer.
- **Risks:** Endianness-sensitive behavior in packed data and ABI structs; subtle divergence from mips64 big-endian expectations.
- **Study notes:** Compare against `mips64` for stat conversion and offset handling parity.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_mipsle.go`
- **Purpose:** 32-bit little-endian MIPS wrappers.
- **Important symbols/config:** Build tag `linux && mipsle`; 64-bit values split low/high in LE order; uses `Syscall9` for some ABI-constrained calls.
- **Dependencies:** Same `syscall` + `unsafe` + helper layer.
- **Integration role:** Complements `mips` big-endian support for O32 Linux targets.
- **Risks:** High chance of mistakes when porting logic between `mips` and `mipsle` due argument-order inversion.
- **Study notes:** Cross-check `fanotifyMark`, `Fallocate`, `SyncFileRange`, `Truncate` packing against `mips`.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc.go`
- **Purpose:** 32-bit PowerPC Linux syscall wrappers.
- **Important symbols/config:** Build tag `linux && ppc`; uses `*64` syscall variants and split 64-bit argument passing; includes classic socket/fs/time wrappers.
- **Dependencies:** Standard `unix` syscall helper functions.
- **Integration role:** Maintains API compatibility on legacy ppc 32-bit systems.
- **Risks:** 32-bit offset splitting and `STAT64` usage can diverge from 64-bit ppc behavior.
- **Study notes:** Compare with `ppc64/ppc64le` for `Getrlimit`, stat syscall names, and offset handling.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64.go`
- **Purpose:** 64-bit PowerPC (big-endian) wrappers.
- **Important symbols/config:** Build tag `linux && ppc64`; direct 64-bit argument passing; uses `SYS_UGETRLIMIT`; includes `syncFileRange2` and `kexecFileLoad`.
- **Dependencies:** Same generated helper/runtime stack.
- **Integration role:** 64-bit ppc backend for networking/fs/process primitives in `unix`.
- **Risks:** `UGETRLIMIT` and `syncFileRange2` differences from amd64/arm64 can surprise portability tests.
- **Study notes:** Track syscall-number/name mismatches rather than assuming amd64 equivalence.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64le.go`
- **Purpose:** 64-bit PowerPC little-endian wrappers.
- **Important symbols/config:** Build tag `linux && ppc64le`; function set mirrors ppc64 closely (`SYS_UGETRLIMIT`, `syncFileRange2`, socket/fs wrappers).
- **Dependencies:** Shared `syscall`, `unsafe`, and package helper functions.
- **Integration role:** LE ppc64 portability layer for vendored `unix` consumers.
- **Risks:** Same semantic risks as ppc64 plus endian-specific data interpretation concerns in binary interfaces.
- **Study notes:** Treat as ppc64 twin with endianness differences; validate struct layout assumptions in any raw binary parsing paths.

