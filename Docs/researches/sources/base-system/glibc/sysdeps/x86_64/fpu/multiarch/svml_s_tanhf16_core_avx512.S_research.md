# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf16_core_avx512.S

Source group: `group-003252-81bfe3062fe8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf8_core_avx2.S`

- **Purpose:** AVX2 8-lane single-precision vector `tanf` core (`_ZGVdN8v_tanf_avx2`) with fast path, large-argument reduction path, and scalar fallback for special lanes.
- **Important symbols/config:**
  - Entry point: `_ZGVdN8v_tanf_avx2`.
  - Main constants in `__svml_stan_data_internal` via fixed byte offsets (`_sInvPi`, `_sRShifter`, `_sPI*_FMA`, `_sP*`, `_sQ*`, `_sRangeReductionVal`, `_sCoeffs`).
  - Large-arg reduction table: `__svml_stan_reduction_data_internal` (`_sPtable[256][3]`).
  - Local masks `.FLT_15`…`.FLT_33` drive bit slicing, scaling, and reconstruction.
- **Dependencies:** `sysdep.h`, FMA/AVX2 instructions, scalar `tanf@PLT` for exceptional lanes.
- **Integration role:** SVML-style backend used by glibc vector math dispatch for `tanf` on AVX2-capable x86_64.
- **Risks/quirks:**
  - Very high complexity in AUX large-range path (manual gather/emulation, multiword arithmetic) is hard to audit.
  - Explicit comment notes denorm handling caveat during significand reconstruction.
  - Accuracy depends on huge embedded coefficient/reduction tables; corruption/regeneration errors are high impact.
  - Scalar fallback loop can be expensive when many lanes are exceptional.
- **Study notes:** Read in three chunks: fast path (octant + rational), AUX branch (huge reduction), scalar special-lane loop. Map masks (`vmovmskps`/bit tests) to lane control flow.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf16_core-avx2.S`

- **Purpose:** AVX2 wrapper binding vector symbol name for 16-lane `tanhf`.
- **Important symbols/config:** `#define _ZGVeN16v_tanhf _ZGVeN16v_tanhf_avx2_wrapper`, then includes shared core `../svml_s_tanhf16_core.S`.
- **Dependencies:** Shared core source layout and preprocessor symbol remapping.
- **Integration role:** Thin ISA-specific front-end to reuse common implementation body.
- **Risks:** Build-time include/symbol mismatch would silently break linkage.
- **Study notes:** Treat as a dispatch alias file, not algorithm logic.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf16_core.c`

- **Purpose:** IFUNC-based resolver glue for 16-lane vector `tanhf`.
- **Important symbols/config:**
  - `SYMBOL_NAME _ZGVeN16v_tanhf`
  - `ifunc-mathvec-avx512-skx.h`
  - `libc_ifunc_redirected(...)`
  - Hidden aliasing under `#ifdef SHARED`.
- **Dependencies:** glibc IFUNC infrastructure/macros and AVX-512-SKX selector header.
- **Integration role:** Chooses best implementation at runtime and exposes canonical symbol.
- **Risks:** Resolver/header mismatch can route to wrong ISA target.
- **Study notes:** Compare with other `*_core.c` files to see standardized multiarch pattern.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf16_core_avx512.S`

- **Purpose:** AVX-512 (SKX) 16-lane `tanhf` kernel (`_ZGVeN16v_tanhf_skx`) using table-selected polynomial approximation on `|x|`.
- **Important symbols/config:**
  - Unaligned control words: `_iExpMantMask_UISA`, `_iMinIdxOfsMask_UISA`, `_iMaxIdxMask_UISA`, `_iExpMask`.
  - 64-byte aligned coefficient blocks `_sC_*`, `_sP7.._sP0_*`, `_sSignMask`.
  - Uses `vpermt2ps` for per-lane coefficient selection and `vfmadd213ps` Horner evaluation.
  - Special lanes detected into `k1`, spilled to `edx`, processed by scalar `tanhf@PLT`.
- **Dependencies:** `sysdep.h`, AVX-512 EVEX instructions, scalar libm `tanhf`.
- **Integration role:** High-throughput path for modern Intel servers; returns directly on no-special fast path.
- **Risks/quirks:**
  - Scalar slow path preserves/restores callee-saved regs manually; unwind metadata must stay in sync.
  - Store-forwarding penalty is acknowledged in comments for special-lane writeback.
  - Correctness tightly coupled to indexed table format.
- **Study notes:** Good exemplar of AVX-512 lane-mask control + mixed fast/slow path structure.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf4_core-sse2.S`

