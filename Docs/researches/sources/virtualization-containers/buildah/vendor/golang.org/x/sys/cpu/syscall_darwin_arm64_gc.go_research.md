# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go

Source group: `group-028104-91728516b9ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/asm_aix_ppc64.s`
- Purpose/integration: AIX `gc` assembly trampolines for `syscall6`/`rawSyscall6`, forwarding to runtime syscall implementations.
- Key symbols/deps: `·syscall6`, `·rawSyscall6`, `syscall·syscall6`, `syscall·rawSyscall6`, `textflag.h`.
- Risks/study notes: ABI/linkname coupling to runtime symbols; tiny but platform-critical glue.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/asm_darwin_arm64_gc.s`
- Purpose/integration: Darwin arm64 trampoline to `libc_sysctlbyname`, plus exported function-address symbol for runtime syscall path.
- Key symbols/deps: `libc_sysctlbyname_trampoline<>`, `·libc_sysctlbyname_trampoline_addr`, `GLOBL/DATA`.
- Risks/study notes: Address symbol must match Go wrapper expectations exactly.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/asm_darwin_x86_gc.s`
- Purpose/integration: Darwin amd64 trampolines for `libc_sysctl` and `libc_sysctlbyname`.
- Key symbols/deps: `libc_sysctl_trampoline<>`, `libc_sysctlbyname_trampoline<>`, exported `_addr` globals.
- Risks/study notes: Breakage here disables Darwin feature probing for x86.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/byteorder.go`
- Purpose/integration: Internal endian decoding helpers for auxv parsing and similar low-level reads.
- Key symbols/config: `byteOrder` interface, `littleEndian`/`bigEndian`, `hostByteOrder()` switch on `runtime.GOARCH`.
- Dependencies: `runtime`.
- Risks/study notes: Panic on unknown arch; architecture list must be maintained.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu.go`
- Purpose/integration: Core package state: feature structs (`X86`, `ARM64`, etc.), init flow (`archInit` → options setup → GODEBUG overrides), and public `Initialized`.
- Key symbols/config: `CacheLinePad`, per-arch feature booleans, `option` struct, `processOptions()` handling `GODEBUG=cpu.*`.
- Dependencies: `os`, `strings`, arch-specific files.
- Risks/study notes: Global mutable flags are init-time sensitive; incorrect `Required` flags or option naming can cause invalid overrides.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_aix.go`
- Purpose/integration: AIX arch init for PPC64 via `getsystemcfg`.
- Key symbols/config: `_SC_IMPL`, `_IMPL_POWER8`, `_IMPL_POWER9`, `archInit()`, `getsystemcfg()`.
- Dependencies: `callgetsystemcfg` from AIX syscall glue.
- Risks/study notes: Detects POWER8/9 only; relies on libc/runtime syscall correctness.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_arm.go`
- Purpose/integration: ARM (32-bit) constants and debug-option registration.
- Key symbols/config: `cacheLineSize=32`, Linux `hwcap`/`hwcap2` bit constants, `initOptions()` name→feature map.
- Dependencies: consumed by `cpu_linux_arm.go`.
- Risks/study notes: Option names must align with `/proc/cpuinfo`/GODEBUG expectations.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_arm64.go`
- Purpose/integration: ARM64 option registration and register-based feature decoding shared across OS paths.
- Key symbols/config: `cacheLineSize=128`, `archInit()`, `setMinimalFeatures()`, `parseARM64SystemRegisters`, `parseARM64SVERegister`, `extractBits`.
- Dependencies: `runtime`, asm getters (`getisar0/getisar1/getpfr0/getzfr0`) or OS-specific `doinit`.
- Risks/study notes: Bit-field decoding must track ARM spec revisions; FreeBSD path differs from most OSes.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_arm64.s`
- Purpose/integration: `gc` arm64 assembly readers for architectural ID registers.
- Key symbols/deps: `getisar0`, `getisar1`, `getpfr0`, `getzfr0` using `MRS`.
- Risks/study notes: Illegal on platforms/kernels that block EL1 register reads; callers gate usage.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64.go`
- Purpose/integration: Darwin arm64 feature probing via `sysctlbyname`, including compatibility between older and newer sysctl naming.
- Key symbols/config: `doinit()`, hardwired true for baseline crypto (`AES/PMULL/SHA1/SHA2`), dual-name checks (old `armv8_*` and new `arm.FEAT_*`).
- Dependencies: `darwinSysctlEnabled` syscall wrapper.
- Risks/study notes: Sysctl naming drift across macOS versions is a maintenance hotspot.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64_other.go`
- Purpose/integration: Non-`gc` Darwin arm64 fallback detection.
- Key symbols/config: `setMinimalFeatures`, unconditional baseline crypto flags, `runtime.GOOS != "ios"` gate for some newer features.
- Dependencies: `runtime`.
- Risks/study notes: Conservative/assumptive path; may under/over-report on edge Apple hardware/OS combos.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_darwin_x86.go`
- Purpose/integration: Darwin-specific AVX512 safety gate.
- Key symbols/config: `darwinSupportsAVX512()`, `darwinKernelVersionCheck(21,3,0)`, parses kernel release.
- Dependencies: `darwinSysctlEnabled`, `darwinOSRelease`.
- Risks/study notes: Prevents known signal-return corruption on older Darwin kernels; version parsing strictness matters.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gc_arm64.go`
- Purpose/integration: `gc` declarations for arm64 register-reader functions implemented in asm.
- Key symbols: `getisar0/getisar1/getpfr0/getzfr0`.
- Risks/study notes: Signature drift vs asm breaks runtime detection silently/at link time.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gc_s390x.go`
- Purpose/integration: `gc` declarations for s390x probing asm, with `haveAsmFunctions()==true`.
- Key symbols: `stfle`, `kmQuery`, `kmcQuery`, `kmctrQuery`, `kmaQuery`, `kimdQuery`, `klmdQuery`.
- Risks/study notes: Calls are marked potentially expensive; caching at higher level is expected.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gc_x86.go`
- Purpose/integration: `gc` declarations for x86 CPUID/XGETBV primitives.
- Key symbols: `cpuid`, `xgetbv`.
- Risks/study notes: Foundational for all x86 feature flags; wrong ABI corrupts detection.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gc_x86.s`
- Purpose/integration: x86 asm implementations for `cpuid` and `xgetbv`.
- Key symbols/config: argument/result register movement; `CPUID`, `XGETBV`.
- Risks/study notes: Must preserve calling convention across 32/64-bit variants covered by build tags.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gccgo_arm64.go`
- Purpose/integration: gccgo arm64 stubs for register readers (all return `0`).
- Key symbols: `getisar0/getisar1/getpfr0/getzfr0`.
- Risks/study notes: Feature detection effectively disabled in this path unless other fallbacks exist.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gccgo_s390x.go`
- Purpose/integration: gccgo s390x fallback: advertises no asm support and panics on direct query calls.
- Key symbols: `haveAsmFunctions() bool { false }`, stub query functions.
- Risks/study notes: Any call site bypassing `haveAsmFunctions` guard will panic.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.c`
- Purpose/integration: gccgo C bridge for x86 CPUID/XGETBV.
- Key symbols/config: `gccgoGetCpuidCount` wrapper for static `__get_cpuid_count`; `gccgoXgetbv` using `_xgetbv(0)` with target pragmas.
- Dependencies: `<cpuid.h>`, `<x86intrin.h>`.
- Risks/study notes: Compiler pragma/target support differences can affect portability.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.go`
- Purpose/integration: Go extern bindings to gccgo x86 C helpers.
- Key symbols: `gccgoGetCpuidCount`, `gccgoXgetbv`, wrapper funcs `cpuid`, `xgetbv`.
- Risks/study notes: cgo/extern symbol naming and calling convention must stay aligned with C file.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux.go`
- Purpose/integration: Generic Linux arch init for non-x86/non-arm64 build tags.
- Key flow: `readHWCAP()`; on success `doinit()` and set `Initialized=true`.
- Risks/study notes: If auxv read fails, initialization remains false unless arch-specific fallbacks exist elsewhere.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_arm.go`
- Purpose/integration: Linux ARM feature population from `hwCap`/`hwCap2`.
- Key symbols: `doinit()`, `isSet`.
- Dependencies: bit constants from `cpu_arm.go`, auxv read from `hwcap_linux.go`.
- Risks/study notes: Direct bit mapping; kernel-exposed flags are source of truth.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_arm64.go`
- Purpose/integration: Linux ARM64 detection from HWCAP, with robust fallbacks when auxv unavailable.
- Key symbols/config: extensive HWCAP/HWCAP2 constants, `linuxKernelCanEmulateCPUID()`, fallback to register reads or `/proc/cpuinfo`.
- Dependencies: `syscall.Uname`, `parseRelease`, `readARM64Registers`, `readLinuxProcCPUInfo`.
- Risks/study notes: Kernel-version-based fallback avoids SIGILL on old kernels; correctness depends on nuanced kernel behavior.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_loong64.go`
- Purpose/integration: Linux loong64 HWCAP detection for LSX/LASX.
- Key symbols: `hwcap_LOONGARCH_LSX/LASX`, `doinit`, `hwcIsSet`.
- Risks/study notes: Limited scope (TODO for broader kernel-supported features).

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_mips64x.go`
- Purpose/integration: Linux mips64/mips64le detection for MSA.
- Key symbols: `hwcap_MIPS_MSA`, `doinit`, `isSet`.
- Risks/study notes: Single-feature detection; dependent on kernel HWCAP exposure.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_noinit.go`
- Purpose/integration: No-op Linux `doinit` for unsupported/irrelevant arch set.
- Key symbols: empty `doinit()`.
- Risks/study notes: Keeps build matrix complete without claiming unsupported features.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_ppc64x.go`
- Purpose/integration: Linux ppc64/ppc64le feature detection via HWCAP2.
- Key symbols: POWER ISA level bits, DARN/SCV bits, `doinit`, `isSet`.
- Risks/study notes: ISA level and kernel-enabled features are separated but both bit-driven.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_riscv64.go`
- Purpose/integration: Linux riscv64 extension detection primarily via `riscv_hwprobe`, with limited HWCAP fallback.
- Key symbols/config: copied syscall constants/types, `riscvHWProbe`, derived crypto shorthand flags (`HasZvkn*`, `HasZvks*`), fast-misaligned check.
- Dependencies: `syscall.Syscall6`, `unsafe`, auxv `hwCap`.
- Risks/study notes: Explicitly handles ecosystem ambiguity around `V`/RVV versions; careful design to avoid false positives.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_linux_s390x.go`
- Purpose/integration: Linux s390x base feature detection from HWCAP bits.
- Key symbols: `initS390Xbase`, per-feature masks, closure `has`.
- Risks/study notes: Only base capabilities here; crypto function discovery happens in `cpu_s390x.go`.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_loong64.go`
- Purpose/integration: Loong64 options and CPUCFG-driven detection for CRC/LAM features.
- Key symbols/config: `cacheLineSize=64`, `cpucfg1_CRC32`, `cpucfg2_LAM_BH/LAMCAS`, `get_cpucfg`.
- Dependencies: asm implementation in `cpu_loong64.s`.
- Risks/study notes: Comments distinguish hardware capability vs kernel support considerations.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_loong64.s`
- Purpose/integration: Loong64 asm primitive to execute `CPUCFG`.
- Key symbols: `get_cpucfg`, raw instruction encoding via `WORD`.
- Risks/study notes: Raw opcode usage is compact but harder to audit/port.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_mips64x.go`
- Purpose/integration: mips64/mips64le cache-line constant and option registration.
- Key symbols: `cacheLineSize=32`, `initOptions` with `"msa"`.
- Risks/study notes: Detection itself is in Linux-specific file.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_mipsx.go`
- Purpose/integration: mips/mipsle cache-line constant with no optional CPU options.
- Key symbols: `cacheLineSize=32`, empty `initOptions`.
- Risks/study notes: Indicates no runtime-togglable feature set exposed here.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_netbsd_arm64.go`
- Purpose/integration: NetBSD arm64 sysctl machinery (without x/sys/unix dependency) and CPU-ID extraction.
- Key symbols/config: low-level `sysctl`, dynamic `nametomib`, `aarch64SysctlCPUID` struct, `sysctlCPUID`, `doinit`.
- Dependencies: `syscall`, `unsafe`, shared `parseARM64SystemRegisters`.
- Risks/study notes: Struct layout and sysctl node traversal are brittle to kernel ABI changes.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.go`
- Purpose/integration: OpenBSD arm64 feature probing via sysctl calls through runtime syscall trampoline.
- Key symbols/config: `sysctl`, `sysctlUint64`, `_CTL_MACHDEP`, `_CPU_ID_AA64ISAR*`, `libc_sysctl_trampoline_addr`.
- Dependencies: runtime `syscall.syscall6` linkname, asm trampoline file.
- Risks/study notes: Linkname/runtime coupling and MIB constants are critical.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.s`
- Purpose/integration: Exposes OpenBSD `libc_sysctl` trampoline and address symbol for Go syscall wrapper.
- Key symbols: `libc_sysctl_trampoline<>`, `·libc_sysctl_trampoline_addr`.
- Risks/study notes: Minimal glue; symbol/address mismatch would break probing.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_other_arm.go`
- Purpose/integration: Non-Linux ARM fallback with no arch initialization.
- Key symbols: empty `archInit`.
- Risks/study notes: Leaves features unset; conservative behavior.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_other_arm64.go`
- Purpose/integration: Generic non-darwin/linux/netbsd/openbsd/windows arm64 fallback.
- Key symbols: `doinit` only calls `setMinimalFeatures`.
- Risks/study notes: Ensures baseline functionality with limited feature claims.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_other_mips64x.go`
- Purpose/integration: Non-Linux mips64 fallback initialization.
- Key symbols: `archInit` sets `Initialized=true`.
- Risks/study notes: No feature probing beyond marking initialized.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_other_ppc64x.go`
- Purpose/integration: Non-AIX/non-Linux PPC64 fallback.
- Key symbols: `PPC64.IsPOWER8=true`, `Initialized=true`.
- Risks/study notes: Assumes POWER8 baseline to keep behavior usable across unknown OSes.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_other_riscv64.go`
- Purpose/integration: Non-Linux riscv64 fallback.
- Key symbols: `archInit` sets `Initialized=true`.
- Risks/study notes: No per-extension detection.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_other_x86.go`
- Purpose/integration: Stub for unsupported Darwin AVX512 check combinations.
- Key symbols: `darwinSupportsAVX512()` panics.
- Risks/study notes: Defensive fail-fast if linked in wrong build context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_ppc64x.go`
- Purpose/integration: PPC64 cache-line size and user-togglable options.
- Key symbols: `cacheLineSize=128`, options `darn`/`scv`.
- Risks/study notes: Actual detection OS-specific (`aix`/`linux`) elsewhere.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_riscv64.go`
- Purpose/integration: riscv64 cache-line constant and GODEBUG option registration for extensions/perf flag.
- Key symbols: options for `c`, `v`, `zba/zbb/zbs`, and crypto extension groups.
- Risks/study notes: Mirrors fields set by Linux hwprobe code.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_s390x.go`
- Purpose/integration: s390x feature model, option registration, bit-index helpers, and crypto facility probing logic.
- Key symbols/config: `cacheLineSize=256`, `facilityList`, `queryResult`, `bitIsSet`, `doinit` flow with `haveAsmFunctions`.
- Dependencies: base init (`initS390Xbase`) + asm query funcs.
- Risks/study notes: Big-endian bit indexing must remain consistent; cryptographic capability detection is multi-stage and subtle.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_s390x.s`
- Purpose/integration: s390x asm implementations for STFLE/KM/KMC/KMCTR/KMA/KIMD/KLMD query operations.
- Key symbols: `stfle`, `kmQuery`, `kmcQuery`, `kmctrQuery`, `kmaQuery`, `kimdQuery`, `klmdQuery`.
- Risks/study notes: Uses raw opcodes for privileged/architectural instructions; correctness directly affects crypto feature flags.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_wasm.go`
- Purpose/integration: wasm placeholder implementation for abstract CPU target.
- Key symbols/config: `cacheLineSize=0`, empty `initOptions`, empty `archInit`.
- Risks/study notes: No hardware probing possible/expected.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_windows.go`
- Purpose/integration: Windows syscall declaration and processor-feature constants; drives generated wrapper file.
- Key symbols/config: `//go:generate ... mkwinsyscall`, `isProcessorFeaturePresent`, `_PF_ARM_*` constants.
- Dependencies: generated `zcpu_windows.go`.
- Risks/study notes: Constant accuracy is critical; generation flow must stay in sync.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_windows_arm64.go`
- Purpose/integration: Windows ARM64 feature detection using `IsProcessorFeaturePresent`.
- Key symbols/config: baseline `HasASIMD/HasFP=true`, conditional sets for crypto/SHA/SVE/JSCVT/etc.
- Dependencies: wrappers/constants from Windows files.
- Risks/study notes: Relies on Windows feature API semantics; some fields are inferred in grouped checks.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_x86.go`
- Purpose/integration: Main x86 feature detection engine (`cpuid` + `xgetbv` + OS gates) and option registration.
- Key symbols/config: large CPUID bit tables, `archInit` with AVX/AVX512 OS-support checks, Darwin-specific AVX512 guard.
- Dependencies: asm or gccgo cpuid/xgetbv backends, `runtime.GOOS/GOARCH`.
- Risks/study notes: Complex gating prevents illegal instruction use; easiest place for regressions when adding new flags.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_zos.go`
- Purpose/integration: z/OS arch init wrapper.
- Key symbols: `archInit` calls `doinit`, sets `Initialized=true`.
- Risks/study notes: Depends on z/OS-specific `doinit` behavior in shared s390x logic.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/cpu_zos_s390x.go`
- Purpose/integration: z/OS s390x base feature initialization via `stfle` facility list (not Linux HWCAP).
- Key symbols: `initS390Xbase`, facility checks (`zarch`, `stflef`, `ldisp`, etc.).
- Dependencies: `stfle` asm + helpers in `cpu_s390x.go`.
- Risks/study notes: OS-specific base path differs from Linux, but feeds same higher-level crypto logic.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/endian_big.go`
- Purpose/integration: Compile-time constant for big-endian GOARCH targets.
- Key symbols/config: `IsBigEndian = true`, build-tag list.
- Risks/study notes: Build-tag arch list must stay aligned with Go toolchain arch semantics.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/endian_little.go`
- Purpose/integration: Compile-time constant for little-endian GOARCH targets.
- Key symbols/config: `IsBigEndian = false`, build-tag list.
- Risks/study notes: Same maintenance concern as big-endian counterpart.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/hwcap_linux.go`
- Purpose/integration: Linux auxv reader for `AT_HWCAP/AT_HWCAP2`, backing many non-CPUID architectures.
- Key symbols/config: `hwCap`, `hwCap2`, `readHWCAP`, runtime fast path `getAuxv()`, fallback `/proc/self/auxv`.
- Dependencies: `os`, `hostByteOrder`, optional runtime link (`runtime_auxv_go121.go`).
- Risks/study notes: Permissions/capabilities can block `/proc/self/auxv`; caller logic must tolerate failure.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/parse.go`
- Purpose/integration: Kernel release parser used for version gating logic.
- Key symbols: `parseRelease(rel string)`.
- Dependencies: `strconv`.
- Risks/study notes: Accepts semver-like strings with optional minor/patch elision and strips `-`/`+` suffixes.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/proc_cpuinfo_linux.go`
- Purpose/integration: Linux arm64 fallback parser for `/proc/cpuinfo` feature list.
- Key symbols/config: `readLinuxProcCPUInfo`, early `initOptions` call, option-name map plus `evtstrm` alias handling.
- Dependencies: `os`, `io`, `strings`.
- Risks/study notes: Reads only initial buffer/first CPU; format-dependent parsing.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/runtime_auxv.go`
- Purpose/integration: Indirection layer for runtime-provided auxv.
- Key symbols: `getAuxvFn`, `getAuxv()`.
- Risks/study notes: Safe nil fallback supports older Go versions/platforms.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/runtime_auxv_go121.go`
- Purpose/integration: Go 1.21+ hook wiring `runtime.getAuxv` into package via linkname.
- Key symbols: `runtime_getAuxv`, `init()` assignment.
- Dependencies: runtime internal symbol.
- Risks/study notes: Linkname dependency is version-sensitive by design.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/syscall_aix_gccgo.go`
- Purpose/integration: AIX gccgo getsystemcfg syscall bridge without x/sys/unix dependency.
- Key symbols: extern `gccgoGetsystemcfg`, `callgetsystemcfg`, `syscall.GetErrno`.
- Risks/study notes: Needed for libgo build path; errno handling comes from gccgo runtime syscall state.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/syscall_aix_ppc64_gc.go`
- Purpose/integration: AIX ppc64 `gc` syscall glue for `getsystemcfg`.
- Key symbols/config: `cgo_import_dynamic libc_getsystemcfg`, runtime `syscall6/rawSyscall6`, `callgetsystemcfg`.
- Dependencies: runtime syscall entry points and libc symbol.
- Risks/study notes: Cross-boundary calling convention and symbol resolution are critical.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go`
- Purpose/integration: Darwin arm64 `sysctlbyname` wrapper and bool helper for feature probes.
- Key symbols: `darwinSysctlEnabled`, `sysctlbyname`, `libc_sysctlbyname_trampoline_addr`, linkname `syscall_syscall6`.
- Dependencies: runtime syscall trampoline + asm address export.
- Risks/study notes: Low-level syscall wrapper correctness directly impacts all Darwin arm64 feature flags.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/syscall_darwin_x86_gc.go`
- Purpose/integration: Darwin amd64 wrappers for `sysctl`/`sysctlbyname` and OS release retrieval.
- Key symbols/config: `darwinOSRelease`, `sysctl`, `darwinSysctlEnabled`, trampoline address globals.
- Dependencies: runtime `syscall.syscall6`, asm trampoline symbols.
- Risks/study notes: Used by AVX512 safety logic; parsing or syscall failures disable feature enabling.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/cpu/zcpu_windows.go`
- Purpose/integration: Generated Windows syscall binding code for `IsProcessorFeaturePresent`.
- Key symbols/config: `modkernel32`, `procIsProcessorFeaturePresent`, `isProcessorFeaturePresent`, `errnoErr`.
- Dependencies: generated from directives in `cpu_windows.go`.
- Risks/study notes: Generated helper includes generic errno boxing behavior; avoid manual edits.

