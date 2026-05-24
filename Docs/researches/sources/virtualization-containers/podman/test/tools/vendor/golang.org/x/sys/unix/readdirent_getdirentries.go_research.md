# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go

Source group: `group-035022-9411edb534c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/.gitignore`
- **Purpose:** Ignore local build/test artifacts in vendored `x/sys/unix`.
- **Key entries:** `_obj/`, `unix.test`.
- **Integration role:** Keeps generated test binaries/object dirs out of VCS diffs.
- **Risk/study note:** Minimal; confirms this vendor tree historically supports local generation/testing.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/README.md`
- **Purpose:** Authoritative guide for generating `x/sys/unix` syscall/types/constants.
- **Key configuration:** Dual build systems (old host-header based; new Docker-based, Linux-focused), per-OS generators (`mksyscall`, `mksysnum`, `mkerrors`, `types.go` + `godefs` + `mkpost`, asm stubs, `mkmerge`).
- **Dependencies:** `bash`, `go`, and for new flow `docker`; OS/arch-specific inputs from kernel/libc headers.
- **Integration role:** Explains how vendored generated files are produced and why reproducibility differs by OS.
- **Risks/study notes:** Host-header drift in old system; Docker flow central for deterministic Linux outputs; manual parsing rules in generators are common breakpoints.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/affinity_linux.go`
- **Purpose:** Linux CPU affinity API (`SchedGetaffinity`, `SchedSetaffinity`) and `CPUSet` helpers.
- **Key symbols:** `CPUSet`, `schedAffinity`, bit helpers (`Set/Clear/IsSet/Count`, `Fill/Zero`), constants `_CPU_SETSIZE/_NCPUBITS`.
- **Dependencies:** `RawSyscall`, syscall numbers `SYS_SCHED_*`, `unsafe`, `math/bits`.
- **Integration role:** Safe-ish wrapper around low-level affinity mask manipulation.
- **Risks/study notes:** Out-of-range CPU indices are silently ignored by helpers; `Fill` relies on kernel ignoring invalid bits.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/aliases.go`
- **Purpose:** Re-export common syscall types for supported Unix targets.
- **Key symbols:** `type Signal`, `Errno`, `SysProcAttr` aliases.
- **Dependencies:** stdlib `syscall`.
- **Integration role:** API convenience/compatibility layer.
- **Risks/study notes:** Tight coupling to `syscall` package type definitions.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_aix_ppc64.s`
- **Purpose:** AIX ppc64 assembly trampolines to syscall package runtime implementations.
- **Key symbols:** `syscall6`, `rawSyscall6` jump stubs.
- **Dependencies:** `syscall·syscall6/rawSyscall6`.
- **Integration role:** Connects `x/sys/unix` ABI entrypoints to runtime-backed syscall logic.
- **Risks/study notes:** Very small surface; correctness depends on external runtime symbols.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_bsd_386.s`
- **Purpose:** BSD/386 syscall trampoline layer.
- **Key symbols:** `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6`.
- **Dependencies:** `syscall` package asm symbols.
- **Integration role:** Avoids duplicating syscall mechanics in `x/sys`.
- **Risks/study notes:** ABI/frame sizes must match Go calling convention.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_bsd_amd64.s`
- **Purpose:** BSD/amd64 syscall trampolines.
- **Key symbols:** Same 5 syscall entrypoints as 386 variant.
- **Dependencies:** `syscall·*` runtime stubs.
- **Integration role:** Architecture-specific call frame wiring.
- **Risks/study notes:** Mostly maintenance of signatures/stack sizes.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_bsd_arm.s`
- **Purpose:** BSD/arm syscall trampolines.
- **Key symbols:** Branch (`B`) stubs for syscall entrypoints.
- **Dependencies:** `syscall` symbols.
- **Integration role:** ARM-specific branch linkage.
- **Risks/study notes:** No extra logic; ABI drift is primary concern.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_bsd_arm64.s`
- **Purpose:** BSD/arm64 syscall trampolines.
- **Key symbols/deps/integration:** Same pattern as other BSD asm stubs.
- **Risks/study notes:** Keep frame annotations aligned with Go toolchain expectations.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_bsd_ppc64.s`
- **Purpose:** BSD/ppc64 syscall trampoline set.
- **Key symbols:** Standard syscall/raw syscall entrypoints.
- **Dependencies:** `syscall` package implementations.
- **Integration role:** Portability coverage for ppc64 BSD targets.
- **Risks/study notes:** Limited logic; correctness is mostly linkage.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_bsd_riscv64.s`
- **Purpose:** BSD/riscv64 syscall trampolines.
- **Key symbols/deps:** Standard jump stubs to `syscall`.
- **Integration role:** Enables Unix package on riscv64 BSD-like targets.
- **Risks/study notes:** Similar low-risk trampoline file.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_386.s`
- **Purpose:** Linux/386 syscall entrypoints, including explicit `*NoError` fast paths.
- **Key symbols:** `SyscallNoError`, `RawSyscallNoError`, `socketcall`, `seek`; uses `int 0x80`.
- **Dependencies:** runtime `entersyscall/exitsyscall`, `syscall` package trampolines.
- **Integration role:** Provides 386-specific syscall behavior for wrappers needing no errno conversion.
- **Risks/study notes:** Legacy syscall path (`int 0x80`) and register conventions are fragile for modifications.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_amd64.s`
- **Purpose:** Linux/amd64 syscall trampolines plus `NoError` variants.
- **Key symbols:** `SyscallNoError`, `RawSyscallNoError`, `gettimeofday`.
- **Dependencies:** `SYSCALL` instruction, runtime scheduler hooks.
- **Integration role:** Core low-level glue for many generated wrappers.
- **Risks/study notes:** Must preserve register assignments (DI/SI/DX/R10/R8/R9, AX trap).

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_arm.s`
- **Purpose:** Linux/arm syscall trampoline and `NoError` helpers.
- **Key symbols:** `SWI` syscall path, `seek` trampoline.
- **Dependencies:** runtime enter/exit syscall.
- **Integration role:** ARM syscall ABI support.
- **Risks/study notes:** Register usage (R7 trap) and zeroed extra args are critical.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_arm64.s`
- **Purpose:** Linux/arm64 syscall trampolines with `SVC`.
- **Key symbols:** `SyscallNoError`, `RawSyscallNoError`.
- **Dependencies:** runtime hooks, syscall symbols.
- **Integration role:** arm64 low-level backend for unix wrappers.
- **Risks/study notes:** Correct trap register (`R8`) and return register mapping required.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_loong64.s`
- **Purpose:** Linux/loong64 trampolines and no-error syscalls.
- **Key symbols:** `SYSCALL`, `runtime·enter/exitsyscall`.
- **Dependencies:** syscall/runtime symbol set.
- **Integration role:** LoongArch support in Unix package.
- **Risks/study notes:** `r2` intentionally fixed to zero comment indicates ABI nuance.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_mips64x.s`
- **Purpose:** Linux mips64/mips64le syscall stubs + `NoError`.
- **Key symbols:** trap in `R2`, returns in `R2/R3`.
- **Dependencies:** runtime hooks and syscall trampolines.
- **Integration role:** MIPS64 architecture compatibility.
- **Risks/study notes:** Endianness/ABI variants share this file; register protocol is sensitive.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_mipsx.s`
- **Purpose:** Linux mips/mipsle syscall stubs with `Syscall9` support.
- **Key symbols:** 32-bit register-width syscall paths.
- **Dependencies:** runtime + syscall package.
- **Integration role:** 32-bit MIPS backend.
- **Risks/study notes:** Multiple entry variants increase ABI mismatch risk.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_ppc64x.s`
- **Purpose:** Linux ppc64/ppc64le no-error syscall entrypoints only.
- **Key symbols:** `SyscallNoError`, `RawSyscallNoError`.
- **Dependencies:** runtime hooks and `SYSCALL R9`.
- **Integration role:** Complements generic stubs elsewhere for ppc64 no-error semantics.
- **Risks/study notes:** Limited scope but critical for wrappers expecting no errno translation.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_riscv64.s`
- **Purpose:** Linux/riscv64 stubs and `NoError` syscall path.
- **Key symbols:** `ECALL`, trap in `A7`.
- **Dependencies:** runtime hooks and syscall trampolines.
- **Integration role:** RISC-V syscall ABI bridge.
- **Risks/study notes:** Return register handling (`A0/A1`) must stay aligned.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_linux_s390x.s`
- **Purpose:** Linux/s390x syscall stubs and no-error variants.
- **Key symbols:** `SYSCALL`, branch (`BR`) trampolines.
- **Dependencies:** runtime hooks, syscall package.
- **Integration role:** s390x architecture support.
- **Risks/study notes:** main risk is low-level ABI/regression during toolchain updates.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_openbsd_mips64.s`
- **Purpose:** OpenBSD/mips64 syscall trampoline layer.
- **Key symbols:** standard syscall/raw syscall functions.
- **Dependencies:** `syscall` package symbol implementations.
- **Integration role:** OpenBSD mips64 compatibility.
- **Risks/study notes:** thin shim; primarily linkage maintenance.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_solaris_amd64.s`
- **Purpose:** Solaris amd64 trampolines for `sysvicall6` variants.
- **Key symbols:** `sysvicall6`, `rawSysvicall6`.
- **Dependencies:** `syscall` package symbols, runtime syscall_solaris implementation.
- **Integration role:** Bridges SysV-style calling path on Solaris.
- **Risks/study notes:** naming/ABI coupling to runtime is key.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/asm_zos_s390x.s`
- **Purpose:** Large z/OS LE/USS interoperability layer (errno access, SVC load/unload/call, pointer safety helpers, LE function call adapters).
- **Key symbols:** `initZosLibVec`, `svcCall/svcLoad/svcUnload`, `CallLeFuncWithErr`, `CallLeFuncWithPtrReturn`, `ptrtest`, `safeload`, low-level control area offsets/macros.
- **Dependencies:** z/OS internal control blocks, runtime save/load g, assembler byte sequences, CAA/LCA layout.
- **Integration role:** Core machinery enabling Go wrappers to call z/OS services and LE functions safely.
- **Risks/study notes:** Highest complexity/risk in set; tightly bound to undocumented-ish offsets and stack model; regressions likely if z/OS ABI/layout changes.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/auxv.go`
- **Purpose:** Expose ELF auxiliary vector via runtime hook on Go 1.21+.
- **Key symbols:** `Auxv()`, `runtime_getAuxv` (`go:linkname`), returns `[][2]uintptr`.
- **Dependencies:** runtime internal `getAuxv`, `unsafe.Slice`, `syscall` errors.
- **Integration role:** Gives low-level consumers access to auxv without procfs parsing.
- **Risks/study notes:** Depends on runtime internal symbol stability; handles odd length/empty vector defensively.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/auxv_unsupported.go`
- **Purpose:** Fallback `Auxv` on pre-Go1.21 builds.
- **Key symbols:** always returns `ENOTSUP`.
- **Dependencies:** `syscall`.
- **Integration role:** API compatibility across Go versions.
- **Risks/study notes:** Consumers must tolerate feature unavailability.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/bluetooth_linux.go`
- **Purpose:** Linux Bluetooth protocol/socket level constants.
- **Key symbols:** `BTPROTO_*`, `HCI_CHANNEL_*`, `SOL_BLUETOOTH/HCI/...`.
- **Dependencies:** none (constant definitions).
- **Integration role:** Used by socket/ioctl helpers and caller code building Bluetooth sockets.
- **Risks/study notes:** Constant drift with kernel headers possible.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/bpxsvc_zos.go`
- **Purpose:** High-level z/OS BPX service wrappers and z/OS-specific structs/constants.
- **Key symbols:** `BpxOpen/Close/Stat/LStat/FStat`, `BpxChattr*`, `BpxCondTimedWait`, `BpxGetthent`, `ZosJobname`, `Bpx4ptq`, `Bpx4ptr`, many `PT_*` ptrace-like constants, converters `A2e/E2a`.
- **Dependencies:** `bpxcall` asm bridge, `unsafe`, EBCDIC conversion funcs, z/OS struct layouts.
- **Integration role:** User-space API surface for USS/BPX operations not covered by generic Unix syscalls.
- **Risks/study notes:** Fixed-size buffers (1024 path), packed-struct/alignment assumptions (`Pgtha`), heavy ABI specificity.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/bpxsvc_zos.s`
- **Purpose:** z/OS assembly for BPX service dispatch and ASCII/EBCDIC translation.
- **Key symbols:** `bpxcall`, `A2e`, `E2a`, translation tables, TROO loop.
- **Dependencies:** z/OS vector table offsets, register conventions.
- **Integration role:** Execution core behind Go BPX wrappers.
- **Risks/study notes:** Hand-coded tables/branch bytes are error-prone; correctness critical for path/string handling on z/OS.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/cap_freebsd.go`
- **Purpose:** Go-side manipulation of FreeBSD Capsicum `CapRights`.
- **Key symbols:** `CapRightsSet/Clear/IsSet/Init/Limit/Get`, version/index helpers (`capidxbit`, `capver`, `bit2idx`).
- **Dependencies:** FreeBSD constants/types (`CAP_RIGHTS_VERSION_00`, `CapRights`), lower-level syscalls `capRightsLimit/get`.
- **Integration role:** Safe API over packed rights bitfields and versioned format.
- **Risks/study notes:** Strong invariants; index/version mismatch checks guard corruption but make portability brittle to future format revisions.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/constants.go`
- **Purpose:** Cross-Unix access mode constants.
- **Key symbols:** `R_OK`, `W_OK`, `X_OK`.
- **Dependencies:** none.
- **Integration role:** Shared flags for access checks.
- **Risks/study notes:** trivial.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_aix_ppc.go`
- **Purpose:** AIX/ppc device major/minor encode/decode helpers.
- **Key symbols:** `Major`, `Minor`, `Mkdev`.
- **Dependencies:** none.
- **Integration role:** Stat/device-node utility compatibility.
- **Risks/study notes:** Comments say “Linux device number” though file is AIX; likely wording carryover.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_aix_ppc64.go`
- **Purpose:** AIX/ppc64 device number encoding with high-bit marker.
- **Key symbols:** `DEVNO64` bit, `Major/Minor/Mkdev`.
- **Dependencies:** none.
- **Integration role:** Correct dev_t composition for AIX ppc64.
- **Risks/study notes:** Encoding differs significantly from 32-bit AIX; misuse across arches will break device IDs.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_darwin.go`
- **Purpose:** Darwin dev_t encode/decode helpers.
- **Key symbols:** major in high 8 bits, 24-bit minor.
- **Integration role:** platform-correct device ID operations.
- **Risks/study notes:** Assumes Darwin header layout; safe for scoped target.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_dragonfly.go`
- **Purpose:** DragonFly dev_t helpers.
- **Key symbols:** cookie-like minor encoding (`0xffff00ff` mask).
- **Integration role:** matches DragonFly `sys/types.h` semantics.
- **Risks/study notes:** Nonlinear minor layout can surprise generic code.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_freebsd.go`
- **Purpose:** FreeBSD dev_t helpers (same style as DragonFly).
- **Key symbols:** `Major` shift 8, `Minor` masked.
- **Integration role:** FreeBSD device ID support.
- **Risks/study notes:** same cookie-style minor caveat.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_linux.go`
- **Purpose:** Linux/glibc-compatible 64-bit dev_t encoding/decoding.
- **Key symbols:** bit-split masks for 32-bit major/minor.
- **Integration role:** foundational helper for stat/device operations.
- **Risks/study notes:** Bit math easy to regress; good candidate for round-trip tests.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_netbsd.go`
- **Purpose:** NetBSD dev_t encode/decode helpers.
- **Key symbols:** major in bits `0x000fff00`, minor split low/high.
- **Integration role:** NetBSD compatibility layer.
- **Risks/study notes:** Arch-/OS-specific bit layout must remain exact.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_openbsd.go`
- **Purpose:** OpenBSD dev_t helpers.
- **Key symbols:** major 8-bit slot, minor split with high portion shifted.
- **Integration role:** OpenBSD stat/device correctness.
- **Risks/study notes:** Similar bitfield fragility as other `dev_*` files.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dev_zos.go`
- **Purpose:** z/OS device major/minor helpers.
- **Key symbols:** 16-bit major/minor halves.
- **Integration role:** z/OS stat/dev portability.
- **Risks/study notes:** constrained to `zos && s390x`.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/dirent.go`
- **Purpose:** Portable dirent byte parsing and directory entry extraction.
- **Key symbols:** `readInt{BE,LE}`, `ParseDirent`.
- **Dependencies:** `isBigEndian`, per-OS `dirent*` helpers, `unsafe.Offsetof`.
- **Integration role:** shared parsing path for `ReadDirent`/`Getdents` consumers.
- **Risks/study notes:** Bounds checks are careful; panic on unsupported integer size by design.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/endian_big.go`
- **Purpose:** Compile-time endianness flag for big-endian arches.
- **Key symbol:** `const isBigEndian = true`.
- **Integration role:** enables generic byte parsing decisions.
- **Risks/study notes:** Build-tag coverage must track new architectures.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/endian_little.go`
- **Purpose:** Compile-time little-endian flag.
- **Key symbol:** `isBigEndian = false`.
- **Integration role:** counterpart to `endian_big.go`.
- **Risks/study notes:** same tag-maintenance concern.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/env_unix.go`
- **Purpose:** Pass-through environment variable helpers.
- **Key symbols:** `Getenv/Setenv/Clearenv/Environ/Unsetenv`.
- **Dependencies:** stdlib `syscall`.
- **Integration role:** keeps API parity inside `unix` package.
- **Risks/study notes:** minimal; behavior delegated fully to `syscall`.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/fcntl.go`
- **Purpose:** Generic `fcntl` wrappers for Linux/FreeBSD/NetBSD/DragonFly.
- **Key symbols:** `fcntl64Syscall` override point, `FcntlInt`, `FcntlFlock`.
- **Dependencies:** `Syscall`, `unsafe`, `SYS_FCNTL` or `SYS_FCNTL64`.
- **Integration role:** unified API over arch-specific syscall numbers.
- **Risks/study notes:** 32-bit Linux mismatch handled separately by init override.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/fcntl_darwin.go`
- **Purpose:** Darwin-specific `fcntl` wrappers including `F_PREALLOCATE`.
- **Key symbols:** `FcntlFstore`.
- **Dependencies:** local `fcntl`, `unsafe`.
- **Integration role:** extends common API with Darwin-only command support.
- **Risks/study notes:** pointer-to-int casts rely on Darwin ABI expectations.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/fcntl_linux_32bit.go`
- **Purpose:** Linux 32-bit init fixup to use `SYS_FCNTL64`.
- **Key symbols:** `init()` assigns `fcntl64Syscall`.
- **Integration role:** correctness shim for struct size expectations.
- **Risks/study notes:** silent but critical for file locking semantics on 32-bit.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/fdset.go`
- **Purpose:** Bitset helpers for `FdSet` used by `select`.
- **Key symbols:** `Set/Clear/IsSet/Zero`.
- **Dependencies:** `NFDBITS`, generated `FdSet` layout.
- **Integration role:** utility methods reduce manual bit fiddling.
- **Risks/study notes:** no bounds checks; caller must ensure fd range.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/gccgo.go`
- **Purpose:** GCCGo implementation of syscall entrypoints in pure Go + C bridge.
- **Key symbols:** `realSyscall*` externs, `Syscall*` and `RawSyscall*` wrappers with `Entersyscall/Exitsyscall`.
- **Dependencies:** stdlib `syscall`, companion `gccgo_c.c`.
- **Integration role:** replaces gc asm dependencies for gccgo builds.
- **Risks/study notes:** ABI contract with C bridge must remain aligned.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/gccgo_c.c`
- **Purpose:** C varargs bridge for gccgo to invoke `syscall(2)` and capture errno.
- **Key symbols:** `gccgoRealSyscall`, `gccgoRealSyscallNoError`, symbol renaming via `GOPKGPATH`.
- **Dependencies:** libc `syscall`, `errno`.
- **Integration role:** enables gccgo syscall backend where direct varargs interop is unavailable.
- **Risks/study notes:** Symbol prefix/path macros are toolchain-sensitive.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/gccgo_linux_amd64.go`
- **Purpose:** gccgo/linux/amd64 `gettimeofday` helper binding.
- **Key symbols:** `realGettimeofday` extern, `gettimeofday`.
- **Dependencies:** `syscall.GetErrno`.
- **Integration role:** fills platform function gap in gccgo path.
- **Risks/study notes:** relies on C extern correctness.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ifreq_linux.go`
- **Purpose:** Type-safe Linux `ifreq` wrapper and union accessors.
- **Key symbols:** `Ifreq`, `NewIfreq`, `Inet4Addr/SetInet4Addr`, `Uint16/Uint32` setters/getters, `ifreqData`.
- **Dependencies:** generated `ifreq` layout, `unsafe`, constants (`IFNAMSIZ`, `AF_INET`).
- **Integration role:** safer netdevice ioctl construction for ethtool/hwtstamp/etc.
- **Risks/study notes:** `unsafe` reinterpretation must match kernel struct packing exactly.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ioctl_linux.go`
- **Purpose:** Rich Linux ioctl convenience API for RTC, ethtool, PTP, watchdog, file clone/dedupe, HID, KCM, loop devices, etc.
- **Key symbols:** `IoctlRetInt`, many `IoctlGet/Set*` helpers, `FdToClockID`, `IoctlFileDedupeRange`.
- **Dependencies:** low-level `ioctl/ioctlPtr`, `Ifreq` helpers, many generated structs/constants.
- **Integration role:** central typed ioctl layer used by higher-level packages/tools.
- **Risks/study notes:** Variable-size marshalling (`FileDedupeRange`) is subtle; kernel ioctl ABI/version changes can break behavior.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ioctl_signed.go`
- **Purpose:** Signed `req` ioctl wrapper variants for AIX/Solaris.
- **Key symbols:** `IoctlSetInt/PointerInt/String/Winsize/Termios`, `IoctlGet*`.
- **Dependencies:** `ioctl/ioctlPtr`, `unsafe`.
- **Integration role:** keeps API consistent despite platform ioctl signature differences.
- **Risks/study notes:** request-type mismatch avoided by build split; wrong file inclusion would break calls.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ioctl_unsigned.go`
- **Purpose:** Unsigned `req` ioctl wrappers for most Unix-like targets.
- **Key symbols:** same API as signed variant with `uint req`.
- **Integration role:** primary ioctl helper set for Linux/BSD/Darwin.
- **Risks/study notes:** parity with signed version should be maintained.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ioctl_zos.go`
- **Purpose:** z/OS ioctl helpers including termios via `Tcsetattr/Tcgetattr`.
- **Key symbols:** `IoctlSetTermios` req whitelist (`TCSETS*`), `IoctlGetTermios` (`TCGETS`).
- **Dependencies:** `runtime.KeepAlive`, `ioctlPtr`, z/OS termios functions.
- **Integration role:** adapts z/OS differences while preserving common API.
- **Risks/study notes:** returns `ENOSYS` for unsupported req values; callers must handle.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/mkall.sh`
- **Purpose:** Top-level generation orchestrator for `x/sys/unix` artifacts.
- **Key configuration:** selects per-`GOOS_GOARCH` generator commands; Linux path enforces Docker workflow; supports dry-run `-n`.
- **Dependencies:** shell tools, Go generators, optionally Docker, OS-specific source URLs for syscall masters.
- **Integration role:** reproducible (or legacy host-based) codegen entrypoint.
- **Risks/study notes:** large case matrix easy to drift; network-based syscall master URLs introduce external dependency.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/mkerrors.sh`
- **Purpose:** Generate constants/errors/signals tables from C headers/preprocessor.
- **Key symbols/config:** massive per-OS `#include` blocks + awk filters; emits Go consts and runtime lookup tables from compiled C helper.
- **Dependencies:** C compiler (`cc/gcc`), `go tool cgo`, awk/sed/sort, OS headers; Linux enforces Docker flag guard.
- **Integration role:** source of `zerrors_*` and error/signal descriptive tables.
- **Risks/study notes:** regex-based constant selection is brittle; header changes can silently add/drop constants.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/mmap_nomremap.go`
- **Purpose:** Initialize standard mmap manager on platforms without `mremap`.
- **Key symbols:** package-global `mapper` (`mmapper` with `active` map).
- **Dependencies:** `mmap/munmap` funcs.
- **Integration role:** backend for `Mmap/Munmap` tracking.
- **Risks/study notes:** no remap support by design for listed OSes.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/mremap.go`
- **Purpose:** Linux/NetBSD `mremap`-aware mapper extension.
- **Key symbols:** `mremapMmapper`, `Mremap`, `MremapPtr`, flag checks (`mremapFixed`, `mremapDontunmap`).
- **Dependencies:** `unsafe`, mmapper active map locking.
- **Integration role:** supports resizing/remapping mapped regions while tracking ownership.
- **Risks/study notes:** strict validation against tracked slices; misuse of untracked/reshaped slices yields `EINVAL`.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/pagesize_unix.go`
- **Purpose:** expose runtime page size.
- **Key symbol:** `Getpagesize` passthrough.
- **Dependencies:** `syscall.Getpagesize`.
- **Integration role:** common utility for memory-related wrappers.
- **Risks/study notes:** trivial.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/pledge_openbsd.go`
- **Purpose:** OpenBSD `pledge(2)` wrappers with version gating.
- **Key symbols:** `Pledge`, `PledgePromises`, `PledgeExecpromises`, `majmin`, `pledgeAvailable`.
- **Dependencies:** `Uname`, string-to-C helpers, internal `pledge` syscall wrapper.
- **Integration role:** safer API surface around promise/execpromise toggling.
- **Risks/study notes:** version parsing uses fixed character positions in `Utsname.Release`; may fail on unexpected format.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ptrace_darwin.go`
- **Purpose:** Darwin ptrace dispatcher to generated `ptrace1`.
- **Key symbol:** `ptrace(...)`.
- **Integration role:** hides OS-specific implementation split.
- **Risks/study notes:** excluded on iOS for policy reasons.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ptrace_ios.go`
- **Purpose:** iOS ptrace stub.
- **Key behavior:** always `ENOTSUP`.
- **Integration role:** API compatibility on unsupported platform.
- **Risks/study notes:** callers must handle non-support.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/race.go`
- **Purpose:** Race-enabled hooks for selected OSes.
- **Key symbols:** `raceenabled = true`, wrappers to `runtime.Race*`.
- **Dependencies:** `runtime`, `unsafe`.
- **Integration role:** allows syscall wrappers to annotate memory sync for race detector.
- **Risks/study notes:** build-tag constrained; must match race-enabled platforms.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/race0.go`
- **Purpose:** no-op race hook implementations when race detector inactive/unsupported.
- **Key symbols:** `raceenabled = false`.
- **Integration role:** keeps callsites simple without build-time conditionals.
- **Risks/study notes:** none beyond ensuring tags complement `race.go`.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/readdirent_getdents.go`
- **Purpose:** `ReadDirent` implementation via `Getdents`.
- **Integration role:** abstraction layer over OS-specific directory read syscall.
- **Risks/study notes:** tiny indirection.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go`
- **Purpose:** `ReadDirent` variant using `Getdirentries` (Darwin/zOS).
- **Key detail:** allocates dummy `basep` pointer due to syscall contract.
- **Integration role:** aligns API across differing kernel interfaces.
- **Risks/study notes:** repeated allocation per call (noted TODO).

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/sockcmsg_dragonfly.go`
- **Purpose:** DragonFly-specific control message alignment logic.
- **Key symbols:** `cmsgAlignOf`, `_dragonflyABIChangeVersion`, `supportsABI`.
- **Dependencies:** runtime ABI detection from `syscall_dragonfly.go`.
- **Integration role:** correct ancillary data parsing/packing across ABI boundary.
- **Risks/study notes:** runtime version check critical for compatibility with pre-2019 kernels.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/sockcmsg_linux.go`
- **Purpose:** Linux-specific control message helpers (credentials, pktinfo, original dst addr parsing).
- **Key symbols:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`, `ParseOrigDstAddr`.
- **Dependencies:** `unsafe`, socket constants/types.
- **Integration role:** convenient typed ancillary message utilities.
- **Risks/study notes:** assumes control data contains expected struct size/layout.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/sockcmsg_unix.go`
- **Purpose:** Generic Unix control message parsing/building.
- **Key symbols:** `CmsgLen`, `CmsgSpace`, `ParseSocketControlMessage`, `ParseOneSocketControlMessage`, `UnixRights`, `ParseUnixRights`.
- **Dependencies:** platform `cmsgAlignOf`, `unsafe`.
- **Integration role:** foundational ancillary-message API used across Unix targets.
- **Risks/study notes:** malformed buffer handling returns `EINVAL`; alignment correctness delegated to OS-specific helper.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/sockcmsg_unix_other.go`
- **Purpose:** `cmsgAlignOf` for non-DragonFly targets with OS/arch special cases.
- **Key configuration:** alignment overrides for AIX, Darwin/Solaris/Illumos, NetBSD/OpenBSD ARM variants, z/OS int-size alignment.
- **Dependencies:** `runtime`.
- **Integration role:** ensures ancillary data alignment matches kernel ABI.
- **Risks/study notes:** subtle cross-platform behavior; wrong alignment corrupts control message parsing.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/sockcmsg_zos.go`
- **Purpose:** z/OS control message helpers (credentials and pktinfo encoders/decoders).
- **Key symbols:** same surface as Linux minus original-dst parser.
- **Dependencies:** `unsafe`, common `Cmsghdr` helpers.
- **Integration role:** z/OS parity for key socket ancillary operations.
- **Risks/study notes:** depends on z/OS constants/struct layout fidelity.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/symaddr_zos_s390x.s`
- **Purpose:** expose function symbol addresses for z/OS fix-up/indirection logic.
- **Key symbols:** `getPipe2Addr`, `get_FlockAddr`, `get_GetxattrAddr`, etc.
- **Dependencies:** direct references to Go function symbols.
- **Integration role:** likely supports dynamic patching/registration of wrappers.
- **Risks/study notes:** fragile if function names/signatures change.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall.go`
- **Purpose:** base package docs + core byte/string conversion utilities for syscall boundaries.
- **Key symbols:** `ByteSliceFromString`, `BytePtrFromString`, `ByteSliceToString`, `BytePtrToString`, `_zero`.
- **Dependencies:** `bytes`, `strings`, `unsafe`.
- **Integration role:** ubiquitous helpers used by many wrappers.
- **Risks/study notes:** `BytePtrToString` scans until NUL and can crash on invalid pointers by contract.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_aix.go`
- **Purpose:** AIX-specific syscall wrappers, socket/address conversion, wait/group/env/file helpers, and extensive `//sys` declarations for generator input.
- **Key symbols:** `Access/Chmod/Chown` wrappers via `*at`, `Utimes*`, sockaddr methods, `Accept`, `recvmsgRaw/sendmsgN`, `Wait4`, `Pipe`, `Poll`, many direct syscalls.
- **Dependencies:** generated stubs from `mksyscall`, runtime syscall entrypoints, `unsafe`.
- **Integration role:** principal AIX implementation file feeding both runtime and code generation.
- **Risks/study notes:** mixed handwritten/generated interface is dense; comments note AIX-specific oddities (e.g., `ERESTART`, `fcntl` caveat).

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_aix_ppc.go`
- **Purpose:** AIX/ppc arch-specific type sizing and syscall mappings.
- **Key symbols:** `Getrlimit` alias to `getrlimit64`, `Seek` alias to `lseek64`, setter methods (`Iovec/Msghdr/Cmsghdr`), stat wrappers.
- **Dependencies:** generated types with 32-bit field widths.
- **Integration role:** normalizes struct method behavior for shared higher-level code.
- **Risks/study notes:** field-size assumptions tied to generated `ztypes`.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_aix_ppc64.go`
- **Purpose:** AIX/ppc64 arch glue including stat timestamp fixups.
- **Key symbols:** `fixStatTimFields` (right-shifts nsec), mmap alias to `mmap64`, setter methods.
- **Dependencies:** generated types where `StTimespec`/`Timespec` mismatch occurs.
- **Integration role:** compensates codegen type coercion artifact on ppc64.
- **Risks/study notes:** manual post-fix of nanoseconds is subtle and easy to overlook in future refactors.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_bsd.go`
- **Purpose:** Shared BSD syscall wrappers and helper logic (wait status, sockaddr conversion, sysctl helpers, kevent, utimes, poll, etc.).
- **Key symbols:** `WaitStatus` methods, `Accept/Getsockname`, `Sysctl*` family, `sendmsgN/recvmsgRaw`, `Kevent`.
- **Dependencies:** generated syscalls, runtime/OS-specific helper `anyToSockaddrGOOS`.
- **Integration role:** large common base reused by Darwin/FreeBSD/NetBSD/OpenBSD/DragonFly.
- **Risks/study notes:** broad surface; behavior differences hidden behind runtime.GOOS checks can be tricky.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_darwin.go`
- **Purpose:** Darwin-specific syscall wrappers, extra sockaddr types (control/vsock), xattr wrappers, sysctl-based uname, readv/writev race hooks, and many `//sys` declarations.
- **Key symbols:** `Getdirentries` emulation, `SockaddrCtl`, `SockaddrVM`, `nametomib`, xattr wrappers, `Connectx`, `Sendfile`, `SysctlKinfoProc*`.
- **Dependencies:** libc trampolines (`syscall_darwin_libSystem.go`), generated stubs, unsafe casting.
- **Integration role:** primary Darwin implementation and generator input.
- **Risks/study notes:** emulated `Getdirentries` is intentionally approximate; many ABI-specific wrappers around libc/syscalls.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_darwin_amd64.go`
- **Purpose:** Darwin/amd64 arch-specific setters and syscall bindings (`*64` variants).
- **Key symbols:** `SetKevent`, `SetLen` methods, `Syscall9` declaration, `Fstat*` mappings.
- **Dependencies:** amd64 ABI and syscall numbers.
- **Integration role:** concrete arch backend for shared Darwin code.
- **Risks/study notes:** must stay synchronized with generated types and syscall names.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_darwin_arm64.go`
- **Purpose:** Darwin/arm64 arch-specific syscall/type glue.
- **Key symbols:** similar setters, `Syscall9` decl, direct `Fstat*` syscalls.
- **Integration role:** arm64 counterpart to amd64 file.
- **Risks/study notes:** signature parity with shared code is essential.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go`
- **Purpose:** Linkname bridge to runtime-provided syscall entrypoints for Darwin.
- **Key symbols:** `syscall_syscall*`, `syscall_rawSyscall*`, `syscall_syscallPtr`, `go:linkname` directives.
- **Dependencies:** runtime/syscall internal symbols.
- **Integration role:** enables calling libc/syscalls without direct asm in package.
- **Risks/study notes:** internal symbol dependency; sensitive to Go runtime changes.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_dragonfly.go`
- **Purpose:** DragonFly-specific syscall wrappers and helpers (ABI probing, dirent parsing, pipe/pipe2, sysctl uname, sendfile, Dup3).
- **Key symbols:** `supportsABI`, `_dragonflyABIChangeVersion`, `Pipe2`, `extpread/extpwrite`, `Accept4`.
- **Dependencies:** shared BSD helpers, generated syscalls, runtime `Syscall`.
- **Integration role:** DragonFly specialization layer.
- **Risks/study notes:** runtime kernel version probing influences ancillary data alignment and must remain accurate.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/syscall_dragonfly_amd64.go`
- **Purpose:** DragonFly/amd64 arch-specific setters and custom `sendfile` via `Syscall9`.
- **Key symbols:** `setTimespec/setTimeval`, `SetKevent`, `sendfile`.
- **Dependencies:** amd64 syscall ABI, `SYS_SENDFILE`.
- **Integration role:** final arch binding for DragonFly syscall layer.
- **Risks/study notes:** manual `Syscall9` argument wiring is easy to mis-handle; written-bytes behavior depends on kernel contract.

