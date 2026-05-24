# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot8_core_avx512.S

Source group: `group-003243-d0c6b9266ced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp28_core_avx512.S`
- **Purpose:** AVX-512/SKX 8-lane vector `exp2` kernel (`_ZGVeN8v_exp2_skx`) using range reduction, table lookup, polynomial correction, then exponent scaling.
- **Important symbols/config:** `__svml_dexp2_data_internal_avx512` table; offsets like `Frac_PowerD0`, `poly_coeff1..6`, `add_const`, `Threshold`, `_lIndexMask`; special-lane mask via `vcmppd` + `kmovw`.
- **Dependencies:** `sysdep.h`, SVML ABI symbol naming, scalar fallback `exp2@PLT` for exceptional lanes.
- **Integration role:** High-throughput vector path for normal inputs; lane-by-lane scalar recovery loop preserves correctness for NaN/Inf/out-of-range cases.
- **Risks/study notes:** Accuracy depends on coefficient/table consistency and `vreducepd` semantics; stack save/restore + CFI complexity is high; fallback path is branchy and may dominate for hostile inputs.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp2_core-sse2.S`
- **Purpose:** SSE2 wrapper name mapping for 2-lane vector `exp`.
- **Important symbols/config:** `#define _ZGVbN2v_exp _ZGVbN2v_exp_sse2`, then includes shared core `../svml_d_exp2_core.S`.
- **Dependencies:** Preprocessor aliasing + common core file.
- **Integration role:** Provides SSE2-targeted symbol without duplicating algorithm source.
- **Risks/study notes:** Behavior entirely inherited from included core; check macro symbol collisions during build.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp2_core.c`
- **Purpose:** IFUNC front for 2-lane vector `exp` symbol.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN2v_exp`, `ifunc-mathvec-sse4_1.h`, `libc_ifunc_redirected`, optional hidden alias under `SHARED`.
- **Dependencies:** glibc IFUNC infrastructure/macros.
- **Integration role:** Runtime CPU dispatch to best implementation while preserving exported ABI.
- **Risks/study notes:** Resolver/header mismatch can silently pick wrong backend.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp2_core_sse4.S`
- **Purpose:** SSE4 2-lane vector `exp` implementation (`_ZGVbN2v_exp_sse4`) with ln2-based decomposition and polynomial approximation.
- **Important symbols/config:** Loads `__svml_dexp_data`; computes `N`, reduced `r`, table index (`__lIndexMask`), polynomial (`__dPC*`), exponent scaling by integer exponent-bit manipulation.
- **Dependencies:** `sysdep.h`, `svml_d_exp_data.h`, scalar fallback `JUMPTARGET(exp)` for flagged lanes.
- **Integration role:** Main fast path for SSE4-capable CPUs in 2-lane ABI.
- **Risks/study notes:** Mix of FP/int bit tricks is fragile; fallback loop handles exceptional lanes but adds overhead.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp4_core-sse.S`
- **Purpose:** SSE wrapper mapping for 4-lane vector `exp`.
- **Important symbols/config:** Defines `_ZGVdN4v_exp` as `_ZGVdN4v_exp_sse_wrapper`, includes shared `../svml_d_exp4_core.S`.
- **Dependencies:** Include-time code reuse.
- **Integration role:** Compatibility/front alias layer for vector-length-4 ABI.
- **Risks/study notes:** Wrapper correctness depends on included core symbol contracts.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp4_core.c`
- **Purpose:** IFUNC dispatch unit for 4-lane vector `exp`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN4v_exp`, `ifunc-mathvec-avx2.h`, hidden alias in shared builds.
- **Dependencies:** glibc IFUNC macros and AVX2 selector header.
- **Integration role:** Chooses AVX2-or-fallback implementation at load/runtime.
- **Risks/study notes:** Selector/header drift affects performance and possibly correctness routing.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp4_core_avx2.S`
- **Purpose:** AVX2 4-lane vector `exp` kernel (`_ZGVdN4v_exp_avx2`).
- **Important symbols/config:** `__svml_dexp_data` constants, FMA reduction/polynomial, `vgatherqpd` table fetch, exponent insertion via `vpaddq`; range mask in `ecx`.
- **Dependencies:** `sysdep.h`, `svml_d_exp_data.h`, scalar `JUMPTARGET(exp)` fallback.
- **Integration role:** Performance path for AVX2 CPUs for N=4 ABI.
- **Risks/study notes:** Gather latency and fallback overhead on exceptional lanes; careful `vzeroupper` placement needed for mixed-width calls.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp8_core-avx2.S`
- **Purpose:** AVX2 wrapper mapping for 8-lane vector `exp`.
- **Important symbols/config:** Defines `_ZGVeN8v_exp` to `_ZGVeN8v_exp_avx2_wrapper`, includes shared core.
- **Dependencies:** Included common source.
- **Integration role:** Exposes AVX2 wrapper variant for N=8 ABI.
- **Risks/study notes:** Mostly indirection; inspect included core for behavior.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane vector `exp`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVeN8v_exp`, `ifunc-mathvec-avx512.h`, hidden alias for shared libc.
- **Dependencies:** AVX-512 selector header and IFUNC runtime.
- **Integration role:** Routes to AVX-512 backend (or wrapper fallback).
- **Risks/study notes:** CPU-feature gating must align with available backends (`knl/skx` etc.).

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `exp` with two entry points (`_knl`, `_skx`), both using table+poly+scaling and lane fallback.
- **Important symbols/config:** Shared `__svml_dexp_data`; differs in gather/index/mask handling between KNL/SKX paths; large register spill areas for fallback calls.
- **Dependencies:** `sysdep.h`, `svml_d_exp_data.h`, `svml_d_wrapper_impl.h`, scalar `JUMPTARGET(exp)`.
- **Integration role:** Top-performance backend for AVX-512 CPUs with microarch-specific tuning.
- **Risks/study notes:** Very complex control flow and CFI state; verify both entries stay numerically aligned.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm12_core-sse2.S`
- **Purpose:** SSE2 wrapper mapping for 2-lane vector `expm1`.
- **Important symbols/config:** Defines `_ZGVbN2v_expm1` alias and includes shared `../svml_d_expm12_core.S`.
- **Dependencies:** Common included core.
- **Integration role:** Symbol-level backend exposure for SSE2 builds.
- **Risks/study notes:** Minimal local logic; core file governs behavior.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm12_core.c`
- **Purpose:** IFUNC front for 2-lane `expm1`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN2v_expm1`, `ifunc-mathvec-sse4_1.h`, hidden alias in shared mode.
- **Dependencies:** IFUNC resolver macros.
- **Integration role:** Runtime dispatch across multiarch `expm1` implementations.
- **Risks/study notes:** Resolver/backend skew can reduce capability usage.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm12_core_sse4.S`
- **Purpose:** SSE4 2-lane vector `expm1` with high/low split reconstruction (`exp(x)-1` accurately near zero).
- **Important symbols/config:** `__svml_dexpm1_data_internal` large HA table, polynomial coefficients, masks (`IndexMask`, `ExpMask`, `Threshold`, etc.); scalar fallback `expm1@PLT`.
- **Dependencies:** `sysdep.h`, embedded lookup tables.
- **Integration role:** Numerically careful `expm1` fast path for SSE4.
- **Risks/study notes:** Near-zero cancellation sensitivity; table/index and bit-masks must stay synchronized.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm14_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `expm1`.
- **Important symbols/config:** Defines `_ZGVdN4v_expm1` as `_sse_wrapper`, includes shared core.
- **Dependencies:** Include-based code reuse.
- **Integration role:** ABI-facing wrapper variant.
- **Risks/study notes:** Wrapper-only file; ensure included core exports expected symbol.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm14_core.c`
- **Purpose:** IFUNC dispatch unit for 4-lane `expm1`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN4v_expm1`, `ifunc-mathvec-avx2.h`.
- **Dependencies:** glibc IFUNC framework.
- **Integration role:** Selects AVX2-class implementation for N=4.
- **Risks/study notes:** Mostly dispatch glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm14_core_avx2.S`
- **Purpose:** AVX2 4-lane `expm1` core with table-based `2^(N/2^k)` and polynomial residual.
- **Important symbols/config:** `__svml_dexpm1_data_internal`, offsets for `Log2e/L2H/L2L/ExpAddConst/...`, packed table loads per lane; fallback `expm1@PLT`.
- **Dependencies:** `sysdep.h`, AVX2/FMA, scalar libm fallback.
- **Integration role:** Main AVX2 backend for N=4 `expm1`.
- **Risks/study notes:** Manual lane table gather via scalar index extraction is brittle; exceptional-lane loop can be expensive.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm18_core-avx2.S`
- **Purpose:** AVX2 wrapper mapping for 8-lane `expm1`.
- **Important symbols/config:** Defines `_ZGVeN8v_expm1` to AVX2 wrapper symbol, includes shared core.
- **Dependencies:** Shared source include.
- **Integration role:** Lower-tier fallback/backend entry for N=8.
- **Risks/study notes:** Logic is in included core.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm18_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane `expm1`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVeN8v_expm1`, `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** AVX-512-SKX selector macros.
- **Integration role:** Dispatches to AVX-512 SKX backend or compatible fallback.
- **Risks/study notes:** Feature gating must match implemented symbol set.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_expm18_core_avx512.S`
- **Purpose:** AVX-512/SKX 8-lane `expm1` kernel optimized for branch-free main path via `vscalefpd`.
- **Important symbols/config:** `__svml_dexpm1_data_internal_avx512` with `Exp_tbl_H/L`, `L2E`, `Shifter`, `EMask`, `ZThres`, `poly_coeff2..7`; special-mask via compare against `Threshold`.
- **Dependencies:** `sysdep.h`, scalar `expm1@PLT` fallback.
- **Integration role:** High-throughput AVX-512 `expm1` with robust special-case handling.
- **Risks/study notes:** Accuracy relies on reduced-argument masking (`EMask`) and multi-part reconstruction; verify edge behavior near overflow/underflow.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot2_core-sse2.S`
- **Purpose:** SSE2 wrapper mapping for 2-lane vector `hypot`.
- **Important symbols/config:** Alias `_ZGVbN2vv_hypot` to `_sse2`, include shared core.
- **Dependencies:** Included `../svml_d_hypot2_core.S`.
- **Integration role:** Symbol-level compatibility path.
- **Risks/study notes:** No local algorithm.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot2_core.c`
- **Purpose:** IFUNC dispatch glue for 2-lane `hypot`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN2vv_hypot`, `ifunc-mathvec-sse4_1.h`.
- **Dependencies:** glibc IFUNC runtime.
- **Integration role:** CPU-based backend selection.
- **Risks/study notes:** Standard multiarch wrapper concerns only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot2_core_sse4.S`
- **Purpose:** SSE4 2-lane `hypot` core using rsqrt approximation + polynomial refinement of `sqrt(x^2+y^2)`.
- **Important symbols/config:** Uses `_POLY_C1..C4`, `_dOne`, exponent boundaries `_LowBoundary/_HighBoundary`; scalar fallback `hypot@PLT`.
- **Dependencies:** `sysdep.h`, `__svml_dhypot_data_internal` constants.
- **Integration role:** Fast vector hypot with fallback for extreme exponents/special values.
- **Risks/study notes:** Approximation path sensitive to boundary mask quality; comments mention multiprecision branch but visible code is simplified path.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot4_core-sse.S`
- **Purpose:** SSE wrapper alias for 4-lane `hypot`.
- **Important symbols/config:** Maps `_ZGVdN4vv_hypot` to `_sse_wrapper`, includes shared core.
- **Dependencies:** Include mechanism.
- **Integration role:** ABI wrapper layer.
- **Risks/study notes:** No local computation.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot4_core.c`
- **Purpose:** IFUNC dispatch source for 4-lane `hypot`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN4vv_hypot`, `ifunc-mathvec-avx2.h`.
- **Dependencies:** IFUNC macros/headers.
- **Integration role:** Selects AVX2-capable backend.
- **Risks/study notes:** Dispatch-only file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot4_core_avx2.S`
- **Purpose:** AVX2 4-lane `hypot` implementation using rsqrt estimate and correction polynomial.
- **Important symbols/config:** `__svml_dhypot_data_internal`, boundary masks, `_POLY_C*`; fallback lane loop invokes `hypot@PLT`.
- **Dependencies:** `sysdep.h`, AVX2/FMA operations.
- **Integration role:** Primary 4-lane high-performance hypot backend.
- **Risks/study notes:** `vcvtpd2ps` + `vrsqrtps` precision tradeoff; extreme ranges diverted to scalar path.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot8_core-avx2.S`
- **Purpose:** AVX2 wrapper mapping for 8-lane `hypot`.
- **Important symbols/config:** Defines `_ZGVeN8vv_hypot` wrapper symbol and includes shared core.
- **Dependencies:** Shared included source.
- **Integration role:** Non-AVX512 backend exposure for N=8 ABI.
- **Risks/study notes:** Wrapper-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot8_core.c`
- **Purpose:** IFUNC dispatch for 8-lane `hypot`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVeN8vv_hypot`, `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** AVX-512 SKX resolver header.
- **Integration role:** Dispatch entry for widest vector hypot ABI.
- **Risks/study notes:** Dispatch correctness tied to resolver implementation.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_hypot8_core_avx512.S`
- **Purpose:** AVX-512/SKX 8-lane `hypot` kernel using exponent checks + `vrsqrt14pd` Newton-style refinement.
- **Important symbols/config:** Table fields `_dAbsMask`, `_lExpBound_uisa`, `_lExpBound`, `_dHalf`; mask from exponent range selects special-lane fallback.
- **Dependencies:** `sysdep.h`, scalar `hypot@PLT`.
- **Integration role:** Top-tier vector hypot backend for AVX-512.
- **Risks/study notes:** Correctness for extreme exponents hinges on bound masks; refinement sequence is concise but nontrivial to audit.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log102_core-sse2.S`
- **Purpose:** SSE2 wrapper mapping for 2-lane vector `log10`.
- **Important symbols/config:** `_ZGVbN2v_log10` -> `_sse2`, include shared core.
- **Dependencies:** Included `../svml_d_log102_core.S`.
- **Integration role:** SSE2 symbol exposure.
- **Risks/study notes:** Algorithm external to this file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log102_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane `log10`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN2v_log10`, `ifunc-mathvec-sse4_1.h`.
- **Dependencies:** glibc IFUNC macros.
- **Integration role:** Runtime backend selection.
- **Risks/study notes:** Dispatch glue only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log102_core_sse4.S`
- **Purpose:** SSE4 2-lane `log10` implementation using reciprocal-mantissa approximation + table log term + polynomial in residual.
- **Important symbols/config:** Large `__svml_dlog10_data_internal` tables (`Log_HA_table`, `Log_LA_table`), coeffs, masks (`ExpMask`, `MinNorm`, `MaxNorm`, `Bias*`, `L2`).
- **Dependencies:** `sysdep.h`, scalar fallback `log10@PLT` for flagged lanes.
- **Integration role:** Accurate vector log10 backend for SSE4 path.
- **Risks/study notes:** Table/index correctness is critical; range detection must cover zero/negative/subnormal/Inf/NaN reliably.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log104_core-sse.S`
- **Purpose:** SSE wrapper mapping for 4-lane `log10`.
- **Important symbols/config:** `_ZGVdN4v_log10` alias to `_sse_wrapper`, include shared core.
- **Dependencies:** include reuse.
- **Integration role:** ABI wrapper for 4-lane variant.
- **Risks/study notes:** No local math logic.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log104_core.c`
- **Purpose:** IFUNC dispatch for 4-lane `log10`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN4v_log10`, `ifunc-mathvec-avx2.h`.
- **Dependencies:** IFUNC infra.
- **Integration role:** Selects AVX2 backend for N=4.
- **Risks/study notes:** Dispatch-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log104_core_avx2.S`
- **Purpose:** AVX2 4-lane `log10` kernel with mantissa normalization, reciprocal approximation, table lookup, polynomial reconstruction.
- **Important symbols/config:** `__svml_dlog10_data_internal` + offsets; scalar lane extraction for table loads; fallback to `log10@PLT`.
- **Dependencies:** `sysdep.h`, AVX2/FMA, scalar libm.
- **Integration role:** Main AVX2 `log10` implementation for N=4 ABI.
- **Risks/study notes:** Scalarized table fetch path may cost latency; exceptional-lane fallback loop preserves correctness but hurts throughput on mixed data.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log108_core-avx2.S`
- **Purpose:** AVX2 wrapper mapping for 8-lane `log10`.
- **Important symbols/config:** `_ZGVeN8v_log10` -> `_avx2_wrapper`, include common core.
- **Dependencies:** shared include.
- **Integration role:** AVX2 fallback/compat path for N=8 interface.
- **Risks/study notes:** Wrapper only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log108_core.c`
- **Purpose:** IFUNC dispatch source for 8-lane `log10`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVeN8v_log10`, `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** AVX-512 SKX resolver support.
- **Integration role:** Chooses AVX-512 implementation.
- **Risks/study notes:** Standard resolver integration risk.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log108_core_avx512.S`
- **Purpose:** AVX-512/SKX 8-lane `log10` using `vgetmantpd`, reciprocal approximation, short table (`Log_tbl`), and high-order polynomial.
- **Important symbols/config:** `__svml_dlog10_data_internal_avx512`; coefficients `poly_coeff1..9`; `C075` exponent-correction threshold; input class detection via `vfpclasspd`.
- **Dependencies:** `sysdep.h`, scalar fallback `log10@PLT`.
- **Integration role:** Wide-vector optimized `log10` backend with compact tables.
- **Risks/study notes:** Accuracy hinges on reciprocal rounding strategy and `C075` correction; special-case mask must exactly match scalar semantics.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane vector `log1p`.
- **Important symbols/config:** `_ZGVbN2v_log1p` alias to `_sse2`; includes shared core.
- **Dependencies:** include-based reuse.
- **Integration role:** Exposes SSE2 symbol variant.
- **Risks/study notes:** No direct algorithm logic here.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p2_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane `log1p`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN2v_log1p`, `ifunc-mathvec-sse4_1.h`.
- **Dependencies:** IFUNC infrastructure.
- **Integration role:** Runtime selection among multiarch `log1p` implementations.
- **Risks/study notes:** Resolver/header consistency is key.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p2_core_sse4.S`
- **Purpose:** SSE4 2-lane `log1p` core; computes `1+x` as hi/lo parts, reciprocal/table reduction, polynomial correction, and sign-preserving `log1p(-0)`.
- **Important symbols/config:** `__svml_dlog1p_data_internal` with huge `Log_HA/LA` tables, coeffs, masks (`MinLog1p`, `XThreshold`, `XhMask`, `Bias*`, `ExpMask*`, `L2`).
- **Dependencies:** `sysdep.h`, scalar fallback `log1p@PLT`.
- **Integration role:** Numerically robust vector log1p backend for near-zero and general ranges.
- **Risks/study notes:** Domain boundary near `x=-1` and tiny-x handling are delicate; table bias/index coupling must remain exact.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p4_core-sse.S`
- **Purpose:** SSE wrapper mapping for 4-lane `log1p`.
- **Important symbols/config:** `_ZGVdN4v_log1p` alias to `_sse_wrapper`; includes `../svml_d_log1p4_core.S`.
- **Dependencies:** Include reuse.
- **Integration role:** Wrapper for N=4 ABI variant.
- **Risks/study notes:** Behavior lives in included core.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p4_core.c`
- **Purpose:** IFUNC dispatch for 4-lane `log1p`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN4v_log1p`, `ifunc-mathvec-avx2.h`, optional hidden alias.
- **Dependencies:** glibc IFUNC machinery.
- **Integration role:** Routes N=4 `log1p` calls to AVX2-capable backend.
- **Risks/study notes:** Dispatch glue only; correctness/perf mostly in selected assembly cores.

