# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh8_core_avx512.S

Source group: `group-003238-0e68f6f35f0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atan4_core_avx2.S`
- **Purpose:** AVX2 4-lane double `atan` kernel (`_ZGVdN4v_atan_avx2`), using piecewise argument reduction + polynomial.
- **Key symbols/config:** Table offsets (`Tbl_H/Tbl_L`, `Shifter`, `MaxThreshold`, `Pi2`, `coeff`), local mask `.FLT_11`; internal table `__svml_datan_data_internal_avx512`.
- **Dependencies:** `sysdep.h`; ABI vector symbol naming; no helper C code in fast path.
- **Integration role:** Concrete AVX2 implementation used by multiarch dispatch path for 4xFP64 vector `atan`.
- **Risks / study notes:** Manual lane-wise table gather via GPR extracts is fragile and slower than true vector gather; threshold/saturation and sign-reapply logic are critical for large inputs and special values.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atan8_core-avx2.S`
- **Purpose:** AVX2 wrapper glue for 8-lane `atan`.
- **Key symbols/config:** `#define _ZGVeN8v_atan _ZGVeN8v_atan_avx2_wrapper`, then includes shared core `../svml_d_atan8_core.S`.
- **Dependencies:** Shared core source file and macro-based symbol renaming.
- **Integration role:** Binds AVX2 wrapper symbol into the generic 8-lane core template.
- **Risks / study notes:** Behavior is inherited from included core; wrapper name consistency is the main maintenance point.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atan8_core.c`
- **Purpose:** IFUNC resolver front-end for 8-lane vector `atan`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_atan`, `libc_ifunc_redirected`, hidden alias in shared builds.
- **Dependencies:** `ifunc-mathvec-avx512-skx.h` selector machinery.
- **Integration role:** Chooses best implementation at runtime (e.g., AVX-512 vs fallback).
- **Risks / study notes:** Dispatch correctness depends on selector header and symbol/version wiring.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atan8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `atan` kernel (`_ZGVeN8v_atan_skx`) with piecewise reduction and polynomial approximation.
- **Key symbols/config:** Offsets for `Shifter`, `MaxThreshold`, `dIndexMed`, `Tbl_H`, `Pi2`, `coeff_1..6`, plus `.FLT_10`.
- **Dependencies:** `sysdep.h`; AVX-512 instructions (`vreducepd`, `vpermt2pd`, mask blends).
- **Integration role:** High-throughput SKX-targeted backend for IFUNC-selected `_ZGVeN8v_atan`.
- **Risks / study notes:** Complex reduction/gather path is sensitive to table alignment and index math; large-argument path forcing `Pi/2` must stay bit-exact with scalar semantics.