- **Purpose:** SSE2 wrapper naming 4-lane vector `tanhf` entry.
- **Important symbols/config:** `#define _ZGVbN4v_tanhf _ZGVbN4v_tanhf_sse2`, include `../svml_s_tanhf4_core.S`.
- **Dependencies:** Shared core include and symbol remap.
- **Integration role:** ISA-specific wrapper layer.
- **Risks:** Minimal; mostly preprocessor/linkage correctness.
- **Study notes:** Mirrors other wrapper-only files.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf4_core.c`

- **Purpose:** IFUNC resolver glue for 4-lane vector `tanhf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN4v_tanhf`, `ifunc-mathvec-sse4_1.h`, `libc_ifunc_redirected`, hidden alias under `SHARED`.
- **Dependencies:** glibc IFUNC machinery + SSE4.1 selector policy.
- **Integration role:** Runtime CPU dispatch for 128-bit vector variant.
- **Risks:** Wrong selector policy can route older CPUs incorrectly.
- **Study notes:** Same template as AVX2/AVX512 `*_core.c` files.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf4_core_sse4.S`

- **Purpose:** SSE4 4-lane `tanhf` implementation with lookup-table polynomial evaluation in mixed SP/DP arithmetic.
- **Important symbols/config:**
  - Entry: `_ZGVbN4v_tanhf_sse4`.
  - Uses `TANHF_DATA(...)` offsets from shared rodata (`svml_s_tanhf_rodata.S` with `ONLY_DECL_OFFSET`).
  - Index extraction via integer ops (`psubd/pmaxsd/pminsd/psrld`) and scalar GPR table addressing.
  - Special-lane mask via `pcmpgtd` against `_iExpMask`, fallback loop calls `tanhf@PLT`.
- **Dependencies:** `sysdep.h`, shared tanhf table layout, scalar `tanhf`.
- **Integration role:** Main non-AVX path for 4-wide vector ABI.
- **Risks/quirks:**
  - Frequent GPR extraction/table loads can be sensitive to microarchitectural latency.
  - Slow-path stack layout/callee-save handling is hand-written.
- **Study notes:** Compare with AVX2 kernel to see same math model with narrower SIMD and more scalar lane indexing.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf8_core-sse.S`

- **Purpose:** SSE wrapper binding symbol for 8-lane `tanhf`.
- **Important symbols/config:** `#define _ZGVdN8v_tanhf _ZGVdN8v_tanhf_sse_wrapper`, includes `../svml_s_tanhf8_core.S`.
- **Dependencies:** Shared core include.
- **Integration role:** Alternate ISA wrapper for 8-wide ABI symbol.
- **Risks:** Primarily symbol naming/inclusion consistency.
- **Study notes:** No algorithm logic here.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf8_core.c`

- **Purpose:** IFUNC resolver glue for 8-lane vector `tanhf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN8v_tanhf`, `ifunc-mathvec-avx2.h`, `libc_ifunc_redirected`, hidden shared alias.
- **Dependencies:** glibc IFUNC and AVX2 selector header.
- **Integration role:** Runtime dispatch between 8-lane implementations.
- **Risks:** Selector assumptions vs build baseline.
- **Study notes:** Dispatch scaffold identical pattern across vector widths.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf8_core_avx2.S`

