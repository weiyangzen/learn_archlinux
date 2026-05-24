# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go

Source group: `group-029139-7fbee8159d9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/asm_aix_ppc64.s`
- Purpose: AIX/ppc64 assembly trampolines for syscall entry points used by this package.
- Key symbols/config: `·syscall6`, `·rawSyscall6`; `//go:build gc`; both `JMP` into `syscall·...` runtime implementations.
- Dependencies: Go runtime symbol `runtime/syscall_aix.go` exports via `syscall` package namespace.
- Integration role: Lets `cpu` package perform libc-backed calls (e.g., `getsystemcfg`) without importing `x/sys/unix`.
- Risks: Hard symbol-name coupling to runtime; breakage if runtime symbol signatures/names change.
- Study notes: This file is glue only; logic lives in Go wrappers and runtime.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/asm_darwin_arm64_gc.s`
- Purpose: Exposes function-pointer trampoline for `sysctlbyname` on Darwin/arm64 with gc compiler.
- Key symbols/config: `libc_sysctlbyname_trampoline<>`, `·libc_sysctlbyname_trampoline_addr`; build tag `darwin && arm64 && gc`.
- Dependencies: Dynamic symbol `libc_sysctlbyname` resolved from libSystem.
- Integration role: Enables `syscall.syscall6`-style call site to invoke libc function via address.
- Risks: ABI mismatch in trampoline/address size would break all Darwin arm64 feature probing.
- Study notes: Same trampoline pattern appears across Darwin/OpenBSD files.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/asm_darwin_x86_gc.s`
- Purpose: Darwin/amd64 gc trampolines for `sysctl` and `sysctlbyname`.
- Key symbols/config: `libc_sysctl_trampoline<>`, `libc_sysctlbyname_trampoline<>`, exported `..._addr` globals.
- Dependencies: `libc_sysctl`, `libc_sysctlbyname` in libSystem.
- Integration role: Supports kernel release checks + feature sysctl reads for x86 feature gating.
- Risks: Incorrect trampoline export would fail AVX512 safety detection path.
- Study notes: Provides raw call indirection only; parsing logic is in Go (`cpu_darwin_x86.go` / syscall wrappers).

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/byteorder.go`
- Purpose: Local endianness decoding utilities for auxv parsing without `encoding/binary`.
- Key symbols/config: `byteOrder` interface; `littleEndian`/`bigEndian`; `hostByteOrder()` via `runtime.GOARCH`.
- Dependencies: `runtime.GOARCH`.
- Integration role: Used by Linux HWCAP loader to parse `/proc/self/auxv` safely across endianness/word size.
- Risks: Missing/unknown GOARCH in switch triggers panic; manual bit shifts require exact bounds.
- Study notes: Bounds-check hints (`_ = b[3]/b[7]`) are deliberate compiler optimization idiom.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu.go`
- Purpose: Core feature-state definitions and runtime override mechanism (`GODEBUG=cpu.*`).
- Key symbols/config: global structs `X86`, `ARM64`, `ARM`, `Loong64`, `MIPS64X`, `PPC64`, `S390X`, `RISCV64`; `Initialized`; `option`; `processOptions`.
- Dependencies: Arch-specific `archInit()`, `initOptions()`, plus `os.Getenv`, `strings`.
- Integration role: Central API surface consumed by stdlib/x packages to branch on CPU capabilities.
- Risks: Incorrect option naming or required-flag handling can enable unsupported code paths or disable required ISA.
- Study notes: `init()` order is important: detect hardware first, then collect options, then apply overrides.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_aix.go`
- Purpose: AIX-specific PPC64 feature initialization via `getsystemcfg`.
- Key symbols/config: `_SC_IMPL`, `_IMPL_POWER8`, `_IMPL_POWER9`; `archInit`; `getsystemcfg`.
- Dependencies: `callgetsystemcfg` (implemented per compiler/runtime path).
- Integration role: Sets `PPC64.IsPOWER8/IsPOWER9` and marks `Initialized=true`.
- Risks: Only ISA-level bits handled; no broader feature probing here.
- Study notes: POWER9 implies POWER8 in flags.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_arm.go`
- Purpose: ARM (32-bit) constants/options for Linux HWCAP-based feature toggles.
- Key symbols/config: `cacheLineSize=32`; HWCAP/HWCAP2 bit constants; `initOptions` mapping names to `ARM.*`.
- Dependencies: Linux ARM `doinit` populates bits from global `hwCap/hwCap2`.
- Integration role: Defines both detection bit masks and debug-option surface.
- Risks: Option key typo risk (`thumbee`, `26bit`, etc.) affecting `GODEBUG` behavior.
- Study notes: Not all HWCAP2 bits are exposed as options (`aes`, `crc32` yes; `sha1/sha2` absent here).

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_arm64.go`
- Purpose: Arch-generic ARM64 detection/parsing logic and option registration.
- Key symbols/config: `cacheLineSize=128`; `archInit`; `setMinimalFeatures`; register parsers (`parseARM64SystemRegisters`, `parseARM64SVERegister`), `extractBits`.
- Dependencies: runtime GOOS; assembly register readers (`getisar0/1`, `getpfr0`, `getzfr0`) or OS-specific `doinit`.
- Integration role: Shared decoding engine used by FreeBSD/NetBSD/OpenBSD/Linux fallback and others.
- Risks: Mis-decoding bitfields can silently misreport cryptographic/vector features.
- Study notes: SVE2 only parsed if SVE exists (`pfr0` gate then `zfr0` parse).

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_arm64.s`
- Purpose: gc assembly accessors for ARM64 system registers.
- Key symbols/config: `getisar0`, `getisar1`, `getpfr0`, `getzfr0`; `MRS` instructions.
- Dependencies: CPU privilege/kernel behavior for register read trapping/emulation.
- Integration role: Feeds raw register values into Go parsers for feature flags.
- Risks: On unsupported kernels/hypervisors can SIGILL (handled by OS-specific fallback logic elsewhere).
- Study notes: Leaf functions, `NOSPLIT`, return one `uint64` each.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64.go`
- Purpose: Darwin/arm64 gc feature detection through `sysctlbyname`.
- Key symbols/config: `doinit`; compatibility comments across macOS 11/12/13 naming; many `ARM64.Has*` assignments.
- Dependencies: `darwinSysctlEnabled` wrapper and syscall trampoline path.
- Integration role: Populates ARM64 features where direct register reads aren’t generally available.
- Risks: Some features are forced `true` (`true || sysctl...`) by design assumptions; could mask unusual environments.
- Study notes: Explicitly keeps old/new sysctl names for backward compatibility.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64_other.go`
- Purpose: Darwin/arm64 non-gc fallback initialization.
- Key symbols/config: `//go:build darwin && arm64 && !gc`; sets baseline features and extra ones for non-iOS.
- Dependencies: `runtime.GOOS` only.
- Integration role: Conservative assumption path when gc-specific sysctl assembly bridge unavailable.
- Risks: Heuristic assumptions tied to Apple silicon generations may over/under-report on edge devices.
- Study notes: Leaves many optional features unset; prioritizes safe baseline.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_darwin_x86.go`
- Purpose: Darwin-specific AVX512 safety gate logic.
- Key symbols/config: `darwinSupportsAVX512`, `darwinKernelVersionCheck`; minimum kernel `21.3.0`.
- Dependencies: `darwinSysctlEnabled("hw.optional.avx512f")`, `darwinOSRelease`.
- Integration role: Prevents enabling AVX512 on known-buggy Darwin kernels despite CPU capability.
- Risks: Kernel release parsing strictness may disable AVX512 when format unexpected.
- Study notes: Security/correctness motivated gating (signal-return mask corruption issue).

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gc_arm64.go`
- Purpose: Declares gc-linked ARM64 assembly probe function signatures.
- Key symbols/config: `getisar0/getisar1/getpfr0/getzfr0`.
- Dependencies: Implemented in `cpu_arm64.s`.
- Integration role: Compile-time bridge for ARM64 register probing.
- Risks: Signature mismatch with assembly would corrupt returns.
- Study notes: No logic here; interface-only file.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gc_s390x.go`
- Purpose: gc declarations for s390x assembly detection routines.
- Key symbols/config: `haveAsmFunctions() bool { true }`; `stfle`, `kmQuery`, `kmcQuery`, `kmctrQuery`, `kmaQuery`, `kimdQuery`, `klmdQuery`.
- Dependencies: `cpu_s390x.s`.
- Integration role: Enables crypto facility probing path in `cpu_s390x.go`.
- Risks: Probes are expensive per comment; callers should cache (current design does).
- Study notes: `haveAsmFunctions` lets shared code branch between gc/gccgo capabilities.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gc_x86.go`
- Purpose: gc declaration layer for x86 CPUID/XGETBV helpers.
- Key symbols/config: `cpuid`, `xgetbv`.
- Dependencies: `cpu_gc_x86.s` implementations.
- Integration role: Used by `cpu_x86.go` to populate all x86 capability flags.
- Risks: Wrong calling convention would poison all feature bits.
- Study notes: Dual-implementation model: assembly for gc, C for gccgo.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gc_x86.s`
- Purpose: x86 assembly implementations for `cpuid` and `xgetbv`.
- Key symbols/config: `CPUID` instruction with leaf/subleaf args; `XGETBV` with `ECX=0`.
- Dependencies: CPU instruction availability and build tags `(386||amd64||amd64p32)&&gc`.
- Integration role: Low-level source of truth for x86 capability detection.
- Risks: Executing on unsupported CPU would fault, but guarded by platform assumptions.
- Study notes: Minimal register shuffling; no stack usage (`NOSPLIT`).

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gccgo_arm64.go`
- Purpose: gccgo ARM64 stubs for register reads.
- Key symbols/config: all `get*` return `0`.
- Dependencies: none.
- Integration role: Allows compile, but effectively disables register-derived detection.
- Risks: Under-detection of features on gccgo ARM64.
- Study notes: Paired with higher-level fallback/minimal-feature behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gccgo_s390x.go`
- Purpose: gccgo s390x fallback stubs.
- Key symbols/config: `haveAsmFunctions=false`; query functions panic.
- Dependencies: none (explicit TODO to implement).
- Integration role: Prevents unsupported assembly path; higher-level code skips advanced crypto probing.
- Risks: Any accidental direct call to query funcs panics.
- Study notes: `doinit` checks `haveAsmFunctions`, so panics should be unreachable in normal flow.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.c`
- Purpose: gccgo x86 C bridge for CPUID/XGETBV.
- Key symbols/config: `gccgoGetCpuidCount`; `gccgoXgetbv`; GCC/Clang target pragmas for xsave.
- Dependencies: `<cpuid.h>`, `<x86intrin.h>`, compiler support for target attributes.
- Integration role: Replaces assembly path for gccgo builds.
- Risks: Compiler pragma portability and intrinsic availability differences.
- Study notes: `__get_cpuid_count` wrapper needed because intrinsic is static.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.go`
- Purpose: Go extern wrappers around gccgo C helpers.
- Key symbols/config: `//extern gccgoGetCpuidCount`, `//extern gccgoXgetbv`; Go-level `cpuid`/`xgetbv`.
- Dependencies: linked C symbols from `cpu_gccgo_x86.c`.
- Integration role: Keeps higher-level x86 detection code identical across gc/gccgo.
- Risks: ABI/type mismatch in pointer arguments.
- Study notes: Temporary locals enforce concrete addresses for extern calls.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux.go`
- Purpose: Common Linux `archInit` for non-x86/non-arm64 architectures.
- Key symbols/config: build constraint excludes `386/amd64/amd64p32/arm64`; `readHWCAP`, `doinit`, `Initialized`.
- Dependencies: `hwcap_linux.go` + arch-specific `doinit`.
- Integration role: Standard init pipeline for Linux ports that rely on auxv HWCAP.
- Risks: If `readHWCAP` fails, package remains uninitialized unless downstream fallback exists.
- Study notes: arm64 has dedicated file with richer fallback policy.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_arm.go`
- Purpose: Linux ARM feature population from HWCAP/HWCAP2.
- Key symbols/config: `doinit` sets all `ARM.Has*`; helper `isSet`.
- Dependencies: globals `hwCap`, `hwCap2`.
- Integration role: Concrete ARM detector backing `cpu_arm.go` options and runtime checks.
- Risks: Direct bit-to-flag mapping assumes kernel HWCAP semantics remain stable.
- Study notes: Very mechanical mapping; good place to verify new ARM bits additions.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_arm64.go`
- Purpose: Linux ARM64 detection with robust fallback paths.
- Key symbols/config: HWCAP/HWCAP2 constants; `linuxKernelCanEmulateCPUID`; `doinit`; `isSet`.
- Dependencies: `readHWCAP`, `syscall.Uname`, `parseRelease`, ARM64 register readers, `/proc/cpuinfo` parser.
- Integration role: Primary ARM64 Linux initializer, handling restricted auxv access and old-kernel behavior.
- Risks: Kernel-version heuristic may misclassify unusual version strings; fallback parsing depends on `/proc/cpuinfo` format.
- Study notes: Explicitly guards against SIGILL on older kernels when reading system registers.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_loong64.go`
- Purpose: Linux loong64 `doinit` mapping for LSX/LASX from HWCAP.
- Key symbols/config: `hwcap_LOONGARCH_LSX`, `hwcap_LOONGARCH_LASX`; `hwcIsSet`.
- Dependencies: `hwCap`.
- Integration role: Kernel-supported vector extension reporting layer.
- Risks: TODO notes incomplete handling for kernel-support-sensitive features.
- Study notes: Complements `cpu_loong64.go` which reads hardware-only CPUCFG bits.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_mips64x.go`
- Purpose: Linux mips64/mips64le detection of MSA via HWCAP.
- Key symbols/config: build tag `linux && (mips64 || mips64le)`; `hwcap_MIPS_MSA`.
- Dependencies: `hwCap`.
- Integration role: Sets `MIPS64X.HasMSA`.
- Risks: Comment ties support to Linux 5.4 HWCAP definition; older kernels may under-report.
- Study notes: Narrow scope by design: single feature bit.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_noinit.go`
- Purpose: No-op Linux `doinit` for architectures without extra per-arch probing.
- Key symbols/config: restrictive build tag excluding known special arches.
- Dependencies: none.
- Integration role: Keeps Linux init pipeline uniform while avoiding compile condition complexity.
- Risks: If new arch needs probing but matches this tag, features stay default false.
- Study notes: Maintenance hotspot when adding new Linux architectures.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_ppc64x.go`
- Purpose: Linux ppc64/ppc64le feature extraction from HWCAP2.
- Key symbols/config: ISA bits `_PPC_FEATURE2_ARCH_2_07/_3_00`; feature bits `_DARN/_SCV`; `isSet`.
- Dependencies: `hwCap2`.
- Integration role: Populates `PPC64` ISA level and kernel-enabled features.
- Risks: Requires kernel exposure accuracy; no fallback path.
- Study notes: POWER9 does not auto-set POWER8 here; both come from independent bits.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_riscv64.go`
- Purpose: Linux riscv64 extension/perf detection using `riscv_hwprobe` with HWCAP fallback for `C`.
- Key symbols/config: replicated syscall constants/types, `riscvHWProbe`, shorthand crypto extension composition (`HasZvkn*`, `HasZvks*`).
- Dependencies: `syscall.Syscall6`, `unsafe`, kernel syscall support, `hwCap`.
- Integration role: Most complete RISC-V feature discovery path in package.
- Risks: Kernel/vendor inconsistencies around vector advertising; syscall unavailable on older kernels.
- Study notes: Design intentionally avoids trusting HWCAP `V` bit for RVV 1.0 due ecosystem ambiguity.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_linux_s390x.go`
- Purpose: Linux s390x base feature init from HWCAP bits.
- Key symbols/config: `hwcap_*` constants; `initS390Xbase`.
- Dependencies: `hwCap`.
- Integration role: Establishes mandatory/optional base before crypto-query expansion in shared `cpu_s390x.go`.
- Risks: If `HasVX` false, `HasVXE` intentionally left false even if bit weirdly set.
- Study notes: Uses local closure `has(mask)` for concise mask checks.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_loong64.go`
- Purpose: loong64 options + CPUCFG-based hardware feature probing.
- Key symbols/config: `cacheLineSize=64`; CPUCFG bit constants (`cpucfg1_CRC32`, `cpucfg2_LAM_*`); `get_cpucfg`.
- Dependencies: assembly function `get_cpucfg`.
- Integration role: Detects hardware-only capabilities unavailable via generic Linux HWCAP.
- Risks: Comments mention kernel-support mismatch for some features; possible optimistic reporting.
- Study notes: `lsx/lasx` options exist but values expected from Linux HWCAP path.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_loong64.s`
- Purpose: assembly implementation of LoongArch `CPUCFG` read.
- Key symbols/config: `get_cpucfg`; raw instruction encoded via `WORD 0x00006ca4`.
- Dependencies: LoongArch ISA support and Go assembler encoding workaround.
- Integration role: Supplies register values for `cpu_loong64.go`.
- Risks: Raw opcode magic value is opaque; assembler/ISA changes can break silently.
- Study notes: Keeps function no-frame, tiny latency.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_mips64x.go`
- Purpose: mips64 option registration.
- Key symbols/config: `cacheLineSize=32`; one option `msa`.
- Dependencies: detection done in Linux/other-specific files.
- Integration role: Exposes `GODEBUG=cpu.msa=` control surface.
- Risks: Minimal scope; if new flags added, this list must be updated.
- Study notes: Clean separation between option config and probe implementation.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_mipsx.go`
- Purpose: mips/mipsle baseline config.
- Key symbols/config: `cacheLineSize=32`; empty `initOptions`.
- Dependencies: none.
- Integration role: Satisfies package compile/init contract on MIPS32.
- Risks: No tunable features surfaced through `GODEBUG`.
- Study notes: Indicates no currently managed CPU feature flags for mips32 in this package.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_netbsd_arm64.go`
- Purpose: NetBSD arm64 feature detection via custom sysctl machinery and CPU ID struct.
- Key symbols/config: `sysctl`, `sysctlNodes`, `nametomib`, `aarch64SysctlCPUID`, `sysctlCPUID`, `doinit`.
- Dependencies: `syscall.SYS___SYSCTL`, `unsafe`, `parseARM64SystemRegisters`.
- Integration role: OS-specific path to obtain ARM64 register-equivalent values without direct register reads.
- Risks: Dynamic name-to-MIB traversal is complex and format-sensitive; potential failure defaults to minimal features.
- Study notes: Package reimplements small unix pieces to avoid `x/sys/unix` dependency cycle.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.go`
- Purpose: OpenBSD arm64 feature detection via machdep sysctl.
- Key symbols/config: `_CTL_MACHDEP`, `_CPU_ID_AA64ISAR0/_1`; runtime-linked `syscall_syscall6`; `sysctlUint64`.
- Dependencies: `libc_sysctl_trampoline_addr` from assembly; `parseARM64SystemRegisters`.
- Integration role: Queries ISAR registers through kernel interface and populates ARM64 flags.
- Risks: Only ISAR0/1 queried; `pfr0` passed as 0, so some features remain unset.
- Study notes: Starts with `setMinimalFeatures` for safe defaults if sysctl fails.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.s`
- Purpose: Exports OpenBSD libc `sysctl` trampoline address.
- Key symbols/config: `libc_sysctl_trampoline<>`; `·libc_sysctl_trampoline_addr`.
- Dependencies: `libc_sysctl`.
- Integration role: Required by Go wrapper calling `syscall_syscall6`.
- Risks: Symbol/address mismatch breaks all OpenBSD arm64 detection.
- Study notes: Same trampoline idiom as Darwin files.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_other_arm.go`
- Purpose: Non-Linux ARM fallback `archInit` no-op.
- Key symbols/config: build tag `!linux && arm`.
- Dependencies: none.
- Integration role: Leaves ARM feature flags default false where probing unsupported.
- Risks: `Initialized` never set here; consumers must tolerate false.
- Study notes: Intentional conservative behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_other_arm64.go`
- Purpose: Generic non-(darwin/linux/netbsd/openbsd/windows) ARM64 `doinit`.
- Key symbols/config: calls `setMinimalFeatures`.
- Dependencies: shared ARM64 helpers.
- Integration role: Ensures baseline FP/ASIMD capabilities expected by tests/runtime assumptions.
- Risks: Under-detection on capable platforms.
- Study notes: Keeps safety over completeness.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_other_mips64x.go`
- Purpose: Non-Linux mips64 init.
- Key symbols/config: `archInit` sets `Initialized=true`.
- Dependencies: none.
- Integration role: Marks init complete even without feature probing.
- Risks: All optional features remain default false.
- Study notes: Matches package convention for unsupported probe environments.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_other_ppc64x.go`
- Purpose: Non-AIX/non-Linux ppc64 fallback.
- Key symbols/config: sets `PPC64.IsPOWER8=true`; `Initialized=true`.
- Dependencies: none.
- Integration role: Establishes minimum assumed ISA level for non-probed OSes.
- Risks: Assumption may not hold on very old/nonstandard hardware.
- Study notes: Leaves POWER9/DARN/SCV false.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_other_riscv64.go`
- Purpose: Non-Linux riscv64 fallback initializer.
- Key symbols/config: `archInit` only sets `Initialized=true`.
- Dependencies: none.
- Integration role: Avoids failed init state on unsupported OS probe paths.
- Risks: All extensions default false, potentially pessimistic.
- Study notes: Linux-specific probing is where real extension detection lives.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_other_x86.go`
- Purpose: Stub for `darwinSupportsAVX512` on unsupported build combos.
- Key symbols/config: build tag includes non-darwin gc amd64 cases; function panics.
- Dependencies: called only if wrongly routed.
- Integration role: Compile-time completeness; should be unreachable on valid Darwin gc amd64 path.
- Risks: Panic if accidentally invoked due build-tag or call-path regression.
- Study notes: Useful sentinel for wrong platform wiring.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_ppc64x.go`
- Purpose: ppc64 option registration.
- Key symbols/config: `cacheLineSize=128`; options `darn`, `scv`.
- Dependencies: OS-specific detection populates `PPC64.*`.
- Integration role: Enables GODEBUG control for kernel-dependent PPC64 features.
- Risks: No option for ISA level bits; only feature toggles exposed.
- Study notes: Aligns with comments in `cpu.go` about optional categories from ISA v3+.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_riscv64.go`
- Purpose: riscv64 option list for extension flags/perf characteristic.
- Key symbols/config: `cacheLineSize=64`; options for `c`, `v`, `zba/zbb/zbs`, and crypto shorthand flags.
- Dependencies: detection mainly from Linux `doinit`.
- Integration role: Makes RISC-V feature toggles externally configurable via `GODEBUG`.
- Risks: Exposing shorthand toggles can create inconsistent combinations if manually forced.
- Study notes: Includes `fastmisaligned` as perf-related non-ISA flag.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_s390x.go`
- Purpose: s390x feature model, facility/function bit helpers, and crypto query-based detection.
- Key symbols/config: `cacheLineSize=256`; required options (`zarch`, `stfle`, `ldisp`, `eimm`); types `facilityList`, `queryResult`; `doinit`.
- Dependencies: `initS390Xbase` (OS-specific), asm query funcs (`stfle`, `km*`, `kimd`, `klmd`) when available.
- Integration role: Rich two-phase detection (base hwcap/facility + crypto function queries).
- Risks: Big-endian bit indexing is subtle; incorrect indices break detection silently.
- Study notes: Cryptographic capabilities are feature-set intersections (e.g., kimd + klmd for hashes).

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_s390x.s`
- Purpose: gc assembly wrappers for s390x facility/crypto query instructions.
- Key symbols/config: `stfle`, `kmQuery`, `kmcQuery`, `kmctrQuery`, `kmaQuery`, `kimdQuery`, `klmdQuery`; raw opcodes.
- Dependencies: IBM Z instruction support and calling convention.
- Integration role: Supplies raw feature bitmaps consumed by Go parsers in `cpu_s390x.go`.
- Risks: Instruction availability and opcode correctness are critical; faults would break init.
- Study notes: Query mode uses function code `0` by convention for capability bitmap.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_wasm.go`
- Purpose: wasm fallback where CPU is abstracted.
- Key symbols/config: `cacheLineSize=0`; empty `initOptions`; no-op `archInit`.
- Dependencies: none.
- Integration role: Keeps package buildable in WebAssembly target with neutral defaults.
- Risks: No hardware-specific optimization flags available.
- Study notes: `CacheLinePad` becomes empty struct effectively.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_windows.go`
- Purpose: Windows shared syscall declaration and processor feature constants.
- Key symbols/config: `//sys isProcessorFeaturePresent`; `_PF_ARM_*` constants; go:generate for `zcpu_windows.go`.
- Dependencies: `kernel32.IsProcessorFeaturePresent`, generated syscall wrapper.
- Integration role: Base for Windows ARM64 detection logic.
- Risks: Constant drift vs Windows headers can misreport capabilities.
- Study notes: Only declares; per-arch use is in `cpu_windows_arm64.go`.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_windows_arm64.go`
- Purpose: Windows ARM64 feature initialization via `IsProcessorFeaturePresent`.
- Key symbols/config: sets baseline `HasASIMD/HasFP`; maps PF constants to `ARM64` flags.
- Dependencies: generated `isProcessorFeaturePresent`.
- Integration role: Windows-specific `doinit` for ARM64 capabilities.
- Risks: Some mappings are grouped/assumed (e.g., DP implies RDM here); may lag future Windows semantics.
- Study notes: Uses OS ABI guarantees for mandatory FP/NEON.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_x86.go`
- Purpose: Full x86 feature detection and option registration.
- Key symbols/config: huge `initOptions`; `archInit` CPUID leaf parsing; OSXSAVE/XGETBV gating; Darwin AVX512 special-case.
- Dependencies: `cpuid`, `xgetbv`, `runtime.GOOS/GOARCH`, `darwinSupportsAVX512`.
- Integration role: Primary source of x86 capability flags used by optimized code paths.
- Risks: Complex interdependencies (HW bit + OS support) can regress silently if bit constants wrong.
- Study notes: AVX/AVX512 enablement requires both CPU support and OS state-save support checks.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_zos.go`
- Purpose: z/OS generic arch init wrapper.
- Key symbols/config: `archInit` calls `doinit` then `Initialized=true`.
- Dependencies: platform-specific `doinit` (s390x path).
- Integration role: Keeps z/OS init flow aligned with package contract.
- Risks: None beyond underlying `doinit`.
- Study notes: Thin glue file.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/cpu_zos_s390x.go`
- Purpose: z/OS s390x base facility detection from `stfle`.
- Key symbols/config: `initS390Xbase`; mandatory and optional facility assignments.
- Dependencies: `stfle` asm function and shared facility constants.
- Integration role: z/OS counterpart to Linux hwcap base init.
- Risks: If `stfle` unavailable/blocked, base detection fails.
- Study notes: Same semantic model as Linux but data source differs.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/endian_big.go`
- Purpose: Compile-time big-endian indicator by GOARCH build tags.
- Key symbols/config: `const IsBigEndian = true`.
- Dependencies: build constraint list of big-endian arches.
- Integration role: Public constant for consumers needing endianness metadata.
- Risks: Arch list must stay synced with Go port matrix.
- Study notes: Separate from runtime `hostByteOrder()` used internally.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/endian_little.go`
- Purpose: Compile-time little-endian indicator counterpart.
- Key symbols/config: `const IsBigEndian = false`.
- Dependencies: little-endian arch build list.
- Integration role: Same API surface as big-endian file.
- Risks: Missing arch in either file causes build/tag issues.
- Study notes: Includes `wasm` as little-endian constant choice.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/hwcap_linux.go`
- Purpose: Linux auxv reader for `AT_HWCAP`/`AT_HWCAP2`.
- Key symbols/config: constants `_AT_HWCAP`, `_AT_HWCAP2`, `procAuxv`; globals `hwCap`, `hwCap2`; `readHWCAP`.
- Dependencies: runtime hook `getAuxv` (Go 1.21+) or `/proc/self/auxv` file IO; `hostByteOrder`.
- Integration role: Foundational data source for many Linux architecture detectors.
- Risks: Restricted `/proc/self/auxv` access leaves uninitialized state unless arch fallback exists.
- Study notes: Handles 32/64-bit auxv widths dynamically via `uintSize`.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/parse.go`
- Purpose: Utility parser for kernel release versions.
- Key symbols/config: `parseRelease(rel)` strips `-`/`+` suffixes and parses `major.minor.patch`.
- Dependencies: `strconv.Atoi`.
- Integration role: Used by Linux ARM64 fallback logic to decide CPUID emulation viability.
- Risks: Requires full three-part version to return `ok=true`; nonstandard versions may fail closed.
- Study notes: Mirrors Go runtime helper for consistency.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/proc_cpuinfo_linux.go`
- Purpose: Linux arm64 fallback feature extraction from `/proc/cpuinfo`.
- Key symbols/config: `readLinuxProcCPUInfo`; parses first CPU block and `Features` line; maps tokens to `options`.
- Dependencies: `os`, `io`, `strings`; `initOptions`.
- Integration role: Last-resort detection when auxv unreadable and register read unsafe.
- Risks: Relies on specific `/proc/cpuinfo` formatting and 1KB read assumption.
- Study notes: Adds explicit alias `evtstrm` -> Go option key `evstrm`.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/runtime_auxv.go`
- Purpose: Indirection for optional runtime-provided auxv access.
- Key symbols/config: `getAuxvFn`, `getAuxv`.
- Dependencies: populated by version-gated init file.
- Integration role: Decouples package from runtime symbol availability.
- Risks: If unset, falls back to filesystem path.
- Study notes: Small compatibility layer for pre/post Go 1.21 behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/runtime_auxv_go121.go`
- Purpose: Go 1.21+ wiring of runtime auxv function via linkname.
- Key symbols/config: `//go:linkname runtime_getAuxv runtime.getAuxv`; init assigns `getAuxvFn`.
- Dependencies: runtime internal symbol existence on supported platforms.
- Integration role: Enables safer/faster auxv reads without `/proc`.
- Risks: Linkname fragility across runtime internals.
- Study notes: Guarded by `//go:build go1.21`.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/syscall_aix_gccgo.go`
- Purpose: gccgo/AIX bridge for `getsystemcfg` without cgo or `x/sys/unix`.
- Key symbols/config: extern `gccgoGetsystemcfg`; `callgetsystemcfg` uses `syscall.GetErrno`.
- Dependencies: libc symbol exposure and gccgo extern linkage.
- Integration role: Supplies `cpu_aix.go` with system config syscall path.
- Risks: Errno handling depends on gccgo/libgo behavior.
- Study notes: Explicitly motivated by dependency-cycle and libgo build constraints.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/syscall_aix_ppc64_gc.go`
- Purpose: gc/AIX/ppc64 syscall wrapper for `getsystemcfg`.
- Key symbols/config: dynamic import `libc_getsystemcfg`; runtime funcs `syscall6/rawSyscall6`; `callgetsystemcfg`.
- Dependencies: trampolines in `asm_aix_ppc64.s`, runtime syscall implementation.
- Integration role: runtime-safe invocation path for AIX feature detection.
- Risks: Tight coupling to runtime syscall ABI and libc symbol resolution.
- Study notes: Minimal x/sys/unix subset copied intentionally.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go`
- Purpose: Darwin arm64 gc sysctl syscall wrappers + boolean helper.
- Key symbols/config: `darwinSysctlEnabled`; `sysctlbyname`; `syscall_syscall6` linkname; libc imports.
- Dependencies: trampoline address from assembly file; runtime syscall function.
- Integration role: Backend for feature probes in `cpu_darwin_arm64.go`.
- Risks: Unsafe pointer/syscall plumbing errors can fail all probes silently (returns false).
- Study notes: Returns `false` on any sysctl error, favoring conservative detection.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/syscall_darwin_x86_gc.go`
- Purpose: Darwin amd64 gc wrappers for `sysctl`, `sysctlbyname`, and OS release query.
- Key symbols/config: `darwinOSRelease`; `sysctl`; `darwinSysctlEnabled`; trampoline addresses; linkname syscall.
- Dependencies: assembly trampolines and runtime syscall6.
- Integration role: Supports AVX512 gating by kernel version and sysctl capability bits.
- Risks: Constant origin comment references OpenBSD file name for Darwin constants; maintenance clarity risk.
- Study notes: `_zero` pointer pattern avoids nil for zero-length slices in raw syscall interfaces.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/cpu/zcpu_windows.go`
- Purpose: Generated syscall wrapper for `IsProcessorFeaturePresent`.
- Key symbols/config: lazy DLL/proc resolution; `isProcessorFeaturePresent`; `errnoErr` boxing helper.
- Dependencies: generated from `mkwinsyscall`; `kernel32.dll`.
- Integration role: Concrete call used by Windows ARM64 `doinit`.
- Risks: Generated `errnoErr` maps `0` to `EINVAL` sentinel pattern (common in generated code); subtle but standard.
- Study notes: Do not edit manually; regenerated via `go generate` directive in `cpu_windows.go`.

