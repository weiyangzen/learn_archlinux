# Research: sources/base-system/glibc/sysdeps/x86/tst-cpu-features-supports-static.c

Source group: `group-003217-461e11b0f83e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86/Makeconfig`
- **Purpose:** Enables x86-specific build behavior.
- **Key config:** `float64x-alias-fcts = yes` (enables alias-function handling for `_Float64x` paths).
- **Integration/deps:** Consumed by glibc make logic in x86 sysdeps selection.
- **Risks/study notes:** Tiny knob but ABI/math symbol behavior depends on consistent use across x86 math builds.

### `sources/base-system/glibc/sysdeps/x86/Makefile`
- **Purpose:** Central x86 sysdeps build/test wiring across subdirs (`elf`, `string`, `setjmp`, `posix`, etc.).
- **Key symbols/config:** Adds x86 routines/headers (`get-cpuid-feature-leaf`, `cacheinfo`, `__longjmp_cancel`), many x86 tests, ISA-level module builds, tunable-driven test env (`GLIBC_TUNABLES`), per-test CFLAGS/LDFLAGS.
- **Integration/deps:** Connects runtime loader CPU-feature code, TLS descriptor tests, IFUNC ISA tests, GNU2 TLS ABI check, cache/sysconf tests.
- **Risks/study notes:** High coupling to toolchain/linker features (`ifunc`, ISA notes, lld xfails); test matrix is large and easy to regress with flag/link changes.

### `sources/base-system/glibc/sysdeps/x86/Versions`
- **Purpose:** Version-map exports for x86-specific symbols.
- **Key symbols/config:** `GLIBC_PRIVATE` exports `_dl_x86_get_cpu_features`; `GLIBC_2.33` exports `__x86_get_cpuid_feature_leaf`; defines `GLIBC_ABI_GNU2_TLS` placeholder.
- **Integration/deps:** Aligns ELF symbol versioning with loader/libc internals and ABI tags.
- **Risks/study notes:** Symbol version moves are ABI-sensitive; private/public boundary must stay stable.

### `sources/base-system/glibc/sysdeps/x86/__longjmp_cancel.S`
- **Purpose:** Builds `__longjmp_cancel` variant from shared `__longjmp.S`.
- **Key symbols/config:** Defines `DO_NOT_RESTORE_SHADOW_STACK` and aliases `__longjmp` to `__longjmp_cancel`.
- **Integration/deps:** Used by cancellation-oriented longjmp path to skip shadow-stack restore.
- **Risks/study notes:** CET/shadow-stack semantics are security-critical; wrong variant usage can break unwinding safety.

### `sources/base-system/glibc/sysdeps/x86/abi-note.c`
- **Purpose:** x86 ABI note composition unit.
- **Key symbols/config:** Includes `isa-level.c` and generic `csu/abi-note.c`.
- **Integration/deps:** Emits GNU property/ABI notes into startup objects.
- **Risks/study notes:** Note emission must match loader property parsing expectations.

### `sources/base-system/glibc/sysdeps/x86/atomic-machine.h`
- **Purpose:** Minimal x86 atomic machine hook.
- **Key symbols/config:** `atomic_spin_nop()` emits `pause`.
- **Integration/deps:** Used by spin-wait paths in generic atomic code.
- **Risks/study notes:** Very small but performance-sensitive on contention loops.

### `sources/base-system/glibc/sysdeps/x86/cacheinfo.c`
- **Purpose:** Exposes cache-related `sysconf` values from initialized CPU feature state.
- **Key symbols/config:** `__cache_sysconf` switch over `_SC_LEVEL*`; shared build wires `init_cacheinfo` through IFUNC trampoline (`__x86_cacheinfo`).
- **Integration/deps:** Depends on `__get_cpu_features`, `cacheinfo.h`, and loader-init ordering.
- **Risks/study notes:** Initialization timing differs static vs shared; stale/uninitialized cache fields can mis-tune memcpy/memset behavior.

### `sources/base-system/glibc/sysdeps/x86/cacheinfo.h`
- **Purpose:** Holds x86 cache/tuning globals and `init_cacheinfo` initializer.
- **Key symbols/config:** Initializes `__x86_data_cache_size`, shared cache sizes, non-temporal and REP MOVSB/STOSB thresholds, `__x86_string_control`.
- **Integration/deps:** Pulls from `cpu_features` fields populated earlier; used by string/memory IFUNC implementations.
- **Risks/study notes:** Threshold math directly impacts large-copy/memset performance; tunable and feature-bit interactions need careful validation.

