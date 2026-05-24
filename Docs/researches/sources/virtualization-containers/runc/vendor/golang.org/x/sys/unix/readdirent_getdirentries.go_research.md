# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go

Source group: `group-037141-0450498292b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/.gitignore`
- **Purpose:** Excludes local build/test artifacts in this package.
- **Key items:** `_obj/`, `unix.test`.
- **Integration/Risks/Notes:** Keeps generated binary clutter out of VCS; no runtime impact.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/README.md`
- **Purpose:** Authoritative maintainer guide for generating `x/sys/unix` syscall/types/constants code.
- **Key symbols/config:** Old vs new build systems, `mkall.sh`, `mkerrors.sh`, `mksyscall.go`, `mksysnum`, `${GOOS}/mkall.go`, Docker requirements for Linux generation.
- **Integration/Risks/Notes:** Core process contract for updating generated files; drift from documented generation steps risks ABI/constant mismatches across platforms.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/affinity_linux.go`
- **Purpose:** Linux CPU affinity helpers for fixed-size and dynamic CPU masks.
- **Key symbols/config:** `CPUSet`, `CPUSetDynamic`, `NewCPUSet`, `SchedGetaffinity*`, `SchedSetaffinity*`, shared mask helpers, `_CPU_SETSIZE`, `_NCPUBITS`, raw syscall path via `RawSyscall`.
- **Integration/Risks/Notes:** Used by sched/mempolicy callers needing affinity bitsets; fixed `CPUSet` only covers CPUs 0–1023, and out-of-bounds `Set/Clear` are silently ignored.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/aliases.go`
- **Purpose:** Re-exports key `syscall` types through `unix` package.
- **Key symbols/config:** `type Signal = syscall.Signal`, `Errno`, `SysProcAttr`; broad Unix build tag.
- **Integration/Risks/Notes:** Minimizes type friction for callers; relies on stdlib syscall type definitions remaining compatible.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_aix_ppc64.s`
- **Purpose:** AIX/ppc64 assembly trampolines for syscall entrypoints.
- **Key symbols/config:** `syscall6`, `rawSyscall6` jump into `syscall` package implementations.
- **Integration/Risks/Notes:** Thin bridge layer only; correctness depends on runtime/syscall AIX implementation.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_bsd_386.s`
- **Purpose:** BSD/386 syscall trampoline stubs.
- **Key symbols/config:** `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6` all `JMP/B` to `syscall` package.
- **Integration/Risks/Notes:** Maintains runtime-aware syscall behavior; low local logic, platform ABI coupling is main risk.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_bsd_amd64.s`
- **Purpose:** BSD/amd64 syscall trampoline stubs.
- **Key symbols/config:** Same core syscall entrypoints forwarded to `syscall.*`.
- **Integration/Risks/Notes:** No local syscall semantics, but frame signatures must stay ABI-correct.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_bsd_arm.s`
- **Purpose:** BSD/arm syscall trampoline stubs.
- **Key symbols/config:** Branches (`B`) to `syscall` package implementations.
- **Integration/Risks/Notes:** Relies on external runtime/syscall behavior; minimal internal complexity.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_bsd_arm64.s`
- **Purpose:** BSD/arm64 syscall trampoline stubs.
- **Key symbols/config:** Standard syscall/raw syscall entrypoints forwarded.
- **Integration/Risks/Notes:** ABI entrypoint correctness is the key maintenance concern.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_bsd_ppc64.s`
- **Purpose:** BSD/ppc64 syscall trampoline stubs.
- **Key symbols/config:** `Syscall*`, `RawSyscall*` jump to `syscall` package.
- **Integration/Risks/Notes:** Behavior mostly delegated; assembly signatures must match Go calling convention.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_bsd_riscv64.s`
- **Purpose:** BSD/riscv64 syscall trampoline stubs.
- **Key symbols/config:** Forwarders for `Syscall*`/`RawSyscall*`.
- **Integration/Risks/Notes:** Thin wrapper; architecture ABI drift is the primary hazard.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_386.s`
- **Purpose:** Linux/386 syscall assembly, including local `*NoError` implementations.
- **Key symbols/config:** Uses `INT $0x80`; `SyscallNoError` and `RawSyscallNoError` manually wrap register setup; other funcs jump to `syscall` package.
- **Integration/Risks/Notes:** Directly touches scheduler hooks (`entersyscall/exitsyscall`) for non-raw path; register/interrupt ABI errors would be severe.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_amd64.s`
- **Purpose:** Linux/amd64 syscall assembly with optimized `NoError` paths.
- **Key symbols/config:** `SYSCALL` instruction; scheduler-aware `SyscallNoError`; raw variant skips scheduler.
- **Integration/Risks/Notes:** Correct register mapping (`DI/SI/DX/R10/R8/R9`, `AX`) is critical.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_arm.s`
- **Purpose:** Linux/arm syscall assembly plus `NoError` implementations.
- **Key symbols/config:** `SWI $0`, trap in `R7`, with runtime enter/exit hooks for managed path.
- **Integration/Risks/Notes:** ARM syscall ABI and result register handling are correctness-sensitive.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_arm64.s`
- **Purpose:** Linux/arm64 syscall assembly plus `NoError` paths.
- **Key symbols/config:** `SVC`, trap in `R8`, args in `R0-R5`; raw/managed variants.
- **Integration/Risks/Notes:** Scheduler hook usage and register conventions must stay exact.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_loong64.s`
- **Purpose:** Linux/loong64 syscall assembly with custom `NoError`.
- **Key symbols/config:** `SYSCALL`, managed/raw no-error variants, `r2` forced zero.
- **Integration/Risks/Notes:** Notes `r2` unused on this ABI; wrong assumptions here would break callers expecting tuple semantics.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_mips64x.s`
- **Purpose:** Linux/mips64{,le} syscall assembly with `NoError`.
- **Key symbols/config:** Trap in `R2`, args in `R4+`; raw and scheduler-aware forms.
- **Integration/Risks/Notes:** MIPS register/result ABI adherence is essential.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_mipsx.s`
- **Purpose:** Linux/mips{,le} syscall assembly including `Syscall9`.
- **Key symbols/config:** `SYSCALL`, explicit `NoError` paths and raw variants.
- **Integration/Risks/Notes:** 32-bit register width assumptions and return packing are risk points.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_ppc64x.s`
- **Purpose:** Linux/ppc64{,le} custom no-error syscall entrypoints.
- **Key symbols/config:** Only `SyscallNoError` and `RawSyscallNoError` implemented here; uses `SYSCALL R9`.
- **Integration/Risks/Notes:** Delegates other entrypoints elsewhere; PPC register mapping must remain aligned with runtime.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_riscv64.s`
- **Purpose:** Linux/riscv64 syscall assembly including no-error variants.
- **Key symbols/config:** `ECALL`, trap in `A7`, args in `A0-A2`; managed/raw paths.
- **Integration/Risks/Notes:** Runtime enter/exit only for managed variant; ABI changes would require careful updates.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_linux_s390x.s`
- **Purpose:** Linux/s390x syscall assembly with no-error paths.
- **Key symbols/config:** `SYSCALL`, args in `R2-R7`, trap in `R1`; jump stubs for standard calls.
- **Integration/Risks/Notes:** Architecture-specific calling convention is the main maintenance burden.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_openbsd_mips64.s`
- **Purpose:** OpenBSD/mips64 syscall trampoline stubs.
- **Key symbols/config:** `Syscall*` and `RawSyscall*` jump to `syscall` package.
- **Integration/Risks/Notes:** Very thin wrapper; relies fully on upstream syscall implementation.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_solaris_amd64.s`
- **Purpose:** Solaris/amd64 trampoline for sysv-style call helpers.
- **Key symbols/config:** `sysvicall6`, `rawSysvicall6` jump to `syscall` package.
- **Integration/Risks/Notes:** Tied to runtime Solaris syscall plumbing.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/asm_zos_s390x.s`
- **Purpose:** z/OS s390x low-level runtime/LE bridge: errno access, SVC load/unload/call, LE function wrappers, safe pointer probing.
- **Key symbols/config:** `initZosLibVec`, `clearErrno`, `svcCall/svcLoad/svcUnload`, `CallLeFuncWithErr`, `CallLeFuncWithPtrReturn`, `ptrtest`, `safeload`; heavy use of PSA/LCA/CAA offsets and function descriptors.
- **Integration/Risks/Notes:** Highly platform-internal and fragile to z/OS ABI/control-block layout changes; central for z/OS interop correctness and error propagation.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/auxv.go`
- **Purpose:** Exposes ELF auxv as key/value pairs on Go 1.21+.
- **Key symbols/config:** `runtime_getAuxv` via `go:linkname`, `Auxv()` validation (non-empty, even length) and defensive copy.
- **Integration/Risks/Notes:** Depends on runtime support and ELF availability; returns `ENOENT`/`EINVAL` in locked-down or malformed cases.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/auxv_unsupported.go`
- **Purpose:** Fallback `Auxv` for pre-Go1.21 builds.
- **Key symbols/config:** `Auxv()` returns `ENOTSUP`.
- **Integration/Risks/Notes:** Compile-time capability split; callers must tolerate unsupported platforms/toolchains.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/bluetooth_linux.go`
- **Purpose:** Linux Bluetooth protocol/channel/socket-level constants.
- **Key symbols/config:** `BTPROTO_*`, `HCI_CHANNEL_*`, `SOL_BLUETOOTH/SOL_HCI/...`.
- **Integration/Risks/Notes:** Constant-only glue for socket/ioctl APIs; correctness tied to kernel UAPI values.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/bpxsvc_zos.go`
- **Purpose:** z/OS BPX service wrappers in Go for open/stat/chattr/thread/ptrace/quiesce/jobname and related structures/constants.
- **Key symbols/config:** `bpxcall`, `A2e/E2a`; many `BPX4*` offsets; packed structs (`Pgtha`, `Bpxystat_t`, `Bpxyatt_t`); helpers like `ZosJobname`, `Bpx4ptr`.
- **Integration/Risks/Notes:** Critical ASCII↔EBCDIC conversion and exact struct packing/length handling (`inlen=26` note) are major risk areas.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/bpxsvc_zos.s`
- **Purpose:** Assembly implementation of z/OS BPX call dispatcher and charset converters.
- **Key symbols/config:** `bpxcall`, `A2e`, `E2a`; hardcoded translation tables and vector-table dispatch sequence.
- **Integration/Risks/Notes:** Any table or register-flow mistake corrupts names/paths or syscall dispatch; tightly bound to z/OS runtime internals.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/cap_freebsd.go`
- **Purpose:** FreeBSD Capsicum capability-rights manipulation helpers.
- **Key symbols/config:** `CapRightsSet/Clear/IsSet/Init/Limit/Get`, version/index helpers (`capidxbit`, `bit2idx`, `CAP_RIGHTS_VERSION_00`).
- **Integration/Risks/Notes:** Enforces version/index sanity checks; misuse yields explicit errors instead of silent privilege bugs.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/constants.go`
- **Purpose:** Shared Unix access mode constants.
- **Key symbols/config:** `R_OK`, `W_OK`, `X_OK`.
- **Integration/Risks/Notes:** Baseline cross-platform constants used by wrappers like `Access`.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_aix_ppc.go`
- **Purpose:** AIX ppc device number encode/decode helpers.
- **Key symbols/config:** `Major`, `Minor`, `Mkdev` with 16/16 split.
- **Integration/Risks/Notes:** Comment references “Linux device number” though file is AIX-specific; verify semantics before reuse.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_aix_ppc64.go`
- **Purpose:** AIX ppc64 device number encode/decode helpers.
- **Key symbols/config:** 30-bit major in high region, 32-bit minor, `DEVNO64` high-bit marker in `Mkdev`.
- **Integration/Risks/Notes:** Bit layout differs from ppc variant; architecture mismatch would corrupt device IDs.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_darwin.go`
- **Purpose:** Darwin device number encode/decode helpers.
- **Key symbols/config:** major in bits 24..31, minor in low 24 bits.
- **Integration/Risks/Notes:** Simple bit packing; intended to match Darwin `sys/types.h`.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_dragonfly.go`
- **Purpose:** DragonFly device number encode/decode helpers.
- **Key symbols/config:** major `(dev>>8)&0xff`, minor cookie `dev&0xffff00ff`.
- **Integration/Risks/Notes:** “Cookie” minor semantics are nonstandard; do not assume contiguous minor bits.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_freebsd.go`
- **Purpose:** FreeBSD device number encode/decode helpers.
- **Key symbols/config:** Same cookie-style encoding pattern as DragonFly.
- **Integration/Risks/Notes:** Preserves BSD-compatible bit semantics over simplistic major/minor assumptions.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_linux.go`
- **Purpose:** Linux/glibc-compatible 64-bit `dev_t` encoding/decoding.
- **Key symbols/config:** Split/merge logic for major and minor high/low bitfields.
- **Integration/Risks/Notes:** Essential for correct stat/mknod behavior across legacy/new Linux formats.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_netbsd.go`
- **Purpose:** NetBSD device number encode/decode helpers.
- **Key symbols/config:** 12-bit major field and split minor packing.
- **Integration/Risks/Notes:** NetBSD-specific layout; mixing with other BSD helpers is unsafe.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_openbsd.go`
- **Purpose:** OpenBSD device number encode/decode helpers.
- **Key symbols/config:** 8-bit major, minor split between low and high ranges.
- **Integration/Risks/Notes:** Different from NetBSD/FreeBSD layouts; platform-specific usage required.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dev_zos.go`
- **Purpose:** z/OS device number encode/decode helpers.
- **Key symbols/config:** 16-bit major/16-bit minor mapping.
- **Integration/Risks/Notes:** Mirrors z/OS `<sys/stat.h>` macro behavior.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/dirent.go`
- **Purpose:** Endian-aware parsing utilities for directory entry buffers.
- **Key symbols/config:** `readInt{BE,LE}`, `ParseDirent`, dependence on platform-specific `dirent*` helpers and `isBigEndian`.
- **Integration/Risks/Notes:** Robust bounds checks reduce panic risk; names `"."`/`"..”` filtered; malformed records terminate parsing early.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/endian_big.go`
- **Purpose:** Compile-time big-endian selector.
- **Key symbols/config:** `const isBigEndian = true` for listed GOARCH values.
- **Integration/Risks/Notes:** Consumed by parsing code (`dirent.go` et al.); wrong build tags would invert binary decoding.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/endian_little.go`
- **Purpose:** Compile-time little-endian selector.
- **Key symbols/config:** `const isBigEndian = false` for listed GOARCH values.
- **Integration/Risks/Notes:** Pair with `endian_big.go`; architecture lists must stay current.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/env_unix.go`
- **Purpose:** Thin environment-variable wrappers.
- **Key symbols/config:** `Getenv/Setenv/Clearenv/Environ/Unsetenv` delegated to `syscall`.
- **Integration/Risks/Notes:** No extra logic; inherits stdlib behavior and thread/process caveats.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/fcntl.go`
- **Purpose:** Generic fcntl wrappers for dragonfly/freebsd/linux/netbsd.
- **Key symbols/config:** `fcntl64Syscall` indirection, `FcntlInt`, `FcntlFlock`.
- **Integration/Risks/Notes:** 32-bit Linux override handled elsewhere; wrong syscall number breaks lock/flag operations.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/fcntl_darwin.go`
- **Purpose:** Darwin-specific fcntl wrappers.
- **Key symbols/config:** `FcntlInt`, `FcntlFlock`, `FcntlFstore` (for `F_PREALLOCATE`).
- **Integration/Risks/Notes:** Uses pointer-to-int conversions for struct args; ABI width assumptions matter.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/fcntl_linux_32bit.go`
- **Purpose:** Runtime init fixup for 32-bit Linux fcntl syscall ID.
- **Key symbols/config:** `init()` sets `fcntl64Syscall = SYS_FCNTL64`.
- **Integration/Risks/Notes:** Prevents struct size mismatch against `Flock_t`; crucial on affected archs.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/fdset.go`
- **Purpose:** Bitset operations for `FdSet` used by `select`.
- **Key symbols/config:** `Set`, `Clear`, `IsSet`, `Zero`, using `NFDBITS`.
- **Integration/Risks/Notes:** No bounds checks; caller must ensure fd index fits `FdSet`.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/gccgo.go`
- **Purpose:** Pure-Go syscall wrappers for gccgo builds (where gc assembly cannot be used).
- **Key symbols/config:** `realSyscall*` externs, `Syscall*` and `RawSyscall*` wrappers, `syscall.Entersyscall/Exitsyscall`.
- **Integration/Risks/Notes:** Maintains scheduler semantics for non-raw calls; depends on C bridge for varargs `syscall`.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/gccgo_c.c`
- **Purpose:** C bridge for gccgo to call varargs `syscall(2)`.
- **Key symbols/config:** `gccgoRealSyscall`, `gccgoRealSyscallNoError`, symbol mapping via `GOPKGPATH`.
- **Integration/Risks/Notes:** Captures `errno` explicitly; correctness depends on C ABI and symbol-prefix setup.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/gccgo_linux_amd64.go`
- **Purpose:** gccgo/linux/amd64 implementation of `gettimeofday`.
- **Key symbols/config:** `realGettimeofday` extern, `syscall.GetErrno` on negative return.
- **Integration/Risks/Notes:** Small platform shim; behavior diverges from gc path only in plumbing.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ifreq_linux.go`
- **Purpose:** Type-safe wrappers around Linux `ifreq` unions.
- **Key symbols/config:** `Ifreq`, `NewIfreq`, `Inet4Addr` getters/setters, `Uint16/Uint32`, `ifreqData` pointer-safe variant.
- **Integration/Risks/Notes:** Uses `unsafe` but centralizes union access safely; name length checks and union zeroing prevent common ioctl bugs.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ioctl_linux.go`
- **Purpose:** Linux ioctl helper surface for many subsystems (RTC, ethtool, PTP, watchdog, loop, HID, KCM, cloning/dedupe, ifreq).
- **Key symbols/config:** `IoctlRetInt`, `ioctlPtr`-based typed helpers, `FdToClockID`, `FileDedupeRange` marshalling logic.
- **Integration/Risks/Notes:** High integration density across kernel APIs; unsafe marshalling for variable structs (`FIDEDUPERANGE`) is a key correctness hotspot.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ioctl_signed.go`
- **Purpose:** Signed-request ioctl wrappers (AIX/Solaris request types are `int`).
- **Key symbols/config:** `IoctlSetInt/PointerInt/String/Winsize/Termios`, `IoctlGet*`.
- **Integration/Risks/Notes:** API signature split avoids accidental unsigned casts; callers must pass correct req domain.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ioctl_unsigned.go`
- **Purpose:** Unsigned-request ioctl wrappers for most Unix targets.
- **Key symbols/config:** Same helper family as signed variant, but `req uint`.
- **Integration/Risks/Notes:** Platform-separated typing prevents cross-OS compile/runtime mistakes.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ioctl_zos.go`
- **Purpose:** z/OS ioctl wrappers with termios-special handling.
- **Key symbols/config:** `IoctlSetTermios`/`IoctlGetTermios` gate to `Tcsetattr/Tcgetattr` for specific req values, `runtime.KeepAlive`.
- **Integration/Risks/Notes:** Explicit req whitelist (`TCSETS*`, `TCGETS`) avoids unsupported ioctl misuse; returns `ENOSYS` otherwise.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/mkall.sh`
- **Purpose:** Main codegen orchestration script per `GOOS/GOARCH`.
- **Key symbols/config:** Old build command matrix, Linux Docker branch, `-n` dry-run, per-target `mksyscall/mkerrors/mksysnum/mktypes/mkasm` pipelines.
- **Integration/Risks/Notes:** Central generation entrypoint; wrong env (`GOOS/GOARCH`) or stale URL/toolchain leads to generated-file drift.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/mkerrors.sh`
- **Purpose:** Generates constant/error/signal tables and descriptions from C headers/preprocessor output.
- **Key symbols/config:** Huge per-OS include blocks, regex filters in `awk`, temporary `_const.go`/`_errors.c`, build guard enforcing Docker for Linux.
- **Integration/Risks/Notes:** Most fragile generator due to macro scraping complexity; over-broad/under-broad regex changes can silently add/remove constants.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/mmap_nomremap.go`
- **Purpose:** Defines default `mapper` for platforms without `mremap`.
- **Key symbols/config:** `mmapper{active map, mmap, munmap}` initialization.
- **Integration/Risks/Notes:** Shared memory-mapping state holder; no resize support by design on these targets.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/mremap.go`
- **Purpose:** Linux/NetBSD `mremap` support with active mapping bookkeeping.
- **Key symbols/config:** `mremapMmapper`, `Mremap`, `MremapPtr`, flag checks (`mremapFixed`, `mremapDontunmap`), map keying by slice end pointer.
- **Integration/Risks/Notes:** Strict invariants (`len==cap`, active tracking) prevent misuse; pointer/slice aliasing errors can still cause `EINVAL` and subtle ownership issues.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/pagesize_unix.go`
- **Purpose:** Exposes runtime page size.
- **Key symbols/config:** `Getpagesize()` -> `syscall.Getpagesize()`.
- **Integration/Risks/Notes:** Minimal wrapper; used by memory-related helpers.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/pledge_openbsd.go`
- **Purpose:** OpenBSD `pledge(2)` wrappers and availability checks.
- **Key symbols/config:** `Pledge`, `PledgePromises`, `PledgeExecpromises`, version parsing via `Uname` in `majmin`/`pledgeAvailable`.
- **Integration/Risks/Notes:** Version parser assumes single-digit major/minor positions (`Release[0]`, `Release[2]`), which is brittle for future format changes.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ptrace_darwin.go`
- **Purpose:** Darwin ptrace bridge.
- **Key symbols/config:** `ptrace` delegates to generated `ptrace1`.
- **Integration/Risks/Notes:** Simple platform hook; unavailable on iOS handled separately.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ptrace_ios.go`
- **Purpose:** iOS ptrace stub.
- **Key symbols/config:** `ptrace` always returns `ENOTSUP`.
- **Integration/Risks/Notes:** Explicitly communicates unsupported debugging syscall on iOS.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/race.go`
- **Purpose:** Race-enabled hooks for supported race detector builds.
- **Key symbols/config:** `raceenabled=true`, wrappers to `runtime.Race*`.
- **Integration/Risks/Notes:** Used by I/O helpers to annotate memory synchronization.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/race0.go`
- **Purpose:** No-op race hooks for non-race builds/platforms.
- **Key symbols/config:** `raceenabled=false`, empty wrapper bodies.
- **Integration/Risks/Notes:** Keeps call sites unconditional while avoiding race runtime dependency.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/readdirent_getdents.go`
- **Purpose:** `ReadDirent` implementation via `Getdents` on most Unix targets.
- **Key symbols/config:** Single wrapper function.
- **Integration/Risks/Notes:** Depends on platform-specific `Getdents` semantics.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go`
- **Purpose:** `ReadDirent` implementation via `Getdirentries` for Darwin/zOS.
- **Key symbols/config:** Allocates non-nil `basep` pointer workaround.
- **Integration/Risks/Notes:** Uses heap-allocated `uint64` each call; correctness note explains syscall nil restriction.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/sockcmsg_dragonfly.go`
- **Purpose:** DragonFly-specific ancillary message alignment.
- **Key symbols/config:** `cmsgAlignOf` with runtime ABI version check (`supportsABI`).
- **Integration/Risks/Notes:** Handles pre/post-2019 ABI alignment differences; incorrect branch causes cmsg parsing corruption.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/sockcmsg_linux.go`
- **Purpose:** Linux-specific socket control message encoders/decoders.
- **Key symbols/config:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`, `ParseOrigDstAddr`.
- **Integration/Risks/Notes:** Expects correct control message header level/type; malformed inputs return `EINVAL`.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/sockcmsg_unix.go`
- **Purpose:** Cross-Unix core ancillary message helpers.
- **Key symbols/config:** `CmsgLen`, `CmsgSpace`, `ParseSocketControlMessage`, `ParseOneSocketControlMessage`, `UnixRights`, `ParseUnixRights`.
- **Integration/Risks/Notes:** Central parser/packer used by sendmsg/recvmsg users; length validation protects against buffer overreads.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/sockcmsg_unix_other.go`
- **Purpose:** Non-DragonFly cmsg alignment policy with OS/arch runtime adjustments.
- **Key symbols/config:** `cmsgAlignOf` branches for AIX, Darwin/Solaris/Illumos, NetBSD/OpenBSD ARM, z/OS.
- **Integration/Risks/Notes:** Alignment subtleties are ABI-critical; wrong alignment breaks cmsg iteration and payload interpretation.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/sockcmsg_zos.go`
- **Purpose:** z/OS control message helpers (credentials and pktinfo).
- **Key symbols/config:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4`, `PktInfo6`.
- **Integration/Risks/Notes:** Mirrors Linux patterns for z/OS build; correctness tied to z/OS struct layouts/constants.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/symaddr_zos_s390x.s`
- **Purpose:** Exposes function symbol addresses for z/OS runtime fixups.
- **Key symbols/config:** `getPipe2Addr`, `get_FlockAddr`, `get_GetxattrAddr`, etc., each returning `&function`.
- **Integration/Risks/Notes:** Enables dynamic patching/indirection infrastructure; stale symbol names break initialization.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall.go`
- **Purpose:** Package-level docs and string/byte conversion utilities used throughout Unix wrappers.
- **Key symbols/config:** `ByteSliceFromString`, `BytePtrFromString`, `ByteSliceToString`, `BytePtrToString`, `_zero`.
- **Integration/Risks/Notes:** Fundamental safety layer for NUL-terminated C interop; `BytePtrToString` assumes terminator and can crash if missing.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_aix.go`
- **Purpose:** AIX syscall wrappers, socket conversions, dirent helpers, and extensive `//sys` declarations for codegen.
- **Key symbols/config:** Wrapped high-level funcs (`Access`, `Utimes*`, `Accept`, `Wait4`, etc.), `anyToSockaddr`, `WaitStatus`, `ioctl/fcntl` bindings, many generated syscall declarations.
- **Integration/Risks/Notes:** Central AIX integration file with both handwritten logic and generation directives; comments call out AIX-specific quirks (`ERESTART`, getsockname bug, `sendfile` TODO).

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_aix_ppc.go`
- **Purpose:** AIX/ppc ABI helpers and syscall bindings.
- **Key symbols/config:** 32-bit timespec/timeval layouts, `SetLen` methods for struct fields, `Seek`/`Getrlimit` aliases.
- **Integration/Risks/Notes:** Type-width correctness is essential; wrong field sizes corrupt syscalls.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_aix_ppc64.go`
- **Purpose:** AIX/ppc64 ABI helpers and stat-time normalization.
- **Key symbols/config:** 64-bit layouts, `mmap64` alias, `fixStatTimFields` shifting `Nsec` from `StTimespec` shape.
- **Integration/Risks/Notes:** Explicit post-processing compensates generator type substitution; omission causes incorrect nanoseconds in stat results.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_bsd.go`
- **Purpose:** Shared BSD syscall wrappers: groups, wait status, sockaddr conversion, send/recvmsg plumbing, sysctl helpers, times/poll wrappers.
- **Key symbols/config:** `WaitStatus` methods, `anyToSockaddr`, `Accept`, `Kevent`, `Sysctl*`, `Utimes*`, and many `//sys` declarations.
- **Integration/Risks/Notes:** Major cross-BSD core; correctness depends on per-OS extension hooks (`anyToSockaddrGOOS`, `nametomib`, struct widths).

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_darwin.go`
- **Purpose:** Darwin-specific syscall wrappers and compatibility shims (dir entries, sockaddr ctl/vsock, xattr APIs, uname/sysctl, vector I/O, sendfile, connectx).
- **Key symbols/config:** `Getdirentries` simulation via `fdopendir/readdir_r`, `SockaddrCtl/SockaddrVM`, `xattrPointer`, `Kill` wrapper, `Uname`, `SysctlKinfoProc*`, huge `//sys` set.
- **Integration/Risks/Notes:** High complexity file with many Darwin quirks; `Getdirentries` emulation is intentionally partial and O(n²)-ish for repeated reads.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_darwin_amd64.go`
- **Purpose:** Darwin/amd64 ABI-specific helpers and syscall aliases.
- **Key symbols/config:** struct setter methods (`SetLen`, `SetIovlen`, etc.), `Syscall9` declaration, `Fstat*` mapped to `*64` syscalls.
- **Integration/Risks/Notes:** Ensures amd64 compatibility with legacy 64-suffixed syscall numbers.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_darwin_arm64.go`
- **Purpose:** Darwin/arm64 ABI-specific helpers and syscall declarations.
- **Key symbols/config:** same setter patterns, `Syscall9` declaration comment (`// sic`), non-`*64` stat syscall bindings.
- **Integration/Risks/Notes:** Split from amd64 reflects Darwin ABI/syscall table differences.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go`
- **Purpose:** Links unix package syscall entry helpers to runtime/syscall internals on Darwin.
- **Key symbols/config:** declarations of `syscall_syscall*` functions and `go:linkname` bindings.
- **Integration/Risks/Notes:** Critical low-level linkage layer; breaks if runtime symbol names/signatures change.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_dragonfly.go`
- **Purpose:** DragonFly-specific syscall wrappers, ABI-version probing, `Pipe/Pipe2`, sysctl/uname, and generated syscall declarations.
- **Key symbols/config:** `supportsABI`, `_dragonflyABIChangeVersion`, `nametomib`, `Accept4`, `Dup3`, `sendfile` wrapper.
- **Integration/Risks/Notes:** Runtime ABI gating is central for compatibility; OS release detection via sysctl must succeed for alignment-sensitive paths.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_dragonfly_amd64.go`
- **Purpose:** DragonFly/amd64 ABI helpers and `sendfile`/`Syscall9` definitions.
- **Key symbols/config:** struct setter methods, `sendfile` implemented via `Syscall9(SYS_SENDFILE, ...)`.
- **Integration/Risks/Notes:** Careful handling of `writtenOut` and syscall return translation; raw syscall argument ordering is critical.