---

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane `atanh`.
- **Key symbols/config:** Defines `_ZGVbN2v_atanh` as `_ZGVbN2v_atanh_sse2`; includes shared core.
- **Dependencies:** `../svml_d_atanh2_core.S`.
- **Integration role:** Exposes SSE2-named entrypoint using shared logic.
- **Risks / study notes:** Thin alias layer; symbol mismatch is primary risk.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh2_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane `atanh`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_atanh`, hidden symbol export in shared mode.
- **Dependencies:** `ifunc-mathvec-sse4_1.h`.
- **Integration role:** Runtime selection among CPU-specific variants.
- **Risks / study notes:** Correctness is mostly in resolver/header; this file is dispatch glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh2_core_sse4.S`
- **Purpose:** SSE4 2-lane `atanh` kernel via `0.5*log((1+x)/(1-x))` with log1p-style reduction.
- **Key symbols/config:** Large constant block `__svml_datanh_data_internal` (`Log_HA_table`, `Log_LA_table`, `poly_coeff`, masks, thresholds).
- **Dependencies:** `sysdep.h`, scalar `atanh@PLT` fallback for exceptional lanes.
- **Integration role:** Main SSE4 fast path for `_ZGVbN2v_atanh`.
- **Risks / study notes:** Very large lookup tables and bit-manipulated indexing increase maintenance risk; scalar callout path is correctness-critical for NaN/|x|>=1/INF.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `atanh`.
- **Key symbols/config:** `_ZGVdN4v_atanh -> _ZGVdN4v_atanh_sse_wrapper`; includes shared 4-lane core.
- **Dependencies:** `../svml_d_atanh4_core.S`.
- **Integration role:** Connects SSE-named interface to common implementation.
- **Risks / study notes:** Wrapper-only; relies on included core and dispatcher.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh4_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane `atanh`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN4v_atanh`, `libc_ifunc_redirected`.
- **Dependencies:** `ifunc-mathvec-avx2.h`.
- **Integration role:** Picks AVX2-capable backend when available.
- **Risks / study notes:** Dispatch/header consistency is the key concern.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh4_core_avx2.S`
- **Purpose:** AVX2 4-lane `atanh` kernel with reciprocal-assisted reduction and polynomial/log-table reconstruction.
- **Key symbols/config:** `Table_Lookup_Bias`, table offsets (`Log_HA_table`, `Log_LA_table`, coeff/masks/thresholds), special-lane mask via `vmovmskpd`.
- **Dependencies:** `sysdep.h`; scalar `atanh@PLT` for exceptional lanes.
- **Integration role:** Primary AVX2 implementation for `_ZGVdN4v_atanh`.
- **Risks / study notes:** Manual scalar table loads per lane and mixed FP/int bit tricks are fragile; must preserve signed-zero behavior (`atanh(-0)` handling is explicit).

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `atanh`.
- **Key symbols/config:** `_ZGVeN8v_atanh -> _ZGVeN8v_atanh_avx2_wrapper`; includes shared core.
- **Dependencies:** `../svml_d_atanh8_core.S`.
- **Integration role:** Symbol-level bridge to shared 8-lane atanh core.
- **Risks / study notes:** Wrapper integrity only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane `atanh`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_atanh`, hidden alias for shared builds.
- **Dependencies:** `ifunc-mathvec-avx512-skx.h`.
- **Integration role:** Routes to AVX-512 SKX or other implementation.
- **Risks / study notes:** Selection policy lives in included IFUNC header.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atanh8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `atanh` kernel using `log((1+x)/(1-x))/2` with compact permute-friendly log tables.
- **Key symbols/config:** `Log_tbl_H/L`, `RcpBitMask`, `AddB5`, polynomial coeffs `poly_coeff0..8`, `Half`, `L2H/L2L`.
- **Dependencies:** `sysdep.h`; scalar `atanh@PLT` fallback for masked exceptional lanes.
- **Integration role:** High-end SKX implementation targeted by IFUNC.
- **Risks / study notes:** Table quantization and rounded reciprocal strategy trade precision for speed; verify edge handling for |x|>=1 and NaNs.

---

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane `cbrt`.
- **Key symbols/config:** `_ZGVbN2v_cbrt -> _ZGVbN2v_cbrt_sse2`; includes shared core.
- **Dependencies:** `../svml_d_cbrt2_core.S`.
- **Integration role:** Exposes SSE2 ABI symbol.
- **Risks / study notes:** Thin wrapper; logic in shared core.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt2_core.c`
- **Purpose:** IFUNC dispatch for 2-lane `cbrt`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_cbrt`; hidden alias wiring.
- **Dependencies:** `ifunc-mathvec-sse4_1.h`.
- **Integration role:** Runtime CPU-feature-based backend selection.
- **Risks / study notes:** Mostly symbol/dispatch plumbing.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt2_core_sse4.S`
- **Purpose:** SSE4 2-lane `cbrt` kernel via exponent decomposition (`x=2^(3k+j)*m`), reciprocal table, and polynomial correction.
- **Key symbols/config:** `__svml_dcbrt_data_internal` with `_dRcp`, `_dCbrtHiLo`, `_dA1.._dA7`, exponent/index masks.
- **Dependencies:** `sysdep.h`; scalar `cbrt@PLT` fallback for denormals/special lanes.
- **Integration role:** Main SSE4 fast path for `_ZGVbN2v_cbrt`.
- **Risks / study notes:** Heavy integer/bitfield exponent logic; table-index correctness is crucial and easy to regress.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `cbrt`.
- **Key symbols/config:** `_ZGVdN4v_cbrt -> _ZGVdN4v_cbrt_sse_wrapper`; includes shared core.
- **Dependencies:** `../svml_d_cbrt4_core.S`.
- **Integration role:** Hook for SSE symbol naming.
- **Risks / study notes:** Wrapper-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt4_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane `cbrt`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN4v_cbrt`, `libc_ifunc_redirected`.
- **Dependencies:** `ifunc-mathvec-avx2.h`.
- **Integration role:** Chooses AVX2 backend on capable CPUs.
- **Risks / study notes:** Dispatch correctness depends on resolver header.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt4_core_avx2.S`
- **Purpose:** AVX2 4-lane `cbrt` implementation using reciprocal and cbrt lookup tables plus polynomial refinement.
- **Key symbols/config:** `_dRcp`, `_dCbrtHiLo`, `_dA1.._dA7`, vector unpack helper constants `__VUNPACK_ODD_*`, masks/index constants.
- **Dependencies:** `sysdep.h`; scalar `cbrt@PLT` fallback for exceptional lanes.
- **Integration role:** AVX2 fast path for `_ZGVdN4v_cbrt`.
- **Risks / study notes:** Mix of vector+scalar gathers and custom unpack masks is brittle; special-case loop must preserve per-lane semantics.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `cbrt`.
- **Key symbols/config:** `_ZGVeN8v_cbrt -> _ZGVeN8v_cbrt_avx2_wrapper`; includes shared core.
- **Dependencies:** `../svml_d_cbrt8_core.S`.
- **Integration role:** Binds AVX2 wrapper symbol to common 8-lane cbrt core.
- **Risks / study notes:** Thin macro/include layer.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane `cbrt`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_cbrt`, hidden alias support.
- **Dependencies:** `ifunc-mathvec-avx512-skx.h`.
- **Integration role:** Selects AVX-512 SKX backend where available.
- **Risks / study notes:** Dispatcher-only logic.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cbrt8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `cbrt` kernel using mantissa/exponent split, exponent/3 decomposition, and polynomial.
- **Key symbols/config:** `etbl_H/L` for `2^(j/3)` factors, `cbrt_tbl_H`, `BiasL`, `OneThird`, `Bias3`, `poly_coeff1..10`.
- **Dependencies:** `sysdep.h`; no explicit scalar fallback path in shown body.
- **Integration role:** High-throughput SKX path for vector `cbrt`.
- **Risks / study notes:** Reliance on `vgetmant/vgetexp` and rounded reciprocal can be sensitive for subnormals/edge cases; branch-free result sign restore via `SZero` mask is key.

---

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane `cos`.
- **Key symbols/config:** `_ZGVbN2v_cos -> _ZGVbN2v_cos_sse2`; includes shared core.
- **Dependencies:** `../svml_d_cos2_core.S`.
- **Integration role:** Exposes SSE2 symbol.
- **Risks / study notes:** Wrapper layer only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos2_core.c`
- **Purpose:** IFUNC dispatch for 2-lane `cos`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_cos`.
- **Dependencies:** `ifunc-mathvec-sse4_1.h`.
- **Integration role:** Runtime multiarch selection.
- **Risks / study notes:** Mostly linkage/dispatch glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos2_core_sse4.S`
- **Purpose:** SSE4 2-lane `cos` kernel via reduction to `sin(x+pi/2)` and odd polynomial in reduced remainder.
- **Key symbols/config:** Uses `svml_d_trig_data.h` constants (`__dHalfPI`, `__dInvPI`, `__dPI1..4`, `__dC1..C7`, range masks).
- **Dependencies:** `sysdep.h`, trig data table, scalar `cos` callout for large/special lanes.
- **Integration role:** Main SSE4 implementation under IFUNC.
- **Risks / study notes:** Marked “low accuracy (<4 ulp)” path; argument reduction quality dominates error for large magnitudes.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `cos`.
- **Key symbols/config:** `_ZGVdN4v_cos -> _ZGVdN4v_cos_sse_wrapper`; includes shared core.
- **Dependencies:** `../svml_d_cos4_core.S`.
- **Integration role:** Symbol wrapper.
- **Risks / study notes:** Thin indirection file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos4_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane `cos`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN4v_cos`, hidden alias in shared builds.
- **Dependencies:** `ifunc-mathvec-avx2.h`.
- **Integration role:** Chooses AVX2 implementation when possible.
- **Risks / study notes:** Dispatch-level only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos4_core_avx2.S`
- **Purpose:** AVX2 4-lane `cos` kernel; same reduced-sin strategy as SSE4, with FMA range reduction/polynomial.
- **Key symbols/config:** `svml_d_trig_data.h` constants, `__dPI*_FMA`, `__dC*`, `__dRangeVal`; large-argument mask and scalar callouts.
- **Dependencies:** `sysdep.h`, trig constant block, scalar `cos` fallback.
- **Integration role:** Primary AVX2 backend for `_ZGVdN4v_cos`.
- **Risks / study notes:** Explicitly low-accuracy/perf-tuned path (<4 ulp); scalar fallback introduces divergence and overhead for extreme inputs.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `cos`.
- **Key symbols/config:** `_ZGVeN8v_cos -> _ZGVeN8v_cos_avx2_wrapper`; includes shared core.
- **Dependencies:** `../svml_d_cos8_core.S`.
- **Integration role:** AVX2 symbol bridge.
- **Risks / study notes:** Wrapper-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos8_core.c`
- **Purpose:** IFUNC dispatch for 8-lane `cos`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_cos`.
- **Dependencies:** `ifunc-mathvec-avx512.h`.
- **Integration role:** Selects AVX-512 family implementations.
- **Risks / study notes:** Resolver/header behavior drives runtime choice.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cos8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `cos` implementations for KNL and SKX (`_ZGVeN8v_cos_knl`, `_ZGVeN8v_cos_skx`), both low-accuracy/perf-oriented.
- **Key symbols/config:** Uses `svml_d_trig_data.h` and wrapper utilities; range reduction with `HalfPI/InvPI/RShifter`, polynomial `C1..C7`.
- **Dependencies:** `sysdep.h`, `svml_d_wrapper_impl.h`, scalar `cos` callout loops.
- **Integration role:** High-width vector backend chosen by IFUNC for AVX-512 targets.
- **Risks / study notes:** Two microarch-specific variants increase maintenance burden; masked special-lane handling and large stack frames are complexity hotspots.