### `sources/base-system/glibc/sysdeps/x86/configure`
- **Purpose:** Generated autoconf script fragment for x86 feature/toolchain detection.
- **Key symbols/config:** Probes linker ISA-note merge support, ISA level, instruction-flag support (LAHF/SAHF, MOVBE), compiler behaviors (direct extern access, trunc/fmod inlining), static PIE support.
- **Integration/deps:** Emits `confdefs.h` defines and `config_vars` used by makefiles/tests.
- **Risks/study notes:** Probe fragility across compilers/binutils can silently alter feature gates and test expectations.

### `sources/base-system/glibc/sysdeps/x86/configure.ac`
- **Purpose:** Source autoconf logic (upstream of generated `configure`).
- **Key symbols/config:** Same checks as above using `AC_CACHE_CHECK`, `LIBC_TRY_*`, `LIBC_CONFIG_VAR`, and ISA-level defines.
- **Integration/deps:** Authoritative place for x86 configure behavior.
- **Risks/study notes:** Changes here must preserve generated-script behavior and cache variable compatibility.

### `sources/base-system/glibc/sysdeps/x86/cpu-features-offsets.sym`
- **Purpose:** Generates assembly-visible offsets into `struct cpu_features`.
- **Key symbols/config:** `XSAVE_STATE_SIZE_OFFSET`, `XSAVE_STATE_FULL_SIZE_OFFSET`.
- **Integration/deps:** Used by assembly runtime-resolver/TLS paths needing struct offsets without C ABI drift.
- **Risks/study notes:** Struct layout mismatch here causes hard-to-debug loader/runtime corruption.

### `sources/base-system/glibc/sysdeps/x86/cpu-features.c`
- **Purpose:** Core x86 CPU detection, usability gating, microarch tuning, resolver/tlsdesc selection.
- **Key symbols/config:** `update_active`, `get_common_indices`, vendor/microarch handling, TSX workarounds, AVX/AVX512/AMX/APX gating via `xgetbv`, xsave size computation, hwcap/platform setting, tunable callbacks, resolver function selection.
- **Integration/deps:** Feeds `GLRO(dl_x86_cpu_features)`, cache/tunable logic, IFUNC dispatch, loader ABI/platform reporting.
- **Risks/study notes:** Very high complexity and vendor/model table churn risk; OS support vs CPUID bits must stay correctly separated; errors affect correctness, startup, and performance.

### `sources/base-system/glibc/sysdeps/x86/cpu-tunables.c`
- **Purpose:** Parses `glibc.cpu.*` tunables and mutates CPU/arch preference bits.
- **Key symbols/config:** `TUNABLE_CALLBACK(set_hwcaps)`, many `CHECK_GLIBC_IFUNC_*` macros; CET callbacks `set_x86_ibt`/`set_x86_shstk`.
- **Integration/deps:** Works on `GLRO(dl_x86_cpu_features)` and influences IFUNC choice and thresholds.
- **Risks/study notes:** Parser is string-name sensitive; unsupported/partial toggles can create inconsistent feature sets if not carefully bounded.

### `sources/base-system/glibc/sysdeps/x86/dl-cacheinfo.h`
- **Purpose:** Implements vendor-specific cache discovery and threshold derivation for loader/libc startup.
- **Key symbols/config:** Intel descriptor table + CPUID leaf parsing, AMD/Hygon/Zhaoxin handlers, `get_common_cache_info`, `dl_init_cacheinfo`, threshold/tunable bounds logic.
- **Integration/deps:** Called from CPU init; populates cache sizes and memcpy/memset/REP thresholds.
- **Risks/study notes:** Large arithmetic/CPUID logic surface; hypervisor quirks and topology interpretation are common regression areas.

