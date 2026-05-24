# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go

Source group: `group-037628-1a19b7b73314`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/.gitignore`
- **Purpose:** Excludes local build artifacts (`_obj/`, `unix.test`) from VCS in this vendored package.
- **Important symbols/configuration:** File patterns only; no code.
- **Dependencies:** Git ignore semantics.
- **Integration role:** Keeps generated/test artifacts out of vendor diffs.
- **Risks:** Missing patterns can cause noisy commits; overly broad patterns can hide real files.
- **Study notes:** Typical for Go package local test/build output.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/README.md`
- **Purpose:** Canonical build/generation guide for `x/sys/unix` syscall/type/constants pipeline.
- **Important symbols/configuration:** Old vs new build systems; `mkall.sh`, `mksyscall.go`, `mksysnum`, `mkerrors.sh`, types generation, asm stubs, `internal/mkmerge`; Linux containerized generation.
- **Dependencies:** Go toolchain, bash, docker (Linux path), C headers/tooling (`cgo/godefs`).
- **Integration role:** Explains how generated `z*` files consumed by package are produced and updated.
- **Risks:** Generation drift across host environments (old system), stale kernel/lib source pins, parser mismatch in generators.
- **Study notes:** This file is the map for any cross-OS syscall constant/type update.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/affinity_linux.go`
- **Purpose:** Linux CPU affinity helpers for fixed-size (`CPUSet`) and dynamic (`CPUSetDynamic`) masks.
- **Important symbols/configuration:** `SchedGetaffinity*`, `SchedSetaffinity*`, `NewCPUSet`, `cpuMask*` helpers; fixed limit note (0–1023) for `CPUSet`.
- **Dependencies:** `RawSyscall`, Linux `SYS_SCHED_*`, `_NCPUBITS`, `_CPU_SETSIZE`, `unsafe`, `math/bits`.
- **Integration role:** User-facing affinity API for thread/process pinning and NUMA policy helpers.
- **Risks:** Silent no-op for out-of-bounds CPU IDs; fixed-size mask truncation; `EINVAL` on undersized dynamic mask.
- **Study notes:** Dynamic API is preferred for large-core machines.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/aliases.go`
- **Purpose:** Re-exports core syscall types under `unix` package names.
- **Important symbols/configuration:** `type Signal = syscall.Signal`, `Errno`, `SysProcAttr`; wide Unix build tags.
- **Dependencies:** Go `syscall` package.
- **Integration role:** Maintains API compatibility and avoids duplicate type definitions.
- **Risks:** Coupling to stdlib `syscall` type behavior.
- **Study notes:** Pure alias layer; no runtime logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_aix_ppc64.s`
- **Purpose:** AIX/ppc64 assembly trampolines into `syscall` package implementations.
- **Important symbols/configuration:** `syscall6`, `rawSyscall6` jump stubs; `//go:build gc`.
- **Dependencies:** Go assembler ABI symbols (`syscall·*`).
- **Integration role:** Wires `unix` entrypoints to runtime/syscall ABI-specific code.
- **Risks:** Symbol/ABI mismatch breaks syscall path.
- **Study notes:** No syscall instruction here; pure forwarding.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_bsd_386.s`
- **Purpose:** BSD 386 syscall trampoline wrappers.
- **Important symbols/configuration:** `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6` all JMP to `syscall` package.
- **Dependencies:** BSD+gc build tags and runtime syscall symbols.
- **Integration role:** Provides architecture-specific linkage with minimal duplication.
- **Risks:** Depends on `syscall` retaining symbol contracts.
- **Study notes:** Pattern repeated across BSD asm files.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_bsd_amd64.s`
- **Purpose:** BSD amd64 trampoline layer.
- **Important symbols/configuration:** Same syscall entrypoint set as 386 file, amd64 frame sizes.
- **Dependencies:** darwin/dragonfly/freebsd/netbsd/openbsd + gc.
- **Integration role:** ABI bridge only.
- **Risks:** Frame/signature drift.
- **Study notes:** Runtime “may know about them” comment indicates scheduler/runtime expectations.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_bsd_arm.s`
- **Purpose:** BSD arm trampolines.
- **Important symbols/configuration:** Uses branch (`B`) to `syscall` symbol entrypoints.
- **Dependencies:** freebsd/netbsd/openbsd + gc.
- **Integration role:** syscall dispatch forwarding.
- **Risks:** ARM calling convention sensitivity.
- **Study notes:** Same logical contract as other BSD stubs.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_bsd_arm64.s`
- **Purpose:** BSD arm64 trampolines.
- **Important symbols/configuration:** Jump stubs for standard and raw syscall variants including `Syscall9`.
- **Dependencies:** darwin/freebsd/netbsd/openbsd + gc.
- **Integration role:** architecture bridge.
- **Risks:** Symbol binding errors.
- **Study notes:** No custom low-level logic here.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_bsd_ppc64.s`
- **Purpose:** BSD ppc64 trampoline layer.
- **Important symbols/configuration:** Same standard forwarding set.
- **Dependencies:** darwin/freebsd/netbsd/openbsd + gc.
- **Integration role:** syscall API exposure for ppc64 targets.
- **Risks:** ABI changes in underlying `syscall` package.
- **Study notes:** Very thin wrapper design keeps maintenance low.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_bsd_riscv64.s`
- **Purpose:** BSD riscv64 trampoline layer.
- **Important symbols/configuration:** Standard `Syscall*` and `RawSyscall*` forwards.
- **Dependencies:** darwin/freebsd/netbsd/openbsd + gc.
- **Integration role:** per-arch stub.
- **Risks:** RISC-V toolchain ABI transitions.
- **Study notes:** Mirrors other BSD trampolines.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_386.s`
- **Purpose:** Linux 386 syscall entrypoints, including explicit `*NoError` variants.
- **Important symbols/configuration:** `INVOKE_SYSCALL INT $0x80`; `SyscallNoError`, `RawSyscallNoError`, plus wrappers for `socketcall`, `seek`.
- **Dependencies:** runtime enter/exit syscall hooks; `syscall` package symbols.
- **Integration role:** Handles scheduler-aware vs raw syscall paths where needed.
- **Risks:** Legacy `int 0x80` behavior/perf; wrong register setup can corrupt calls.
- **Study notes:** Custom hand-written path exists only for no-error variants here.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_amd64.s`
- **Purpose:** Linux amd64 syscall trampolines plus custom no-error paths.
- **Important symbols/configuration:** `SYSCALL` instruction; explicit register loading for 3-arg syscall; `gettimeofday` trampoline.
- **Dependencies:** runtime entersyscall/exitsyscall and `syscall` package symbols.
- **Integration role:** Efficient syscall entry with optional error-less fast path.
- **Risks:** Register assignment must match Linux syscall ABI exactly.
- **Study notes:** `r2` sourced from `DX` to preserve kernel return register convention.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_arm.s`
- **Purpose:** Linux ARM syscall stubs and no-error implementations.
- **Important symbols/configuration:** `SWI $0`; trap in `R7`; sets `r2` to zero in no-error paths.
- **Dependencies:** runtime syscall hooks, syscall symbols.
- **Integration role:** ARM-specific syscall bridge with scheduler hooks.
- **Risks:** SWI ABI differences across ARM variants; register clobber assumptions.
- **Study notes:** `seek` is forwarded rather than reimplemented.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_arm64.s`
- **Purpose:** Linux arm64 stubs and no-error syscall code.
- **Important symbols/configuration:** `SVC`; trap in `R8`; standard/raw no-error variants.
- **Dependencies:** runtime entersyscall/exitsyscall.
- **Integration role:** arm64 low-level syscall plumbing.
- **Risks:** Argument register misuse causes subtle data corruption.
- **Study notes:** Most other entrypoints just branch to `syscall` package.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_loong64.s`
- **Purpose:** Linux loong64 syscall stubs with explicit no-error variants.
- **Important symbols/configuration:** `SYSCALL`; trap in `R11`; `r2` always zero comment.
- **Dependencies:** runtime hooks and syscall symbols.
- **Integration role:** loong64 support for unix syscall APIs.
- **Risks:** Newer architecture support can lag kernel/toolchain conventions.
- **Study notes:** Includes both scheduler-aware and raw paths.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_mips64x.s`
- **Purpose:** Linux mips64/mips64le syscall bridges.
- **Important symbols/configuration:** `SYSCALL`; trap in `R2`; returns in `R2/R3`.
- **Dependencies:** runtime entersyscall/exitsyscall and syscall symbols.
- **Integration role:** architecture-specific syscall ABI binding.
- **Risks:** Endianness/ABI variant complexity on MIPS.
- **Study notes:** `NoError` still returns `r2` register as second value.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_mipsx.s`
- **Purpose:** Linux mips/mipsle 32-bit syscall trampolines.
- **Important symbols/configuration:** Includes `Syscall9`; custom `NoError` with `SYSCALL`.
- **Dependencies:** runtime hooks; syscall symbols.
- **Integration role:** 32-bit MIPS syscall support.
- **Risks:** 32-bit argument width and sign-extension pitfalls.
- **Study notes:** Similar structure to mips64 version with 32-bit ops.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_ppc64x.s`
- **Purpose:** Linux ppc64/ppc64le no-error syscall assembly.
- **Important symbols/configuration:** Only `SyscallNoError` and `RawSyscallNoError` implemented here.
- **Dependencies:** runtime enter/exit syscall.
- **Integration role:** Complements other syscall wrappers likely generated/forwarded elsewhere.
- **Risks:** Partial coverage requires consistency with other files for full API.
- **Study notes:** Uses `SYSCALL R9` style PPC instruction form.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_riscv64.s`
- **Purpose:** Linux riscv64 syscall stubs plus no-error implementations.
- **Important symbols/configuration:** `ECALL`; args in `A0-A2`, trap in `A7`.
- **Dependencies:** runtime hooks and syscall package symbols.
- **Integration role:** RISC-V syscall ABI mapping.
- **Risks:** Register convention drift between toolchain/runtime versions.
- **Study notes:** Clear separation between forwarding and hand-coded variants.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_linux_s390x.s`
- **Purpose:** Linux s390x syscall forwarding plus no-error code.
- **Important symbols/configuration:** branch `BR` for forwards; trap in `R1`; scheduler-aware/raw variants.
- **Dependencies:** runtime hooks, syscall symbols.
- **Integration role:** s390x syscall ABI support.
- **Risks:** s390 register conventions are specialized; fragile if edited.
- **Study notes:** Common pattern across Linux asm family.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_openbsd_mips64.s`
- **Purpose:** OpenBSD mips64 syscall trampoline layer.
- **Important symbols/configuration:** Forwards standard and raw syscall entrypoints.
- **Dependencies:** gc build + syscall symbols.
- **Integration role:** Minimal per-arch glue for OpenBSD.
- **Risks:** Dependent on `syscall` symbols staying stable.
- **Study notes:** Pure forwarding, no syscall instruction logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_solaris_amd64.s`
- **Purpose:** Solaris amd64 forwarding stubs for `sysvicall6` variants.
- **Important symbols/configuration:** `sysvicall6`, `rawSysvicall6` -> `syscall` package.
- **Dependencies:** runtime/syscall Solaris implementation.
- **Integration role:** exposes Solaris-specific calling path used by generated wrappers.
- **Risks:** Naming mismatch would break many wrappers.
- **Study notes:** Solaris uses `sysvicall` abstraction instead of plain syscall wrappers here.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/asm_zos_s390x.s`
- **Purpose:** Complex z/OS s390x low-level support: LE stack switching, errno access, SVC load/delete, safe pointer probes, LE function invocation with errno2 handling.
- **Important symbols/configuration:** `initZosLibVec`, `clearErrno`, `svcCall`, `svcLoad`, `svcUnload`, `gettid`, `CallLeFuncWithErr`, `CallLeFuncWithPtrReturn`, `ptrtest`, `safeload`; many PSA/LCA/CAA offsets and function descriptor constants.
- **Dependencies:** z/OS LE internals, runtime save/load `g`, assembler macros, global `zosLibVec`.
- **Integration role:** Foundation for z/OS syscall/libcall interop and robust error extraction for higher-level Go wrappers.
- **Risks:** Extremely ABI/version-sensitive offsets; stack switching bugs can crash process; inline opcodes hard to audit.
- **Study notes:** This is one of the highest-risk maintenance hotspots in the package.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/auxv.go`
- **Purpose:** Exposes runtime auxiliary vector as Go key/value pairs on supported Go versions.
- **Important symbols/configuration:** `runtime_getAuxv` linkname, `Auxv()` returns `[][2]uintptr`; validation for empty/odd length.
- **Dependencies:** Go runtime internals (`runtime.getAuxv`), `unsafe`, `syscall` errors.
- **Integration role:** Enables users to inspect ELF auxv without parsing `/proc` manually.
- **Risks:** Linkname dependency may break with runtime changes; non-ELF/locked environments return errors.
- **Study notes:** Returns a copied slice to avoid aliasing runtime memory.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/auxv_unsupported.go`
- **Purpose:** Stub for pre-Go1.21 builds where runtime auxv access is unavailable.
- **Important symbols/configuration:** `Auxv()` returns `ENOTSUP`.
- **Dependencies:** build tags and `syscall`.
- **Integration role:** Keeps API surface consistent across toolchains.
- **Risks:** Callers must handle unsupported error path.
- **Study notes:** Feature gating is compile-time, not runtime.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/bluetooth_linux.go`
- **Purpose:** Defines Linux Bluetooth protocol/socket constants.
- **Important symbols/configuration:** `BTPROTO_*`, `HCI_CHANNEL_*`, `SOL_BLUETOOTH`, `SOL_HCI/L2CAP/RFCOMM/SCO`.
- **Dependencies:** Linux kernel ABI constants.
- **Integration role:** Used by socket/ioctl code that manipulates Bluetooth sockets.
- **Risks:** Constant drift if kernel APIs evolve.
- **Study notes:** Constant-only file; no logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/bpxsvc_zos.go`
- **Purpose:** z/OS BPX service wrappers and related structs/constants for file attrs, stat, thread/process queries, ptrace-like calls, and EBCDIC conversion integration.
- **Important symbols/configuration:** `bpxcall`, `A2e/E2a`, BPX offsets (`BPX4*`), structs `Bpxystat_t`, `Bpxyatt_t`, `Pgtha`; helpers `BpxOpen/Close/Stat/...`, `ZosJobname`, `Bpx4ptr`; many ptrace constants.
- **Dependencies:** `unsafe`, z/OS BPX ABI, assembly implementations in `bpxsvc_zos.s`.
- **Integration role:** High-level Go interface over z/OS USS service vectors used where POSIX-like syscalls are insufficient.
- **Risks:** Fixed buffer limits (1024), packed-struct assumptions (26-byte `Pgtha`), EBCDIC conversion correctness, many magic offsets.
- **Study notes:** Error contract is `(rv, rc, rn)` triplet, not Go `error`; callers must map carefully.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/bpxsvc_zos.s`
- **Purpose:** Assembly backend for BPX calls and ASCII/EBCDIC table conversions.
- **Important symbols/configuration:** `bpxcall` vector call mechanism, `A2e`, `E2a`; hardcoded 256-byte translation tables; uses TROO loop.
- **Dependencies:** z/OS control blocks and assembler opcodes.
- **Integration role:** Critical primitive used by `bpxsvc_zos.go` wrappers.
- **Risks:** Hardcoded table correctness and ABI dependence; low-level register restore errors can be catastrophic.
- **Study notes:** Conversion runs in place on byte slices.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/cap_freebsd.go`
- **Purpose:** FreeBSD Capsicum capability-rights bitset operations in pure Go.
- **Important symbols/configuration:** `CapRightsSet/Clear/IsSet/Init/Limit/Get`; version checks (`CAP_RIGHTS_VERSION_00`), index mapping `bit2idx`.
- **Dependencies:** FreeBSD `CapRights` layout/constants and lower-level syscall wrappers (`capRightsLimit/get`).
- **Integration role:** Safer manipulation of capability rights masks before kernel calls.
- **Risks:** Version/layout mismatch breaks rights semantics; index mismatch checks guard corruption.
- **Study notes:** Explicitly mirrors kernel C logic from `subr_capability.c`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/constants.go`
- **Purpose:** Portable access constants (`R_OK`, `W_OK`, `X_OK`) across Unix targets.
- **Important symbols/configuration:** Numeric constants only.
- **Dependencies:** None at runtime.
- **Integration role:** Used by access-related wrappers (`Access/Faccessat` callers).
- **Risks:** Minimal; values are stable POSIX conventions.
- **Study notes:** Shared build-tag scope matches major Unix targets.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_aix_ppc.go`
- **Purpose:** Device major/minor encode/decode for AIX ppc.
- **Important symbols/configuration:** `Major`, `Minor`, `Mkdev` bit layout (16/16 split).
- **Dependencies:** AIX dev_t encoding assumptions.
- **Integration role:** Normalizes stat device field handling in cross-platform code.
- **Risks:** Comments mention “Linux device number” though file is AIX; documentation confusion risk.
- **Study notes:** Encoding differs from Linux/glibc scheme.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_aix_ppc64.go`
- **Purpose:** AIX ppc64 device number encode/decode with high-bit marker.
- **Important symbols/configuration:** masks for 30-bit major and 32-bit minor, `DEVNO64` high bit set.
- **Dependencies:** AIX 64-bit device encoding ABI.
- **Integration role:** Platform-correct `Mkdev/Major/Minor`.
- **Risks:** Bitmask errors would break device identification.
- **Study notes:** Different from ppc variant; arch-specific split is important.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_darwin.go`
- **Purpose:** Darwin `dev_t` major/minor helpers.
- **Important symbols/configuration:** major in bits 24..31, minor low 24 bits.
- **Dependencies:** Darwin sys/types encoding.
- **Integration role:** portable device metadata conversion.
- **Risks:** None beyond ABI drift.
- **Study notes:** Compact encoding compared to Linux.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_dragonfly.go`
- **Purpose:** DragonFlyBSD device number helpers.
- **Important symbols/configuration:** major in bits 8..15, minor cookie in mixed bits.
- **Dependencies:** DragonFly header semantics.
- **Integration role:** translates kernel `dev_t` to user-level fields.
- **Risks:** Nonlinear minor cookie can surprise consumers expecting contiguous minor.
- **Study notes:** Same pattern as FreeBSD file.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_freebsd.go`
- **Purpose:** FreeBSD device number helpers.
- **Important symbols/configuration:** same mixed-cookie style as DragonFly.
- **Dependencies:** FreeBSD `sys/types.h`.
- **Integration role:** consistent `Major/Minor/Mkdev` API across OSes.
- **Risks:** Misinterpreting minor as simple index.
- **Study notes:** Comments explicitly explain cookie rationale.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_linux.go`
- **Purpose:** Linux/glibc-compatible `dev_t` split/compose logic.
- **Important symbols/configuration:** major/minor extracted from multiple bit ranges (`MMMM Mmmm mmmM MMmm`-style).
- **Dependencies:** Linux kernel and glibc encoding conventions.
- **Integration role:** core for parsing `stat` device fields on Linux.
- **Risks:** Bit math errors silently produce wrong major/minor mapping.
- **Study notes:** Preserves backward compatibility with legacy encodings.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_netbsd.go`
- **Purpose:** NetBSD device number helpers.
- **Important symbols/configuration:** major 12 bits, minor split between low 8 and high bits.
- **Dependencies:** NetBSD `sys/types.h`.
- **Integration role:** platform-specific `dev_t` conversion.
- **Risks:** Wrong masks produce interop issues with mknod/stat.
- **Study notes:** Similar complexity class to Linux but smaller field widths.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_openbsd.go`
- **Purpose:** OpenBSD device number helpers.
- **Important symbols/configuration:** major 8 bits, minor split across low/high segments.
- **Dependencies:** OpenBSD ABI.
- **Integration role:** device number correctness for file metadata ops.
- **Risks:** Minor split non-obvious; easy to misuse manually.
- **Study notes:** Keep paired with OpenBSD `stat` structs when auditing.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dev_zos.go`
- **Purpose:** z/OS device encode/decode helpers.
- **Important symbols/configuration:** simple 16/16 major/minor split.
- **Dependencies:** z/OS `<sys/stat.h>` macros.
- **Integration role:** normalization of device metadata.
- **Risks:** Limited width if future ABI expands.
- **Study notes:** Much simpler than Linux encoding.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/dirent.go`
- **Purpose:** Directory entry parsing utilities and generic `ParseDirent`.
- **Important symbols/configuration:** endian-aware `readInt`, `ParseDirent` loop, skips `.`/`..`, uses OS-specific `dirent*` helpers from other files.
- **Dependencies:** `unsafe`, per-OS `Dirent` layout methods, `isBigEndian`.
- **Integration role:** Converts raw `getdents/getdirentries` bytes into name slices for higher-level consumers.
- **Risks:** Bad `reclen`/`namlen` handling can cause bounds errors; parsing depends on per-OS struct correctness.
- **Study notes:** Carefully avoids allocations before filtering useless names.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/endian_big.go`
- **Purpose:** Compile-time endianness flag for big-endian arches.
- **Important symbols/configuration:** `const isBigEndian = true`; architecture build tags.
- **Dependencies:** Go build constraints.
- **Integration role:** Used by `dirent` integer readers and any byte-order-sensitive helpers.
- **Risks:** Incorrect arch list would break binary parsing.
- **Study notes:** Pure configuration constant.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/endian_little.go`
- **Purpose:** Compile-time endianness flag for little-endian arches.
- **Important symbols/configuration:** `const isBigEndian = false`; arch tags.
- **Dependencies:** Go build constraints.
- **Integration role:** Complement to big-endian file.
- **Risks:** Same arch-tag correctness concern.
- **Study notes:** Affects all code using `readInt`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/env_unix.go`
- **Purpose:** Unix environment variable wrappers.
- **Important symbols/configuration:** `Getenv`, `Setenv`, `Clearenv`, `Environ`, `Unsetenv`.
- **Dependencies:** Go `syscall` package.
- **Integration role:** Re-exports env handling via `unix` package namespace.
- **Risks:** Same process-global env race semantics as stdlib.
- **Study notes:** Thin pass-through layer.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/fcntl.go`
- **Purpose:** Cross-OS `fcntl` helpers for integer and `Flock_t` operations.
- **Important symbols/configuration:** `fcntl64Syscall` variable defaulting to `SYS_FCNTL`; `FcntlInt`, `FcntlFlock`.
- **Dependencies:** `Syscall`, syscall constants, `unsafe`.
- **Integration role:** Uniform API over platform syscall number differences.
- **Risks:** Wrong syscall number on 32-bit Linux if override missing.
- **Study notes:** 32-bit override done in dedicated init file.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/fcntl_darwin.go`
- **Purpose:** Darwin-specific wrappers around local `fcntl` function.
- **Important symbols/configuration:** `FcntlInt`, `FcntlFlock`, `FcntlFstore`.
- **Dependencies:** Darwin `fcntl` wrapper and `unsafe`.
- **Integration role:** Adds `F_PREALLOCATE` path not present in generic file.
- **Risks:** Pointer-to-int casts rely on uintptr width assumptions.
- **Study notes:** Uses existing `fcntl` helper, not direct `Syscall`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/fcntl_linux_32bit.go`
- **Purpose:** Corrects Linux 32-bit `fcntl` syscall number mapping at init time.
- **Important symbols/configuration:** `init()` sets `fcntl64Syscall = SYS_FCNTL64`.
- **Dependencies:** build tags for linux 32-bit arches.
- **Integration role:** Ensures `Flock_t`-compatible syscall ABI.
- **Risks:** Missing arch in tags would produce subtle lock bugs.
- **Study notes:** Small but critical compatibility fix.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/fdset.go`
- **Purpose:** Bit operations on `FdSet` for `select/pselect`.
- **Important symbols/configuration:** `Set`, `Clear`, `IsSet`, `Zero`, uses `NFDBITS`.
- **Dependencies:** generated `FdSet`/`NFDBITS`.
- **Integration role:** Utility API for readiness-mask management.
- **Risks:** No bounds checks; invalid fd index can panic/out-of-range.
- **Study notes:** Callers must size/check file descriptors appropriately.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/gccgo.go`
- **Purpose:** `unix` syscall implementation path for gccgo (non-gc toolchain).
- **Important symbols/configuration:** `realSyscall*` externs; wrappers with/without `Entersyscall/Exitsyscall`.
- **Dependencies:** gccgo C bridge (`gccgo_c.c`) and `syscall` package scheduler hooks.
- **Integration role:** Replaces gc assembly syscall stubs unavailable in gccgo.
- **Risks:** Divergence from gc behavior/perf; foreign function boundary overhead.
- **Study notes:** Raw variants intentionally skip scheduler hooks.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/gccgo_c.c`
- **Purpose:** C varargs bridge for gccgo syscall invocation and errno capture.
- **Important symbols/configuration:** `gccgoRealSyscall`, `gccgoRealSyscallNoError`, `struct ret`, symbol aliasing with `GOPKGPATH`.
- **Dependencies:** libc `syscall`, `errno`, gccgo symbol naming.
- **Integration role:** Implements functions declared in `gccgo.go`.
- **Risks:** Varargs ABI/uintptr width assumptions across targets.
- **Study notes:** Explicitly resets errno before call for accurate reporting.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/gccgo_linux_amd64.go`
- **Purpose:** gccgo/Linux amd64-specific `gettimeofday` helper.
- **Important symbols/configuration:** extern `realGettimeofday`, wrapper translating negative return to `syscall.GetErrno`.
- **Dependencies:** libc symbol resolution and gccgo extern support.
- **Integration role:** fills compatibility gap for this function under gccgo.
- **Risks:** Depends on libc ABI for `gettimeofday`.
- **Study notes:** Very narrow platform-specific shim.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ifreq_linux.go`
- **Purpose:** Type-safe wrapper around Linux `ifreq` union layout.
- **Important symbols/configuration:** `Ifreq`/`ifreqData`, `NewIfreq`, `Inet4Addr`/`SetInet4Addr`, `Uint16/Uint32` accessors, `withData`.
- **Dependencies:** `unsafe`, generated `ifreq` struct, `IFNAMSIZ`, sockaddr types.
- **Integration role:** Safer API for ioctl network operations requiring `ifreq`.
- **Risks:** Union interpretation still unsafe if wrong accessor used; interface-name length constraints.
- **Study notes:** `clear()` prevents stale bytes in reused structs.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ioctl_linux.go`
- **Purpose:** Large Linux ioctl helper suite for RTC, ethtool, PTP, watchdog, HID, KCM, loop, file clone/dedupe, ifreq-based calls.
- **Important symbols/configuration:** `IoctlRetInt`, `ioctlPtr` wrappers, many `Ioctl*` APIs, `FdToClockID`, `FileDedupeRange` marshal/unmarshal logic.
- **Dependencies:** Linux ioctl constants/types, `unsafe`, `Ifreq` helpers.
- **Integration role:** High-level typed ioctl accessors reduce per-caller unsafe boilerplate.
- **Risks:** Struct packing/layout drift with kernel; variable-length buffer arithmetic in dedupe path; caller must provide valid fds/device types.
- **Study notes:** Dedupe API does in-place input/output transformation via raw buffer.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ioctl_signed.go`
- **Purpose:** ioctl helper signatures where request type is signed int (AIX/Solaris).
- **Important symbols/configuration:** `IoctlSetInt`, `IoctlSetPointerInt`, `IoctlSetString`, `Ioctl*Winsize/Termios`, `IoctlGetInt`.
- **Dependencies:** `ioctl`, `ioctlPtr`, `unsafe`.
- **Integration role:** Matches OS ABI type expectations without per-caller casts.
- **Risks:** Wrong req value type across OSes can break calls.
- **Study notes:** Mirrors `ioctl_unsigned.go` API shape.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ioctl_unsigned.go`
- **Purpose:** ioctl helper signatures where request is unsigned (`uint`) on BSD/Linux/Hurd.
- **Important symbols/configuration:** same helper set as signed variant with `req uint`.
- **Dependencies:** `ioctl`, `ioctlPtr`, `unsafe`.
- **Integration role:** ABI-correct wrapper layer for common Unix targets.
- **Risks:** Passing wrong request constants still easy; API only enforces type.
- **Study notes:** Shared naming eases cross-platform callers via build tags.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ioctl_zos.go`
- **Purpose:** z/OS ioctl helpers with termios behavior routed through `Tcgetattr/Tcsetattr`.
- **Important symbols/configuration:** `IoctlSetTermios` accepts only `TCSETS/TCSETSW/TCSETSF`; `IoctlGetTermios` only `TCGETS`; `runtime.KeepAlive`.
- **Dependencies:** z/OS constants and termios wrappers.
- **Integration role:** Harmonizes ioctl-style API with z/OS-specific terminal call requirements.
- **Risks:** Non-supported req returns `ENOSYS`; callers must branch by platform.
- **Study notes:** Adds explicit validation unlike generic ioctl wrappers.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/mkall.sh`
- **Purpose:** Main generation orchestrator for syscall/types/errors/asm files.
- **Important symbols/configuration:** `GOOS/GOARCH` dispatch, `-n` dry-run, Linux Docker path, per-target command matrix (`mksyscall`, `mksysnum`, `mktypes`, `mkasm`, `mkerrors`).
- **Dependencies:** bash, go toolchain, docker for Linux generation, multiple helper scripts.
- **Integration role:** Entry point for regenerating vendored `z*` outputs.
- **Risks:** Complex case logic can rot; host environment differences in old path; network URLs for syscall masters.
- **Study notes:** Useful for auditing what generated each platform file.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/mkerrors.sh`
- **Purpose:** Generates constants, errno/signal typed constants, and string tables via C preprocessor + C helper program.
- **Important symbols/configuration:** huge include lists per OS, awk filters for constant selection, docker guard for Linux, emits `errorList/signalList`.
- **Dependencies:** C compiler, `go tool cgo -godefs`, awk/sed/sort, OS headers.
- **Integration role:** Source of `zerrors_*` and textual errno/signal metadata used in package.
- **Risks:** Header/regex drift can miss or misclassify constants; platform compiler quirks.
- **Study notes:** One of the most intricate generation scripts; changes need careful review.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/mmap_nomremap.go`
- **Purpose:** Initializes default `mapper` for OSes without `mremap`.
- **Important symbols/configuration:** `mapper = &mmapper{active map, mmap, munmap}`.
- **Dependencies:** `mmapper` type and `mmap/munmap` functions elsewhere.
- **Integration role:** Backend for `Mmap/Munmap` bookkeeping where resize is unsupported.
- **Risks:** Active map consistency critical for unmap safety.
- **Study notes:** Linux/netbsd use different mapper in `mremap.go`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/mremap.go`
- **Purpose:** Adds `Mremap` support and remap-aware mapper state for Linux/NetBSD.
- **Important symbols/configuration:** `mremapMmapper`, `Mremap`, `MremapPtr`; validates slice invariants and flags.
- **Dependencies:** `unsafe`, `mremap` syscall wrapper, mutex/map from embedded `mmapper`.
- **Integration role:** Enables resizing/remapping mapped memory while tracking active regions.
- **Risks:** Requires `len==cap` and ownership check; incorrect state update can leak or double-track mappings.
- **Study notes:** Supports `mremapDontunmap` semantics by optionally retaining old mapping in active map.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/pagesize_unix.go`
- **Purpose:** Exposes runtime page size through `unix.Getpagesize`.
- **Important symbols/configuration:** direct call to `syscall.Getpagesize`.
- **Dependencies:** stdlib syscall.
- **Integration role:** simple portability utility.
- **Risks:** Minimal.
- **Study notes:** Commonly used in mmap/alignment code.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/pledge_openbsd.go`
- **Purpose:** OpenBSD pledge wrappers with version gating and helper variants.
- **Important symbols/configuration:** `Pledge`, `PledgePromises`, `PledgeExecpromises`, `pledgeAvailable`, `majmin`.
- **Dependencies:** `Uname`, `BytePtrFromString`, underlying `pledge` syscall wrapper.
- **Integration role:** Security hardening API on OpenBSD.
- **Risks:** Version parser assumes single-digit major/minor positions in release string; could fail on format changes.
- **Study notes:** Enforces minimum OpenBSD 6.4 check before syscall.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ptrace_darwin.go`
- **Purpose:** Darwin ptrace dispatch to `ptrace1`.
- **Important symbols/configuration:** tiny wrapper `ptrace(...)`.
- **Dependencies:** `ptrace1` syscall binding (arch files).
- **Integration role:** allows generic ptrace helpers to compile against a common function name.
- **Risks:** None beyond underlying ptrace behavior.
- **Study notes:** Excluded on iOS by build tags.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ptrace_ios.go`
- **Purpose:** iOS stub for ptrace.
- **Important symbols/configuration:** always returns `ENOTSUP`.
- **Dependencies:** error constants.
- **Integration role:** API compatibility on unsupported platform.
- **Risks:** Callers must handle unsupported operations.
- **Study notes:** Explicit policy difference from macOS.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/race.go`
- **Purpose:** Race-detector integration hooks for selected OSes when `-race` build tag active.
- **Important symbols/configuration:** `raceenabled=true`, wrappers to `runtime.Race*`.
- **Dependencies:** runtime race APIs.
- **Integration role:** Enables syscall I/O wrappers to annotate memory synchronization and accesses.
- **Risks:** Wrong ranges can hide/introduce race reports.
- **Study notes:** Used by writev/readv/sendfile wrappers.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/race0.go`
- **Purpose:** No-op race hook implementation when race detector not enabled/unsupported.
- **Important symbols/configuration:** `raceenabled=false`; empty hook functions.
- **Dependencies:** none besides `unsafe` types.
- **Integration role:** Keeps call sites buildable without conditionals.
- **Risks:** None; intentional no-ops.
- **Study notes:** Build tag matrix complements `race.go`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/readdirent_getdents.go`
- **Purpose:** Maps `ReadDirent` to `Getdents` on OSes that provide it.
- **Important symbols/configuration:** single wrapper function.
- **Dependencies:** per-OS `Getdents` syscall wrappers.
- **Integration role:** unifies directory-reading API.
- **Risks:** Depends on correct `Getdents` semantics.
- **Study notes:** Alternative implementation exists for darwin/zos.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go`
- **Purpose:** Implements `ReadDirent` via `Getdirentries` for darwin/zos.
- **Important symbols/configuration:** allocates non-nil `basep` pointer.
- **Dependencies:** `Getdirentries`, `unsafe`.
- **Integration role:** platform-specific backend selection for same API.
- **Risks:** Per-call allocation; base offset semantics simplified.
- **Study notes:** Comment explains syscall cannot accept nil basep.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/sockcmsg_dragonfly.go`
- **Purpose:** DragonFly-specific control-message alignment rule with runtime ABI switch.
- **Important symbols/configuration:** `cmsgAlignOf`, `supportsABI(_dragonflyABIChangeVersion)`.
- **Dependencies:** `SizeofPtr`, ABI detection in `syscall_dragonfly.go`.
- **Integration role:** Ensures ancillary data parsing/packing matches kernel expectations.
- **Risks:** Wrong alignment corrupts control message decoding.
- **Study notes:** 64-bit pre-ABI-change uses 32-bit alignment.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/sockcmsg_linux.go`
- **Purpose:** Linux socket control-message helpers for credentials, pktinfo, and original destination parsing.
- **Important symbols/configuration:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`, `ParseOrigDstAddr`.
- **Dependencies:** `Cmsghdr`, sockaddr/raw structs, `unsafe`, socket constants.
- **Integration role:** Simplifies constructing/parsing ancillary data in `recvmsg/sendmsg` workflows.
- **Risks:** Assumes data buffer has correct struct size/layout; malformed control message can panic if not prevalidated upstream.
- **Study notes:** `ParseOrigDstAddr` handles both IPv4 and IPv6 cases.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/sockcmsg_unix.go`
- **Purpose:** Core platform-agnostic ancillary data parsing/packing (`Cmsg*`, rights passing).
- **Important symbols/configuration:** `CmsgLen`, `CmsgSpace`, `ParseSocketControlMessage`, `ParseOneSocketControlMessage`, `UnixRights`, `ParseUnixRights`.
- **Dependencies:** `unsafe`, per-OS `cmsgAlignOf`.
- **Integration role:** Base utility used by OS-specific cmsg helpers and callers using FD passing.
- **Risks:** `socketControlMessageHeaderAndData` trusts initial bytes as `Cmsghdr`; malformed inputs return `EINVAL` but caller must provide adequate buffer.
- **Study notes:** Central for SCM_RIGHTS interoperability.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/sockcmsg_unix_other.go`
- **Purpose:** Default `cmsgAlignOf` implementation for non-DragonFly Unix, with GOOS/GOARCH exceptions.
- **Important symbols/configuration:** special alignment rules for AIX (1), darwin/illumos/solaris (4 on 64-bit), NetBSD/OpenBSD ARM variants, z/OS int-width.
- **Dependencies:** `runtime`, `SizeofPtr`, `SizeofInt`.
- **Integration role:** Critical for correct ancillary data framing.
- **Risks:** Runtime-conditional alignment bugs can break cross-platform message parsing.
- **Study notes:** DragonFly intentionally excluded because runtime ABI probing differs.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/sockcmsg_zos.go`
- **Purpose:** z/OS cmsg helpers mirroring Linux credentials/pktinfo constructors/parsers.
- **Important symbols/configuration:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`.
- **Dependencies:** `unsafe`, shared cmsg core helpers.
- **Integration role:** Provides comparable API surface on z/OS.
- **Risks:** Assumes z/OS support/compatibility for these cmsg types.
- **Study notes:** No `ParseOrigDstAddr` variant here.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/symaddr_zos_s390x.s`
- **Purpose:** Exposes addresses of selected function variables for runtime fixups/patching on z/OS.
- **Important symbols/configuration:** `getPipe2Addr`, `get_FlockAddr`, `get_GetxattrAddr`, etc.
- **Dependencies:** z/OS gc assembler, function symbols in package.
- **Integration role:** Supports dynamic linkage/adjustment mechanisms specific to z/OS implementation.
- **Risks:** If target function names/signatures change, fixup layer can break.
- **Study notes:** Pure address-return stubs; no syscall logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall.go`
- **Purpose:** Package-level docs and core string/byte conversion helpers used across syscall wrappers.
- **Important symbols/configuration:** `ByteSliceFromString`, `BytePtrFromString`, `ByteSliceToString`, `BytePtrToString`, `_zero`.
- **Dependencies:** `bytes`, `strings`, `unsafe`.
- **Integration role:** Fundamental utility layer for NUL-terminated C interop.
- **Risks:** `BytePtrToString` can crash if pointer isn’t NUL-terminated; callers must trust source.
- **Study notes:** `_zero` serves safe pointer for zero-length I/O vector elements.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_aix.go`
- **Purpose:** AIX syscall wrapper implementations, higher-level helpers, sockaddr conversions, and many `//sys` declarations for code generation.
- **Important symbols/configuration:** wrappers for `Utimes*`, `Accept`, `recvmsgRaw/sendmsgN`, `Wait4` retry on `ERESTART`, `Pipe`, `Poll`, numerous direct syscall declarations.
- **Dependencies:** generated stubs from `mksyscall`, runtime syscall entrypoints, `unsafe`.
- **Integration role:** Main AIX backend for unix package APIs.
- **Risks:** Large surface area; subtle AIX-specific behaviors (e.g., wait4 ERESTART loop, abstract UNIX socket handling) can regress portability.
- **Study notes:** File doubles as generator input and runtime code.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_aix_ppc.go`
- **Purpose:** AIX ppc arch-specific syscall aliases and struct-field sizing helpers.
- **Important symbols/configuration:** `Getrlimit` alias to `getrlimit64`, `Seek`->`lseek64`, `SetLen/SetControllen/SetIovlen`, `Fstat/Lstat/Stat` wrappers.
- **Dependencies:** generated types for 32-bit ABI.
- **Integration role:** Fixes ABI-size differences for generic code.
- **Risks:** Field width mismatch would break message/io vectors.
- **Study notes:** Companion to ppc64 file with different width handling.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_aix_ppc64.go`
- **Purpose:** AIX ppc64 arch-specific ABI adjustments and stat timestamp fixups.
- **Important symbols/configuration:** `mmap` alias to `mmap64`; `fixStatTimFields` shifts nanoseconds; length setter methods.
- **Dependencies:** AIX ppc64 struct layout peculiarities.
- **Integration role:** Corrects generated `Stat_t` temporal fields and sizing semantics.
- **Risks:** Bit-shift fix is fragile and must track generator/type decisions.
- **Study notes:** Required because `Timespec` and native `StTimespec` nsec widths differ.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_bsd.go`
- **Purpose:** Shared BSD syscall wrappers, sockaddr conversions, wait status logic, sysctl helpers, send/recvmsg glue, and utility wrappers.
- **Important symbols/configuration:** `WaitStatus` methods, `Accept`, `anyToSockaddr`, `Sysctl*`, `Kevent`, `Utimes*`, `Poll`, numerous `//sys` declarations.
- **Dependencies:** runtime/unsafe/syscall package, generated stubs per BSD OS.
- **Integration role:** Core BSD common backend reused by Darwin/FreeBSD/NetBSD/OpenBSD/DragonFly.
- **Risks:** Highly central; any parsing/conversion bug affects multiple OSes.
- **Study notes:** GOOS-specific extensions delegated to `anyToSockaddrGOOS` and sibling files.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_darwin.go`
- **Purpose:** Darwin-specific syscall wrappers and extensions: `Getdirentries` emulation, sockaddr types (`Ctl`, `VM`), xattr wrappers, sendfile, sysctl uname, vectored I/O race hooks, and many direct syscalls.
- **Important symbols/configuration:** `fdopendir` trampoline import, `xattrPointer`, `IoctlCtlInfo`, `Connectx`, `appendBytes`, `PthreadChdir/Fchdir`, extensive `//sys` list.
- **Dependencies:** libSystem dynamic symbols, `syscall_syscallPtr` runtime links, BSD shared helpers.
- **Integration role:** Main Darwin backend with platform-specific behavior not covered by shared BSD file.
- **Risks:** `Getdirentries` emulation has non-identical semantics and O(n²) restart behavior; many wrappers depend on libc/syscall ABI details.
- **Study notes:** Handles iov race instrumentation and a broad syscall surface.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_darwin_amd64.go`
- **Purpose:** Darwin amd64 arch bindings and struct field-width methods.
- **Important symbols/configuration:** `setTimespec/Timeval`, `SetKevent`, setters for `Iovec/Msghdr/Cmsghdr`, `Syscall9` declaration, `//sys` mappings to `*64` syscall numbers.
- **Dependencies:** amd64 syscall numbering and generated types.
- **Integration role:** Architecture-specific ABI adjustments for shared Darwin code.
- **Risks:** Wrong `SYS_*64` mapping can break stat/fs APIs.
- **Study notes:** Explicitly maps to legacy 64-suffixed syscall IDs where needed.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_darwin_arm64.go`
- **Purpose:** Darwin arm64 arch bindings.
- **Important symbols/configuration:** same setter helpers and `Syscall9` declaration (commented “sic”), direct `//sys` without `*64` aliases.
- **Dependencies:** arm64 Darwin ABI and generated stubs.
- **Integration role:** Arm64 counterpart to amd64 file.
- **Risks:** Signature drift between arch files can cause subtle compile/runtime issues.
- **Study notes:** Cleaner syscall mapping than amd64 legacy paths.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go`
- **Purpose:** Linkname bridge exposing runtime `syscall.*` functions for Darwin.
- **Important symbols/configuration:** declarations for `syscall_syscall*` and `syscall_rawSyscall*`, `//go:linkname` directives.
- **Dependencies:** Go runtime internal symbols.
- **Integration role:** Enables calling libSystem-backed syscall paths from this package.
- **Risks:** Linkname to internal symbols is brittle across Go runtime changes.
- **Study notes:** Critical plumbing for Darwin dynamic syscall model.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_dragonfly.go`
- **Purpose:** DragonFly-specific syscall wrappers, ABI feature detection, `Pipe/Pipe2`, pread/pwrite shims, uname/sysctl handling, and direct syscall declarations.
- **Important symbols/configuration:** `supportsABI`, `_dragonflyABIChangeVersion`, `dirent*` layout logic, `Accept4`, `Dup3`.
- **Dependencies:** shared BSD helpers, DragonFly syscall IDs, runtime sync.Once for osreldate.
- **Integration role:** DragonFly backend and ABI-awareness source for cmsg alignment logic.
- **Risks:** Runtime ABI probe failure affects control-message alignment; custom dirent reclen formula must match kernel.
- **Study notes:** `pipe2` syscall peculiarity documented (returns FDs and fills array).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_dragonfly_amd64.go`
- **Purpose:** DragonFly amd64 arch-specific helpers and `sendfile` implementation.
- **Important symbols/configuration:** setters for struct lengths, `Syscall9` declaration, custom `sendfile` using `SYS_SENDFILE` with `writtenOut`.
- **Dependencies:** syscall ABI and `unsafe`.
- **Integration role:** Supplies arch-level behavior used by generic DragonFly file.
- **Risks:** `sendfile` argument ordering/width errors would misreport writes or fail.
- **Study notes:** Completes DragonFly backend with amd64-specific syscall calling.

