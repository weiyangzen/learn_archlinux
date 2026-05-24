# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go

Source group: `group-037154-a3f9cfc2a95e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_solaris_amd64.go`
- Purpose: generated Solaris/amd64 constant and errno/signal catalog for `unix` package.
- Important symbols/configuration: massive constant blocks (`AF_*`, `SO_*`, `SIOC*`, `O_*`, `TCP_*`, etc.), `E*` `syscall.Errno` constants, `SIG*` `syscall.Signal` constants, plus `errorList`/`signalList`.
- Dependencies: only `syscall`; data is generated via `mkerrors.sh` + `cgo -godefs`.
- Integration role: compile-time OS ABI mapping so higher-level `x/sys/unix` APIs use correct Solaris numeric values and string descriptions.
- Risks: generated snapshot can drift from newer Solaris headers; aliases/duplicates (`EAGAIN`=`EWOULDBLOCK`, multiple signal aliases) can confuse manual comparisons.
- Study notes: treat as authoritative numeric map, not business logic; focus on how `errorList`/`signalList` feed errno/signal stringification.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_zos_s390x.go`
- Purpose: z/OS s390x constants/errors/signals map for `unix`.
- Important symbols/configuration: broad syscall/socket/fs constants, z/OS-specific errno set (`EDC5xxx`, `EIBMx...`, `EOFFLOADbox...`), `errorList`/`signalList`; header notes it is hand-edited and has `TODO: auto-generate`.
- Dependencies: package-local `Errno`/`Signal` types; no external imports.
- Integration role: enables Linux-like API surface in `x/sys/unix` on z/OS with platform-specific numeric translations.
- Risks: manual maintenance (not auto-generated) increases drift/typo risk; some table entries are intentionally blank name/desc.
- Study notes: many constants are compatibility shims (“for Linux compatibility -- no zos semantics”); verify behavior against z/OS docs before relying on Linux semantics.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zptrace_armnn_linux.go`
- Purpose: generated ptrace register structs/getters/setters for ARM and ARM64 binaries on Linux.
- Important symbols/configuration: `PtraceRegsArm`, `PtraceRegsArm64`, `PtraceGetRegs*`, `PtraceSetRegs*`; build tag `linux && (arm || arm64)`.
- Dependencies: `unsafe`, shared `ptracePtr`, `PTRACE_GETREGS`, `PTRACE_SETREGS`.
- Integration role: architecture-specific register ABI bridge used by debuggers/tracers built on `unix`.
- Risks: strict kernel-ABI layout dependency; wrong struct layout or kernel expectation breaks tracing silently.
- Study notes: this file handles both 32-bit ARM and 64-bit ARM register payloads in one generated unit.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zptrace_linux_arm64.go`
- Purpose: generated ARM64 regset ptrace helpers (`GETREGSET`/`SETREGSET` path).
- Important symbols/configuration: `PtraceGetRegSetArm64`, `PtraceSetRegSetArm64`, local `Iovec` wrapping `PtraceRegsArm64` with `unsafe.Sizeof`.
- Dependencies: `unsafe`, `Iovec`, `ptracePtr`, `PTRACE_GETREGSET`, `PTRACE_SETREGSET`.
- Integration role: supports regset-style ptrace operations where `addr` selects regset class (caller-provided).
- Risks: incorrect `addr` selector or mismatched regset struct causes `EINVAL`/bad reads; no runtime validation here.
- Study notes: complements `GETREGS/SETREGS`; regset path is generally more extensible across kernels.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zptrace_mipsnn_linux.go`
- Purpose: generated ptrace register support for MIPS and MIPS64 Linux.
- Important symbols/configuration: `PtraceRegsMips`, `PtraceRegsMips64`, `PtraceGetRegs*`, `PtraceSetRegs*`.
- Dependencies: `unsafe`, shared ptrace helpers/constants.
- Integration role: exposes MIPS register ABI for tracing/debugging through unified `unix` API.
- Risks: struct fields are numerically sensitive (`Regs`, `Lo`, `Hi`, `Epc`, etc.); ABI mismatch breaks correctness.
- Study notes: both 32/64 variants currently share 64-bit field widths in generated structs.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zptrace_mipsnnle_linux.go`
- Purpose: generated ptrace register support for little-endian MIPS (`mipsle`, `mips64le`).
- Important symbols/configuration: `PtraceRegsMipsle`, `PtraceRegsMips64le`, matching get/set helpers.
- Dependencies: `unsafe`, shared ptrace layer.
- Integration role: endian-specific companion to MIPS ptrace support so builds pick correct file by GOARCH.
- Risks: endian/ABI mistakes are hard to detect without live ptrace tests.
- Study notes: structure shape mirrors non-LE file; differentiation is by build tags/file suffix.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zptrace_x86_linux.go`
- Purpose: generated ptrace register support for x86 (`386` and `amd64`) Linux.
- Important symbols/configuration: `PtraceRegs386`, `PtraceRegsAmd64`, corresponding get/set wrappers.
- Dependencies: `unsafe`, shared ptrace primitives/constants.
- Integration role: core tracing register access on mainstream x86 Linux targets.
- Risks: mixed signed/unsigned field types and exact order must match kernel structs; any drift causes corrupted register views.
- Study notes: includes segment/base fields (`Fs_base`, `Gs_base`) and orig syscall registers (`Orig_eax`, `Orig_rax`) used in syscall tracing.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsymaddr_zos_s390x.s`
- Purpose: generated z/OS s390x assembly helpers that return addresses of function variables (symbol fix-up support).
- Important symbols/configuration: many `TEXT ·get_<Name>Addr` stubs, each `MOVD $·<Name>(SB), R8` then return pointer.
- Dependencies: Go assembler, `textflag.h`, symbols defined elsewhere in `unix` package.
- Integration role: plumbing for generated z/OS syscall indirection where function pointers are patched/resolved at runtime.
- Risks: symbol list must stay synchronized with generated syscall variable set; missing/misaligned names cause link/runtime failures.
- Study notes: zero logic beyond address exposure; this is linkage glue, not syscall behavior implementation.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc.go`
- Purpose: generated AIX/ppc syscall wrappers implemented through cgo C function calls.
- Important symbols/configuration: large C prototype block, Go wrappers for file/process/net/memory/sysinfo APIs, build tag `aix && ppc`.
- Dependencies: cgo (`import "C"`), `unsafe`, AIX libc symbols.
- Integration role: platform backend for `x/sys/unix` on 32-bit PowerPC AIX.
- Risks: wrappers create C strings via `C.CString` without visible `C.free` in this file (possible per-call C-heap leak unless handled externally); cgo call overhead; ABI/type-width sensitivity.
- Study notes: error handling pattern is mostly `if r0 == -1 && er != nil`; verify semantics for APIs where valid return can be `-1`-like sentinel.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64.go`
- Purpose: generated high-level AIX/ppc64 wrappers that call internal `call*` trampolines.
- Important symbols/configuration: uses `BytePtrFromString` (not `C.CString`), `errnoErr`, and `call...` helpers for all major syscalls.
- Dependencies: `unsafe`, helper functions/types generated in companion backend files.
- Integration role: common API layer for ppc64, independent of whether backend is gc (`syscall6`) or gccgo (cgo stubs).
- Risks: tightly coupled to signatures/semantics of `call*` helpers; mismatch across generated files breaks builds/runtime.
- Study notes: this file is the stable facade; backend choice is split by build tags (`gc` vs `gccgo`).

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gc.go`
- Purpose: generated gc-specific low-level syscall trampoline layer for AIX/ppc64.
- Important symbols/configuration: `//go:cgo_import_dynamic` bindings, `//go:linkname` variables, `syscall6/rawSyscall6` wrappers, `call*` functions for each libc symbol.
- Dependencies: runtime-provided `rawSyscall6`/`syscall6` (`runtime/syscall_aix.go`), `unsafe`, dynamic libc loader behavior.
- Integration role: concrete backend invoked by `zsyscall_aix_ppc64.go` when using the gc toolchain.
- Risks: highly ABI-fragile (argument count/order, raw vs non-raw syscall choice, symbol naming); generator drift can cause subtle corruption.
- Study notes: raw calls are used for some “simple” syscalls to reduce overhead/side effects; this split is intentional and generated.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go`
- Purpose: generated gccgo-specific low-level backend for AIX/ppc64, implemented with cgo C calls.
- Important symbols/configuration: C prototypes + `call*` functions returning `(uintptr, Errno)` via `syscall.GetErrno()`.
- Dependencies: cgo (`import "C"`), `syscall`, `unsafe`, AIX libc.
- Integration role: alternative backend matching the same `call*` interface used by `zsyscall_aix_ppc64.go`.
- Risks: correctness depends on errno capture discipline after each C call; cgo overhead and libc ABI assumptions remain.
- Study notes: contrasts with `*_gc.go` by avoiding `go:linkname/syscall6`; same logical surface, different invocation mechanism.