### `sources/base-system/glibc/sysdeps/x86/dl-diagnostics-cpu.c`
- **Purpose:** Dumps x86 CPU feature and CPUID diagnostics from ld.so.
- **Key symbols/config:** `_dl_diagnostics_cpu`, generic CPUID collector/compressor/differential reporter, XGETBV capture.
- **Integration/deps:** Uses `__get_cpu_features`, `_dl_iterate_cpu_*`, diagnostics printer utilities.
- **Risks/study notes:** Debug-only path but complex; output format stability matters for tooling/support workflows.

### `sources/base-system/glibc/sysdeps/x86/dl-get-cpu-features.c`
- **Purpose:** Initializes CPU features in shared loader context and exports getter.
- **Key symbols/config:** `_dl_x86_init_cpu_features`, IFUNC-wrapped `__x86_cpu_features`, fatal ISA-level/APX checks for rtld builds, `_dl_x86_get_cpu_features`.
- **Integration/deps:** Bridges `cpu-features.c` init into runtime loader relocation/init flow.
- **Risks/study notes:** Initialization is intentionally callable from multiple paths; double-init assumptions must remain safe.

### `sources/base-system/glibc/sysdeps/x86/dl-hwcap.h`
- **Purpose:** Defines x86 HWCAP bit flags.
- **Key symbols/config:** `HWCAP_X86_SSE2`, `HWCAP_X86_64`, `HWCAP_X86_AVX512_1`.
- **Integration/deps:** Used when setting `GLRO(dl_hwcap)` and cache/loader selection.
- **Risks/study notes:** Bit definitions are ABI-like constants for loader consumers.

### `sources/base-system/glibc/sysdeps/x86/dl-hwcap2.h`
- **Purpose:** Generic x86 placeholder for AT_HWCAP2 handling.
- **Key symbols/config:** Empty inline `dl_check_hwcap2`.
- **Integration/deps:** Hook called from CPU init, overridden by more specific sysdeps if needed.
- **Risks/study notes:** No-op by design; architecture-specific extensions must override correctly.

### `sources/base-system/glibc/sysdeps/x86/dl-isa-level.h`
- **Purpose:** Checks ld.so.cache entry ISA-level compatibility against current CPU.
- **Key symbols/config:** `dl_cache_hwcap_isa_level_compatible`, extracts ISA bits from `entry->hwcap` high 32 bits.
- **Integration/deps:** Used by cache lookup path when filtering candidate DSOs.
- **Risks/study notes:** Bit encoding coupling with cache format is strict.

### `sources/base-system/glibc/sysdeps/x86/dl-lookupcfg.h`
- **Purpose:** x86-specific lookup configuration hook for unmapping.
- **Key symbols/config:** `DL_UNMAP_IS_SPECIAL`, declares `_dl_unmap`, maps `DL_UNMAP(map)` macro.
- **Integration/deps:** Overrides generic lookup/unmap behavior.
- **Risks/study notes:** Loader lifecycle correctness depends on matching expected unmap semantics.

### `sources/base-system/glibc/sysdeps/x86/dl-minsigstacksize.h`
- **Purpose:** Generic x86 emulation hook for `AT_MINSIGSTKSZ`.
- **Key symbols/config:** `dl_check_minsigstacksize` sets `GLRO(dl_minsigstacksize)=MINSIGSTKSZ`.
- **Integration/deps:** Called during CPU feature init.
- **Risks/study notes:** Conservative constant fallback; architecture variants may need richer sizing.

### `sources/base-system/glibc/sysdeps/x86/dl-new-hash.h`
- **Purpose:** x86 wrapper around generic symbol-hash logic.
- **Key symbols/config:** Defines `__asm_reassociation_barrier` as `__asm__` before including generic implementation.
- **Integration/deps:** Affects optimizer barrier behavior in hash function.
- **Risks/study notes:** Subtle codegen/perf correctness hook; macro redefinition guarded with `#error`.

### `sources/base-system/glibc/sysdeps/x86/dl-procinfo.c`
- **Purpose:** Declares/initializes x86 loader global CPU-feature state objects.
- **Key symbols/config:** `_dl_x86_cpu_features` and `_dl_x86_tlsdesc_dynamic` declarations/initializers vary by `SHARED`/`PROCINFO_DECL`.
- **Integration/deps:** Included in procinfo arrays and global object definitions.
- **Risks/study notes:** Macro-conditional structure is easy to break during refactors.

