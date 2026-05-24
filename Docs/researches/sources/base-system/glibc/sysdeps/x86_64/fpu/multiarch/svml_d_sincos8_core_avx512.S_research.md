# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos8_core_avx512.S

Source group: `group-003245-bd34da5bec5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin2_core_sse4.S`
- Purpose: SSE4 2-lane vector `sin` core (`_ZGVbN2v_sin_sse4`) with fast polynomial path and scalar fallback for out-of-range lanes.
- Important symbols/configuration: Uses `__svml_d_trig_data` (`__dAbsMask`, `__dInvPI`, `__dRShifter`, `__dPI1..4`, `__dC1..7_sin`, `__dRangeVal`); range reduction `x = N*pi + R`; stated target `<4 ulp`.
- Dependencies: `sysdep.h`, `svml_d_trig_data.h`, `JUMPTARGET(sin)`.
- Integration role: Backend implementation selected by higher-level multiarch dispatch; lane mask (`movmskpd`) triggers per-lane scalar repair.
- Risks: Complex save/restore + lane loop logic is fragile; scalar fallback can dominate latency for mixed vectors.
- Study notes: Compare with AVX2/AVX-512 versions to understand evolution of reduction/polynomial and mask handling.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin4_core-sse.S`
- Purpose: SSE wrapper variant for 4-lane `sin`.
- Important symbols/configuration: Macro remaps `_ZGVdN4v_sin` to `_ZGVdN4v_sin_sse_wrapper`, then includes shared core.
- Dependencies: `../svml_d_sin4_core.S`.
- Integration role: Provides ISA-specific symbol binding without duplicating algorithm body.
- Risks: Real behavior hidden in included file; wrapper/core symbol mismatch would break linkage.
- Study notes: Read included `svml_d_sin4_core.S` for actual math path.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin4_core.c`
- Purpose: IFUNC dispatcher for 4-lane `sin`.
- Important symbols/configuration: `SYMBOL_NAME _ZGVdN4v_sin`; `ifunc-mathvec-avx2.h`; `libc_ifunc_redirected`.
- Dependencies: glibc IFUNC macros and resolver framework.
- Integration role: Chooses best implementation at load/runtime (e.g., SSE/AVX2 paths).
- Risks: Resolver/header mismatch can select unavailable symbol.
- Study notes: This file is dispatch glue only; no numeric algorithm here.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin4_core_avx2.S`
- Purpose: AVX2 4-lane vector `sin` core (`_ZGVdN4v_sin_avx2`).
- Important symbols/configuration: FMA-heavy range reduction with `__dPI*_FMA`; polynomial via `__dC1..7_sin`; per-lane out-of-range mask from `vcmpnle_uqpd`.
- Dependencies: `sysdep.h`, `svml_d_trig_data.h`, scalar `sin`.
- Integration role: Main fast path for AVX2-capable CPUs under IFUNC.
- Risks: `vzeroupper`/state transitions around scalar calls are correctness/perf sensitive.
- Study notes: Good reference for “vector fast path + scalar lane fixup” pattern reused across libmvec.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin8_core-avx2.S`
- Purpose: AVX2 wrapper binding for 8-lane `sin`.
- Important symbols/configuration: `_ZGVeN8v_sin` remapped to `_ZGVeN8v_sin_avx2_wrapper`.
- Dependencies: `../svml_d_sin8_core.S`.
- Integration role: Exposes AVX2-named symbol while reusing shared source.
- Risks: Actual implementation not visible here.
- Study notes: Use alongside AVX-512 file to track width-8 implementation split by ISA.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin8_core.c`
- Purpose: IFUNC dispatcher for 8-lane `sin`.
- Important symbols/configuration: `ifunc-mathvec-avx512.h`.
- Dependencies: glibc IFUNC machinery.
- Integration role: Selects AVX-512-capable backend (and fallbacks) for `_ZGVeN8v_sin`.
- Risks: Wrong resolver policy impacts both correctness and performance on mixed AVX-512 families.
- Study notes: Dispatch layer only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin8_core_avx512.S`
- Purpose: AVX-512 8-lane `sin` implementations for KNL and SKX (`_ZGVeN8v_sin_knl`, `_ZGVeN8v_sin_skx`).
- Important symbols/configuration: Shared trig tables; different mask/range detection idioms (`vcmppd` variants, mask regs); scalar fallback loops for exceptional lanes.
- Dependencies: `sysdep.h`, `svml_d_trig_data.h`, `svml_d_wrapper_impl.h`, scalar `sin`.
- Integration role: High-throughput backend chosen by AVX-512 IFUNC path.
- Risks: Two microarch-specific codepaths increase maintenance; duplicated scalar-fallback scaffolding.
- Study notes: Compare KNL vs SKX mask generation to understand why separate entries exist.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos2_core-sse2.S`
- Purpose: SSE2 wrapper for 2-lane `sincos`.
- Important symbols/configuration: Maps `_ZGVbN2vvv_sincos` to `_ZGVbN2vvv_sincos_sse2`.
- Dependencies: `../svml_d_sincos2_core.S`.
- Integration role: Legacy ISA entry point.
- Risks: No algorithm visibility in wrapper.
- Study notes: Core math lives in included file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos2_core.c`
- Purpose: IFUNC dispatcher for 2-lane `sincos`.
- Important symbols/configuration: Uses `ifunc-mathvec-sse4_1.h`.
- Dependencies: IFUNC framework.
- Integration role: Routes `_ZGVbN2vvv_sincos` to best available implementation.
- Risks: Dispatch/header coupling.
- Study notes: Dispatch glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos2_core_sse4.S`
- Purpose: SSE4 2-lane `sincos` core with both `vl8l8` pointer-output entry and `vvv` wrapper entry.
- Important symbols/configuration: `_ZGVbN2vl8l8_sincos_sse4` computes sin/cos via shared reduction and two polynomial evaluations; `_ZGVbN2vvv_sincos_sse4` adapts ABI (pointer vectors); uses `__dPI1..4`, `__dC1..7`, masks.
- Dependencies: `sysdep.h`, `svml_d_trig_data.h`, scalar `sin`/`cos`.
- Integration role: Actual SSE4 compute kernel and ABI bridge for vector ABI variants.
- Risks: Very dense calling-convention glue (LP64/ILP32 branches) and fallback loops are bug-prone.
- Study notes: Key file for understanding `vvv` vs `vl8l8` conventions in libmvec.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos4_core-sse.S`
- Purpose: SSE wrapper for 4-lane `sincos`.
- Important symbols/configuration: `_ZGVdN4vvv_sincos` remapped to `_ZGVdN4vvv_sincos_sse_wrapper`.
- Dependencies: `../svml_d_sincos4_core.S`.
- Integration role: Symbol-level ISA binding.
- Risks: Depends entirely on included core.
- Study notes: Minimal glue file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos4_core.c`
- Purpose: IFUNC dispatch for 4-lane `sincos`.
- Important symbols/configuration: `ifunc-mathvec-avx2.h`.
- Dependencies: glibc resolver macros.
- Integration role: Runtime CPU-based selection.
- Risks: Resolver misconfiguration can pick wrong width/ISA backend.
- Study notes: Dispatch-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos4_core_avx2.S`
- Purpose: AVX2 4-lane `sincos` core and `vvv`↔`vl8l8` wrapper.
- Important symbols/configuration: `_ZGVdN4vl8l8_sincos_avx2` uses FMA reduction and paired sin/cos polynomial chains; `_ZGVdN4vvv_sincos_avx2` marshals pointer-vector ABI for LP64/ILP32.
- Dependencies: `sysdep.h`, `svml_d_trig_data.h`, scalar `sin`/`cos`.
- Integration role: Primary AVX2 backend plus ABI adapter.
- Risks: Large hand-written marshal/unmarshal sequences; scalar fallback path can erode vector gains.
- Study notes: Mirrors SSE4 structure with wider vectors and `vzeroupper` before scalar calls.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos8_core-avx2.S`
- Purpose: AVX2 wrapper for 8-lane `sincos`.
- Important symbols/configuration: `_ZGVeN8vvv_sincos` remapped to `_ZGVeN8vvv_sincos_avx2_wrapper`.
- Dependencies: `../svml_d_sincos8_core.S`.
- Integration role: Provides AVX2 symbol aliasing.
- Risks: Behavior hidden in included source.
- Study notes: Thin wrapper.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos8_core.c`
- Purpose: IFUNC dispatcher for 8-lane `sincos`.
- Important symbols/configuration: `ifunc-mathvec-avx512.h`.
- Dependencies: IFUNC runtime selection.
- Integration role: Chooses AVX-512 capable backend.
- Risks: CPU-feature granularity (KNL/SKX) must match assembly entries.
- Study notes: Dispatch glue only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sincos8_core_avx512.S`
- Purpose: AVX-512 8-lane `sincos` implementations for KNL/SKX, plus macro-generated `vvv` wrappers.
- Important symbols/configuration: Entries `_ZGVeN8vl8l8_sincos_knl/skx`; macro `WRAPPER_AVX512_vvv_vl8l8`; shared trig constants; scalar fallback on masked lanes.
- Dependencies: `sysdep.h`, `svml_d_trig_data.h`, `svml_d_wrapper_impl.h`, scalar `sin`/`cos`.
- Integration role: Highest-width vector backend with ABI bridging.
- Risks: Extremely long register-save and pointer scatter code; dual-ISA variants + ILP32 paths increase audit cost.
- Study notes: Important for understanding AVX-512 mask-driven exception handling and wrapper generation.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh2_core-sse2.S`
- Purpose: SSE2 wrapper for 2-lane `sinh`.
- Important symbols/configuration: `_ZGVbN2v_sinh` alias to `_ZGVbN2v_sinh_sse2`.
- Dependencies: `../svml_d_sinh2_core.S`.
- Integration role: Legacy entry binding.
- Risks: No algorithm details here.
- Study notes: Real kernel in included file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh2_core.c`
- Purpose: IFUNC dispatcher for 2-lane `sinh`.
- Important symbols/configuration: Uses `ifunc-mathvec-sse4_1.h`.
- Dependencies: glibc IFUNC macros.
- Integration role: Runtime version selection.
- Risks: Dispatch coupling.
- Study notes: No numeric logic.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh2_core_sse4.S`
- Purpose: SSE4 2-lane `sinh` kernel with internal coefficient/table blob and scalar fallback.
- Important symbols/configuration: Entry `_ZGVbN2v_sinh_sse4`; table `__svml_dsinh_data_internal` (invln2, ln2 split, 128-entry exp helper table, polynomial coeffs, masks); computes `(exp(x)-exp(-x))/2`.
- Dependencies: `sysdep.h`, scalar `sinh@PLT`.
- Integration role: Concrete SSE4 implementation used by IFUNC when supported.
- Risks: Massive in-file constants and manual table indexing (`j` extraction) are maintenance-sensitive; special-case loop depends on precise mask bits.
- Study notes: Good exemplar of SVML exp-reduction style for hyperbolic functions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh4_core-sse.S`
- Purpose: SSE wrapper for 4-lane `sinh`.
- Important symbols/configuration: `_ZGVdN4v_sinh` → `_ZGVdN4v_sinh_sse_wrapper`.
- Dependencies: `../svml_d_sinh4_core.S`.
- Integration role: SSE symbol adaptation.
- Risks: Underlying kernel not shown.
- Study notes: Thin alias layer.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh4_core.c`
- Purpose: IFUNC dispatcher for 4-lane `sinh`.
- Important symbols/configuration: `ifunc-mathvec-avx2.h`.
- Dependencies: IFUNC resolver.
- Integration role: Chooses best 4-lane backend.
- Risks: Resolver/entry mismatch.
- Study notes: Dispatch-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh4_core_avx2.S`
- Purpose: AVX2 4-lane `sinh` kernel with embedded data table and scalar exception fallback.
- Important symbols/configuration: Entry `_ZGVdN4v_sinh_avx2`; same exp-based decomposition as 2-lane, expanded to YMM width; explicit gathers via scalar loads + lane assembly.
- Dependencies: `sysdep.h`, scalar `sinh@PLT`.
- Integration role: Main AVX2 `sinh` backend for 4-wide vectors.
- Risks: Complicated per-lane index extraction, mixed xmm/ymm moves, and fallback mask loop.
- Study notes: Compare with 2-lane and 8-lane versions: identical math skeleton, scaled table layout/alignment.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh8_core-avx2.S`
- Purpose: AVX2 wrapper for 8-lane `sinh`.
- Important symbols/configuration: `_ZGVeN8v_sinh` alias to `_ZGVeN8v_sinh_avx2_wrapper`.
- Dependencies: `../svml_d_sinh8_core.S`.
- Integration role: AVX2-named wrapper entry.
- Risks: No algorithm body present.
- Study notes: Included core holds real computation.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh8_core.c`
- Purpose: IFUNC dispatch for 8-lane `sinh`.
- Important symbols/configuration: `ifunc-mathvec-avx512-skx.h` (not generic avx512 header).
- Dependencies: IFUNC framework.
- Integration role: Selects AVX-512-SKX-capable implementation for `_ZGVeN8v_sinh`.
- Risks: Narrower feature policy than generic AVX-512 dispatch.
- Study notes: Dispatch policy hints that only SKX path is provided in this unit.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sinh8_core_avx512.S`
- Purpose: AVX-512 SKX 8-lane `sinh` kernel with embedded constants and masked scalar fallback.
- Important symbols/configuration: Entry `_ZGVeN8v_sinh_skx`; uses AVX-512 gather (`vgatherdpd`) for exp-table terms; table `__svml_dsinh_data_internal` aligned to 64 bytes.
- Dependencies: `sysdep.h`, scalar `sinh@PLT`.
- Integration role: Highest-width `sinh` backend chosen by SKX-focused IFUNC.
- Risks: Gather/index path is sensitive to index-mask correctness; giant constant block duplicates across widths.
- Study notes: Key difference vs smaller widths is native gather-based table fetch instead of manual lane stitching.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan2_core-sse2.S`
- Purpose: SSE2 wrapper for 2-lane `tan`.
- Important symbols/configuration: `_ZGVbN2v_tan` mapped to `_ZGVbN2v_tan_sse2`.
- Dependencies: `../svml_d_tan2_core.S`.
- Integration role: Provides SSE2 symbol variant.
- Risks: Core algorithm not visible.
- Study notes: Thin include wrapper.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan2_core.c`
- Purpose: IFUNC dispatcher for 2-lane `tan`.
- Important symbols/configuration: `ifunc-mathvec-sse4_1.h`, `SYMBOL_NAME _ZGVbN2v_tan`.
- Dependencies: glibc IFUNC macros.
- Integration role: Runtime backend selection.
- Risks: Resolver glue only; correctness depends on external implementations.
- Study notes: No computation in this file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan4_core-sse.S`
- Purpose: SSE wrapper for 4-lane `tan`.
- Important symbols/configuration: `_ZGVdN4v_tan` aliased to `_ZGVdN4v_tan_sse_wrapper`.
- Dependencies: `../svml_d_tan4_core.S`.
- Integration role: ISA-specific symbol indirection.
- Risks: Real behavior hidden.
- Study notes: Wrapper pattern matches other trig functions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan4_core.c`
- Purpose: IFUNC dispatcher for 4-lane `tan`.
- Important symbols/configuration: Uses `ifunc-mathvec-avx2.h`.
- Dependencies: IFUNC infrastructure.
- Integration role: Chooses optimal implementation by CPU features.
- Risks: Dispatch mismatch risk only.
- Study notes: Glue layer.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan8_core-avx2.S`
- Purpose: AVX2 wrapper for 8-lane `tan`.
- Important symbols/configuration: `_ZGVeN8v_tan` remapped to `_ZGVeN8v_tan_avx2_wrapper`.
- Dependencies: `../svml_d_tan8_core.S`.
- Integration role: AVX2 vector-width-8 alias entry.
- Risks: Underlying core not shown.
- Study notes: Minimal wrapper.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan8_core.c`
- Purpose: IFUNC dispatcher for 8-lane `tan`.
- Important symbols/configuration: Includes `ifunc-mathvec-avx512-skx.h`.
- Dependencies: glibc IFUNC resolver macros.
- Integration role: Selects AVX-512-SKX path for `_ZGVeN8v_tan`.
- Risks: Feature policy tied to SKX-specific availability.
- Study notes: Consistent with `sinh8` dispatch strategy.

