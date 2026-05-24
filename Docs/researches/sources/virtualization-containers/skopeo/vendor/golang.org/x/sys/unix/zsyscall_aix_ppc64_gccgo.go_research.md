# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go

Source group: `group-037641-5e5a089e54f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_solaris_amd64.go`
- **Purpose:** Auto-generated Solaris/amd64 constant and table source for `x/sys/unix`; defines syscall-facing numeric ABI values plus errno/signal lookup tables.
- **Important symbols/config:**
  - Build tags: `amd64 && solaris`.
  - Massive constant surface: socket families (`AF_*`), ioctls (`SIOC*`, `BIOC*`), file flags (`O_*`), mmap/prot (`MAP_*`, `PROT_*`), signals, routing flags, etc.
  - `errorList` and `signalList` map numeric codes to names/descriptions.
- **Dependencies:** `syscall` package for typed `Errno`/`Signal`.
- **Integration role:** Core platform data used by higher-level `unix` APIs to produce correct Solaris behavior and readable error/signal strings.
- **Risks:** Regeneration drift vs actual Solaris headers can silently break ABI assumptions; hand edits are unsafe because file is generated.
- **Study notes:** Treat as ABI data, not logic. When debugging Solaris mismatches, compare generated values against current system headers and generator scripts.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_zos_s390x.go`
- **Purpose:** z/OS s390x constants/errors/signals for `unix` package; unlike most files, explicitly marked as hand-edited baseline from Linux variant.
- **Important symbols/config:**
  - Build tags: `zos && s390x`.
  - POSIX-ish plus z/OS-specific constants (`FSTYPE_*`, `MTM_*`, `EMVS*`, `EIBM*`).
  - `errorList` uses IBM EDC message IDs/descriptions; some entries intentionally blank.
- **Dependencies:** local `Errno`/`Signal` types in package `unix`.
- **Integration role:** Enables z/OS syscall wrappers and errno formatting to behave consistently with USS and IBM networking stacks.
- **Risks:** Hand-maintained constant file is prone to drift/incompleteness (explicit TODO to auto-generate); blank error-table descriptions reduce diagnostic quality.
- **Study notes:** Prioritize verifying z/OS-specific errno ranges and networking constants when porting Linux-oriented code paths.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zptrace_armnn_linux.go`
- **Purpose:** Generated ptrace register structs/helpers for Linux `arm` and `arm64` in one file.
- **Important symbols/config:**
  - Build tags: `linux && (arm || arm64)`.
  - `PtraceRegsArm`, `PtraceRegsArm64`.
  - `PtraceGetRegs*` / `PtraceSetRegs*` wrappers over `ptracePtr(PTRACE_GETREGS/SETREGS, ...)`.
- **Dependencies:** `unsafe`, shared internal `ptracePtr`, `PTRACE_*` constants.
- **Integration role:** Architecture-specific register marshaling for debuggers/tracers built on `unix`.
- **Risks:** Struct layout must exactly match kernel ABI; any field/order mismatch corrupts register I/O.
- **Study notes:** Different from regset API; this is classic GETREGS/SETREGS path.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zptrace_linux_arm64.go`
- **Purpose:** Generated Linux arm64 ptrace **regset** helpers using `iovec`.
- **Important symbols/config:**
  - `PtraceGetRegSetArm64`, `PtraceSetRegSetArm64`.
  - Uses `Iovec{Base, Len}` with `unsafe.Sizeof(*regs)`.
- **Dependencies:** `unsafe`, `Iovec`, `ptracePtr`, `PTRACE_GETREGSET/SETREGSET`.
- **Integration role:** Supports ptrace regset operations (addr selects register set, e.g. NT_PRSTATUS), complementary to GETREGS/SETREGS.
- **Risks:** Wrong `addr` selector or struct shape yields kernel errors or truncated state.
- **Study notes:** Use regset helpers when kernel/tooling expects `PTRACE_*REGSET` semantics.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zptrace_mipsnn_linux.go`
- **Purpose:** Generated ptrace register wrappers for Linux `mips`/`mips64`.
- **Important symbols/config:**
  - Build tags: `linux && (mips || mips64)`.
  - `PtraceRegsMips` and `PtraceRegsMips64` (same field schema).
- **Dependencies:** `unsafe`, shared ptrace internals/constants.
- **Integration role:** Enables register get/set on MIPS targets through uniform `unix` API.
- **Risks:** Endianness/ABI subtleties can still matter despite identical struct definitions here.
- **Study notes:** Compare with `mipsnnle` file for endianness-targeted build split.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zptrace_mipsnnle_linux.go`
- **Purpose:** Generated ptrace register wrappers for Linux little-endian MIPS variants.
- **Important symbols/config:**
  - Build tags: `linux && (mipsle || mips64le)`.
  - `PtraceRegsMipsle`, `PtraceRegsMips64le`.
- **Dependencies:** `unsafe`, shared ptrace helper path.
- **Integration role:** Same interface as MIPS big-endian file, selected by build tags for LE targets.
- **Risks:** Confusing BE/LE file selection during cross-compilation can produce wrong binary behavior.
- **Study notes:** Names differ mainly for build-time clarity; field layout mirrors other MIPS ptrace structs.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zptrace_x86_linux.go`
- **Purpose:** Generated ptrace register wrappers for Linux `386` and `amd64`.
- **Important symbols/config:**
  - Build tags: `linux && (386 || amd64)`.
  - `PtraceRegs386` (legacy 32-bit register set) and `PtraceRegsAmd64` (full 64-bit GPR/segment fields).