### `sources/base-system/glibc/sysdeps/x86/dl-prop.h`
- **Purpose:** Processes GNU property notes (ISA/CET-related) and enforces ISA-level compatibility.
- **Key symbols/config:** `dl_isa_level_check`, `_rtld_main_check`, `_dl_open_check`, `_dl_check_gnu_property`, `_dl_process_property_note`, `_dl_process_gnu_property`.
- **Integration/deps:** Ties ELF note parsing to link_map fields and runtime rejection/fatal reporting.
- **Risks/study notes:** Security/compatibility critical; malformed-note handling and ordering assumptions must remain strict.

### `sources/base-system/glibc/sysdeps/x86/dl-tunables.list`
- **Purpose:** Declares x86-specific tunable schema.
- **Key symbols/config:** `glibc.cpu.hwcaps`, CET mode tunables, threshold tunables, cache-size overrides, `plt_rewrite` bounds.
- **Integration/deps:** Consumed by tunables framework and `cpu-tunables.c`/cache init logic.
- **Risks/study notes:** Bounds/default semantics directly affect runtime tuning and must align with code assumptions.

### `sources/base-system/glibc/sysdeps/x86/elf-initfini.h`
- **Purpose:** Enables DT_INIT/DT_FINI support on x86.
- **Key symbols/config:** `#define ELF_INITFINI 1`.
- **Integration/deps:** Consumed by loader startup/finalization logic.
- **Risks/study notes:** Simple compile-time switch; mismatch with architecture expectations would affect ctor/dtor execution.

### `sources/base-system/glibc/sysdeps/x86/features-offsets.sym`
- **Purpose:** Exposes rtld global offsets for assembly.
- **Key symbols/config:** `RTLD_GLOBAL_RO_DL_X86_CPU_FEATURES_OFFSET`, and on x86_64 `RTLD_GLOBAL_DL_X86_FEATURE_1_OFFSET`.
- **Integration/deps:** Used by assembly accessors in loader fast paths.
- **Risks/study notes:** Must track struct layout changes exactly.

### `sources/base-system/glibc/sysdeps/x86/float128-abi.h`
- **Purpose:** Pins ABI version tags for `_Float128` introduction.
- **Key symbols/config:** `FLOAT128_VERSION GLIBC_2.26`, `FLOAT128_VERSION_M GLIBC_2_26`.
- **Integration/deps:** Used in symbol versioning decisions for float128 interfaces.
- **Risks/study notes:** ABI version constants should never be changed retroactively.

### `sources/base-system/glibc/sysdeps/x86/fpu_control.h`
- **Purpose:** Defines x87 FPU control-word API/constants for x86.
- **Key symbols/config:** exception masks, precision/rounding bits, `_FPU_DEFAULT`, `_FPU_GETCW`, `_FPU_SETCW`, `fpu_control_t`.
- **Integration/deps:** Used by legacy/x87 control paths; explicitly notes SSE control is separate.
- **Risks/study notes:** Easy to misuse on modern SSE-heavy code if assumed to control all FP behavior.

### `sources/base-system/glibc/sysdeps/x86/get-cpuid-feature-leaf.c`
- **Purpose:** Exposes safe indexed access to stored CPUID feature leaves.
- **Key symbols/config:** `__x86_get_cpuid_feature_leaf`; returns static zero leaf when out-of-range.
- **Integration/deps:** Reads `GLRO(dl_x86_cpu_features).features`; symbol versioned in `Versions`.
- **Risks/study notes:** ABI helper is simple; bounds behavior intentionally stable.

### `sources/base-system/glibc/sysdeps/x86/get-isa-level.h`
- **Purpose:** Computes GNU x86 ISA-level bitmask from usable CPU features.
- **Key symbols/config:** `get_isa_level` sets BASELINE/V2/V3/V4 bits based on feature predicates.
- **Integration/deps:** Called during CPU init; later used for property checks and cache compatibility.
- **Risks/study notes:** Must stay consistent with GNU property definitions and compiler/build ISA assumptions.

### `sources/base-system/glibc/sysdeps/x86/gmp-arch.h`
- **Purpose:** x86 specialization for GMP limb division primitive.
- **Key symbols/config:** `udiv_qrnnd_x86` inline asm (`divq`/`divl`), `udiv_qrnnd` macro mapping.
- **Integration/deps:** Included before generic GMP arch fallback.
- **Risks/study notes:** Inline asm constraints are correctness-critical for multiprecision routines.