- **Purpose:** AVX2 8-lane `tanhf` kernel (`_ZGVdN8v_tanhf_avx2`) using lookup-table coefficients and Horner-like evaluation.
- **Important symbols/config:**
  - Includes shared rodata file directly (`svml_s_tanhf_rodata.S`).
  - Index pipeline: mask exponent/mantissa, clamp, shift to table offsets.
  - Heavy use of manual lane-to-GPR extraction + memory loads instead of wide permutes.
  - Special masks (`vpcmpgtd` vs `_iExpMask`) trigger scalar `tanhf@PLT` per marked lane.
- **Dependencies:** `sysdep.h`, AVX2/FMA, shared lookup table layout, scalar `tanhf`.
- **Integration role:** Primary 256-bit tanhf backend selected by IFUNC.
- **Risks/quirks:**
  - Hand-optimized load strategy depends on specific bottleneck assumptions (comment references p5 pressure).
  - Complex register choreography increases maintenance risk.
  - Special-lane loop uses bit-scan/clear sequence; correctness depends on mask semantics.
- **Study notes:** Good case study in trading SIMD permutes for scalar address generation.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanhf_rodata.S`

- **Purpose:** Shared constants and lookup table for AVX2/SSE4 tanhf implementations.
- **Important symbols/config:**
  - Offset macros: `_iExpMantMask`, `_iMinIdxOfsMask`, `_iMaxIdxMask`, `_sAbsMask`, `_iExpMask`, `_lookupTable`.
  - Data object `__svml_stanh_data_internal_avx2` includes control masks + dense polynomial table (`_lookupTable[(134*4)][2]`).
  - `ONLY_DECL_OFFSET` mode allows consumers to import only macro offsets without emitting data.
- **Dependencies:** Consumed by `svml_s_tanhf4_core_sse4.S` and `svml_s_tanhf8_core_avx2.S`.
- **Integration role:** Central data contract for table-driven tanhf kernels.
- **Risks:**
  - Table/order mismatch with kernel expectations causes silent numerical corruption.
  - Huge static table size affects I-cache/D-cache cold behavior.
- **Study notes:** Validate table stride/slot mapping against load offsets in both kernels.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/w_exp.c`

- **Purpose:** Chooses ISA-specific `w_exp` wrapper source at compile time.
- **Important symbols/config:** `MINIMUM_X86_ISA_LEVEL >= AVX2_X86_ISA_LEVEL` selects `sysdeps/ieee754/dbl-64/w_exp.c`, else generic `sysdeps/../math/w_exp.c`.
- **Dependencies:** `sysdeps/x86/isa-level.h`, underlying selected wrapper source.
- **Integration role:** Build-time multiarch source selection rather than runtime dispatch.
- **Risks:** Baseline ISA config changes behavior/ABI path unexpectedly during distribution builds.
- **Study notes:** Same pattern appears in `w_log.c` and `w_pow.c`.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/w_log.c`

- **Purpose:** Compile-time selector for `w_log` wrapper implementation by minimum ISA level.
- **Important symbols/config:** AVX2-level gate identical to `w_exp.c`.
- **Dependencies:** `isa-level.h`, ieee754 or generic wrapper source.
- **Integration role:** Keeps optimized dbl-64 path when AVX2 baseline is guaranteed.
- **Risks:** Divergent behavior between AVX2-baseline and legacy builds.
- **Study notes:** Minimal glue file; inspect selected included file for actual logic.

---

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/w_pow.c`

- **Purpose:** Compile-time selector for `w_pow` wrapper implementation by minimum ISA level.
- **Important symbols/config:** Same AVX2 conditional inclusion pattern.
- **Dependencies:** `isa-level.h`, ieee754 dbl-64 wrapper or generic `math/w_pow.c`.
- **Integration role:** Multiarch build plumbing for scalar `pow` wrapper.
- **Risks:** Configuration-dependent source inclusion may complicate reproducibility/debugging across targets.
- **Study notes:** Trio (`w_exp/w_log/w_pow`) should be audited together for consistent ISA gating.

