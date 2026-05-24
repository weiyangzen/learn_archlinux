# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go

Source group: `group-029154-915a0349d4ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zerrors_solaris_amd64.go`
- Purpose: Generated Solaris/amd64 constant and errno/signal catalog for `golang.org/x/sys/unix`.
- Important symbols/configuration: Huge constant block (socket/domain/ioctl/fs/tty/ptrace-related values), `Errno` constants, `Signal` constants, `errorList`, `signalList`; build tag `amd64 && solaris`.
- Dependencies: `syscall` package types (`syscall.Errno`, `syscall.Signal`) and consumers in the same `unix` package that stringify/map errors/signals.
- Integration role: Provides OS-accurate numeric ABI values so higher-level unix wrappers compile and behave correctly on Solaris.
- Risks: Generated static table can go stale versus newer Solaris headers; many aliases (`EWOULDBLOCK=EAGAIN`, duplicate signal names) can confuse logic if code assumes uniqueness.
- Study notes: Treat as reference data, not logic. If behavior seems wrong, regenerate from upstream scripts/headers instead of hand-editing.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zerrors_zos_s390x.go`
- Purpose: z/OS s390x constants, errno/signal definitions, and error/signal description tables for `unix`.
- Important symbols/configuration: Build tag `zos && s390x`; marked “Hand edited… TODO: auto-generate”; includes many Linux-compat constants and z/OS-specific errno ranges (e.g., `EDC5xxx/EDC8xxx` mappings).
- Dependencies: Package-local `Errno`/`Signal` types; other z/OS syscall wrappers relying on these constants.
- Integration role: Compatibility bridge so Linux-style unix APIs can compile against z/OS, with mapped semantics/messages.
- Risks: Hand-maintained file is drift-prone; several constants explicitly marked “Linux compatibility -- no zos semantics”; some error table entries have empty name/desc, reducing diagnosability.
- Study notes: Validate any semantic-critical constant against real z/OS docs before relying on Linux-equivalent behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zptrace_armnn_linux.go`
- Purpose: Generated ptrace register structs/get-set helpers for ARM and ARM64 Linux targets.
- Important symbols/configuration: Build tag `linux && (arm || arm64)`; `PtraceRegsArm`, `PtraceRegsArm64`; `PtraceGetRegs*`/`PtraceSetRegs*` using `PTRACE_GETREGS`/`PTRACE_SETREGS`.
- Dependencies: `ptracePtr`, ptrace constants, `unsafe`.
- Integration role: Arch-specific typed wrappers over generic ptrace syscall path.
- Risks: Strict struct layout dependency on kernel ABI; wrong target/process ABI can yield corrupted register views.
- Study notes: Use matching helper for traced binary architecture, not just host architecture assumptions.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zptrace_linux_arm64.go`
- Purpose: Generated ARM64 regset-based ptrace helpers.
- Important symbols/configuration: `PtraceGetRegSetArm64`/`PtraceSetRegSetArm64`; builds `Iovec` pointing at `PtraceRegsArm64`; uses `PTRACE_GETREGSET`/`PTRACE_SETREGSET`.
- Dependencies: `Iovec`, `ptracePtr`, `PtraceRegsArm64`, `unsafe`.
- Integration role: Alternative ptrace path for regset operations (more extensible than legacy GETREGS in some contexts).
- Risks: Caller must pass correct `addr` regset selector; incorrect iovec size/type breaks syscall contract.
- Study notes: Compare with `zptrace_armnn_linux.go` when debugging toolchain/kernel differences between GETREGS and GETREGSET behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zptrace_mipsnn_linux.go`
- Purpose: Generated ptrace register structs/get-set wrappers for MIPS/MIPS64 (big-endian variants).
- Important symbols/configuration: Build tag `linux && (mips || mips64)`; `PtraceRegsMips`, `PtraceRegsMips64`; both include GPRs + `Lo/Hi/Epc/Badvaddr/Status/Cause`.
- Dependencies: `ptracePtr`, ptrace constants, `unsafe`.
- Integration role: Typed register access for debuggers/tracers on MIPS Linux.
- Risks: MIPS ABI/endianness sensitivity; struct mismatch or wrong binary ABI assumption can misread critical control registers.
- Study notes: Near-duplicate with little-endian file; differences are mostly target selection, not struct shape.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zptrace_mipsnnle_linux.go`
- Purpose: Generated ptrace register structs/get-set wrappers for MIPSLE/MIPS64LE.
- Important symbols/configuration: Build tag `linux && (mipsle || mips64le)`; `PtraceRegsMipsle`, `PtraceRegsMips64le`; GET/SET helpers.
- Dependencies: `ptracePtr`, ptrace constants, `unsafe`.
- Integration role: Little-endian counterpart to MIPS ptrace support.
- Risks: Easy to mix up with big-endian helpers in cross-build scenarios; register interpretation bugs if tooling assumes wrong endianness.
- Study notes: Keep architecture suffixes straight when wiring cross-arch debugging features.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zptrace_x86_linux.go`
- Purpose: Generated ptrace register definitions/helpers for x86 (386 + amd64) Linux.
- Important symbols/configuration: Build tag `linux && (386 || amd64)`; `PtraceRegs386`, `PtraceRegsAmd64`; GET/SET helpers.
- Dependencies: `ptracePtr`, ptrace constants, `unsafe`.
- Integration role: Primary ptrace register interface for common x86 Linux debugging/tracing.
- Risks: Mixed 32/64-bit tracing scenarios can be subtle; field naming aliases (`Orig_eax`, `Orig_rax`) matter for syscall-tracing correctness.
- Study notes: Use the struct that matches traced task ABI; don’t infer from host alone in multi-arch/containerized debugging setups.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsymaddr_zos_s390x.s`
- Purpose: Generated z/OS s390x assembly helpers returning addresses of function variables.
- Important symbols/configuration: Build tag `zos && s390x`; many `TEXT ·get_*Addr` routines returning `&symbol` via `MOVD`.
- Dependencies: Go assembler ABI (`textflag.h`), corresponding Go-level function variables (e.g., `·openat`, `·EpollWait`).
- Integration role: Symbol-address plumbing for runtime fixups/dynamic syscall/function resolution on z/OS.
- Risks: Symbol name drift between Go and asm would fail linkage or runtime dispatch; highly platform/toolchain-specific.
- Study notes: This file is glue code; investigate paired Go loader/binder code to understand how returned addresses are consumed.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc.go`
- Purpose: Generated AIX/ppc syscall wrappers using cgo C function calls directly.
- Important symbols/configuration: Build tag `aix && ppc`; C preamble declares many libc/syscall-like functions; Go wrappers convert args/results and map `-1`+`er` to `err`.
- Dependencies: cgo (`import "C"`), `unsafe`, AIX libc symbols, package structs (`Stat_t`, `Rusage`, `Msghdr`, etc.).
- Integration role: Low-level syscall backend for 32-bit PowerPC AIX builds.
- Risks: Repeated `C.CString(path)` without visible frees in wrappers can imply C-heap leakage on path-taking calls; cgo overhead and ABI coupling are high.
- Study notes: Compare with ppc64 path (`BytePtrFromString` + `call*`) for cleaner string handling and clearer errno path.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64.go`
- Purpose: Generated high-level AIX/ppc64 syscall wrappers calling internal `call*` trampolines.
- Important symbols/configuration: Build tag `aix && ppc64`; path args use `BytePtrFromString`; errors mapped via `errnoErr`; wrappers cover FS/process/net/memory APIs.
- Dependencies: `unsafe`, package-local `call*` functions (provided by gc/gccgo backend files), unix type definitions.
- Integration role: Toolchain-neutral API layer shared by backend implementations.
- Risks: Any mismatch between wrapper signatures and backend trampoline ABI causes subtle runtime failures; broad surface makes regeneration consistency critical.
- Study notes: Read this with `zsyscall_aix_ppc64_gc.go` or `_gccgo.go` together; this file is mostly stable facade logic.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gc.go`
- Purpose: Generated AIX/ppc64 backend for Go gc toolchain using runtime syscall trampolines.
- Important symbols/configuration: Build tag `aix && ppc64 && gc`; `//go:cgo_import_dynamic` + `//go:linkname` to libc symbols; `syscall6`/`rawSyscall6` dispatch; huge `call*` trampoline set.
- Dependencies: Runtime support in `runtime/syscall_aix.go`, `unsafe`, dynamic libc symbol availability.
- Integration role: Implements the backend called by `zsyscall_aix_ppc64.go` without cgo per-call overhead.
- Risks: Fragile coupling to runtime internals/linkname conventions; wrong choice of `rawSyscall6` vs `syscall6` affects scheduler/signal semantics; large generated surface increases drift risk.
- Study notes: Treat as generated ABI glue. Debugging should focus on one failing `call*` path plus corresponding high-level wrapper.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go`
- Purpose: Generated AIX/ppc64 backend for gccgo using cgo-call trampolines.
- Important symbols/configuration: Build tag `aix && ppc64 && gccgo`; C declarations for libc entrypoints; each `call*` invokes C function then `syscall.GetErrno()`.
- Dependencies: cgo, `syscall` (`GetErrno`), `unsafe`, AIX libc.
- Integration role: Alternative backend satisfying same `call*` contract used by `zsyscall_aix_ppc64.go`.
- Risks: Depends on correct errno capture timing across cgo boundary; performance overhead vs gc trampoline backend; must stay signature-compatible with shared wrappers.
- Study notes: Useful for comparing toolchain-specific behavior when gc and gccgo differ on AIX syscall handling.