### `sources/base-system/glibc/sysdeps/x86/hp-timing.h`
- **Purpose:** High-precision timing abstraction using TSC on suitable x86 ISA.
- **Key symbols/config:** `hp_timing_t`, `HP_TIMING_NOW` via `rdtsc` or `rdtscp` (`USE_RDTSCP`), generic fallback include when ISA insufficient.
- **Integration/deps:** Used by benchmark/timing internals.
- **Risks/study notes:** Timing accuracy/order semantics differ between RDTSC and RDTSCP.

### `sources/base-system/glibc/sysdeps/x86/init-arch.h`
- **Purpose:** Architecture-init macros for IFUNC/feature-based selection.
- **Key symbols/config:** Includes loader/ifunc headers; defines `USE_I586`/`USE_I686` logic on 32-bit; uses ISA IFUNC macros on x86_64.
- **Integration/deps:** Consumed by multiarch selection code.
- **Risks/study notes:** 32-bit fallback policy can impact performance/function choice on edge CPUs.

### `sources/base-system/glibc/sysdeps/x86/isa-ifunc-macros.h`
- **Purpose:** Compile-time gating helpers for registering ISA-tier IFUNC impls.
- **Key symbols/config:** `X86_IFUNC_IMPL_ADD_V{1,2,3,4}` conditioned on `MINIMUM_X86_ISA_LEVEL`.
- **Integration/deps:** Used in IFUNC impl lists to include only relevant variants.
- **Risks/study notes:** Wrong gating can drop needed implementations or bloat builds.

### `sources/base-system/glibc/sysdeps/x86/isa-level.c`
- **Purpose:** Emits `.note.gnu.property` for required x86 ISA level.
- **Key symbols/config:** `INCLUDE_X86_ISA_LEVEL`, computed `ISA_LEVEL`, inline `asm` note payload with `GNU_PROPERTY_X86_ISA_1_NEEDED`.
- **Integration/deps:** Linked into startup/ABI-note units.
- **Risks/study notes:** ELF note layout/alignment must match loader parser exactly.

### `sources/base-system/glibc/sysdeps/x86/isa-level.h`
- **Purpose:** Defines compile-time minimum ISA-level derivation and helper macros.
- **Key symbols/config:** `__X86_ISA_V{1..4}`, `MINIMUM_X86_ISA_LEVEL`, feature-level constants, `X86_ISA_CPU_FEATURE_*` wrappers, `ISA_SHOULD_BUILD`.
- **Integration/deps:** Used across build-time pruning and runtime feature checks.
- **Risks/study notes:** Mixed compile-time/runtime logic is subtle; naming mismatch or level drift can miscompile IFUNC paths.

### `sources/base-system/glibc/sysdeps/x86/jmp_buf-ssp.sym`
- **Purpose:** Placeholder for shadow-stack offset symbol generation.
- **Key symbols/config:** `FIXME` comment indicates `SHADOW_STACK_POINTER_OFFSET` not yet defined here.
- **Integration/deps:** Mentioned by make rules (`gen-as-const-headers` for setjmp subdir).
- **Risks/study notes:** Indicates incomplete SSP/shadow-stack constant support in this layer.

### `sources/base-system/glibc/sysdeps/x86/ldbl2mpn.c`
- **Purpose:** Converts x86 long double (IEEE854 extended) significand/exponent into GMP limbs.
- **Key symbols/config:** `__mpn_extract_long_double`; handles normal, zero, denormal, pseudo-denormal/pseudo-zero cases.
- **Integration/deps:** Used by libm/multiprecision conversion paths.
- **Risks/study notes:** Bitfield/denormal edge handling is delicate and architecture-format specific.

