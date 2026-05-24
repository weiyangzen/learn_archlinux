# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go

Source group: `group-037156-84c6850fb030`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_freebsd_386.go`
- **Purpose**: Auto-generated FreeBSD/386 syscall shims for `golang.org/x/sys/unix`; exposes low-level wrappers (`open`, `read`, `kevent`, `mmap`, etc.) used by higher-level Unix APIs.
- **Important symbols/config**:
  - Build tag: `freebsd && 386`.
  - Generated via `mksyscall.go -l32` (32-bit ABI path).
  - Core call paths: `RawSyscall`, `Syscall`, `Syscall6`, `Syscall9`.
  - Error mapping convention: nonzero `e1` -> `errnoErr(e1)`.
  - String/pointer marshaling: `BytePtrFromString`, `unsafe.Pointer`, `_zero` for empty slices.
- **Dependencies**: `syscall`, `unsafe`, plus package-local types/constants (`SYS_*`, `_Socklen`, `Timespec`, `Rusage`, `CapRights`, etc.).
- **Integration role**: Architecture-specific backend for `unix` package APIs consumed indirectly by runc when built for FreeBSD/386.
- **Risks**:
  - 32-bit argument packing/splitting is easy to break (e.g., `Seek`, `mmap`, `Ftruncate`, `pread/pwrite` high/low word handling).
  - Unsafe pointer use means caller-side lifetime/size mistakes can cause memory faults.
  - Generated file: manual edits will be overwritten and should be avoided.
- **Study notes**: Use this file as the reference for 32-bit ABI quirks; compare against amd64/arm64 to spot syscall argument order/width differences.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_freebsd_amd64.go`
- **Purpose**: Same syscall surface as 386 file, specialized for FreeBSD amd64 ABI.
- **Important symbols/config**:
  - Build tag: `freebsd && amd64`.
  - Generated without `-l32`; uses native 64-bit argument passing.
  - Simpler 64-bit wrappers (e.g., `Seek` returns `int64(r0)`, fewer split hi/lo words).
- **Dependencies**: Same as 386 variant (`syscall`, `unsafe`, package-local syscall constants/types/helpers).
- **Integration role**: Primary FreeBSD path for modern x86_64 systems running runc.
- **Risks**:
  - Any mismatch between generated wrappers and FreeBSD kernel syscall signatures can cause subtle runtime failures.
  - Unsafe marshaling and manual buffer handling still require strict caller correctness.
- **Study notes**: This is the cleanest baseline for FreeBSD syscall intent; use it to understand logical API coverage before checking 32-bit/ARM-specific calling-convention variants.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm.go`
- **Purpose**: FreeBSD ARM (32-bit) syscall wrappers with ARM-specific calling convention handling.
- **Important symbols/config**:
  - Build tag: `freebsd && arm`.
  - Generated with `-l32 -arm`.
  - Several wrappers show ARM-specific register/slot placement (`Fadvise` via `Syscall9`, `Truncate`/`Ftruncate`/`Seek` with inserted zero placeholders).
- **Dependencies**: Same foundational dependencies; heavy reliance on generated ABI layout correctness.
- **Integration role**: Enables `unix` package functionality on FreeBSD ARM targets.
- **Risks**:
  - Highest ABI fragility among listed FreeBSD files due to ARM 32-bit argument alignment constraints.
  - Regression risk if syscall generator or signatures change and architecture-specific packing is not regenerated consistently.
- **Study notes**: Focus review on 64-bit offset syscalls and device-related calls (`Mknodat`) where argument slot ordering differs most from amd64.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm64.go`
- **Purpose**: FreeBSD ARM64 syscall glue; functionally parallel to amd64 with 64-bit ABI.
- **Important symbols/config**:
  - Build tag: `freebsd && arm64`.
  - Generated with standard 64-bit path (`mksyscall.go -tags freebsd,arm64`).
  - Uses standard `Syscall/Syscall6` patterns; no 32-bit hi/lo splitting complexity.
- **Dependencies**: `syscall`, `unsafe`, and package-local FreeBSD syscall/type definitions.
- **Integration role**: Runtime syscall backend for FreeBSD ARM64 builds of x/sys users (including runc consumers).
- **Risks**:
  - Same generic unsafe-pointer and generated-signature risks.
  - Cross-arch drift risk if patches are reasoned from amd64 only and not regenerated/tested for arm64.
- **Study notes**: Treat as a near-isomorphic variant to amd64; differences are mostly build gating and any architecture-specific kernel ABI details hidden by generator.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go`
- **Purpose**: FreeBSD RISC-V 64-bit syscall wrapper set.
- **Important symbols/config**:
  - Build tag: `freebsd && riscv64`.
  - Generated 64-bit wrappers across process, fs, net, memory, and capability syscalls.
  - Same wrapper idioms (`BytePtrFromString`, `_zero`, `errnoErr`).
- **Dependencies**: Same core dependencies and package-local syscall/type declarations.
- **Integration role**: Extends FreeBSD support to riscv64 without changing higher-level `unix` API surface.
- **Risks**:
  - Lower ecosystem usage can hide architecture-specific issues longer (test coverage risk).
  - Generated code must track kernel ABI and `SYS_*` constant accuracy.
- **Study notes**: Good candidate for parity checks against amd64/arm64 to detect accidental generator regressions for newer architectures.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_illumos_amd64.go`
- **Purpose**: Auto-generated illumos/amd64 wrappers for a smaller syscall subset (`readv`, `preadv`, `writev`, `pwritev`, `accept4`) using dynamic libc symbol calls instead of direct `SYS_*`.
- **Important symbols/config**:
  - Build tag: `illumos && amd64`.
  - Generated by `mksyscall_solaris.go -illumos`.
  - Dynamic imports: `//go:cgo_import_dynamic` from `libc.so` and `libsocket.so`.
  - Linkage: `//go:linkname` into `syscallFunc` vars and invocation via `sysvicall6`.
- **Dependencies**: `unsafe` plus runtime/linker support for dynamic symbol resolution and internal `sysvicall6`/`syscallFunc` plumbing in the `unix` package.
- **Integration role**: Platform adapter for vectored I/O and `accept4` on illumos where libc entry points are used.
- **Risks**:
  - Symbol availability/ABI compatibility in target illumos userland libraries is a runtime dependency.
  - Linkname/dynamic call path is less transparent than direct syscall constants and can be harder to debug.
- **Study notes**: Key contrast with FreeBSD files: this is libc-mediated, not kernel syscall-number mediated; debugging should include dynamic symbol resolution path, not only syscall arguments.

