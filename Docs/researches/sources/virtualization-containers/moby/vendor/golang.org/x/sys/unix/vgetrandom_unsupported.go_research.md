# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/vgetrandom_unsupported.go

Source group: `group-034300-1e33e521d13f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_unix.go`

- **Purpose**: Cross-Unix core syscall wrappers and helpers shared by aix/darwin/*bsd/linux/solaris; provides stable high-level APIs over low-level generated syscalls.
- **Important symbols/config**
  - `errnoErr`, `ErrnoName`, `SignalName`, `SignalNum`: error/signal normalization and lookup via generated `errorList`/`signalList`.
  - `mmapper` + `Mmap/Munmap/MmapPtr/MunmapPtr`: mapping lifecycle tracking (`active` map keyed by last byte pointer).
  - Socket abstractions: `Sockaddr` interface, `SockaddrInet4/6`, `SockaddrUnix`, plus `Bind/Connect/Recvmsg/Sendmsg/...`.
  - Race-detector hooks in `Read/Write/Pread/Pwrite` (`raceenabled`, `ioSync`).
  - `SocketDisableIPv6` test knob; `SetNonblock`, `CloseOnExec`, `Lutimes`, `Setrlimit`.
- **Dependencies**
  - Go `syscall`, `unsafe`, `sync`, `sort`, `bytes`.
  - Arch/OS-specific generated internals (`read`, `write`, `sendmsgN`, `anyToSockaddr`, constants/types).
- **Integration role**: Main portability layer that higher-level packages (including container runtime/networking paths in moby) rely on for file/socket/time/process primitives.
- **Risks**
  - Heavy `unsafe` usage (slice over mapped memory, sockaddr casts) can fail badly if invariants break.
  - `Munmap` requires full-capacity slice from `Mmap`; subslices fail with `EINVAL`.
  - Socket control-data behavior (`SendmsgN` empty payload workaround) differs by socket type and can surprise non-Go peers.
- **Study notes**: This file is the canonical “shape” of unix API behavior; OS-specific files mainly supply syscall bodies and struct layout differences.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_unix_gc.go`

- **Purpose**: Declares assembly/runtime-provided syscall entry points for `gc` on most supported Unix targets.
- **Important symbols/config**: `Syscall`, `Syscall6`, `RawSyscall`, `RawSyscall6`; guarded by build tags excluding linux ppc64/ppc64le.
- **Dependencies**: `syscall.Errno` type signatures; actual implementations elsewhere (assembly/runtime glue).
- **Integration role**: Common syscall trampoline declarations used by generated wrappers.
- **Risks**: Build-tag mismatch would cause missing symbol/link issues.
- **Study notes**: Pure declarations; behavior is defined outside this file.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_unix_gc_ppc64x.go`

- **Purpose**: Linux ppc64/ppc64le `gc` fallback that directly delegates syscall wrappers to `syscall` package functions.
- **Important symbols/config**: Concrete implementations of `Syscall*`/`RawSyscall*`.
- **Dependencies**: Standard library `syscall` implementations.
- **Integration role**: Closes the build-tag gap left by `syscall_unix_gc.go`.
- **Risks**: Semantics are tied to stdlib syscall behavior for this architecture.
- **Study notes**: Minimal adapter; useful when tracing arch-specific syscall path differences.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_zos_s390x.go`

- **Purpose**: z/OS s390x Unix layer with extensive compatibility shims, LE (Language Environment) function calls, dynamic feature detection, and syscall/polyfill implementations.
- **Important symbols/config**
  - LE plumbing: `initZosLibVec`, `GetZosLibVec`, `CallLeFuncWithErr`, `CallLeFuncWithPtrReturn`, `funcptrtest`, `getLeFuncName`.
  - Lazy capability-dispatch pattern: `var X = enter_X`, then install `impl_X` or `legacy_X/error_X` (`Getxattr`, `Setxattr`, `Readlinkat`, `Wait4`, `UtimesNano*`, `Mount`, `Unmount`, `Mkfifoat`, `Nanosleep`, etc.).
  - z/OS-specific errno handling: `errnoErr2` with optional tracing via env vars `__ZOS_XSYSTRACE` and `__ZOS_XSYSTRACEFD`.
  - Emulations/fallbacks: `legacyWait4`, `legacyFlock`, `legacyMount/Unmount`, `sendfile` loop, `ClockGettime` synthesis, `Mlock*` via `_BPX_NONSWAP/_BPX_SWAP`.
  - TCP info path: `GetsockoptTCPInfo` via SVC `EZBNMIF4` and custom NWM structs.
- **Dependencies**
  - `runtime` low-level hooks (`EnterSyscall`, `CallLeFuncByPtr`, `Nanotime1`), `unsafe`, `reflect`, `regexp`, `os`, many generated `//sys` bindings.
  - z/OS ABI details (function descriptors, EBCDIC conversion, packed structs).
- **Integration role**: Enables x/sys `unix` API surface on z/OS despite incomplete native syscall parity; critical for portability of code expecting Linux-like APIs.
- **Risks**
  - Very high complexity and many unsafe pointer/ABI assumptions.
  - Behavior can vary by z/OS version due to runtime capability probing.
  - Some APIs are semantic approximations (e.g., `sendfile`, `ClockGettime`, `Madvise` no-op).
  - Fallback error modes (`ENOSYS`/custom errors) may differ from Linux expectations.
- **Study notes**: The dynamic “install implementation on first call” pattern is central; understanding that pattern explains most z/OS divergence handling.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sysvshm_linux.go`

- **Purpose**: Linux-specific `SysvShmCtl` wrapper with arch-dependent `ipc_64` flag adjustment.
- **Important symbols/config**: Adds `ipc_64` on `arm`, `mips64`, `mips64le` before `shmctl`.
- **Dependencies**: `runtime.GOARCH`, generated `shmctl`.
- **Integration role**: Ensures correct SysV shared-memory control ABI on affected Linux arches.
- **Risks**: Wrong arch handling would produce kernel ABI mismatch.
- **Study notes**: Small but important compatibility fix.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sysvshm_unix.go`

- **Purpose**: Portable SysV shared memory attach/detach/get helpers for `(darwin && !ios) || linux || zos`.
- **Important symbols/config**
  - `SysvShmAttach`: `shmat` + `SysvShmCtl(IPC_STAT)` to size slice; detaches on metadata failure.
  - `SysvShmDetach`: validates non-empty slice then `shmdt`.
  - `SysvShmGet`: wrapper over `shmget`.
- **Dependencies**: `unsafe`, platform-specific `SysvShmCtl`.
- **Integration role**: Uniform memory-segment API for callers across supported OSes.
- **Risks**: Returned `[]byte` directly aliases shared memory; misuse after detach is unsafe.
- **Study notes**: Good example of combining raw syscall + metadata query to expose safe-ish Go slice.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sysvshm_unix_other.go`

- **Purpose**: Non-Linux `SysvShmCtl` passthrough for darwin/zos.
- **Important symbols/config**: direct `return shmctl(id, cmd, desc)`.
- **Dependencies**: platform `shmctl`.
- **Integration role**: Complements Linux special-case file.
- **Risks**: None beyond underlying syscall behavior.
- **Study notes**: Split keeps Linux ABI tweak isolated.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/timestruct.go`

- **Purpose**: Time conversion helpers (`Timespec`, `Timeval`, `time.Time`) shared across many Unix targets.
- **Important symbols/config**
  - `NsecToTimespec`, `NsecToTimeval` normalize negative values and rounding.
  - `TimeToTimespec` validates representable range (`ERANGE` guard).
  - `Unix`, `Nano` methods for `Timespec`/`Timeval`.
- **Dependencies**: `time`, per-OS `setTimespec`/`setTimeval`.
- **Integration role**: Common conversion layer used by timestamp-related syscalls throughout package.
- **Risks**: Subtle rounding behavior (`NsecToTimeval` rounds up to microsecond) may affect precision-sensitive code.
- **Study notes**: Range-check in `TimeToTimespec` prevents silent overflow on 32-bit sec fields.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/unveil_openbsd.go`

- **Purpose**: OpenBSD `unveil(2)` wrapper with runtime version gating.
- **Important symbols/config**
  - `Unveil(path, flags)`, `UnveilBlock()`.
  - `supportsUnveil()` checks `majmin()` and rejects OpenBSD `< 6.4`.
- **Dependencies**: `BytePtrFromString`, underlying `unveil` syscall binding, version helper `majmin`.
- **Integration role**: Safe feature-gated access to OpenBSD filesystem exposure controls.
- **Risks**: Runtime OS-version dependency; callers must handle feature unavailability errors.
- **Study notes**: Explicit gating avoids undefined behavior on older kernels.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/vgetrandom_linux.go`

- **Purpose**: Linux + Go1.24 bridge to runtime fast randomness path.
- **Important symbols/config**: `//go:linkname vgetrandom runtime.vgetrandom`; signature returns `(ret, supported)`.
- **Dependencies**: Go runtime symbol availability; build tags `linux && go1.24`.
- **Integration role**: Lets unix package opportunistically use runtime-backed getrandom acceleration.
- **Risks**: Linkname is brittle across runtime/internal changes.
- **Study notes**: This is compile-time feature wiring, not standalone randomness logic.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/vgetrandom_unsupported.go`

- **Purpose**: Fallback implementation when not `linux && go1.24`.
- **Important symbols/config**: returns `(-1, false)` unconditionally.
- **Dependencies**: none.
- **Integration role**: Unified call site can probe support without build-time branching elsewhere.
- **Risks**: None; explicit unsupported signal.
- **Study notes**: Standard pattern for conditional runtime feature stubs.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/xattr_bsd.go`

- **Purpose**: FreeBSD/NetBSD extended-attribute API shim translating Linux-like xattr API into BSD `extattr_*` namespaces/syscalls.
- **Important symbols/config**
  - `xattrnamespace("user.foo"/"system.foo")` parser; invalid names return `ENOATTR`.
  - `initxattrdest` preserves nil-vs-empty-pointer semantics required by BSD syscalls.
  - `Get/Fget/Lgetxattr`, `Set/Fset/Lsetxattr`, remove variants.
  - Listing functions iterate USER + SYSTEM namespaces and suppress `EPERM` for non-user namespace to mimic Linux behavior.
- **Dependencies**: `strings`, `unsafe`, `Extattr*` syscall wrappers.
- **Integration role**: Compatibility translation layer for callers written against Linux xattr conventions.
- **Risks**
  - Namespace parsing strictness can break callers using nonstandard names.
  - Linux-compat error masking (`EPERM` on system attrs) may hide permission diagnostics.
- **Study notes**: Nil-pointer preservation is a subtle but important ABI correctness detail.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_aix_ppc.go`

- **Purpose**: Generated AIX/ppc constant and lookup table definitions (errno, signals, socket/ioctl constants, etc.).
- **Important symbols/config**
  - Massive `const` surface used package-wide.
  - `errorList` and `signalList` back `ErrnoName`/`SignalName`.
- **Dependencies**: Generated from AIX headers via `mkerrors.sh` + `cgo -godefs`.
- **Integration role**: Authoritative platform numeric values for syscall wrappers and helpers.
- **Risks**
  - Generated data must match target headers; stale generation can create silent ABI drift.
  - Duplicate aliases (e.g., `EWOULDBLOCK`/`EAGAIN`) require callers to treat equivalences correctly.
- **Study notes**: Do not edit manually; regeneration pipeline is source of truth.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_aix_ppc64.go`

- **Purpose**: Generated AIX/ppc64 counterpart to ppc file with 64-bit-specific values/layout-sensitive constants.
- **Important symbols/config**
  - Same categories as ppc file: syscall/socket/ioctl constants, errno/signal constants, `errorList`, `signalList`.
  - Some values differ from 32-bit variant (e.g., ioctls, `RLIM_INFINITY`, signal maxima nuances).
- **Dependencies**: Generated by `mkerrors.sh -maix64` and `cgo -godefs`.
- **Integration role**: Platform ABI ground truth for AIX 64-bit builds.
- **Risks**: Architecture-specific mismatches can cause low-level syscall misbehavior that is hard to debug.
- **Study notes**: Compare with ppc variant when investigating cross-bitness behavior differences.