---

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane `cosh`.
- **Key symbols/config:** `_ZGVbN2v_cosh -> _ZGVbN2v_cosh_sse2`; includes shared core.
- **Dependencies:** `../svml_d_cosh2_core.S`.
- **Integration role:** Exposes SSE2 entrypoint.
- **Risks / study notes:** Thin alias wrapper.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh2_core.c`
- **Purpose:** IFUNC dispatch file for 2-lane `cosh`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_cosh`, hidden alias in shared builds.
- **Dependencies:** `ifunc-mathvec-sse4_1.h`.
- **Integration role:** Selects best ISA implementation at runtime.
- **Risks / study notes:** Dispatch/linkage correctness is key.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh2_core_sse4.S`
- **Purpose:** SSE4 2-lane `cosh` kernel using `cosh(x)=(exp(x)+exp(-x))/2` with table-based exp decomposition.
- **Key symbols/config:** `__svml_dcosh_data_internal` (`_dbT`, `_dbInvLn2`, `_dbLn2hi/lo`, `_dbShifter`, `_dPC2..4`, masks/range constants).
- **Dependencies:** `sysdep.h`; scalar `cosh@PLT` fallback for out-of-domain/special lanes.
- **Integration role:** SSE4 fast path for `_ZGVbN2v_cosh`.
- **Risks / study notes:** Overflow-domain checks and exp-table indexing are critical; precision/overflow behavior near maximum range needs regression coverage.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `cosh`.
- **Key symbols/config:** `_ZGVdN4v_cosh -> _ZGVdN4v_cosh_sse_wrapper`; includes shared core.
- **Dependencies:** `../svml_d_cosh4_core.S`.
- **Integration role:** Symbol glue for 4-lane SSE variant.
- **Risks / study notes:** Minimal wrapper logic.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh4_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane `cosh`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN4v_cosh`, `libc_ifunc_redirected`, hidden alias.
- **Dependencies:** `ifunc-mathvec-avx2.h`.
- **Integration role:** Runtime route to AVX2-capable implementation.
- **Risks / study notes:** Primarily integration plumbing; validate symbol/version consistency across shared/static builds.

