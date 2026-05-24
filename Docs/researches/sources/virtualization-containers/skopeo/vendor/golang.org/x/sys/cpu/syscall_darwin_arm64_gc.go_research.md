# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go

Source group: `group-037626-3bcbfd9482b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/asm_aix_ppc64.s`
- **Purpose:** Go assembly trampolines for AIX/ppc64 syscall entry points used by this package.
- **Important symbols/config:** `·syscall6`, `·rawSyscall6`; both `NOSPLIT`, direct `JMP` to `syscall·...` runtime symbols.
- **Dependencies/integration:** Couples `cpu` package AIX syscall helpers to runtime’s AIX syscall implementation.
- **Risks/study notes:** Very thin wrapper; breakage risk is ABI/symbol-name drift between runtime and `x/sys/cpu`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/asm_darwin_arm64_gc.s`
- **Purpose:** Exposes a callable trampoline address for `sysctlbyname` on Darwin arm64 (gc toolchain).
- **Important symbols/config:** `libc_sysctlbyname_trampoline<>`, exported pointer `·libc_sysctlbyname_trampoline_addr`.
- **Dependencies/integration:** Used by Go code doing runtime-style `syscall6` into libc without importing `x/sys/unix`.
- **Risks/study notes:** Relies on cgo-imported libc symbol resolution and correct trampoline address wiring.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/asm_darwin_x86_gc.s`
- **Purpose:** Darwin amd64 trampolines for `sysctl` and `sysctlbyname`.
- **Important symbols/config:** `libc_sysctl_trampoline<>`, `libc_sysctlbyname_trampoline<>`, corresponding global addr symbols.
- **Dependencies/integration:** Supports syscall wrappers in Darwin x86 Go files (kernel release + feature sysctl checks).
- **Risks/study notes:** Same ABI fragility risk as arm64 variant; if symbols change, feature detection silently degrades.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/byteorder.go`
- **Purpose:** Local byte-order parsing helpers for auxv parsing without `encoding/binary` dependency.
- **Important symbols/config:** `byteOrder` interface, `littleEndian`/`bigEndian`, `hostByteOrder()` switch on `runtime.GOARCH`.
- **Dependencies/integration:** Consumed by `readHWCAP()` for `/proc/self/auxv` decoding.
- **Risks/study notes:** Architecture list in `hostByteOrder` must stay synchronized with supported GOARCH set.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu.go`
- **Purpose:** Core package surface and initialization flow for CPU feature flags across architectures.
- **Important symbols/config:** Global structs (`X86`, `ARM64`, `ARM`, `PPC64`, `S390X`, etc.), `Initialized`, `init()`, `options`, `processOptions()`.
- **Dependencies/integration:** `init()` calls arch-specific `archInit()`, `initOptions()`, then `GODEBUG=cpu.*` override processing.
- **Risks/study notes:** `GODEBUG` can only disable supported features (or enable existing ones); required features cannot be disabled.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_aix.go`
- **Purpose:** AIX PPC64 feature initialization via `getsystemcfg`.
- **Important symbols/config:** `_SC_IMPL`, `_IMPL_POWER8`, `_IMPL_POWER9`, `archInit()`, `getsystemcfg()`.
- **Dependencies/integration:** Uses `callgetsystemcfg` from AIX-specific syscall glue files.
- **Risks/study notes:** Limited feature model here (POWER level only); depends on correct libc syscall bridge.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_arm.go`
- **Purpose:** ARM (32-bit) constants and `GODEBUG` option registration.
- **Important symbols/config:** `cacheLineSize=32`; Linux HWCAP/HWCAP2 bit constants; `initOptions()` mapping names to `ARM.*`.
- **Dependencies/integration:** Detection bits are consumed in `cpu_linux_arm.go`.
- **Risks/study notes:** Option names are user-facing (`cpu.<name>=on/off`), so renames are compatibility-sensitive.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_arm64.go`
- **Purpose:** ARM64 generic detection logic from system registers and option registration.
- **Important symbols/config:** `cacheLineSize=128`; `archInit()`, `readARM64Registers()`, `parseARM64SystemRegisters()`, `extractBits()`.
- **Dependencies/integration:** Uses assembly register readers on supported builds; OS-specific `doinit()` fallback paths.
- **Risks/study notes:** Correct bitfield interpretation is critical; parse logic centralizes feature derivation for multiple OS paths.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_arm64.s`
- **Purpose:** GC assembly routines to read ARM64 ID registers.
- **Important symbols/config:** `getisar0`, `getisar1`, `getpfr0`, `getzfr0` using `MRS`.
- **Dependencies/integration:** Called from `readARM64Registers()` for direct feature parsing.
- **Risks/study notes:** Illegal-instruction risk on kernels/platforms that block EL1 register access (handled by higher-level fallbacks).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64.go`
- **Purpose:** Darwin arm64 feature detection via `sysctlbyname`, with macOS-version naming compatibility.
- **Important symbols/config:** `doinit()`, many `ARM64.Has*` assignments from `darwinSysctlEnabled`.
- **Dependencies/integration:** Depends on syscall glue (`syscall_darwin_arm64_gc.go`) and trampoline asm.
- **Risks/study notes:** Explicit compatibility for old/new sysctl names; some features are hardcoded unsupported or always-on.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_darwin_arm64_other.go`
- **Purpose:** Non-gc Darwin arm64 fallback feature setup.
- **Important symbols/config:** Minimal guaranteed flags, extra flags enabled for non-iOS.
- **Dependencies/integration:** Avoids gc-only syscall machinery; keeps package usable on gccgo/other toolchains.
- **Risks/study notes:** Coarser assumptions than gc path; may under/over approximate on fringe Apple hardware/OS combos.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_darwin_x86.go`
- **Purpose:** Darwin-specific AVX512 safety gate (hardware + kernel version safety).
- **Important symbols/config:** `darwinSupportsAVX512()`, `darwinKernelVersionCheck(21,3,0)`.
- **Dependencies/integration:** Used by x86 init to avoid enabling AVX512 on kernels with known signal-state corruption.
- **Risks/study notes:** Conservative gating intentionally trades performance for correctness on affected macOS releases.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gc_arm64.go`
- **Purpose:** Declares gc-linked ARM64 assembly register-reader functions.
- **Important symbols/config:** Function declarations for `getisar0/getisar1/getpfr0/getzfr0`.
- **Dependencies/integration:** Bridge between Go parsing logic and `cpu_arm64.s`.
- **Risks/study notes:** Pure linkage file; mismatched signatures would cause runtime corruption.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gc_s390x.go`
- **Purpose:** GC-path declarations for s390x asm feature-query intrinsics.
- **Important symbols/config:** `haveAsmFunctions() bool { true }`, declarations `stfle`, `kmQuery`, etc.
- **Dependencies/integration:** Enables full crypto-facility discovery in `cpu_s390x.go`.
- **Risks/study notes:** Assumes asm availability on gc builds; performance note says query results should be cached.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gc_x86.go`
- **Purpose:** Declares x86 CPUID/XGETBV intrinsics for gc builds.
- **Important symbols/config:** `cpuid`, `xgetbv` function declarations.
- **Dependencies/integration:** Core input to `cpu_x86.go` feature matrix evaluation.
- **Risks/study notes:** ABI consistency with assembly implementation is essential.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gc_x86.s`
- **Purpose:** Assembly implementation of x86 `cpuid` and `xgetbv`.
- **Important symbols/config:** `TEXT ·cpuid`, `TEXT ·xgetbv`, `NOSPLIT`.
- **Dependencies/integration:** Called by architecture init for feature and OS register-state support checks.
- **Risks/study notes:** Low-level correctness critical; wrong register moves misreport many downstream flags.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gccgo_arm64.go`
- **Purpose:** gccgo ARM64 stubs for register readers.
- **Important symbols/config:** `getisar*`/`getpfr0`/`getzfr0` return `0`.
- **Dependencies/integration:** Lets package compile on gccgo where asm path is absent.
- **Risks/study notes:** Direct register-based detection unavailable; relies on other OS-specific detection/fallback behavior.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gccgo_s390x.go`
- **Purpose:** gccgo fallback indicating s390x asm query functions are unavailable.
- **Important symbols/config:** `haveAsmFunctions() false`, query funcs panic stubs.
- **Dependencies/integration:** `doinit()` checks `haveAsmFunctions` before calling these; avoids panic in normal flow.
- **Risks/study notes:** Reduced feature visibility under gccgo; cryptographic acceleration flags may remain false.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.c`
- **Purpose:** C shim for gccgo x86 CPUID/XGETBV.
- **Important symbols/config:** `gccgoGetCpuidCount`, `gccgoXgetbv`; pragma/target attributes enabling `xsave`.
- **Dependencies/integration:** Called from Go extern declarations in `cpu_gccgo_x86.go`.
- **Risks/study notes:** Compiler pragma portability (GCC/Clang) is handled but still toolchain-sensitive.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_gccgo_x86.go`
- **Purpose:** Go wrapper around gccgo C shims for x86 feature instructions.
- **Important symbols/config:** `//extern` bindings, wrapper `cpuid()` and `xgetbv()`.
- **Dependencies/integration:** Presents same API as gc path, enabling shared `cpu_x86.go` logic.
- **Risks/study notes:** FFI signatures must stay aligned with C declarations.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux.go`
- **Purpose:** Generic Linux arch init path for non-x86/non-arm64 targets.
- **Important symbols/config:** `archInit()` calls `readHWCAP()`, `doinit()`, sets `Initialized`.
- **Dependencies/integration:** Delegates per-arch parsing to `doinit` in arch-specific files.
- **Risks/study notes:** If auxv read fails, initialization remains false unless arch fallback exists.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_arm.go`
- **Purpose:** Linux arm (32-bit) mapping from HWCAP/HWCAP2 to `ARM` feature booleans.
- **Important symbols/config:** `doinit()` assignments; helper `isSet`.
- **Dependencies/integration:** Consumes `hwCap`, `hwCap2` populated by `readHWCAP()`.
- **Risks/study notes:** Straight bit mapping; correctness depends on kernel-defined bit constants.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_arm64.go`
- **Purpose:** Linux arm64 detection with layered fallbacks (`auxv` -> register reads -> `/proc/cpuinfo`).
- **Important symbols/config:** HWCAP constants, `linuxKernelCanEmulateCPUID()`, `doinit()`.
- **Dependencies/integration:** Uses `parseRelease`, `readARM64Registers`, `readLinuxProcCPUInfo`, `readHWCAP`.
- **Risks/study notes:** Handles kernel capability edge cases (e.g., setcap + old kernels); avoids SIGILL on older kernels.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_loong64.go`
- **Purpose:** Linux loong64 HWCAP-based detection for LSX/LASX.
- **Important symbols/config:** `hwcap_LOONGARCH_LSX/LASX`, `doinit()`.
- **Dependencies/integration:** Reads global `hwCap`.
- **Risks/study notes:** TODO notes incomplete kernel-support-sensitive detection coverage.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_mips64x.go`
- **Purpose:** Linux mips64/mips64le HWCAP detection for MSA.
- **Important symbols/config:** `hwcap_MIPS_MSA`, `doinit()`.
- **Dependencies/integration:** Integrates with generic Linux `archInit`.
- **Risks/study notes:** Minimal surface; tied to kernel 5.4-exposed bit definitions.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_noinit.go`
- **Purpose:** No-op Linux `doinit` for arches without extra per-arch parsing.
- **Important symbols/config:** Build-tag restricted empty `doinit()`.
- **Dependencies/integration:** Used after successful `readHWCAP()` in generic Linux path.
- **Risks/study notes:** Implies feature structs remain default false where not explicitly supported.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_ppc64x.go`
- **Purpose:** Linux PPC64 HWCAP2 decoding for ISA level and special features.
- **Important symbols/config:** `_PPC_FEATURE2_ARCH_2_07`, `_ARCH_3_00`, `_DARN`, `_SCV`.
- **Dependencies/integration:** Sets `PPC64` fields consumed by callers and `GODEBUG` options.
- **Risks/study notes:** ISA level semantics important (`POWER9` implies newer baseline assumptions elsewhere).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_riscv64.go`
- **Purpose:** Linux riscv64 feature detection via `riscv_hwprobe` syscall with HWCAP fallback for `C`.
- **Important symbols/config:** copied syscall/constants/types, `riscvHWProbe`, extension synthesis (`HasZvkn*`, `HasZvks*`).
- **Dependencies/integration:** Uses raw `syscall.Syscall6`, global `hwCap`.
- **Risks/study notes:** Handles kernel/vendor inconsistency for vector extension meaning; avoids trusting ambiguous HWCAP `V` bit alone.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_linux_s390x.go`
- **Purpose:** Base Linux s390x feature extraction from HWCAP.
- **Important symbols/config:** hwcap constants, `initS390Xbase()`.
- **Dependencies/integration:** Called before expensive asm crypto queries in `cpu_s390x.go`.
- **Risks/study notes:** `HasVXE` only set if `HasVX`; preserves logical dependency chain.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_loong64.go`
- **Purpose:** Loong64 option registration and CPUCFG-based feature reads.
- **Important symbols/config:** `cpucfg1_CRC32`, `cpucfg2_LAM_BH/LAMCAS`, `get_cpucfg`.
- **Dependencies/integration:** Combines static options list with immediate CPUCFG probing.
- **Risks/study notes:** Comment notes distinction between hardware capability vs kernel support (not all features safe to infer from CPUCFG alone).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_loong64.s`
- **Purpose:** Assembly instruction wrapper for Loong64 `CPUCFG`.
- **Important symbols/config:** `get_cpucfg(reg uint32) uint32`; raw `WORD` opcode emission.
- **Dependencies/integration:** Used by `cpu_loong64.go`.
- **Risks/study notes:** Raw opcode embedding is less self-documenting and assembler-support sensitive.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_mips64x.go`
- **Purpose:** mips64/mips64le cache line constant and option wiring.
- **Important symbols/config:** `cacheLineSize=32`, `initOptions()` with `msa`.
- **Dependencies/integration:** Feature value comes from Linux-specific `doinit` or defaults.
- **Risks/study notes:** Narrow scope; mostly glue for runtime tuning + `GODEBUG` override support.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_mipsx.go`
- **Purpose:** mips/mipsle minimal arch config.
- **Important symbols/config:** `cacheLineSize=32`, empty `initOptions()`.
- **Dependencies/integration:** No feature toggles exposed for this arch in this package.
- **Risks/study notes:** Default-false behavior means consumers should not expect granular MIPS feature flags here.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_netbsd_arm64.go`
- **Purpose:** NetBSD arm64 sysctl traversal and ARM64 register field retrieval.
- **Important symbols/config:** custom `sysctl`, node discovery (`sysctlNodes`, `nametomib`), `aarch64SysctlCPUID`.
- **Dependencies/integration:** Avoids importing `x/sys/unix`; feeds `parseARM64SystemRegisters`.
- **Risks/study notes:** Dynamic name-to-MIB lookup is complex and brittle to sysctl tree changes; fallback to minimal features on failure.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.go`
- **Purpose:** OpenBSD arm64 feature detection via libc `sysctl` calls through runtime syscall trampoline.
- **Important symbols/config:** `_CTL_MACHDEP`, `_CPU_ID_AA64ISAR0/1`, `sysctlUint64`, `doinit`.
- **Dependencies/integration:** Uses assembly trampoline addr symbol and `go:linkname` syscall hook.
- **Risks/study notes:** Partial register input (`pfr0=0`) may limit detection breadth compared to full register path.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_openbsd_arm64.s`
- **Purpose:** Exposes libc `sysctl` trampoline address for OpenBSD arm64.
- **Important symbols/config:** `libc_sysctl_trampoline<>`, `·libc_sysctl_trampoline_addr`.
- **Dependencies/integration:** Called by Go wrapper in `cpu_openbsd_arm64.go`.
- **Risks/study notes:** Same syscall ABI/address binding sensitivity as Darwin trampoline files.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_other_arm.go`
- **Purpose:** Non-Linux arm fallback with no feature initialization.
- **Important symbols/config:** empty `archInit()`.
- **Dependencies/integration:** Selected by build tags `!linux && arm`.
- **Risks/study notes:** Leaves `Initialized` false and features default false; consumers should treat as unknown capability environment.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_other_arm64.go`
- **Purpose:** Generic arm64 fallback for non-darwin/linux/netbsd/openbsd/windows.
- **Important symbols/config:** `doinit()` only calls `setMinimalFeatures()`.
- **Dependencies/integration:** Ensures FP/ASIMD baseline assumptions only.
- **Risks/study notes:** Conservative; many optional features intentionally left unset.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_other_mips64x.go`
- **Purpose:** Non-Linux mips64 fallback arch initialization.
- **Important symbols/config:** `archInit()` sets `Initialized = true`.
- **Dependencies/integration:** No feature discovery mechanism.
- **Risks/study notes:** `Initialized` true does not imply optional features known; only means init path completed.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_other_ppc64x.go`
- **Purpose:** Non-AIX/non-Linux PPC64 fallback assumptions.
- **Important symbols/config:** sets `PPC64.IsPOWER8 = true`, `Initialized=true`.
- **Dependencies/integration:** Provides minimum ISA baseline assumption on unsupported OSes.
- **Risks/study notes:** Assumption may be optimistic on exotic ports; chosen for practical compatibility.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_other_riscv64.go`
- **Purpose:** Non-Linux riscv64 minimal init.
- **Important symbols/config:** `archInit()` sets `Initialized=true`.
- **Dependencies/integration:** No extension probing outside Linux path.
- **Risks/study notes:** All optional riscv64 extension flags remain false unless set elsewhere.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_other_x86.go`
- **Purpose:** Stub guard for Darwin AVX512 check in non-supported build contexts.
- **Important symbols/config:** `darwinSupportsAVX512()` panics.
- **Dependencies/integration:** Ensures function exists for shared x86 code but fails if wrongly called.
- **Risks/study notes:** Panic is intentional sentinel for build-tag misuse/logic regression.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_ppc64x.go`
- **Purpose:** PPC64 common config and debug option registration.
- **Important symbols/config:** `cacheLineSize=128`, options `darn`, `scv`.
- **Dependencies/integration:** Actual values populated by OS-specific init (`aix`/`linux`/fallback).
- **Risks/study notes:** Small but important for user override consistency.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_riscv64.go`
- **Purpose:** riscv64 option registration and cacheline definition.
- **Important symbols/config:** `cacheLineSize=64`, options for `c`, `v`, `z*`, `zvk*`, `fastmisaligned`.
- **Dependencies/integration:** Values fed by Linux hwprobe/HWCAP path or defaults on other OSes.
- **Risks/study notes:** Option list mirrors many synthesized crypto shorthand flags; keep in sync with detection logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_s390x.go`
- **Purpose:** s390x feature model, bit utilities, cryptographic capability discovery orchestration.
- **Important symbols/config:** `cacheLineSize=256`, `facilityList`, `queryResult`, `doinit()`, required options (`zarch`, `stfle`, `ldisp`, `eimm`).
- **Dependencies/integration:** Combines base HWCAP/STFLE data with asm query instructions.
- **Risks/study notes:** Big-endian bit indexing logic must remain exact; required-feature handling enforces safety in `GODEBUG` overrides.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_s390x.s`
- **Purpose:** Implements STFLE and crypto query instructions (KM/KMC/KMA/KIMD/KLMD) for gc builds.
- **Important symbols/config:** `stfle`, `kmQuery`, `kmcQuery`, `kmctrQuery`, `kmaQuery`, `kimdQuery`, `klmdQuery`.
- **Dependencies/integration:** Called by `cpu_s390x.go` to populate crypto-related feature flags.
- **Risks/study notes:** Uses raw opcodes; architectural correctness and calling convention adherence are critical.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_wasm.go`
- **Purpose:** WASM fallback: no meaningful host CPU probing.
- **Important symbols/config:** `cacheLineSize=0`, empty `initOptions()`, empty `archInit()`.
- **Dependencies/integration:** Keeps API shape while acknowledging software-abstracted CPU model.
- **Risks/study notes:** Consumers should not expect real hardware feature detection under wasm targets.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_windows.go`
- **Purpose:** Windows syscall declaration source for processor feature checks.
- **Important symbols/config:** `go:generate mkwinsyscall`, `//sys isProcessorFeaturePresent`, `_PF_*` constants.
- **Dependencies/integration:** Generated `zcpu_windows.go` provides the runtime binding used by windows arm64 init.
- **Risks/study notes:** Constant correctness against Win32 API is essential; generation drift can break ABI silently.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_windows_arm64.go`
- **Purpose:** Windows arm64 feature initialization via `IsProcessorFeaturePresent`.
- **Important symbols/config:** sets FP/ASIMD baseline true; maps `_PF_*` capabilities to `ARM64.Has*`.
- **Dependencies/integration:** Depends on generated syscall wrapper in `zcpu_windows.go`.
- **Risks/study notes:** Some flags are inferred in groups (e.g., crypto bundle); API semantics must match Windows docs.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_x86.go`
- **Purpose:** Full x86/amd64 feature detection from CPUID + XGETBV + OS constraints.
- **Important symbols/config:** large CPUID bit constant map, `archInit()`, Darwin-specific AVX512 gating.
- **Dependencies/integration:** Uses `cpuid/xgetbv` impls (gc or gccgo), runtime GOOS/GOARCH, `darwinSupportsAVX512`.
- **Risks/study notes:** Highest complexity file; key correctness axis is combining CPU capability with OS state-save support before enabling SIMD/AVX512 flags.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_zos.go`
- **Purpose:** z/OS generic arch init wrapper.
- **Important symbols/config:** `archInit()` calls `doinit()`, sets `Initialized=true`.
- **Dependencies/integration:** z/OS s390x path reuses core s390x detection logic.
- **Risks/study notes:** Thin glue; correctness driven by underlying `doinit/initS390Xbase`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/cpu_zos_s390x.go`
- **Purpose:** z/OS-specific `initS390Xbase` via STFLE facilities list (not Linux HWCAP).
- **Important symbols/config:** sets mandatory and optional `S390X` base fields from `facilities.Has(...)`.
- **Dependencies/integration:** consumed by common `cpu_s390x.go` `doinit`.
- **Risks/study notes:** Divergence from Linux base path is intentional; facility-index mapping consistency remains critical.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/endian_big.go`
- **Purpose:** Compile-time big-endian marker.
- **Important symbols/config:** `const IsBigEndian = true` with big-endian GOARCH build tags.
- **Dependencies/integration:** Utility constant for callers needing branchless compile-time endianness checks.
- **Risks/study notes:** Build-tag list must remain aligned with supported big-endian architectures.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/endian_little.go`
- **Purpose:** Compile-time little-endian marker.
- **Important symbols/config:** `const IsBigEndian = false` with little-endian GOARCH build tags.
- **Dependencies/integration:** Complement to `endian_big.go`.
- **Risks/study notes:** Same maintenance risk: architecture tag drift causes wrong compile-time constant.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/hwcap_linux.go`
- **Purpose:** Shared Linux auxv reader for `AT_HWCAP`/`AT_HWCAP2`.
- **Important symbols/config:** globals `hwCap/hwCap2`, `readHWCAP()`, runtime auxv fast path (`getAuxv()`), `/proc/self/auxv` fallback.
- **Dependencies/integration:** Fundamental input for many Linux arch `doinit` implementations.
- **Risks/study notes:** Handles inaccessible `/proc/self/auxv` gracefully; `hostByteOrder`/`uintSize` correctness is essential when parsing raw bytes.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/parse.go`
- **Purpose:** Kernel release/version parser utility.
- **Important symbols/config:** `parseRelease(rel)` strips `-`/`+` suffixes, parses major/minor/patch.
- **Dependencies/integration:** Used by Linux arm64 kernel capability gating.
- **Risks/study notes:** Strict parser; malformed release strings return `ok=false` and trigger safer fallback behavior.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/proc_cpuinfo_linux.go`
- **Purpose:** Linux arm64 fallback feature parsing from `/proc/cpuinfo`.
- **Important symbols/config:** `readLinuxProcCPUInfo()`, feature-line parse, temporary option map, `evtstrm` alias handling.
- **Dependencies/integration:** Used when auxv unavailable and kernel too old for safe register emulation path.
- **Risks/study notes:** Text parsing is fragile to format variance; intentionally scoped to first CPU block.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/runtime_auxv.go`
- **Purpose:** Optional runtime auxv accessor indirection.
- **Important symbols/config:** `getAuxvFn`, `getAuxv()`.
- **Dependencies/integration:** Used by `readHWCAP`; populated only on compatible Go versions/platforms.
- **Risks/study notes:** Nil-safe fallback prevents hard dependency on runtime symbol availability.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/runtime_auxv_go121.go`
- **Purpose:** Go 1.21+ linkname hook to runtime `getAuxv`.
- **Important symbols/config:** `//go:linkname runtime_getAuxv runtime.getAuxv`, `init()` assigns `getAuxvFn`.
- **Dependencies/integration:** Enables faster/safer auxv retrieval path in Linux HWCAP reader.
- **Risks/study notes:** Linkname is fragile across runtime internal API changes.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/syscall_aix_gccgo.go`
- **Purpose:** AIX gccgo `getsystemcfg` syscall bridge without importing `x/sys/unix` or cgo wrappers.
- **Important symbols/config:** extern `gccgoGetsystemcfg`, `callgetsystemcfg`.
- **Dependencies/integration:** Used by `cpu_aix.go`.
- **Risks/study notes:** Depends on gccgo/libgo syscall errno behavior (`syscall.GetErrno()`).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/syscall_aix_ppc64_gc.go`
- **Purpose:** AIX ppc64 gc syscall glue for `getsystemcfg` via runtime syscall6.
- **Important symbols/config:** `cgo_import_dynamic libc_getsystemcfg`, `callgetsystemcfg(label)`.
- **Dependencies/integration:** Works with assembly jump shims and runtime AIX syscall implementation.
- **Risks/study notes:** Multi-part linkage chain (dynamic import + runtime syscall + asm wrappers) is integration-sensitive.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/syscall_darwin_arm64_gc.go`
- **Purpose:** Darwin arm64 gc syscall wrappers for `sysctlbyname`-based feature checks.
- **Important symbols/config:** `darwinSysctlEnabled`, `sysctlbyname`, `syscall_syscall6` linkname hook.
- **Dependencies/integration:** Uses trampoline address symbol from asm file.
- **Risks/study notes:** Runtime syscall ABI + imported symbol names must remain compatible with Darwin libc/runtime internals.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/syscall_darwin_x86_gc.go`
- **Purpose:** Darwin amd64 syscall wrappers for `sysctl`, `sysctlbyname`, and OS release query.
- **Important symbols/config:** `darwinOSRelease`, `sysctl`, `darwinSysctlEnabled`, trampoline addr vars.
- **Dependencies/integration:** Supports AVX512 safety gating and generic sysctl feature probes.
- **Risks/study notes:** Incorrect OS release parsing or syscall failures can conservatively disable features.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/cpu/zcpu_windows.go`
- **Purpose:** Generated Windows syscall binding implementation.
- **Important symbols/config:** `procIsProcessorFeaturePresent`, `isProcessorFeaturePresent`, `errnoErr`.
- **Dependencies/integration:** Generated from `cpu_windows.go`; consumed by `cpu_windows_arm64.go`.
- **Risks/study notes:** Generated code should not be edited manually; regeneration needed when declarations change.