### `sources/base-system/glibc/sysdeps/x86/ldsodefs.h`
- **Purpose:** Extends loader definitions with x86 audit/PLT hook structures.
- **Key symbols/config:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS`, includes x86/x32 register structs then `include_next`.
- **Integration/deps:** Shapes audit interface function-pointer layout in loader globals.
- **Risks/study notes:** ABI/signature mismatch here breaks audit callbacks.

### `sources/base-system/glibc/sysdeps/x86/libc-start.c`
- **Purpose:** Static (non-shared) startup path wires CPU feature init early.
- **Key symbols/config:** Includes `cpu-features.c`; defines `ARCH_INIT_CPU_FEATURES()` to call `init_cpu_features`.
- **Integration/deps:** Injects x86 CPU init into generic `csu/libc-start.c` flow.
- **Risks/study notes:** Early init ordering is essential for IFUNC and static PIE startup correctness.

### `sources/base-system/glibc/sysdeps/x86/link_map.h`
- **Purpose:** Adds x86 GNU property fields to `struct link_map`.
- **Key symbols/config:** `l_property` enum/bitfield, `l_x86_feature_1_and`, `l_x86_isa_1_needed`.
- **Integration/deps:** Used by property parsing/checking (`dl-prop.h`) and loader policy decisions.
- **Risks/study notes:** Struct extension must stay synchronized with property-processing logic.

### `sources/base-system/glibc/sysdeps/x86/linkmap.h`
- **Purpose:** Defines machine-specific `link_map_machine` fields.
- **Key symbols/config:** PLT/GOTPLT addresses and `tlsdesc_table`, with 32/64-bit layout differences.
- **Integration/deps:** Used by dynamic linker relocation and TLS descriptor mechanisms.
- **Risks/study notes:** Offsets are architecture-critical for resolver code.

### `sources/base-system/glibc/sysdeps/x86/longjmp.c`
- **Purpose:** x86 `__libc_longjmp` wrapper for cancellation/internal use without shadow-stack restore.
- **Key symbols/config:** Calls `_longjmp_unwind`, restores signal mask if saved, then invokes `__longjmp_cancel`.
- **Integration/deps:** Combines generic setjmp logic with x86-specific machine-state restore path.
- **Risks/study notes:** Unwind/signal-mask/shadow-stack sequencing must remain exact.

### `sources/base-system/glibc/sysdeps/x86/readelflib.c`
- **Purpose:** x86 `ldconfig`-side ELF reader wrapper selecting machine/class handling.
- **Key symbols/config:** `process_elf_file` sets x86/x32 flags, dispatches to generated 32/64 handlers via re-inclusion of generic `elf/readelflib.c`.
- **Integration/deps:** Drives soname/flags/ISA extraction for cache generation.
- **Risks/study notes:** Misclassification (EM/ei_class) affects cache entries and loader behavior.

### `sources/base-system/glibc/sysdeps/x86/sysdep.h`
- **Purpose:** Core x86 low-level constants/macros for asm and runtime resolver save areas.
- **Key symbols/config:** xstate IDs/masks, `STATE_SAVE_OFFSET`, `TLSDESC_CALL_REGISTER_SAVE_AREA`, `FULL_STATE_SAVE_MASK`, assembler helpers (`ENTRY`, `L`, alignment), stack realign policy.
- **Integration/deps:** Used by many assembler resolver/TLS/IFUNC paths.
- **Risks/study notes:** Incorrect offsets/masks can corrupt state during resolver calls; this header is central for x86 ABI-preservation correctness.

### `sources/base-system/glibc/sysdeps/x86/tininess.h`
- **Purpose:** Defines floating-point tininess detection mode.
- **Key symbols/config:** `TININESS_AFTER_ROUNDING 1`.
- **Integration/deps:** Used by FP exception/rounding behavior logic in math code.
- **Risks/study notes:** Tiny constant with standards/compatibility impact.

### `sources/base-system/glibc/sysdeps/x86/tst-cpu-features-cpuinfo-static.c`
- **Purpose:** Static-build variant wrapper for CPU-vs-`/proc/cpuinfo` test.
- **Key symbols/config:** Includes shared test body `tst-cpu-features-cpuinfo.c`.
- **Integration/deps:** Added to static tests in Makefile.
- **Risks/study notes:** Ensures static init paths expose same feature view as shared.

### `sources/base-system/glibc/sysdeps/x86/tst-cpu-features-cpuinfo.c`
- **Purpose:** Validates glibc CPU feature bits against `/proc/cpuinfo` flags.
- **Key symbols/config:** `get_cpuinfo`, `check_proc`, large `CHECK_PROC` matrix with vendor-conditional logic.
- **Integration/deps:** Exercises `__get_cpu_features`/macros and kernel-exposed flag naming.
- **Risks/study notes:** `/proc/cpuinfo` is not a perfect ground truth for all features; test already marks some known non-reported flags.

### `sources/base-system/glibc/sysdeps/x86/tst-cpu-features-supports-static.c`
- **Purpose:** Static-build wrapper for builtin-support comparison test.
- **Key symbols/config:** Includes `tst-cpu-features-supports.c`.
- **Integration/deps:** Ensures static and shared paths both covered.
- **Risks/study notes:** Same caveats as dynamic test plus static-init ordering sensitivity.

### `sources/base-system/glibc/sysdeps/x86/tst-cpu-features-supports.c`
- **Purpose:** Compares glibc feature states with `__builtin_cpu_supports`.
- **Key symbols/config:** `check_supports`, `CHECK_FEATURE_{ACTIVE,PRESENT}`, GCC-version-gated feature checks.
- **Integration/deps:** Cross-validates glibc detection against compiler runtime builtins.
- **Risks/study notes:** Compiler-version gating is essential; builtin feature name support changes across GCC releases.

### `sources/base-system/glibc/sysdeps/x86/tst-get-cpu-features-static.c`
- **Purpose:** Static wrapper for API dump/sanity test of `<sys/platform/x86.h>`.
- **Key symbols/config:** Includes `tst-get-cpu-features.c`.
- **Integration/deps:** Covers static linking path.
- **Risks/study notes:** Mostly compile/runtime coverage shim.

### `sources/base-system/glibc/sysdeps/x86/tst-get-cpu-features.c`
- **Purpose:** Enumerates and prints present/active CPU features via public macros.
- **Key symbols/config:** `CHECK_CPU_FEATURE_PRESENT/ACTIVE`, optional AVX10 subtype checks.
- **Integration/deps:** Tests public x86 platform API and internal feature table completeness.
- **Risks/study notes:** Large enumerations can lag new features; output useful for manual diagnostics.

### `sources/base-system/glibc/sysdeps/x86/tst-gnu2-tls2-x86-noxsave.c`
- **Purpose:** Variant wrapper of TLS descriptor test with XSAVE disabled via env in Makefile.
- **Key symbols/config:** Includes `tst-gnu2-tls2.c`.
- **Integration/deps:** Part of bug-32810 regression set.
- **Risks/study notes:** Relies on external tunable env setup in build rules.

### `sources/base-system/glibc/sysdeps/x86/tst-gnu2-tls2-x86-noxsavec.c`
- **Purpose:** Wrapper variant with XSAVEC disabled.
- **Key symbols/config:** Includes `tst-gnu2-tls2.c`.
- **Integration/deps:** Same regression cluster.
- **Risks/study notes:** Same env-driven behavior dependency.

### `sources/base-system/glibc/sysdeps/x86/tst-gnu2-tls2-x86-noxsavexsavec.c`
- **Purpose:** Wrapper variant with both XSAVE and XSAVEC disabled.
- **Key symbols/config:** Includes `tst-gnu2-tls2.c`.
- **Integration/deps:** Verifies fallback state-size handling.
- **Risks/study notes:** Sensitive to resolver state-save sizing logic.

### `sources/base-system/glibc/sysdeps/x86/tst-gnu2-tls2.c`
- **Purpose:** x86 glue around generic GNU2 TLS descriptor test.
- **Key symbols/config:** Optional SSE2 support gating on 32-bit, `PREPARE_MALLOC` initializes XMM registers, defines test vectors `v1/v2/v3`.
- **Integration/deps:** Includes generic `elf/tst-gnu2-tls2.c`.
- **Risks/study notes:** Designed to catch register/state corruption across TLS descriptor calls.

### `sources/base-system/glibc/sysdeps/x86/tst-gnu2-tls2.h`
- **Purpose:** x86 hooks for TLS descriptor test pre/post checks.
- **Key symbols/config:** `BEFORE_TLSDESC_CALL` zeroes vectors, `AFTER_TLSDESC_CALL` verifies preserved vector state.
- **Integration/deps:** Included by generic TLS test harness.
- **Risks/study notes:** Focuses on SIMD register preservation correctness in descriptor call path.

