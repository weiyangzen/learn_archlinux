# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go

Source group: `group-034298-43e7895fb7a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/.gitignore`
**Purpose:** Excludes local build artifacts for this submodule. **Key symbols/config:** `_obj/`, `unix.test`. **Deps/integration:** Keeps generated/test binaries out of VCS for `x/sys/unix`. **Risks/study notes:** Minimal risk; confirms this directory is built/tested standalone during development.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/README.md`
**Purpose:** Canonical maintainer guide for generating syscall/types/constants across OS/arch. **Key symbols/config:** old vs new (Docker) build systems, `mkall.sh`, `mkerrors.sh`, `mksyscall.go`, `mksysnum`, `types.go`, `internal/mkmerge`, generated `z*` files. **Deps/integration:** Explains how handwritten syscall/type specs become generated platform files consumed by package APIs. **Risks/study notes:** Generation is highly environment-sensitive (especially non-Linux old path); version/header drift and wrong host toolchain can silently change ABI bindings.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/affinity_linux.go`
**Purpose:** Linux CPU affinity helpers and data structures (fixed and dynamic masks). **Key symbols/config:** `CPUSet`, `CPUSetDynamic`, `SchedGetaffinity*`, `SchedSetaffinity*`, `_CPU_SETSIZE`, `_NCPUBITS`, `RawSyscall`. **Deps/integration:** Wraps `SYS_SCHED_GETAFFINITY`/`SETAFFINITY`; used by callers needing thread CPU pinning and NUMA policy masks. **Risks/study notes:** Fixed `CPUSet` is limited (0..1023); out-of-bounds CPUs are silently ignored by helpers and sometimes by kernel, so logic bugs can be masked.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/aliases.go`
**Purpose:** Re-exports common syscall types under `unix` package. **Key symbols/config:** type aliases `Signal`, `Errno`, `SysProcAttr`; broad Unix build tags. **Deps/integration:** Thin compatibility layer over stdlib `syscall`. **Risks/study notes:** No behavior; mainly API surface stabilization.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_aix_ppc64.s`
**Purpose:** AIX/ppc64 assembly shims for 6-arg syscall entrypoints. **Key symbols/config:** `syscall6`, `rawSyscall6` jump to `syscall` package symbols. **Deps/integration:** Delegates real implementation to runtime/syscall AIX path. **Risks/study notes:** Symbol name/ABI mismatch would fail at link/runtime; otherwise intentionally minimal.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_bsd_386.s`
**Purpose:** BSD/386 syscall trampolines. **Key symbols/config:** `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6` all JMP to `syscall` package. **Deps/integration:** Keeps runtime-aware syscall path centralized. **Risks/study notes:** Pure forwarding; correctness depends on external `syscall` ABI.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_bsd_amd64.s`
**Purpose:** BSD/amd64 syscall trampolines. **Key symbols/config:** same forwarding set as 386 variant. **Deps/integration:** Reuses stdlib `syscall` runtime-integrated implementations. **Risks/study notes:** Low local complexity; high dependence on symbol stability.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_bsd_arm.s`
**Purpose:** BSD/arm syscall trampolines. **Key symbols/config:** branch (`B`) forwards to `syscall` package functions. **Deps/integration:** architecture-specific forwarding only. **Risks/study notes:** Same as other trampoline files.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_bsd_arm64.s`
**Purpose:** BSD/arm64 syscall trampolines. **Key symbols/config:** forwards standard and raw syscall entrypoints. **Deps/integration:** runtime/syscall centralization. **Risks/study notes:** Minimal logic.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_bsd_ppc64.s`
**Purpose:** BSD/ppc64 syscall trampolines. **Key symbols/config:** `Syscall*` and `RawSyscall*` jump wrappers. **Deps/integration:** delegates implementation to package `syscall`. **Risks/study notes:** mostly linkage/ABI correctness.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_bsd_riscv64.s`
**Purpose:** BSD/riscv64 syscall trampolines. **Key symbols/config:** standard/raw syscall forwarding. **Deps/integration:** unified syscall behavior via stdlib. **Risks/study notes:** no local syscall logic.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_386.s`
**Purpose:** Linux/386 syscall entrypoints, including explicit no-error variants. **Key symbols/config:** `INVOKE_SYSCALL`=`int 0x80`, `SyscallNoError`, `RawSyscallNoError`, plus forwarded helpers (`socketcall`, `seek`). **Deps/integration:** mixes runtime enter/exit hooks with direct trap for no-error forms; other forms forwarded. **Risks/study notes:** architecture-specific register discipline is critical; direct trap path can diverge from libc/vDSO assumptions by design.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_amd64.s`
**Purpose:** Linux/amd64 syscall wrappers with direct no-error variants. **Key symbols/config:** `SYSCALL` instruction path in `SyscallNoError`/`RawSyscallNoError`; others forwarded. **Deps/integration:** runtime enter/exit hooks for scheduler-aware syscall transitions. **Risks/study notes:** register assignments (`DI/SI/DX/R10/R8/R9`) must match Linux ABI exactly.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_arm.s`
**Purpose:** Linux/arm syscall wrappers and direct no-error paths. **Key symbols/config:** `SWI $0`, trap in `R7`, runtime enter/exit in managed version. **Deps/integration:** supports low-level wrappers while delegating common forms to stdlib syscall. **Risks/study notes:** arm ABI details and limited register result semantics (`r2` forced 0 in no-error path) are subtle.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_arm64.s`
**Purpose:** Linux/arm64 syscall wrappers and no-error forms. **Key symbols/config:** `SVC`, trap in `R8`; managed and raw variants. **Deps/integration:** runtime syscall boundary integration for managed variant. **Risks/study notes:** accurate register/result mapping required.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_loong64.s`
**Purpose:** Linux/loong64 syscall wrappers, with custom no-error implementation. **Key symbols/config:** `SYSCALL`, trap in `R11`, result from `R4`, `r2` explicitly zeroed. **Deps/integration:** forwards standard calls; local direct trap for no-error. **Risks/study notes:** architecture convention differs from others; easy to misread result register behavior.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_mips64x.s`
**Purpose:** Linux/mips64(mips64le) syscall wrappers and no-error direct traps. **Key symbols/config:** trap number in `R2`, results `R2/R3`. **Deps/integration:** runtime enter/exit on managed no-error path. **Risks/study notes:** mips register/result dual values must stay aligned with kernel ABI.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_mipsx.s`
**Purpose:** Linux/mips(32) syscall wrappers including `Syscall9` forwarding and no-error direct traps. **Key symbols/config:** `SYSCALL`, trap in `R2`, results in `R2/R3`. **Deps/integration:** blends forwarding with local trap paths. **Risks/study notes:** 32-bit ABI and syscall width mismatches are common failure points.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_ppc64x.s`
**Purpose:** Linux/ppc64 no-error syscall wrappers. **Key symbols/config:** only `SyscallNoError` and `RawSyscallNoError` implemented locally; `SYSCALL R9`. **Deps/integration:** assumes other syscall variants provided elsewhere (generated/forwarded). **Risks/study notes:** partial implementation file; callers must use matching available symbols.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_riscv64.s`
**Purpose:** Linux/riscv64 syscall forwarding plus no-error direct paths. **Key symbols/config:** `ECALL`, trap in `A7`, results `A0/A1`. **Deps/integration:** runtime boundaries for managed variant. **Risks/study notes:** straightforward but ABI-sensitive.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_linux_s390x.s`
**Purpose:** Linux/s390x syscall wrappers and no-error forms. **Key symbols/config:** `SYSCALL`, trap in `R1`, result in `R2/R3`; `BR`/`BL` instructions for flow. **Deps/integration:** mix of forwarding and local direct trap. **Risks/study notes:** s390x calling convention intricacies make this high-impact for regressions.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_openbsd_mips64.s`
**Purpose:** OpenBSD/mips64 trampoline wrappers. **Key symbols/config:** forwards `Syscall*` and `RawSyscall*` to package `syscall`. **Deps/integration:** central syscall implementation reuse. **Risks/study notes:** linker/symbol correctness only.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_solaris_amd64.s`
**Purpose:** Solaris amd64 wrappers for SysV-style 6-arg calls. **Key symbols/config:** `sysvicall6`, `rawSysvicall6` jump to `syscall` package. **Deps/integration:** runtime/syscall has true implementation. **Risks/study notes:** narrow shim; compatibility hinges on symbol continuity.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/asm_zos_s390x.s`
**Purpose:** Major z/OS s390x assembly backend for LE interop, SVC loading/unloading, errno retrieval, thread id, safe pointer probing/loading. **Key symbols/config:** many PSA/LCA/CAA offsets, `initZosLibVec`, `svcCall`, `svcLoad/svcUnload`, `CallLeFuncWithErr`, `ptrtest`, `safeload`. **Deps/integration:** bridges Go runtime stack/g handling with z/OS LE conventions and BPX/libvec calls; foundational for z/OS-specific Go wrappers. **Risks/study notes:** highest complexity in this batch; hard-coded offsets and handcrafted byte opcodes are fragile across ABI/version changes.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/auxv.go`
**Purpose:** Exposes runtime auxiliary vector as `[2]uintptr` key/value pairs (Go 1.21+). **Key symbols/config:** `//go:linkname runtime_getAuxv runtime.getAuxv`, returns `ENOENT`/`EINVAL` on empty/odd vector. **Deps/integration:** depends on runtime internals and unsafe slice reinterpretation. **Risks/study notes:** linkname coupling to runtime internals is brittle; behavior differs by platform/build mode.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/auxv_unsupported.go`
**Purpose:** Stub for pre-Go1.21 builds. **Key symbols/config:** `Auxv()` returns `ENOTSUP`. **Deps/integration:** build-tag fallback paired with `auxv.go`. **Risks/study notes:** clear capability boundary; callers must handle unsupported path.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/bluetooth_linux.go`
**Purpose:** Defines Linux Bluetooth protocol/channel/socket-level constants. **Key symbols/config:** `BTPROTO_*`, `HCI_CHANNEL_*`, `SOL_BLUETOOTH`, `SOL_HCI/L2CAP/RFCOMM/SCO`. **Deps/integration:** used by socket/ioctl code paths requiring these constants. **Risks/study notes:** constant drift with kernel headers is possible; no runtime logic here.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/bpxsvc_zos.go`
**Purpose:** Go-side wrappers and structs for z/OS BPX services (open/stat/chattr/ptrace/thread queries, quiesce, etc.). **Key symbols/config:** `bpxcall`, codepage converters `A2e/E2a`, many BPX offsets/constants, `Bpxystat_t`, `Bpxyatt_t`, `Pgtha`, helper copy funcs. **Deps/integration:** depends on `bpxsvc_zos.s` and z/OS assembly/runtime conventions; provides high-level APIs used by z/OS syscall wrappers. **Risks/study notes:** strict packed-struct/length requirements (e.g., `Pgtha` 26-byte note), EBCDIC conversions, and fixed buffer sizes are correctness hotspots.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/bpxsvc_zos.s`
**Purpose:** z/OS assembly for BPX call dispatch and ASCII/EBCDIC conversion tables. **Key symbols/config:** `bpxcall`, `A2e`, `E2a`, inline translation tables, S/390 TROO loop. **Deps/integration:** low-level backend for `bpxsvc_zos.go`. **Risks/study notes:** table correctness and calling convention compliance are critical; opaque bytecode sequences are difficult to audit.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/cap_freebsd.go`
**Purpose:** Go implementation of FreeBSD Capsicum rights bitset manipulation. **Key symbols/config:** `CapRightsSet/Clear/IsSet/Init/Get/Limit`, `CAP_RIGHTS_VERSION_00`, `bit2idx` mapping, index/version guards. **Deps/integration:** wraps generated `CapRights` type and lower-level `capRights*` syscalls. **Risks/study notes:** bit encoding/version rules are subtle; strict validation prevents misuse but may surprise callers with index/version errors.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/constants.go`
**Purpose:** Common access-mode constants for Unix targets. **Key symbols/config:** `R_OK`, `W_OK`, `X_OK`. **Deps/integration:** used by APIs like `Access/Faccessat`. **Risks/study notes:** trivial.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_aix_ppc.go`
**Purpose:** AIX/ppc device major/minor encode/decode helpers. **Key symbols/config:** `Major`, `Minor`, `Mkdev` with 16/16 split. **Deps/integration:** filesystem/stat consumers needing `dev_t` manipulation. **Risks/study notes:** comments mention Linux wording though file is AIX-specific (doc inconsistency risk).

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_aix_ppc64.go`
**Purpose:** AIX/ppc64 device number helpers with 64-bit format. **Key symbols/config:** masks for major/minor and `DEVNO64` high bit in `Mkdev`. **Deps/integration:** AIX stat/device APIs. **Risks/study notes:** format is non-obvious; must match kernel macros exactly.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_darwin.go`
**Purpose:** Darwin `dev_t` major/minor helpers. **Key symbols/config:** major in bits 24..31, minor in low 24 bits. **Deps/integration:** stat/device utilities. **Risks/study notes:** straightforward but OS-specific layout.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_dragonfly.go`
**Purpose:** DragonFly device encode/decode helpers. **Key symbols/config:** major from bits 8..15; minor as cookie (`0xffff00ff` pattern). **Deps/integration:** aligns with DragonFly `sys/types.h` semantics. **Risks/study notes:** non-contiguous minor field can surprise generic code.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_freebsd.go`
**Purpose:** FreeBSD device encode/decode helpers. **Key symbols/config:** same cookie-style split as DragonFly. **Deps/integration:** used by filesystem/stat callers. **Risks/study notes:** same minor-field nonlinearity caveat.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_linux.go`
**Purpose:** Linux/glibc-compatible `dev_t` packing/unpacking. **Key symbols/config:** split/merge masks handling legacy and extended major/minor bits. **Deps/integration:** core for interpreting `Stat_t` device IDs. **Risks/study notes:** bit math errors would silently corrupt device mapping; this file centralizes correctness.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_netbsd.go`
**Purpose:** NetBSD device number helpers. **Key symbols/config:** 12-bit major and split minor (`0xfff00000` + low byte). **Deps/integration:** NetBSD stat/device handling. **Risks/study notes:** mixed-field minor encoding needs careful interop.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_openbsd.go`
**Purpose:** OpenBSD device encode/decode helpers. **Key symbols/config:** 8-bit major, minor split between low and upper bits. **Deps/integration:** OpenBSD stat/device tooling. **Risks/study notes:** format differs from Linux/BSD peers; avoid cross-OS assumptions.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dev_zos.go`
**Purpose:** z/OS device number helpers. **Key symbols/config:** simple 16-bit major + 16-bit minor composition. **Deps/integration:** z/OS stat/device APIs. **Risks/study notes:** constrained width versus wider Linux `dev_t`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/dirent.go`
**Purpose:** Cross-Unix helpers for parsing raw directory entry buffers into names. **Key symbols/config:** endian-aware `readInt*`, `ParseDirent`, uses OS-specific `dirent*` field helpers from other files. **Deps/integration:** paired with `ReadDirent/Getdents/Getdirentries`; used by higher-level directory reads. **Risks/study notes:** malformed record lengths can terminate parsing; ignores `"."`/`".."`; parsing correctness depends on per-OS field extractors.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/endian_big.go`
**Purpose:** Compile-time endianness flag for big-endian architectures. **Key symbols/config:** `const isBigEndian = true` with arch build tags. **Deps/integration:** consumed by `dirent.go` integer readers and similar binary parsing. **Risks/study notes:** tag coverage must track supported arches.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/endian_little.go`
**Purpose:** Compile-time endianness flag for little-endian architectures. **Key symbols/config:** `const isBigEndian = false`. **Deps/integration:** counterpart to big-endian file. **Risks/study notes:** same tag-maintenance concern.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/env_unix.go`
**Purpose:** Environment variable wrappers. **Key symbols/config:** `Getenv/Setenv/Clearenv/Environ/Unsetenv`. **Deps/integration:** direct delegation to stdlib `syscall`. **Risks/study notes:** no extra semantics; mainly API consistency.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/fcntl.go`
**Purpose:** Generic `fcntl` wrappers for selected Unix OSes, including lock operations. **Key symbols/config:** `fcntl64Syscall` default `SYS_FCNTL`, `FcntlInt`, `FcntlFlock`. **Deps/integration:** syscall entrypoints and generated `Flock_t`; overridden by `fcntl_linux_32bit.go` when needed. **Risks/study notes:** wrong syscall number on 32-bit Linux would break lock ABI; handled via init override.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/fcntl_darwin.go`
**Purpose:** Darwin-specific fcntl wrappers including preallocation support. **Key symbols/config:** `FcntlInt`, `FcntlFlock`, `FcntlFstore`. **Deps/integration:** uses local `fcntl` wrapper and unsafe pointer casts. **Risks/study notes:** pointer-to-int conversion depends on platform pointer width assumptions already satisfied by target.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/fcntl_linux_32bit.go`
**Purpose:** Adjusts fcntl syscall number for Linux 32-bit targets. **Key symbols/config:** `init()` sets `fcntl64Syscall = SYS_FCNTL64`. **Deps/integration:** mutates global used by `fcntl.go`. **Risks/study notes:** init-order/global mutable configuration, but simple and intentional.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/fdset.go`
**Purpose:** Utility methods for `FdSet` bitmask manipulation. **Key symbols/config:** `Set/Clear/IsSet/Zero`, uses `NFDBITS`. **Deps/integration:** supports `Select`-based APIs. **Risks/study notes:** no bounds checks on `fd`; caller must ensure descriptor fits set size.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/gccgo.go`
**Purpose:** Syscall implementations for gccgo where gc assembly stubs are unavailable. **Key symbols/config:** `realSyscall*` externs, `Syscall*` and `RawSyscall*` wrappers with `syscall.Entersyscall/Exitsyscall`. **Deps/integration:** pairs with C bridge file. **Risks/study notes:** vararg syscall bridging and errno handling rely on C shim correctness.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/gccgo_c.c`
**Purpose:** C shim enabling gccgo to call varargs `syscall(2)`. **Key symbols/config:** `gccgoRealSyscall`, `gccgoRealSyscallNoError`, errno capture, symbol naming via `GOPKGPATH`. **Deps/integration:** linked by gccgo build tags with Go wrappers. **Risks/study notes:** symbol mangling and package-path macro correctness are essential for linkage.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/gccgo_linux_amd64.go`
**Purpose:** gccgo/linux/amd64 wrapper for `gettimeofday`. **Key symbols/config:** `realGettimeofday` extern, `gettimeofday` returns `syscall.GetErrno()` on negative result. **Deps/integration:** supplements gccgo syscall set with direct libc call. **Risks/study notes:** narrow platform-specific patch path.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ifreq_linux.go`
**Purpose:** Type-safe helpers around Linux `ifreq` union-based ioctl payloads. **Key symbols/config:** `Ifreq`, `NewIfreq`, `Inet4Addr/SetInet4Addr`, `Uint16/Uint32` accessors, internal `ifreqData` for pointer payload ioctls. **Deps/integration:** used by ethtool, hwtstamp, and netdevice ioctl wrappers. **Risks/study notes:** heavy `unsafe` use and strict layout assumptions; `clear()` is important to avoid stale union bytes leaking to kernel.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ioctl_linux.go`
**Purpose:** Extensive Linux ioctl convenience layer for many subsystems (RTC, ethtool, PTP, watchdog, loop, file clone/dedupe, HID, KCM, ifreq). **Key symbols/config:** `IoctlRetInt`, `IoctlGet/Set*`, `FdToClockID`, `IoctlFileDedupeRange` raw packing/unpacking, `ioctlIfreqData`. **Deps/integration:** depends on `ioctl/ioctlPtr`, `Ifreq` helpers, generated constants/structs; central integration point for Linux-specific control APIs. **Risks/study notes:** binary layout packing in dedupe path and pointer lifetimes are critical; many wrappers assume kernel struct compatibility and request-code correctness.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ioctl_signed.go`
**Purpose:** Signed-request ioctl wrappers for AIX/Solaris. **Key symbols/config:** `IoctlSetInt`, `IoctlSetPointerInt`, `IoctlSetString`, `IoctlGetInt`, termios/winsize helpers with `req int`. **Deps/integration:** typed API over shared internal ioctl helpers. **Risks/study notes:** request type width/sign differs from unsigned variant; misuse across OS-specific build tags would break calls.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ioctl_unsigned.go`
**Purpose:** Unsigned-request ioctl wrappers for Darwin/BSD/Linux/Hurd/OpenBSD family. **Key symbols/config:** same API shape as signed variant but `req uint`. **Deps/integration:** selected by build tags to match platform ioctl macro type. **Risks/study notes:** type mismatch avoided by split files; callers get consistent functions by platform.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ioctl_zos.go`
**Purpose:** z/OS ioctl helpers with termios special-casing. **Key symbols/config:** `IoctlSet/GetInt`, `IoctlSet/GetWinsize`, `IoctlSet/GetTermios`; uses `Tcsetattr/Tcgetattr` for valid termios reqs and `ENOSYS` otherwise. **Deps/integration:** adapts z/OS behavior differences while keeping API compatible. **Risks/study notes:** request validation is strict; divergent behavior from other Unix targets is intentional.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/mkall.sh`
**Purpose:** Main generation orchestrator for syscall/types/errors files per `GOOS/GOARCH`. **Key symbols/config:** `-n`, `-syscalls`, Docker path for Linux, large case matrix selecting `mksyscall/mkerrors/mksysnum/mktypes/mkasm`. **Deps/integration:** drives all codegen tools referenced in README; generates `zsyscall/zerrors/ztypes/zsysnum/zsysctl`. **Risks/study notes:** environment/toolchain sensitive; incorrect GOOS/GOARCH or stale URLs can produce wrong generated code.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/mkerrors.sh`
**Purpose:** Generates constants, errno/signal tables, and descriptions from C headers via preprocessor + cgo + helper C program. **Key symbols/config:** per-OS include blocks, large AWK regex filter, Linux Docker-guard (`GOLANG_SYS_BUILD=docker`), outputs constants and `errorList/signalList`. **Deps/integration:** feeds `zerrors_*` generation pipeline; heavy dependence on C compiler/header availability. **Risks/study notes:** regex-driven constant selection is fragile; header drift or compiler differences can alter output unexpectedly.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/mmap_nomremap.go`
**Purpose:** Initializes default mapper for OSes without `mremap`. **Key symbols/config:** global `mapper` as `mmapper{active map, mmap, munmap}`. **Deps/integration:** backing state for `Mmap/Munmap` lifecycle management elsewhere. **Risks/study notes:** no resize support by design on these targets.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/mremap.go`
**Purpose:** Linux/NetBSD mapper with `Mremap` support and tracked active mappings. **Key symbols/config:** `mremapMmapper`, `Mremap`, `MremapPtr`, flags checks (`mremapFixed`, `mremapDontunmap`), map keyed by last byte pointer. **Deps/integration:** extends shared `mmapper` with resize/readdress functionality. **Risks/study notes:** strict invariants (slice len==cap, ownership in `active`) prevent misuse; pointer-key strategy is subtle and important for safety.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/pagesize_unix.go`
**Purpose:** Exposes page size via runtime/syscall. **Key symbols/config:** `Getpagesize()` delegates to `syscall.Getpagesize`. **Deps/integration:** generic utility used by memory APIs. **Risks/study notes:** minimal.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/pledge_openbsd.go`
**Purpose:** OpenBSD `pledge(2)` wrappers with runtime version gate. **Key symbols/config:** `Pledge`, `PledgePromises`, `PledgeExecpromises`, `majmin`, `pledgeAvailable` (requires >=6.4 by parsed `uname`). **Deps/integration:** wraps generated `pledge` syscall and string-to-C conversions. **Risks/study notes:** version parsing assumes specific release string positions; nonstandard format could break availability detection.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ptrace_darwin.go`
**Purpose:** Darwin ptrace implementation bridge. **Key symbols/config:** `ptrace` delegates to `ptrace1`. **Deps/integration:** shared ptrace APIs route through this on darwin non-iOS. **Risks/study notes:** thin shim.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ptrace_ios.go`
**Purpose:** iOS ptrace stub. **Key symbols/config:** always returns `ENOTSUP`. **Deps/integration:** platform restriction handling. **Risks/study notes:** callers must expect unsupported behavior on iOS.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/race.go`
**Purpose:** Enables runtime race instrumentation hooks on supported OSes when built with `race`. **Key symbols/config:** `raceenabled=true`, wrappers to `runtime.Race*`. **Deps/integration:** used by I/O wrappers to annotate synchronization/memory access. **Risks/study notes:** build-tag-gated only; no-op behavior elsewhere.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/race0.go`
**Purpose:** No-op race hook implementations for non-race builds/other OSes. **Key symbols/config:** `raceenabled=false`, empty hook functions. **Deps/integration:** keeps shared code compileable without race runtime. **Risks/study notes:** ensures low overhead when race disabled.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/readdirent_getdents.go`
**Purpose:** Implements `ReadDirent` via `Getdents` on platforms that provide it. **Key symbols/config:** single wrapper function. **Deps/integration:** consumed by higher-level directory parsing (`ParseDirent`). **Risks/study notes:** behavior depends on underlying `Getdents` semantics.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go`
**Purpose:** Implements `ReadDirent` via `Getdirentries` on darwin/zos. **Key symbols/config:** allocates non-nil `basep` pointer each call due syscall requirement. **Deps/integration:** alternative backend for directory reads. **Risks/study notes:** per-call allocation noted by TODO; semantics rely on platform getdirentries variant.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sockcmsg_dragonfly.go`
**Purpose:** DragonFly-specific control-message alignment logic. **Key symbols/config:** `cmsgAlignOf` runtime ABI-version check with `_dragonflyABIChangeVersion`. **Deps/integration:** used by cmsg parsing/building helpers. **Risks/study notes:** runtime ABI detection failure would misalign ancillary data parsing.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sockcmsg_linux.go`
**Purpose:** Linux socket ancillary message helpers for credentials, pktinfo, and original-destination parsing. **Key symbols/config:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`, `ParseOrigDstAddr`. **Deps/integration:** built atop generic cmsg utilities and Linux socket structs/constants. **Risks/study notes:** assumes message payload sizes/types are valid; malformed control data can lead to bad casts if upstream validation is bypassed.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sockcmsg_unix.go`
**Purpose:** Cross-Unix core ancillary message APIs (length math, parsing, fd passing). **Key symbols/config:** `CmsgLen`, `CmsgSpace`, `ParseSocketControlMessage`, `ParseOneSocketControlMessage`, `UnixRights`, `ParseUnixRights`. **Deps/integration:** foundation used by OS-specific cmsg helpers. **Risks/study notes:** relies on alignment function and header `Len` correctness; returns `EINVAL` on malformed data.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sockcmsg_unix_other.go`
**Purpose:** Non-DragonFly alignment policy for control messages with per-OS/arch nuances. **Key symbols/config:** `cmsgAlignOf` runtime switch over `GOOS/GOARCH`; special cases (AIX no align, Solaris/Darwin 4-byte on 64-bit, NetBSD arm64 16-byte, z/OS `SizeofInt`). **Deps/integration:** shared by cmsg pack/unpack routines. **Risks/study notes:** alignment mismatches cause hard-to-debug ancillary parsing failures.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/sockcmsg_zos.go`
**Purpose:** z/OS ancillary helpers mirroring Linux credential/pktinfo builders/parsers. **Key symbols/config:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`. **Deps/integration:** extends generic cmsg support for z/OS build target. **Risks/study notes:** same type/size assumptions as Linux variant.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/symaddr_zos_s390x.s`
**Purpose:** Exposes addresses of selected function symbols for z/OS fix-up/indirection use. **Key symbols/config:** `getPipe2Addr`, `get_FlockAddr`, `get_GetxattrAddr`, etc., each returns symbol address. **Deps/integration:** supports z/OS runtime patching or dynamic binding logic in other files. **Risks/study notes:** symbol renames break this silently at build/link stage.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall.go`
**Purpose:** Package-level docs and string/byte conversion helpers used throughout syscall wrappers. **Key symbols/config:** `ByteSliceFromString`, `BytePtrFromString`, `ByteSliceToString`, `BytePtrToString`, `_zero`. **Deps/integration:** foundational utility functions for C-string interop and zero-byte safe pointers. **Risks/study notes:** `BytePtrToString` scans until NUL and can crash on invalid pointers; caller responsibility is explicit.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_aix.go`
**Purpose:** Main AIX syscall wrapper layer (handwritten + `//sys` generation directives). **Key symbols/config:** wrappers for path/utime/sockaddr/getwd/groups/accept/recvmsg/sendmsg/wait/ioctl/fcntl/etc.; `WaitStatus` semantics; many `//sys` declarations. **Deps/integration:** feeds `mksyscall` while providing AIX-specific behavior adjustments (e.g., `wait4` ERESTART loop, sockaddr handling). **Risks/study notes:** this dual role (runtime code + codegen input) is high-maintenance; subtle AIX quirks are encoded directly.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_aix_ppc.go`
**Purpose:** AIX/ppc arch-specific type setters, struct field-width adapters, and syscall bindings. **Key symbols/config:** `Getrlimit` alias to `getrlimit64`, `Seek` to `lseek64`, `mmap`, `SetLen` methods for `Iovec/Msghdr/Cmsghdr`, stat wrappers. **Deps/integration:** selected by arch tags to normalize API despite 32-bit ABI. **Risks/study notes:** width conversions (`int32/uint32`) can truncate if misused.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_aix_ppc64.go`
**Purpose:** AIX/ppc64-specific syscall and struct adaptation, including stat timestamp fixups. **Key symbols/config:** `mmap64`, 64-bit `SetLen`, `fixStatTimFields` shifting nanoseconds. **Deps/integration:** compensates codegen/type transformation mismatch (`StTimespec` vs `Timespec`) noted in comments. **Risks/study notes:** manual bit shifting for timestamps is subtle and regression-prone.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_bsd.go`
**Purpose:** Shared BSD wrapper layer with WaitStatus semantics, sockaddr conversion, sysctl helpers, socket/message helpers, and time/update utilities. **Key symbols/config:** `WaitStatus`, `Accept`, `Getsockname`, `recvmsgRaw/sendmsgN`, `Kevent`, `Sysctl*`, `Utimes*`, `Poll`, many `//sys` directives. **Deps/integration:** central shared backend for darwin/dragonfly/freebsd/netbsd/openbsd. **Risks/study notes:** broad surface area; subtle per-OS behaviors are abstracted here and delegated via extension hooks (`anyToSockaddrGOOS`).

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_darwin.go`
**Purpose:** Darwin-specific syscall wrappers, sockaddr extensions (ctl/vsock), direntry emulation, xattr wrappers, uname/sysctl logic, sendfile/readv/writev helpers, and many `//sys` declarations. **Key symbols/config:** `fdopendir/readdir_r`-based `Getdirentries`, `SockaddrCtl`, `SockaddrVM`, `nametomib`, xattr `xattrPointer`, `Connectx`, race-aware vectored I/O. **Deps/integration:** builds atop shared BSD layer and runtime libSystem trampolines; major darwin specialization point. **Risks/study notes:** `Getdirentries` emulation is intentionally imperfect/O(n²) for repeated scans; many unsafe conversions and Darwin-specific ABI assumptions.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_darwin_amd64.go`
**Purpose:** Darwin/amd64 arch glue (timespec/timeval setters, kevent init, len setters, syscall declarations/aliases). **Key symbols/config:** `Syscall9` decl, `SYS_*64`-mapped stat calls, `ptrace1`. **Deps/integration:** arch-specific bindings consumed by darwin generic file. **Risks/study notes:** aliasing to correct syscall numbers is critical.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_darwin_arm64.go`
**Purpose:** Darwin/arm64 arch glue analogous to amd64 variant. **Key symbols/config:** setter methods, `Syscall9` decl, direct stat/ptrace syscall declarations. **Deps/integration:** selected by build tags for arm64 darwin. **Risks/study notes:** comment notes “sic” on `Syscall9` declaration; indicates compatibility artifact.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go`
**Purpose:** Declares and linknames runtime/syscall entrypoints used by darwin wrappers. **Key symbols/config:** `syscall_syscall*`, `syscall_rawSyscall*`, `//go:linkname` to `syscall` package internals. **Deps/integration:** critical plumbing between `unix` package and stdlib/runtime syscall implementations on darwin. **Risks/study notes:** internal symbol coupling can break with runtime/std changes.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_dragonfly.go`
**Purpose:** DragonFly-specific syscall wrappers and quirks (ABI detection, dirent interpretation, pipe semantics, uname/sysctl handling, Dup3 emulation). **Key symbols/config:** `supportsABI`, `_dragonflyABIChangeVersion`, `direntReclen` recompute, `Pipe/Pipe2`, `extpread/extpwrite`, `sysctlUname`, many `//sys` bindings. **Deps/integration:** extends shared BSD layer with DragonFly behaviors and kernel ABI differences. **Risks/study notes:** runtime ABI/version logic and custom dirent sizing are key correctness areas.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_dragonfly_amd64.go`
**Purpose:** DragonFly/amd64 arch-specific setters and sendfile syscall wrapper using `Syscall9`. **Key symbols/config:** `SetKevent`, `SetLen` methods, `sendfile` capturing `writtenOut`, external `Syscall9` decl. **Deps/integration:** arch implementation backing generic DragonFly wrappers. **Risks/study notes:** manual `Syscall9` argument ordering and written-byte extraction must match kernel ABI exactly.