- **Dependencies:** `unsafe`, `ptracePtr`, `PTRACE_GETREGS/SETREGS`.
- **Integration role:** Key tracing/debugging register bridge for x86 container/host tooling.
- **Risks:** 32-bit vs 64-bit struct confusion can cause subtle debugging corruption.
- **Study notes:** Ensure caller selects matching struct for tracee architecture, not just host.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsymaddr_zos_s390x.s`
- **Purpose:** Generated z/OS s390x assembly trampolines returning addresses of function variables (symbol fixup support).
- **Important symbols/config:**
  - Build tags: `zos && s390x`.
  - Repeated `TEXT ·get_<Func>Addr` routines loading `·<Func>(SB)` into return slot.
- **Dependencies:** Go assembler, `textflag.h`, corresponding Go-level function variables (`accept4`, `openat2`, xattr funcs, epoll/inotify, namespace funcs, etc.).
- **Integration role:** Allows runtime/init code to obtain mutable function-variable addresses for syscall availability patching.
- **Risks:** Symbol mismatch between this asm and Go declarations breaks link or runtime patching.
- **Study notes:** This file is mechanical glue; behavior is defined by who consumes these addresses.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc.go`
- **Purpose:** Generated AIX/ppc syscall wrappers using cgo C function calls.
- **Important symbols/config:**
  - Build tags: `aix && ppc`.
  - Large C preamble declares libc/syscall signatures.
  - Go wrappers convert args and map `-1` + `er != nil` into `error`.
- **Dependencies:** cgo (`import "C"`), `unsafe`, AIX libc entry points.
- **Integration role:** Platform syscall backend for 32-bit PowerPC AIX builds.
- **Risks:** Many wrappers use `C.CString(path)` without visible `C.free`; likely per-call C-heap leak risk unless handled elsewhere/generated intentionally.
- **Study notes:** Compare with ppc64 implementation style (`BytePtrFromString` + call stubs) for memory-handling differences.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64.go`
- **Purpose:** Generated high-level AIX/ppc64 syscall wrappers calling internal `call*` stubs.
- **Important symbols/config:**
  - Build tags: `aix && ppc64`.
  - Uses `BytePtrFromString` and `errnoErr(e1)` conversion.
  - Exposes broad syscall surface (`Openat`, `Statx`, socket ops, mmap, poll, etc.).
- **Dependencies:** `unsafe`, helper stubs (`callopenat`, `callmmap64`, etc.) implemented in GC/GCCGO-specific files.
- **Integration role:** Common API layer decoupled from compiler-specific low-level calling mechanism.
- **Risks:** Correctness depends on matching signatures between wrappers and backend `call*` functions.
- **Study notes:** This is the central ppc64 wrapper layer; backend choice is via build tags (`gc` vs `gccgo`).

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gc.go`
- **Purpose:** Generated AIX/ppc64 **gc compiler** syscall backend with dynamic libc imports and raw syscall trampolines.
- **Important symbols/config:**
  - Build tags: `aix && ppc64 && gc`.
  - `//go:cgo_import_dynamic` + `//go:linkname` bind many libc symbols.
  - `syscall6`/`rawSyscall6` used to implement `call*` wrappers.
- **Dependencies:** runtime syscall support (`runtime/syscall_aix.go`), `unsafe`, linked libc objects.
- **Integration role:** Low-level execution engine for `zsyscall_aix_ppc64.go`.
- **Risks:** Extremely ABI-sensitive; wrong nargs/argument order causes hard-to-debug runtime failures.
- **Study notes:** Distinguish use of `rawSyscall6` (no scheduler interaction assumptions) vs `syscall6`.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_aix_ppc64_gccgo.go`
- **Purpose:** Generated AIX/ppc64 **gccgo compiler** backend; implements same `call*` symbols via direct cgo C calls.
- **Important symbols/config:**
  - Build tags: `aix && ppc64 && gccgo`.
  - C preamble declares libc funcs; each `call*` invokes `C.<func>` and reads `syscall.GetErrno()`.
- **Dependencies:** cgo, `syscall` errno getter, `unsafe`.
- **Integration role:** Alternative backend matching gc backend API so shared wrapper file remains unchanged.
- **Risks:** Divergence between gc/gccgo backends can create compiler-specific bugs; error capture via global errno must align with call boundaries.
- **Study notes:** Function-for-function parity with `*_gc.go` is the key maintenance requirement.

