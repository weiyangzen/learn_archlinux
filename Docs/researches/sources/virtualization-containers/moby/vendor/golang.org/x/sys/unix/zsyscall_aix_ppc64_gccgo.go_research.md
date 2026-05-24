# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go

Source group: `group-034311-24e37b99a9ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_solaris_amd64.go`
- **Purpose:** Generated Solaris/amd64 constant, errno, and signal catalog for `x/sys/unix`.
- **Important symbols/config:** Massive `const` block (socket/ioctl/fs/termios/protocol flags), `errorList`, `signalList`; build tag `amd64 && solaris`.
- **Dependencies:** `syscall` for `Errno`/`Signal` types.
- **Integration role:** Canonical numeric ABI mapping so higher-level unix wrappers compile/run correctly on Solaris.
- **Risks:** Generated snapshot can drift from newer Solaris headers; duplicate aliases (`EWOULDBLOCK == EAGAIN`, etc.) must be handled consistently by callers.
- **Study notes:** Treat as data table, not logic; when debugging Solaris behavior, verify constants here against OS headers and generation scripts.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_zos_s390x.go`
- **Purpose:** z/OS s390x constant/errno/signal definitions plus lookup tables.
- **Important symbols/config:** Large `const` sets for fs/net/process APIs, `errorList`, `signalList`; build tag `zos && s390x`; comment says **hand edited** with `TODO: auto-generate`.
- **Dependencies:** Package-local `Errno`/`Signal` types.
- **Integration role:** Enables Linux-like unix API surface on z/OS with z/OS-specific numeric mappings.
- **Risks:** Manual maintenance increases divergence risk from true platform ABI; table entries include blanks/aliases and non-POSIX z/OS-specific errors.
- **Study notes:** Pay extra attention to nonstandard errno ranges (1000+, 1100+) and compatibility constants marked “Linux compatibility -- no zos semantics”.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zptrace_armnn_linux.go`
- **Purpose:** Generated ptrace register structs/get/set helpers for ARM and ARM64 binaries.
- **Important symbols/config:** `PtraceRegsArm`, `PtraceRegsArm64`, `PtraceGetRegs*`, `PtraceSetRegs*`; build tag `linux && (arm || arm64)`.
- **Dependencies:** `unsafe`, internal `ptracePtr`, ptrace constants (`PTRACE_GETREGS`, `PTRACE_SETREGS`).
- **Integration role:** Architecture-specific register marshalling for debuggers/tracers.
- **Risks:** Struct layout must exactly match kernel ABI; mismatch corrupts register reads/writes.
- **Study notes:** This file handles legacy GETREGS/SETREGS path; compare with regset APIs for newer kernels.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zptrace_linux_arm64.go`
- **Purpose:** ARM64 ptrace regset helpers using `PTRACE_GETREGSET/SETREGSET`.
- **Important symbols/config:** `PtraceGetRegSetArm64`, `PtraceSetRegSetArm64`, `Iovec` sizing with `unsafe.Sizeof`.
- **Dependencies:** `unsafe`, `Iovec`, `ptracePtr`.
- **Integration role:** Modern ARM64 register access path (addr typically identifies regset kind).
- **Risks:** Caller must pass correct `addr` regset selector; wrong selector/size causes kernel errors.
- **Study notes:** Complements `zptrace_armnn_linux.go`; use regset path when kernel/tooling expects NT_* sets.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zptrace_mipsnn_linux.go`
- **Purpose:** Generated ptrace register structs/get/set for MIPS and MIPS64 (big-endian variants).
- **Important symbols/config:** `PtraceRegsMips`, `PtraceRegsMips64`, shared register fields (`Regs`, `Lo`, `Hi`, `Epc`, etc.); build tag `linux && (mips || mips64)`.
- **Dependencies:** `unsafe`, `ptracePtr`.
- **Integration role:** ABI bridge for MIPS tracing.
- **Risks:** Endianness/ABI assumptions are architecture-specific; misuse across LE/BE variants will fail subtly.
- **Study notes:** Compare with `mipsnnle` file for little-endian targets.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zptrace_mipsnnle_linux.go`
- **Purpose:** Generated ptrace register structs/get/set for MIPSLE and MIPS64LE.
- **Important symbols/config:** `PtraceRegsMipsle`, `PtraceRegsMips64le`; build tag `linux && (mipsle || mips64le)`.
- **Dependencies:** `unsafe`, `ptracePtr`.
- **Integration role:** Little-endian MIPS ptrace ABI support.
- **Risks:** Same struct shape as BE file but different target ABI context; cross-target confusion is easy.
- **Study notes:** Keep endian-specific files paired during reviews/upgrades.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zptrace_x86_linux.go`
- **Purpose:** Generated ptrace register structs/get/set for 386 and amd64.
- **Important symbols/config:** `PtraceRegs386`, `PtraceRegsAmd64`, `PtraceGetRegs*`, `PtraceSetRegs*`; build tag `linux && (386 || amd64)`.
- **Dependencies:** `unsafe`, `ptracePtr`.
- **Integration role:** Core x86 tracing register access.
- **Risks:** Field order is ABI-critical (especially segment/base registers on amd64).
- **Study notes:** Useful reference for register naming conventions in Go tracer code.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsymaddr_zos_s390x.s`
- **Purpose:** Generated z/OS s390x assembly helpers returning addresses of syscall-function variables for runtime fix-up.
- **Important symbols/config:** Repeated `TEXT ·get_*Addr` functions returning `&·Symbol(SB)`; build tag `zos && s390x`.
- **Dependencies:** Go assembler (`textflag.h`), symbol names defined in Go sources.
- **Integration role:** Supports indirection/dynamic binding of syscall entrypoints on z/OS.
- **Risks:** Symbol rename/removal in Go files breaks address getters; large generated set is brittle to manual edits.
- **Study notes:** This is plumbing for syscall dispatch bootstrap, not syscall behavior itself.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc.go`
- **Purpose:** Generated AIX/ppc syscall wrappers via cgo C prototypes and direct `C.*` calls.
- **Important symbols/config:** Huge wrapper set (`Open`, `Fchownat`, `recvmsg`, `mmap`, etc.); build tag `aix && ppc`.
- **Dependencies:** cgo (`import "C"`), `unsafe`, C libc/syscall symbols.
- **Integration role:** Primary Unix API implementation path on 32-bit AIX PPC.
- **Risks:** Path wrappers use `C.CString(...)` without visible `C.free`, implying potential C-heap leaks on repeated string-based calls.
- **Study notes:** Compare with ppc64 non-cgo-string path (`BytePtrFromString`) for memory-lifetime differences.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64.go`
- **Purpose:** Generated high-level syscall wrappers for AIX/ppc64 using internal `call*` trampolines.
- **Important symbols/config:** `call...`-backed wrappers, `errnoErr` mapping, `BytePtrFromString` for path arguments; build tag `aix && ppc64`.
- **Dependencies:** `unsafe`, lower-level `call*` functions from companion gc/gccgo files.
- **Integration role:** Common ppc64 API layer independent of backend implementation mechanism.
- **Risks:** Correctness depends on matching signatures between wrapper and `call*` backend; mismatches can cause hard-to-debug ABI faults.
- **Study notes:** This is the stable facade; backend split is by compiler (`gc` vs `gccgo`).

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gc.go`
- **Purpose:** gc-specific AIX/ppc64 syscall backend: dynamic libc symbol imports + raw syscall trampolines.
- **Important symbols/config:** `//go:cgo_import_dynamic`, `//go:linkname`, `libc_*` vars, `syscall6/rawSyscall6`, many `call*` functions; build tag `aix && ppc64 && gc`.
- **Dependencies:** Go runtime syscall stubs (`runtime/syscall_aix.go`), `unsafe`.
- **Integration role:** Low-level execution engine used by `zsyscall_aix_ppc64.go` on gc toolchain.
- **Risks:** Extremely ABI-sensitive; incorrect nargs/order or wrong raw-vs-nonraw syscall choice impacts signal/preemption/error behavior.
- **Study notes:** Distinguish `rawSyscall6` usage (no runtime wrappers) from `syscall6` usage for blocking-safe calls.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go`
- **Purpose:** gccgo-specific AIX/ppc64 backend implementing `call*` via cgo `C.*` plus `syscall.GetErrno`.
- **Important symbols/config:** Large C prototype block and mirrored `call*` functions; build tag `aix && ppc64 && gccgo`.
- **Dependencies:** cgo (`import "C"`), `syscall.GetErrno`, `unsafe`.
- **Integration role:** Alternative backend so the same higher-level wrappers work under gccgo.
- **Risks:** Error capture via global errno is sensitive to call boundaries; any added calls between syscall and `GetErrno` would corrupt errors.
- **Study notes:** Functional parity target with gc backend; differences are implementation mechanics, not API surface.

