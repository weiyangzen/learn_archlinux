# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go

Source group: `group-028106-e78447a5a744`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/.gitignore`
- **Purpose:** Ignore local/generated test artifacts in this vendored package.
- **Important symbols/config:** `_obj/`, `unix.test`.
- **Integration role:** Keeps repo/vendor tree clean during local builds/tests.
- **Risks/study notes:** Minimal; only affects VCS hygiene.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/README.md`
- **Purpose:** Authoritative guide for generating `x/sys/unix` syscall/types/constants files.
- **Important symbols/config:** Old vs new build systems (`mkall.sh`, Docker for Linux), generators (`mksyscall`, `mksysnum`, `mkerrors`, `mkpost`, `mkmerge`), generated `z*` files.
- **Dependencies/integration:** Depends on Go, bash, Docker (Linux path), OS headers/kernel sources.
- **Risks/study notes:** Generation is OS/arch/version sensitive; mismatched headers or wrong environment can silently produce incompatible constants/types.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/affinity_linux.go`
- **Purpose:** Linux CPU-affinity APIs and bitmask helpers.
- **Important symbols/config:** `CPUSet` (fixed, max 1023 CPUs), `CPUSetDynamic`/`NewCPUSet`, `SchedGetaffinity*`, `SchedSetaffinity*`, shared mask helpers/count via `bits.OnesCount64`.
- **Dependencies/integration:** Uses raw syscalls (`SYS_SCHED_*`, `RawSyscall`), `unsafe` for pointer/size passing.
- **Risks/study notes:** Fixed `CPUSet` truncation risk on large-CPU systems; dynamic variant is safer. Out-of-range `Set/Clear` are no-ops, which can hide mistakes.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/aliases.go`
- **Purpose:** Re-export selected `syscall` types under `unix`.
- **Important symbols/config:** Type aliases for `Signal`, `Errno`, `SysProcAttr`; build-tagged for Unix-like OSes.
- **Dependencies/integration:** Tight API compatibility bridge to stdlib `syscall`.
- **Risks/study notes:** Alias behavior tracks stdlib type definitions.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_aix_ppc64.s`
- **Purpose:** AIX/ppc64 assembly trampoline wrappers.
- **Important symbols/config:** `syscall6`, `rawSyscall6` just `JMP` to `syscall` package impl.
- **Dependencies/integration:** Relies on runtime/syscall AIX implementation.
- **Risks/study notes:** ABI coupling to Go runtime/syscall symbols.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_bsd_386.s`
- **Purpose:** BSD/i386 syscall trampoline layer.
- **Important symbols/config:** `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6` forward to `syscall`.
- **Dependencies/integration:** Runtime may special-case these entrypoints.
- **Risks/study notes:** Architecture-specific frame sizes must match ABI.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_bsd_amd64.s`
- **Purpose:** BSD/amd64 syscall trampolines.
- **Important symbols/config:** Same forwarding pattern as other BSD asm files.
- **Dependencies/integration:** Depends on `syscall` package implementations.
- **Risks/study notes:** Wrong stack frame declarations would break calls across Go versions/ABIs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_bsd_arm.s`
- **Purpose:** BSD/arm syscall trampolines.
- **Important symbols/config:** Uses branch instruction (`B`) to forward.
- **Dependencies/integration:** Delegates syscall mechanics to stdlib/runtime.
- **Risks/study notes:** Instruction-level ABI correctness is critical.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_bsd_arm64.s`
- **Purpose:** BSD/arm64 syscall trampolines.
- **Important symbols/config:** Forwarders for normal/raw syscall variants.
- **Dependencies/integration:** Calls into `syscall` symbols.
- **Risks/study notes:** Mostly stable shim; low logic risk.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_bsd_ppc64.s`
- **Purpose:** BSD/ppc64 syscall trampoline wrappers.
- **Important symbols/config:** Forward-only stubs.
- **Dependencies/integration:** Runtime/syscall-provided implementations.
- **Risks/study notes:** Build-tag/arch coverage correctness matters.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_bsd_riscv64.s`
- **Purpose:** BSD/riscv64 syscall trampolines.
- **Important symbols/config:** Standard `Syscall*`/`RawSyscall*` forwarding.
- **Dependencies/integration:** Uses `syscall` package routines.
- **Risks/study notes:** Same ABI-coupling considerations.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_386.s`
- **Purpose:** Linux/386 syscall entrypoints; includes local no-error variants.
- **Important symbols/config:** `INVOKE_SYSCALL` via `int $0x80`, `SyscallNoError`, `RawSyscallNoError`, `socketcall/rawsocketcall/seek` forwarders.
- **Dependencies/integration:** Uses `runtime·entersyscall/exitsyscall`; rest delegates to `syscall`.
- **Risks/study notes:** Manual register setup is fragile; wrong convention causes silent corruption.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_amd64.s`
- **Purpose:** Linux/amd64 syscall entrypoints with no-error helpers.
- **Important symbols/config:** Manual `SYSCALL` path in `SyscallNoError`/`RawSyscallNoError`; other wrappers jump to stdlib.
- **Dependencies/integration:** Runtime scheduler hooks for non-raw paths.
- **Risks/study notes:** Register mapping must follow Linux syscall ABI (`DI/SI/DX/R10/R8/R9`).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_arm.s`
- **Purpose:** Linux/arm syscall wrappers.
- **Important symbols/config:** `SWI $0` syscall mechanism; no-error and raw variants.
- **Dependencies/integration:** Runtime enter/exit syscall integration.
- **Risks/study notes:** ARM calling convention/zeroed extra args are easy regression points.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_arm64.s`
- **Purpose:** Linux/arm64 syscall wrappers.
- **Important symbols/config:** `SVC`, trap in `R8`, explicit no-error helpers.
- **Dependencies/integration:** Hooks into runtime for scheduler-aware wrappers.
- **Risks/study notes:** Correct return register handling (`R0`,`R1`) required.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_loong64.s`
- **Purpose:** Linux/loong64 syscall wrappers.
- **Important symbols/config:** `SYSCALL` with manual register setup for no-error/raw no-error.
- **Dependencies/integration:** Runtime enter/exit around scheduler-aware path.
- **Risks/study notes:** Explicitly sets `r2` return to zero in comments; behavior assumptions are arch-specific.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_mips64x.s`
- **Purpose:** Linux/mips64(+le) syscall wrappers.
- **Important symbols/config:** Manual no-error/raw-no-error using `R2` trap, returns in `R2/R3`.
- **Dependencies/integration:** Delegates most calls to `syscall`.
- **Risks/study notes:** MIPS register conventions must stay exact.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_mipsx.s`
- **Purpose:** Linux/mips32(+le) syscall wrappers.
- **Important symbols/config:** Includes `Syscall9` trampoline plus no-error/raw-no-error custom bodies.
- **Dependencies/integration:** Runtime scheduler hooks on non-raw no-error.
- **Risks/study notes:** 32-bit argument/register truncation hazards.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_ppc64x.s`
- **Purpose:** Linux/ppc64 syscall no-error wrappers.
- **Important symbols/config:** Only defines `SyscallNoError` and `RawSyscallNoError`.
- **Dependencies/integration:** Uses `SYSCALL R9`.
- **Risks/study notes:** Fewer wrappers here implies reliance on external implementations for standard syscall paths.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_riscv64.s`
- **Purpose:** Linux/riscv64 syscall wrappers.
- **Important symbols/config:** `ECALL` path for no-error/raw-no-error; others jump to `syscall`.
- **Dependencies/integration:** Runtime enter/exit around scheduler-aware no-error.
- **Risks/study notes:** Trap number in `A7`, returns in `A0/A1`.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_linux_s390x.s`
- **Purpose:** Linux/s390x syscall wrappers.
- **Important symbols/config:** Branch form (`BR`) jump wrappers + manual no-error/raw-no-error.
- **Dependencies/integration:** Runtime hooks for managed syscall path.
- **Risks/study notes:** Explicit zeroing of argument regs before syscall; architecture-specific correctness required.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_openbsd_mips64.s`
- **Purpose:** OpenBSD/mips64 syscall trampoline wrappers.
- **Important symbols/config:** Standard jump-only wrappers including `Syscall9`.
- **Dependencies/integration:** Delegates execution to stdlib syscall.
- **Risks/study notes:** Mostly ABI shim.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_solaris_amd64.s`
- **Purpose:** Solaris/amd64 syscall trampoline wrappers for sysv calls.
- **Important symbols/config:** `sysvicall6`, `rawSysvicall6` forwarders.
- **Dependencies/integration:** Runtime/syscall Solaris implementation owns logic.
- **Risks/study notes:** Symbol availability in runtime/syscall is a hard dependency.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/asm_zos_s390x.s`
- **Purpose:** Core z/OS s390x assembly interop layer (LE runtime, SVC LOAD/DELETE, errno/err2, safe pointer probing/loading, BPX/LE calls).
- **Important symbols/config:** `initZosLibVec`, `clearErrno`, `svcCall`, `svcLoad/svcUnload`, `CallLeFuncWithErr`, `CallLeFuncWithPtrReturn`, `ptrtest`, `safeload`; many PSA/LCA/CAA offsets and function descriptor constants.
- **Dependencies/integration:** Tightly coupled to z/OS LE internals and Go runtime stack/g handling.
- **Risks/study notes:** Highest fragility area: hardcoded offsets/opcodes, manual stack switching, and pointer trap shunts can break across runtime/OS ABI shifts.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/auxv.go`
- **Purpose:** Exposes ELF auxiliary vector via runtime hook (Go 1.21+).
- **Important symbols/config:** `runtime_getAuxv` linkname; `Auxv() ([][2]uintptr, error)` with copy-out semantics.
- **Dependencies/integration:** Depends on runtime-provided auxv and `unsafe.Slice`.
- **Risks/study notes:** Returns `ENOENT`/`EINVAL` for missing/odd vector; caller must treat as environment-dependent availability.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/auxv_unsupported.go`
- **Purpose:** Fallback when Go <1.21.
- **Important symbols/config:** `Auxv` returns `ENOTSUP`.
- **Dependencies/integration:** Build-tag-gated compatibility stub.
- **Risks/study notes:** Callers need feature detection.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/bluetooth_linux.go`
- **Purpose:** Linux Bluetooth protocol/channel/socket-level constants.
- **Important symbols/config:** `BTPROTO_*`, `HCI_CHANNEL_*`, `SOL_*` values.
- **Dependencies/integration:** Used by socket creation/options APIs in this package/user code.
- **Risks/study notes:** Constant drift with kernel headers is possible in older vendored versions.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/bpxsvc_zos.go`
- **Purpose:** Go wrappers for z/OS BPX service calls (open/stat/chattr/getthent/ptrace/quiesce etc.) plus large z/OS constant/struct mappings.
- **Important symbols/config:** `bpxcall`, EBCDIC converters `A2e/E2a`, `Bpxystat_t`, `Bpxyatt_t`, `Pgtha`, `BpxOpen/BpxFileStat/...`, `ZosJobname`, `Bpx4ptr`, extensive `PT_*`.
- **Dependencies/integration:** Depends on assembly `bpxcall` and conversion routines; heavy `unsafe.Pointer` plist marshaling.
- **Risks/study notes:** Packed-struct size/alignment assumptions (e.g., 26-byte `Pgtha`) and charset conversion handling are key correctness hotspots.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/bpxsvc_zos.s`
- **Purpose:** z/OS assembly for BPX plist call and ASCII/EBCDIC conversion tables.
- **Important symbols/config:** `bpxcall`, `A2e`, `E2a`, translation tables, low-level vector lookup.
- **Dependencies/integration:** Called from `bpxsvc_zos.go`; depends on z/OS calling conventions/opcodes.
- **Risks/study notes:** Table correctness and instruction encoding directly affect all z/OS pathname/data operations.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/cap_freebsd.go`
- **Purpose:** FreeBSD Capsicum rights manipulation helpers in Go.
- **Important symbols/config:** `CapRightsSet/Clear/IsSet/Init/Limit/Get`, version/index helpers (`caprver`, `capidxbit`, `bit2idx`), version constants.
- **Dependencies/integration:** Wraps/validates around generated `CapRights` type and underlying syscalls.
- **Risks/study notes:** Version/index mismatch checks are strict; callers can hit errors if constants/types drift.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/constants.go`
- **Purpose:** Cross-Unix access mode constants.
- **Important symbols/config:** `R_OK`, `W_OK`, `X_OK`.
- **Dependencies/integration:** Shared by access-related wrappers.
- **Risks/study notes:** Low risk.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_aix_ppc.go`
- **Purpose:** AIX/ppc device major/minor encoding helpers.
- **Important symbols/config:** `Major`, `Minor`, `Mkdev` bit layout (16/16 split).
- **Dependencies/integration:** Used with stat device IDs.
- **Risks/study notes:** Comments say “Linux device number” though file is AIX-specific; semantic confusion risk for readers.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_aix_ppc64.go`
- **Purpose:** AIX/ppc64 device ID encoding helpers.
- **Important symbols/config:** 30-bit major extraction, 32-bit minor, `DEVNO64` high-bit marker.
- **Dependencies/integration:** Device ID conversions for AIX 64-bit.
- **Risks/study notes:** Bitmask constants are non-obvious; easy to regress without tests.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_darwin.go`
- **Purpose:** Darwin `dev_t` major/minor encode/decode.
- **Important symbols/config:** major in high 8 bits, minor low 24 bits.
- **Dependencies/integration:** Stat/device node helpers.
- **Risks/study notes:** OS-specific format; not portable across files.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_dragonfly.go`
- **Purpose:** DragonFlyBSD device ID helpers.
- **Important symbols/config:** major at bits 8..15; minor cookie layout.
- **Dependencies/integration:** Device metadata conversion.
- **Risks/study notes:** “minor as cookie” behavior differs from index-like schemes.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_freebsd.go`
- **Purpose:** FreeBSD device ID helpers.
- **Important symbols/config:** Same cookie-style pattern as DragonFly.
- **Dependencies/integration:** Used by stat/device operations.
- **Risks/study notes:** OS-specific layout.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_linux.go`
- **Purpose:** Linux/glibc-compatible 64-bit `dev_t` encode/decode.
- **Important symbols/config:** Split bitfields for major/minor high/low parts in `Major/Minor/Mkdev`.
- **Dependencies/integration:** Core for translating `Stat_t.Rdev` / `Mknod` values.
- **Risks/study notes:** Bit math must stay exact; subtle errors cause wrong device node mapping.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_netbsd.go`
- **Purpose:** NetBSD device ID helpers.
- **Important symbols/config:** 12-bit major, split minor.
- **Dependencies/integration:** Stat/device conversions.
- **Risks/study notes:** Layout differs from other BSDs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_openbsd.go`
- **Purpose:** OpenBSD device ID helpers.
- **Important symbols/config:** 8-bit major with minor split across low/high fields.
- **Dependencies/integration:** Device metadata handling.
- **Risks/study notes:** Easy cross-OS confusion.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dev_zos.go`
- **Purpose:** z/OS device ID helpers.
- **Important symbols/config:** simple 16-bit major + 16-bit minor.
- **Dependencies/integration:** z/OS stat/device wrappers.
- **Risks/study notes:** Limited width compared to Linux-style encodings.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/dirent.go`
- **Purpose:** Portable directory-entry parsing utilities.
- **Important symbols/config:** `readInt` endian-aware helpers, `ParseDirent`.
- **Dependencies/integration:** Consumed by `ReadDirent/Getdents/Getdirentries` paths and OS-specific dirent field extractors.
- **Risks/study notes:** Unsafe offset assumptions rely on generated `Dirent` layout; malformed buffers guarded but partial parse returns are possible.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/endian_big.go`
- **Purpose:** Compile-time endianness flag for big-endian arches.
- **Important symbols/config:** `const isBigEndian = true`.
- **Dependencies/integration:** Used by generic binary parsers (e.g., dirent reads).
- **Risks/study notes:** Build-tag coverage must stay accurate for new arches.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/endian_little.go`
- **Purpose:** Compile-time endianness flag for little-endian arches.
- **Important symbols/config:** `const isBigEndian = false`.
- **Dependencies/integration:** Paired with `endian_big.go`.
- **Risks/study notes:** Same build-tag accuracy concern.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/env_unix.go`
- **Purpose:** Environment variable wrappers.
- **Important symbols/config:** `Getenv/Setenv/Clearenv/Environ/Unsetenv`.
- **Dependencies/integration:** Direct passthrough to stdlib `syscall`.
- **Risks/study notes:** Low logic risk; follows syscall package semantics.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/fcntl.go`
- **Purpose:** Common `fcntl` helpers for dragonfly/freebsd/linux/netbsd.
- **Important symbols/config:** `fcntl64Syscall` (overrideable), `FcntlInt`, `FcntlFlock`.
- **Dependencies/integration:** Uses `Syscall` and platform constants (`SYS_FCNTL`/`SYS_FCNTL64`).
- **Risks/study notes:** Wrong syscall number on 32-bit Linux would corrupt flock behavior; guarded by init override file.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/fcntl_darwin.go`
- **Purpose:** Darwin `fcntl` helpers, including preallocation.
- **Important symbols/config:** `FcntlInt`, `FcntlFlock`, `FcntlFstore`.
- **Dependencies/integration:** Uses local `fcntl` wrapper and `unsafe` pointer casts.
- **Risks/study notes:** Pointer-to-int casts rely on ABI width.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/fcntl_linux_32bit.go`
- **Purpose:** 32-bit Linux fixup for flock-compatible `fcntl` syscall number.
- **Important symbols/config:** `init()` sets `fcntl64Syscall = SYS_FCNTL64`.
- **Dependencies/integration:** Overrides shared `fcntl.go` behavior.
- **Risks/study notes:** Critical for correct lock struct width on 32-bit platforms.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/fdset.go`
- **Purpose:** Utility methods for `FdSet` bit operations.
- **Important symbols/config:** `Set`, `Clear`, `IsSet`, `Zero` using `NFDBITS`.
- **Dependencies/integration:** Used with `Select/Pselect`.
- **Risks/study notes:** No bounds checks on `fd`; caller must provide valid range.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/gccgo.go`
- **Purpose:** `gccgo` fallback syscall implementations in Go.
- **Important symbols/config:** `realSyscall*` externs, scheduler-aware `Syscall*` and raw variants.
- **Dependencies/integration:** Paired with C bridge (`gccgo_c.c`), stdlib `syscall.Entersyscall/Exitsyscall`.
- **Risks/study notes:** Vararg syscall invocation correctness depends on C bridge.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/gccgo_c.c`
- **Purpose:** C bridge enabling varargs `syscall(2)` for gccgo builds.
- **Important symbols/config:** `gccgoRealSyscall`, `gccgoRealSyscallNoError`, `struct ret`, symbol mangling via `GOPKGPATH`.
- **Dependencies/integration:** Called by Go wrappers in `gccgo.go`.
- **Risks/study notes:** ABI/symbol-name coupling to gccgo toolchain.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/gccgo_linux_amd64.go`
- **Purpose:** gccgo-specific `gettimeofday` binding for linux/amd64.
- **Important symbols/config:** `realGettimeofday` extern, `gettimeofday` wrapper using `syscall.GetErrno`.
- **Dependencies/integration:** Supplements gccgo syscall support for time calls.
- **Risks/study notes:** Negative return/error mapping must match C ABI.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ifreq_linux.go`
- **Purpose:** Type-safe Linux `ifreq` wrapper around union-heavy struct.
- **Important symbols/config:** `Ifreq`, `NewIfreq`, `Inet4Addr`/`SetInet4Addr`, `Uint16/Uint32` setters/getters, internal `ifreqData` pointer-carrying mirror.
- **Dependencies/integration:** Used by ioctl helpers (`ioctl_linux.go`) for network device operations.
- **Risks/study notes:** Heavy `unsafe` layout assumptions; clear-before-set prevents stale union garbage.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ioctl_linux.go`
- **Purpose:** Large Linux ioctl helper surface for RTC, ethtool, PTP, watchdog, cloning/dedupe, HID, loop/KCM, ifreq, etc.
- **Important symbols/config:** `IoctlRetInt`, `IoctlGet/Set*` families, `FdToClockID`, `FileDedupeRange` marshaling to raw packed buffer.
- **Dependencies/integration:** Uses `ioctl/ioctlPtr`, `Ifreq` helpers, many generated structs/constants.
- **Risks/study notes:** Pointer/packed-buffer construction is error-prone; dedupe helper does manual offset math and in-place output unmarshaling.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ioctl_signed.go`
- **Purpose:** ioctl helper signatures for OSes where request type is signed int (`aix`, `solaris`).
- **Important symbols/config:** `IoctlSetInt`, pointer-int/string/termios/winsize get/set wrappers.
- **Dependencies/integration:** Delegates to internal `ioctl`/`ioctlPtr`.
- **Risks/study notes:** Request type split avoids API mismatch across OS families.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ioctl_unsigned.go`
- **Purpose:** ioctl helper signatures where request type is unsigned (`darwin`, BSD, Linux, etc.).
- **Important symbols/config:** Same helper shape as signed version but `req uint`.
- **Dependencies/integration:** Shared user-facing ioctl convenience layer.
- **Risks/study notes:** Prevents accidental signed/unsigned truncation issues.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ioctl_zos.go`
- **Purpose:** z/OS-specific ioctl helpers and termios compatibility behavior.
- **Important symbols/config:** `IoctlSet/Get*`; `IoctlSetTermios`/`IoctlGetTermios` restrict request set and route to `Tcsetattr/Tcgetattr`.
- **Dependencies/integration:** Uses runtime `KeepAlive` for pointer safety.
- **Risks/study notes:** Returns `ENOSYS` for unsupported request codes; behavior differs from generic ioctl wrappers.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/mkall.sh`
- **Purpose:** Main codegen orchestrator for syscall/types/errors/sysnum/sysctl/asm.
- **Important symbols/config:** `-n` dry-run, Linux Docker path, large `GOOS_GOARCH` case matrix, special AIX/illumos handling.
- **Dependencies/integration:** Invokes Go generator programs + `mkerrors.sh` + `gofmt`.
- **Risks/study notes:** Environment-sensitive script; wrong GOOS/GOARCH or stale URLs/header bases produce incorrect generated files.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/mkerrors.sh`
- **Purpose:** Generates constants/error/signal tables from C headers via preprocessor + cgo.
- **Important symbols/config:** Per-OS include blocks, massive awk filters, Linux Docker build guard, emits constants and `errorList`/`signalList`.
- **Dependencies/integration:** Requires compiler toolchain, cgo, OS headers; feeds `zerrors_*`.
- **Risks/study notes:** Regex-based filtering is brittle; header changes can unexpectedly add/drop constants.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/mmap_nomremap.go`
- **Purpose:** Mapper initialization for OSes without `mremap`.
- **Important symbols/config:** package-level `mapper` as `mmapper{active map, mmap, munmap}`.
- **Dependencies/integration:** Used by mmap APIs in package.
- **Risks/study notes:** Only tracks active mappings; remap unsupported on these OSes.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/mremap.go`
- **Purpose:** Linux/NetBSD `mremap` support with mapping bookkeeping.
- **Important symbols/config:** `mremapMmapper`, `Mremap`, `MremapPtr`, map keyed by end-pointer, checks for contiguous/capacity/full-slice invariants.
- **Dependencies/integration:** Extends shared `mmapper` with syscall-backed `mremap`.
- **Risks/study notes:** Strict preconditions reject many slices; active-map integrity is central to safety.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/pagesize_unix.go`
- **Purpose:** Unix page-size accessor.
- **Important symbols/config:** `Getpagesize()` passthrough to `syscall.Getpagesize`.
- **Dependencies/integration:** Utility for mmap/buffer sizing code.
- **Risks/study notes:** Minimal.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/pledge_openbsd.go`
- **Purpose:** OpenBSD `pledge(2)` wrappers and runtime availability check.
- **Important symbols/config:** `Pledge`, `PledgePromises`, `PledgeExecpromises`, `majmin` parser via `Uname`, minimum version gate (>=6.4).
- **Dependencies/integration:** Uses byte-pointer conversion helpers and generated syscall stub `pledge`.
- **Risks/study notes:** Version parsing assumes release string shape (`x.y` positions), which is brittle if format changes.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ptrace_darwin.go`
- **Purpose:** Darwin ptrace implementation wrapper.
- **Important symbols/config:** `ptrace` delegates to `ptrace1`.
- **Dependencies/integration:** Used by higher-level ptrace helpers.
- **Risks/study notes:** Excluded on iOS for policy reasons.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ptrace_ios.go`
- **Purpose:** iOS ptrace stub.
- **Important symbols/config:** always returns `ENOTSUP`.
- **Dependencies/integration:** Keeps API compile-compatible on iOS.
- **Risks/study notes:** Callers must handle unsupported platform behavior.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/race.go`
- **Purpose:** Race-detector hooks for supported OSes when `-race`.
- **Important symbols/config:** `raceenabled=true`, wrappers around `runtime.Race*`.
- **Dependencies/integration:** Used by I/O helpers to annotate memory synchronization.
- **Risks/study notes:** Build-tag controlled; behavior differs from non-race builds.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/race0.go`
- **Purpose:** No-op race hook implementation for non-race/unsupported OSes.
- **Important symbols/config:** `raceenabled=false`, empty hook funcs.
- **Dependencies/integration:** Shared code can call race hooks without build conditionals.
- **Risks/study notes:** Ensures zero overhead but no dynamic race instrumentation.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/readdirent_getdents.go`
- **Purpose:** `ReadDirent` implementation via `Getdents` on most Unix platforms.
- **Important symbols/config:** single wrapper function.
- **Dependencies/integration:** Feeds higher-level directory parsing (`ParseDirent`).
- **Risks/study notes:** Platform syscall semantics differ underneath.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go`
- **Purpose:** `ReadDirent` implementation via `Getdirentries` on Darwin/zOS.
- **Important symbols/config:** allocates non-nil `basep` pointer to satisfy syscall contract.
- **Dependencies/integration:** Alternate backend to getdents path.
- **Risks/study notes:** `basep` handling is heuristic and noted as TODO.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/sockcmsg_dragonfly.go`
- **Purpose:** DragonFly-specific control-message alignment logic.
- **Important symbols/config:** `cmsgAlignOf` with ABI-version runtime check.
- **Dependencies/integration:** Called by generic `CmsgLen/CmsgSpace` parsing/serialization.
- **Risks/study notes:** Runtime ABI detection (`supportsABI`) affects wire-compat alignment.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/sockcmsg_linux.go`
- **Purpose:** Linux socket ancillary message builders/parsers.
- **Important symbols/config:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`, `ParseOrigDstAddr`.
- **Dependencies/integration:** Uses generic cmsg helpers and raw sockaddr structures.
- **Risks/study notes:** Assumes data layout in control-message payload; malformed data yields `EINVAL`.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/sockcmsg_unix.go`
- **Purpose:** Cross-Unix generic cmsg size/alignment, parsing, and SCM_RIGHTS support.
- **Important symbols/config:** `CmsgLen`, `CmsgSpace`, `ParseSocketControlMessage`, `ParseOneSocketControlMessage`, `UnixRights`, `ParseUnixRights`.
- **Dependencies/integration:** Foundation for OS-specific ancillary helpers.
- **Risks/study notes:** Direct `unsafe` header casts; invalid lengths are guarded but caller-provided buffers remain trust boundary.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/sockcmsg_unix_other.go`
- **Purpose:** Non-DragonFly cmsg alignment policy by runtime GOOS/GOARCH.
- **Important symbols/config:** `cmsgAlignOf` rules for aix/darwin/solaris/netbsd/openbsd/zos.
- **Dependencies/integration:** Used package-wide by cmsg encoding/parsing.
- **Risks/study notes:** Alignment mismatches break ancillary message parsing across kernel/user boundaries.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/sockcmsg_zos.go`
- **Purpose:** z/OS-specific ancillary helpers (credentials and pktinfo builders/parsers).
- **Important symbols/config:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4`, `PktInfo6`.
- **Dependencies/integration:** Reuses generic cmsg primitives with z/OS constants/types.
- **Risks/study notes:** No `ParseOrigDstAddr` equivalent here; feature parity differs from Linux helper set.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/symaddr_zos_s390x.s`
- **Purpose:** Returns symbol addresses for selected function variables on z/OS.
- **Important symbols/config:** `getPipe2Addr`, `get_FlockAddr`, `get_GetxattrAddr`, etc.
- **Dependencies/integration:** Likely used by z/OS fixup/indirection logic requiring function pointers.
- **Risks/study notes:** Direct symbol-address exposure is runtime/linker sensitive.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall.go`
- **Purpose:** Core package docs + shared string/byte conversion utilities.
- **Important symbols/config:** `ByteSliceFromString`, `BytePtrFromString`, `ByteSliceToString`, `BytePtrToString`, `_zero`.
- **Dependencies/integration:** Widely used across syscall wrappers for C-string boundary handling.
- **Risks/study notes:** `BytePtrToString` scans until NUL and can crash if pointer is invalid/non-terminated.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_aix.go`
- **Purpose:** AIX syscall wrappers, sockaddr conversions, dirent parsing hooks, wait/status, and many `//sys` declarations for code generation.
- **Important symbols/config:** Wrapped APIs (`Utimes*`, `Pipe`, `Poll`, `Unmount`), `WaitStatus` semantics, `anyToSockaddr`, `sendmsg/recvmsg` plumbing, `Getwd/Getcwd`.
- **Dependencies/integration:** Mixed handwritten logic + generated syscall stubs from `mksyscall`; heavy `unsafe`.
- **Risks/study notes:** Large integration surface; multiple manual conversions and AIX quirks (`ERESTART`, unsupported sendfile/unmount flags).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_aix_ppc.go`
- **Purpose:** AIX/ppc arch-specific syscall/type adapters.
- **Important symbols/config:** `Getrlimit` alias to `getrlimit64`, `Seek` to `lseek64`, `mmap`, struct length setters, `Fstat*` wrappers.
- **Dependencies/integration:** Completes AIX generic layer with 32-bit field widths.
- **Risks/study notes:** Type width conversion correctness is key.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_aix_ppc64.go`
- **Purpose:** AIX/ppc64 arch-specific syscall/type adapters and stat timestamp fixups.
- **Important symbols/config:** `mmap64`, `fixStatTimFields` right-shifts nanoseconds, `Fstat/Fstatat/Lstat/Stat` wrappers apply fix.
- **Dependencies/integration:** Works around generated type mismatch between `Timespec` and underlying AIX stat fields.
- **Risks/study notes:** Critical compatibility workaround; removing/altering shift logic would corrupt timestamps.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_bsd.go`
- **Purpose:** Shared BSD-family syscall wrappers (sockets, wait, sysctl, times, poll, u*times, etc.) and generated `//sys` declarations.
- **Important symbols/config:** `WaitStatus`, `anyToSockaddr`, `Accept/Getsockname`, `Kevent`, `Sysctl*`, `recvmsg/sendmsg` plumbing.
- **Dependencies/integration:** Backbone for darwin/dragonfly/freebsd/netbsd/openbsd variants.
- **Risks/study notes:** Broad and low-level; multiple OS quirks handled inline (Darwin accepted-socket bug, DragonFly socket anomaly).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_darwin.go`
- **Purpose:** Darwin-specific syscall wrappers, xattr behaviors, socket addr types (`Ctl`, `VM`), `Uname`, dir reading emulation, and many direct syscall declarations.
- **Important symbols/config:** `Getdirentries` emulation via `fdopendir/readdir_r`, `xattrPointer` nil semantics, `IoctlCtlInfo`, `Sendfile`, `Connectx`, vectored I/O helpers.
- **Dependencies/integration:** Builds on BSD shared layer; uses runtime-linked libc/syscall trampolines.
- **Risks/study notes:** Emulated `Getdirentries` uses seek-based skip counter (documented partial semantics); many unsafe conversions and OS-specific corner cases.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_darwin_amd64.go`
- **Purpose:** Darwin/amd64 type setters and syscall bindings.
- **Important symbols/config:** `setTimespec`, `SetKevent`, `SetLen` helpers, `Syscall9` decl, 64-bit stat syscall aliases.
- **Dependencies/integration:** Arch glue for generated/runtime syscall interfaces.
- **Risks/study notes:** Must match amd64 struct field widths exactly.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_darwin_arm64.go`
- **Purpose:** Darwin/arm64 arch glue similar to amd64 variant.
- **Important symbols/config:** Same helper pattern; native stat syscall bindings.
- **Dependencies/integration:** Supports arm64 Darwin ABI differences.
- **Risks/study notes:** `Syscall9` declaration comment (`// sic`) highlights atypical signature retention.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go`
- **Purpose:** Links unix package syscall functions to stdlib/runtime darwin syscall entrypoints.
- **Important symbols/config:** declarations + `go:linkname` for `syscall.syscall*`, `rawSyscall*`, pointer syscall.
- **Dependencies/integration:** Critical plumbing for darwin where direct syscalls are constrained.
- **Risks/study notes:** Linkname usage is brittle across runtime/internal API changes.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_dragonfly.go`
- **Purpose:** DragonFly-specific syscall wrappers and quirks.
- **Important symbols/config:** ABI-version detection (`supportsABI`), dirent field logic, `Pipe/Pipe2`, `pread/pwrite` via `ext*`, `Uname` via `sysctl`, `Dup3`.
- **Dependencies/integration:** Extends BSD shared layer with DragonFly-specific behavior.
- **Risks/study notes:** Runtime ABI checks influence socket cmsg alignment; syscall behavior differences are explicitly patched here.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_dragonfly_amd64.go`
- **Purpose:** DragonFly/amd64 arch-specific helpers and `sendfile` implementation.
- **Important symbols/config:** `setTimespec/Timeval`, `SetKevent`, length setters, `sendfile` via `Syscall9`.
- **Dependencies/integration:** Completes dragonfly generic layer for amd64 ABI.
- **Risks/study notes:** `sendfile` manual syscall invocation depends on exact argument ordering/written-byte pointer handling.

