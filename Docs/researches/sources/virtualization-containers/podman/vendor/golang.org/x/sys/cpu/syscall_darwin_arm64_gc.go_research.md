# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go

Source group: `group-035843-78a505bcf30e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/asm_aix_ppc64.s`
- **Purpose:** AIX/ppc64 assembly trampolines for `syscall6` and `rawSyscall6`.
- **Important symbols/config:** `TEXT ·syscall6`, `TEXT ·rawSyscall6`, both `NOSPLIT`; build tag `gc`.
- **Dependencies/integration/risk:** Jumps into runtime syscall implementations (`syscall·syscall6`, `syscall·rawSyscall6`), keeping `cpu` package independent from `x/sys/unix`; correctness depends on runtime symbol availability and ABI compatibility.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/asm_darwin_arm64_gc.s`
- **Purpose:** Exposes a callable trampoline address for `sysctlbyname` on Darwin/arm64.
- **Important symbols/config:** `libc_sysctlbyname_trampoline<>`, global `·libc_sysctlbyname_trampoline_addr`; build tags `darwin && arm64 && gc`.
- **Dependencies/integration/risk:** Used by Go-side syscall wrappers to invoke libc dynamically; wrong symbol/linkage would break feature probing on macOS.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/asm_darwin_x86_gc.s`
- **Purpose:** Provides trampoline entrypoints and addresses for `sysctl` and `sysctlbyname` on Darwin/amd64.
- **Important symbols/config:** `libc_sysctl_trampoline<>`, `libc_sysctlbyname_trampoline<>`, plus exported addr globals; build tags `darwin && amd64 && gc`.
- **Dependencies/integration/risk:** Supports runtime-style indirect syscalls in `cpu` package; miswired trampolines would disable Darwin-specific AVX512 gating and other capability checks.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/byteorder.go`
- **Purpose:** Local byte-order decoding utilities for auxv parsing without `encoding/binary` dependency.
- **Important symbols/config:** `byteOrder` interface; `littleEndian`/`bigEndian` `Uint32/Uint64`; `hostByteOrder()` arch switch.
- **Dependencies/integration/risk:** Used by `readHWCAP` when reading `/proc/self/auxv`; panic on unknown `GOARCH` is intentional fail-fast for unsupported ports.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu.go`
- **Purpose:** Core package state: feature structs per architecture, init lifecycle, and `GODEBUG=cpu.*` override processing.
- **Important symbols/config:** global structs (`X86`, `ARM64`, `S390X`, etc.), `Initialized`, `options`, `option`, `init()`, `processOptions()`.
- **Dependencies/integration/risk:** Architecture-specific files populate features and options; override logic can only disable detected features (cannot force unsupported hardware), and enforces `Required` features.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_aix.go`
- **Purpose:** AIX-specific PPC64 ISA-level detection via `getsystemcfg`.
- **Important symbols/config:** `_SC_IMPL`, `_IMPL_POWER8`, `_IMPL_POWER9`, `archInit()`, `getsystemcfg()`.
- **Dependencies/integration/risk:** Calls `callgetsystemcfg` backend from compiler/ABI-specific files; only sets POWER8/POWER9 and `Initialized=true`, so detection scope is narrow by design.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_arm.go`
- **Purpose:** ARM(32-bit) constants and debug option registration.
- **Important symbols/config:** `cacheLineSize=32`; Linux `hwcap_*`/`hwcap2_*` bit constants; `initOptions()` mapping GODEBUG names to `ARM` fields.
- **Dependencies/integration/risk:** Actual feature values are populated by OS-specific `doinit` (not here); option names must align with parser (`cpu.<name>=on/off`).

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_arm64.go`
- **Purpose:** ARM64 shared setup and architectural register decoding.
- **Important symbols/config:** `cacheLineSize=128`; `archInit()` dispatch (`freebsd` direct register read, otherwise `doinit`); `parseARM64SystemRegisters`, `parseARM64SVERegister`, `extractBits`.
- **Dependencies/integration/risk:** Depends on OS-specific register/sysctl providers; decoding tables define interpretation of ARM ID registers, so mistakes here would globally misreport ARM64 features.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_arm64.s`
- **Purpose:** GC assembly accessors for ARM64 system registers.
- **Important symbols/config:** `getisar0`, `getisar1`, `getpfr0`, `getzfr0` using `MRS`.
- **Dependencies/integration/risk:** Called by `readARM64Registers`; requires privileged trap emulation by OS/kernel where direct user access is not native.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64.go`
- **Purpose:** Darwin/arm64(gc) feature probing via `sysctlbyname` with backward-compatible key set.
- **Important symbols/config:** `doinit()`, `setMinimalFeatures()`, many `hw.optional.*` probes; some features forced true (`true || ...`) for baseline Apple support.
- **Dependencies/integration/risk:** Relies on syscall wrapper and Apple sysctl naming stability; mixed old/new keys handle macOS 11–13+ differences.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64_other.go`
- **Purpose:** Darwin/arm64 non-gc fallback feature initialization.
- **Important symbols/config:** `doinit()` sets baseline features and enables a subset conditionally for non-iOS.
- **Dependencies/integration/risk:** No sysctl probing, so this is heuristic/conservative; avoids overclaiming on older iOS-era ARMv8 variants.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_darwin_x86.go`
- **Purpose:** Safe AVX512 enablement policy on Darwin/amd64.
- **Important symbols/config:** `darwinSupportsAVX512()`, `darwinKernelVersionCheck()`, kernel min version `21.3.0`.
- **Dependencies/integration/risk:** Integrates CPUID with OS-kernel bug gating; mitigates known kernel corruption issues in older Darwin versions.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gc_arm64.go`
- **Purpose:** Declares GC-compiler ARM64 asm hooks.
- **Important symbols/config:** prototypes for `getisar0/getisar1/getpfr0/getzfr0`; build tag `gc`.
- **Dependencies/integration/risk:** Must match signatures in `cpu_arm64.s`; GCCGO has separate stubs.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gc_s390x.go`
- **Purpose:** GC path for s390x feature-query asm availability.
- **Important symbols/config:** `haveAsmFunctions() == true`; declarations of `stfle`, `kmQuery`, `kimdQuery`, etc.
- **Dependencies/integration/risk:** `cpu_s390x.go` assumes these are callable when true; expensive query calls are intended to be cached by caller logic.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gc_x86.go`
- **Purpose:** Declares GC x86 intrinsic-like hooks.
- **Important symbols/config:** `cpuid(eax,ecx)` and `xgetbv()` declarations; build `(386||amd64||amd64p32)&&gc`.
- **Dependencies/integration/risk:** Implemented in `.s`; core dependency for x86 feature detection.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gc_x86.s`
- **Purpose:** Actual x86 assembly implementations for `cpuid` and `xgetbv`.
- **Important symbols/config:** Uses `CPUID`, `XGETBV`, returns register outputs via Go ABI frame slots.
- **Dependencies/integration/risk:** Low-level correctness-critical; wrong register handling would corrupt all x86 capability flags.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gccgo_arm64.go`
- **Purpose:** GCCGO stub implementations for ARM64 register readers.
- **Important symbols/config:** all getters return `0`.
- **Dependencies/integration/risk:** Forces “no extra register-discovered features” unless OS-specific code populates them elsewhere; conservative fallback.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gccgo_s390x.go`
- **Purpose:** GCCGO fallback for s390x where asm query helpers are unavailable.
- **Important symbols/config:** `haveAsmFunctions() == false`; query functions panic if called.
- **Dependencies/integration/risk:** `cpu_s390x.go` guards on `haveAsmFunctions` to avoid panics; cryptographic subfeature detection is unavailable in this mode.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.c`
- **Purpose:** C bridge for GCCGO x86 feature instructions.
- **Important symbols/config:** `gccgoGetCpuidCount`, `gccgoXgetbv`; GCC/Clang target pragmas for `xsave`.
- **Dependencies/integration/risk:** Enables `_xgetbv` availability at compile-time; toolchain pragma handling is portability-sensitive.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.go`
- **Purpose:** Go wrappers around GCCGO C bridge functions.
- **Important symbols/config:** `//extern` bindings, `cpuid` and `xgetbv` wrappers.
- **Dependencies/integration/risk:** ABI alignment with C symbols is essential; integrates seamlessly with shared x86 detection logic.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux.go`
- **Purpose:** Generic Linux arch init for non-x86/non-arm64 group in this build expression.
- **Important symbols/config:** `archInit()` -> `readHWCAP()`, `doinit()`, set `Initialized`.
- **Dependencies/integration/risk:** If auxv read fails, `Initialized` remains false unless arch-specific fallback code exists.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_arm.go`
- **Purpose:** Linux ARM feature population from `hwCap/hwCap2`.
- **Important symbols/config:** `doinit()` assignments for all ARM fields; local `isSet`.
- **Dependencies/integration/risk:** Pure bit mapping; depends on prior successful `readHWCAP`.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_arm64.go`
- **Purpose:** Linux ARM64 detection from HWCAP with robust fallback paths.
- **Important symbols/config:** ARM64 `hwcap_*` constants, `linuxKernelCanEmulateCPUID()`, `doinit()` with auxv failure fallback (`readARM64Registers` or `/proc/cpuinfo`), `isSet`.
- **Dependencies/integration/risk:** Handles capability-elevated binaries where `/proc/self/auxv` is blocked; kernel-version parsing quality is critical to avoid SIGILL on old kernels.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_loong64.go`
- **Purpose:** Linux loong64 HWCAP-based detection (currently LSX/LASX).
- **Important symbols/config:** `hwcap_LOONGARCH_LSX`, `hwcap_LOONGARCH_LASX`, `doinit()`.
- **Dependencies/integration/risk:** Contains TODO about kernel-supported features; current scope is intentionally limited.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_mips64x.go`
- **Purpose:** Linux mips64/mips64le feature detection.
- **Important symbols/config:** `hwcap_MIPS_MSA`; `doinit` sets `MIPS64X.HasMSA`.
- **Dependencies/integration/risk:** Build-tag restricted to Linux mips64 variants; straightforward bit test.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_noinit.go`
- **Purpose:** No-op Linux `doinit` for architectures without special per-arch feature mapping.
- **Important symbols/config:** empty `doinit()`.
- **Dependencies/integration/risk:** `Initialized` still controlled by higher-level `archInit` path; implies no fine-grained features for these arches.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_ppc64x.go`
- **Purpose:** Linux ppc64/ppc64le feature extraction from HWCAP2.
- **Important symbols/config:** ISA level bits and feature bits (`DARN`, `SCV`); `doinit()` sets `PPC64`.
- **Dependencies/integration/risk:** Assumes kernel-exposed bits accurately reflect availability including kernel-gated instructions.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_riscv64.go`
- **Purpose:** RISC-V Linux extension detection using `riscv_hwprobe` syscall, with targeted HWCAP fallback.
- **Important symbols/config:** copied syscall/constant definitions, `riscvHWProbePairs`, `riscvHWProbe`, composition of shorthand crypto flags (`Zvkn*`, `Zvks*`).
- **Dependencies/integration/risk:** Strong kernel-version/ABI coupling; explicitly documents HWCAP ambiguity for Vector versions, reducing false-positive `HasV`.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_linux_s390x.go`
- **Purpose:** Base s390x Linux feature mapping from HWCAP bits.
- **Important symbols/config:** `initS390Xbase()`, mandatory/optional flags, `HasVXE` gated by `HasVX`.
- **Dependencies/integration/risk:** Forms baseline before extra cryptographic query instructions in `cpu_s390x.go`.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_loong64.go`
- **Purpose:** Loong64 shared config: debug options and CPUCFG-based capability extraction.
- **Important symbols/config:** `cacheLineSize=64`; CPUCFG bit constants; `initOptions()` + `get_cpucfg` declaration.
- **Dependencies/integration/risk:** Notes split between raw hardware and kernel-supported features; current direct CPUCFG use mainly for CRC/LAM*.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_loong64.s`
- **Purpose:** Assembly implementation of `get_cpucfg`.
- **Important symbols/config:** emits raw `CPUCFG` instruction via `WORD 0x00006ca4`.
- **Dependencies/integration/risk:** Encoded instruction literal is architecture/toolchain sensitive; used by `cpu_loong64.go`.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_mips64x.go`
- **Purpose:** MIPS64 shared init options.
- **Important symbols/config:** `cacheLineSize=32`; option `msa`.
- **Dependencies/integration/risk:** Actual value comes from OS-specific init; this only wires debug controls.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_mipsx.go`
- **Purpose:** MIPS(32-bit) minimal config.
- **Important symbols/config:** `cacheLineSize=32`, `initOptions()` empty.
- **Dependencies/integration/risk:** No exposed feature toggles here.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_netbsd_arm64.go`
- **Purpose:** NetBSD arm64 feature detection via direct `__sysctl` traversal and `machdep.cpu0.cpu_id`.
- **Important symbols/config:** local sysctl plumbing (`sysctl`, `sysctlNodes`, `nametomib`, `sysctlCPUID`), `aarch64SysctlCPUID` struct, `doinit`.
- **Dependencies/integration/risk:** Reimplements parts of x/sys/unix; fragile if kernel node formats/names change.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.go`
- **Purpose:** OpenBSD arm64 feature probing via `sysctl` and runtime syscall trampoline.
- **Important symbols/config:** constants `_CTL_MACHDEP`, `_CPU_ID_AA64ISAR*`; `sysctl`, `sysctlUint64`, `doinit`.
- **Dependencies/integration/risk:** Parses only ISAR0/ISAR1 (passes `pfr0=0`), so some features may remain at minimal defaults.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.s`
- **Purpose:** Assembly trampoline + exported address for libc `sysctl`.
- **Important symbols/config:** `libc_sysctl_trampoline<>`, `·libc_sysctl_trampoline_addr`.
- **Dependencies/integration/risk:** Required by OpenBSD arm64 syscall wrapper; linkage break blocks detection.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_other_arm.go`
- **Purpose:** Non-Linux ARM fallback arch init.
- **Important symbols/config:** empty `archInit`.
- **Dependencies/integration/risk:** Leaves `Initialized` false and no feature probing on unsupported ARM OS targets.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_other_arm64.go`
- **Purpose:** Generic arm64 fallback for OSes without dedicated probes.
- **Important symbols/config:** `doinit()` calls `setMinimalFeatures()`.
- **Dependencies/integration/risk:** Conservative baseline only (`FP`,`ASIMD`).

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_other_mips64x.go`
- **Purpose:** Non-Linux mips64 fallback.
- **Important symbols/config:** `archInit()` sets `Initialized=true`.
- **Dependencies/integration/risk:** No detailed feature probing; indicates init succeeded functionally.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_other_ppc64x.go`
- **Purpose:** Non-AIX/non-Linux PPC64 fallback.
- **Important symbols/config:** sets `PPC64.IsPOWER8=true`, `Initialized=true`.
- **Dependencies/integration/risk:** Assumes POWER8 baseline for portability; does not detect finer capabilities.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_other_riscv64.go`
- **Purpose:** Non-Linux riscv64 fallback arch init.
- **Important symbols/config:** `archInit()` only sets `Initialized=true`.
- **Dependencies/integration/risk:** No extension discovery outside Linux path.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_other_x86.go`
- **Purpose:** Guard stub for unsupported Darwin AVX512 check combinations.
- **Important symbols/config:** `darwinSupportsAVX512()` panics.
- **Dependencies/integration/risk:** Prevents silent misuse when build tags exclude real implementation.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_ppc64x.go`
- **Purpose:** PPC64 shared options wiring.
- **Important symbols/config:** `cacheLineSize=128`; options `darn` and `scv`.
- **Dependencies/integration/risk:** Feature values sourced by OS-specific `doinit`.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_riscv64.go`
- **Purpose:** RISC-V shared options wiring.
- **Important symbols/config:** `cacheLineSize=64`; options include base/perf/crypto vector extensions.
- **Dependencies/integration/risk:** Option names must match detection fields from Linux hwprobe path.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_s390x.go`
- **Purpose:** Main s390x feature model, facility/function bit abstractions, and cryptographic capability derivation.
- **Important symbols/config:** `cacheLineSize=256`; required options (`zarch`,`stfle`,`ldisp`,`eimm`); types `facilityList`, `queryResult`; `doinit()` queries KM/KIMD/KLMD families.
- **Dependencies/integration/risk:** Requires assembly query helpers for full crypto flags; careful big-endian bit indexing is central to correctness.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_s390x.s`
- **Purpose:** s390x assembly for STFLE and cryptographic query instructions.
- **Important symbols/config:** `stfle`, `kmQuery`, `kmcQuery`, `kmctrQuery`, `kmaQuery`, `kimdQuery`, `klmdQuery`.
- **Dependencies/integration/risk:** Direct machine opcodes; any opcode/ABI mismatch would mis-detect or fault during init.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_wasm.go`
- **Purpose:** WASM placeholder CPU backend.
- **Important symbols/config:** `cacheLineSize=0`, empty `initOptions` and `archInit`.
- **Dependencies/integration/risk:** Assumes abstracted CPU; no runtime feature detection.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_windows.go`
- **Purpose:** Windows syscall declaration surface for processor feature queries.
- **Important symbols/config:** `//go:generate mkwinsyscall` for `zcpu_windows.go`; `isProcessorFeaturePresent`; ARM64 `PF_*` constants.
- **Dependencies/integration/risk:** Generated wrapper must stay in sync with declarations and Windows API constant values.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_windows_arm64.go`
- **Purpose:** Windows ARM64 feature detection via `IsProcessorFeaturePresent`.
- **Important symbols/config:** `doinit()` sets ABI-guaranteed baseline (`HasFP`,`HasASIMD`) and conditionally sets crypto/SVE/etc.
- **Dependencies/integration/risk:** Depends on OS-reported processor feature bits; some grouped assumptions (e.g., DP implies RDM here) are policy choices.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_x86.go`
- **Purpose:** Full x86/amd64 capability detection using CPUID + XGETBV + OS gating.
- **Important symbols/config:** large `initOptions`; `archInit()` CPUID leaf parsing; AVX/AVX512 OS support checks; Darwin-specific AVX512 gate.
- **Dependencies/integration/risk:** Highly integration-critical for crypto/vector dispatch in dependent code; combines hardware bits with OS state to avoid illegal instruction use.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_zos.go`
- **Purpose:** z/OS generic arch init hook.
- **Important symbols/config:** `archInit()` calls `doinit()` and sets `Initialized`.
- **Dependencies/integration/risk:** Relies on s390x shared logic and z/OS-specific base detection helpers.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/cpu_zos_s390x.go`
- **Purpose:** z/OS s390x baseline facility initialization using STFLE (not Linux HWCAP).
- **Important symbols/config:** `initS390Xbase()` sets mandatory/optional features from `facilities.Has(...)`.
- **Dependencies/integration/risk:** Reuses facility constants/types from `cpu_s390x.go`; platform-appropriate alternative backend.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/endian_big.go`
- **Purpose:** Compile-time declaration of big-endian architectures.
- **Important symbols/config:** build tags for big-endian GOARCH list; `const IsBigEndian = true`.
- **Dependencies/integration/risk:** Pure compile-time flag; used by callers needing architecture byte-order metadata.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/endian_little.go`
- **Purpose:** Compile-time declaration of little-endian architectures.
- **Important symbols/config:** build tags for little-endian GOARCH list; `const IsBigEndian = false`.
- **Dependencies/integration/risk:** Complements `endian_big.go`; correctness depends on build-tag coverage.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/hwcap_linux.go`
- **Purpose:** Reads Linux `AT_HWCAP`/`AT_HWCAP2` from runtime auxv or `/proc/self/auxv`.
- **Important symbols/config:** constants `_AT_HWCAP`, `_AT_HWCAP2`, `procAuxv`; globals `hwCap`, `hwCap2`; `readHWCAP()`.
- **Dependencies/integration/risk:** Central dependency for many Linux arch backends; handles inaccessible `/proc/self/auxv` by returning error for fallback logic.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/parse.go`
- **Purpose:** Parses dot-separated release versions (`major.minor.patch` with semver-ish trimming).
- **Important symbols/config:** `parseRelease(rel string)`.
- **Dependencies/integration/risk:** Used in Darwin/Linux kernel version gating paths; parser intentionally strict about numeric segments.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/proc_cpuinfo_linux.go`
- **Purpose:** Linux arm64 fallback parser for `/proc/cpuinfo` features.
- **Important symbols/config:** `readLinuxProcCPUInfo()`, reads first CPU block, maps feature tokens to `options`.
- **Dependencies/integration/risk:** Fallback when auxv/register read unavailable; string-format dependence on `/proc/cpuinfo` layout is a known fragility.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/runtime_auxv.go`
- **Purpose:** Indirection layer to optionally obtain auxv from runtime.
- **Important symbols/config:** `getAuxvFn` function var; `getAuxv()` helper.
- **Dependencies/integration/risk:** Enables Go-version/platform-dependent runtime linkage without hard dependency.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/runtime_auxv_go121.go`
- **Purpose:** Go 1.21+ integration: link to `runtime.getAuxv`.
- **Important symbols/config:** build tag `go1.21`; `//go:linkname runtime_getAuxv runtime.getAuxv`; `init()` sets `getAuxvFn`.
- **Dependencies/integration/risk:** Linkname is internal/fragile by nature but keeps package decoupled from external syscall reads.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/syscall_aix_gccgo.go`
- **Purpose:** GCCGO/AIX getsystemcfg syscall shim without cgo or x/sys/unix dependency.
- **Important symbols/config:** `gccgoGetsystemcfg` extern; `callgetsystemcfg`.
- **Dependencies/integration/risk:** Couples to gccgo runtime errno handling (`syscall.GetErrno()`).

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/syscall_aix_ppc64_gc.go`
- **Purpose:** GC/AIX/ppc64 minimal syscall plumbing for `getsystemcfg`.
- **Important symbols/config:** dynamic import `libc_getsystemcfg`; runtime-provided `syscall6/rawSyscall6`; `callgetsystemcfg`.
- **Dependencies/integration/risk:** Must match runtime syscall ABI; trampoline layer in asm supports this path.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go`
- **Purpose:** Darwin arm64(gc) local syscall wrappers for `sysctlbyname` and feature checks.
- **Important symbols/config:** `darwinSysctlEnabled`, `sysctlbyname`, dynamic import `libc_sysctlbyname`, linkname to `syscall.syscall6`.
- **Dependencies/integration/risk:** Bridge depends on trampoline address exported by assembly file; failure returns false (feature off), favoring safety.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/syscall_darwin_x86_gc.go`
- **Purpose:** Darwin amd64(gc) wrappers for `sysctl`, `sysctlbyname`, and OS release query.
- **Important symbols/config:** `darwinOSRelease`, `sysctl`, `darwinSysctlEnabled`, `sysctlbyname`, trampoline globals, runtime syscall linkname.
- **Dependencies/integration/risk:** Required by AVX512 kernel-version safety check path; syscall errors cause conservative feature disablement.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/cpu/zcpu_windows.go`
- **Purpose:** Generated Windows syscall binding implementation.
- **Important symbols/config:** lazy load `kernel32.dll`, proc `IsProcessorFeaturePresent`, wrapper `isProcessorFeaturePresent`.
- **Dependencies/integration/risk:** Generated `errnoErr` helper appears generic/boilerplate; key integration point is syscall thunk correctness, not handwritten logic.

