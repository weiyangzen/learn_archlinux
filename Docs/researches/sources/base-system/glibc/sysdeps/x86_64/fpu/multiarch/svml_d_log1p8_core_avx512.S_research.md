# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p8_core_avx512.S

Source group: `group-003244-9a7b3d290f9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p4_core_avx2.S`
- **Purpose:** AVX2 4-lane double `log1p` kernel (`_ZGVdN4v_log1p_avx2`) with table-driven reduction and polynomial reconstruction.
- **Key symbols/config:** Large constant block `__svml_dlog1p_data_internal`; fixed offset macros (`Log_HA_table`, `poly_coeff`, `Bias*`, `L2`, etc.); `Table_Lookup_Bias`.
- **Dependencies/integration:** Includes `<sysdep.h>`; scalar fallback calls `log1p@PLT` per-lane for exceptional inputs; serves as multiarch backend for vector ABI symbol.
- **Risks/study notes:** Accuracy relies on reciprocal-approx + rounding sequence and exact tables; offset/table layout coupling is fragile; explicit sign reinjection handles `log1p(-0)`; special-value branch cost is lane-dependent.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p8_core-avx2.S`
- **Purpose:** Thin AVX2 wrapper for 8-lane `log1p`.
- **Key symbols/config:** Macro remaps `_ZGVeN8v_log1p` to `_ZGVeN8v_log1p_avx2_wrapper`.
- **Dependencies/integration:** `#include "../svml_d_log1p8_core.S"` pulls shared core; this file just selects symbol name/variant.
- **Risks/study notes:** Minimal logic; correctness depends entirely on included core and macro naming consistency.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p8_core.c`
- **Purpose:** IFUNC dispatch unit for 8-lane vector `log1p`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_log1p`; `libc_ifunc_redirected(...)`; hidden alias via `__hidden_ver1` in shared builds.
- **Dependencies/integration:** Includes `ifunc-mathvec-avx512-skx.h`; runtime CPU selection decides final implementation.
- **Risks/study notes:** Dispatch/header pairing must match available implementations and ABI symbol names.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log1p8_core_avx512.S`
- **Purpose:** AVX-512 (SKX) 8-lane `log1p` kernel (`_ZGVeN8v_log1p_skx`).
- **Key symbols/config:** `__svml_dlog1p_data_internal_avx512` with `Log_tbl`, `poly_coeff9..2`, `L2`, `C075`; uses `vgetmantpd`, `vgetexppd`, `vrcp14pd`, mask registers.
- **Dependencies/integration:** `<sysdep.h>`; scalar exception handling via `log1p@PLT` in per-lane loop.
- **Risks/study notes:** Heavy dependence on EVEX rounding/masking semantics; table permute/index path is performance-critical and easy to break.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log22_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane vector `log2`.
- **Key symbols/config:** Macro `#define _ZGVbN2v_log2 _ZGVbN2v_log2_sse2`.
- **Dependencies/integration:** Includes shared `../svml_d_log22_core.S`.
- **Risks/study notes:** Wrapper-only; risk is symbol wiring mismatch.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log22_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane `log2`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_log2`, `libc_ifunc_redirected`, hidden symbol aliasing.
- **Dependencies/integration:** `ifunc-mathvec-sse4_1.h` controls runtime selection.
- **Risks/study notes:** Dispatch policy must remain aligned with compiled SSE2/SSE4 variants.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log22_core_sse4.S`
- **Purpose:** SSE4 implementation of 2-lane `log2` (`_ZGVbN2v_log2_sse4`).
- **Key symbols/config:** Table object `__svml_dlog2_data_internal`, offset macros, polynomial coefficients, `.FLT_11` rounding helper.
- **Dependencies/integration:** `<sysdep.h>`; per-lane exceptional fallback to `log2@PLT`.
- **Risks/study notes:** Very table/bit-layout sensitive; subnormal/NaN/Inf paths handled via mask+scalar loop; maintaining coefficient/table coherence is critical.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log24_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane vector `log2`.
- **Key symbols/config:** `_ZGVdN4v_log2` remapped to `_ZGVdN4v_log2_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_d_log24_core.S`.
- **Risks/study notes:** Pure wrapper; depends on included core correctness.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log24_core.c`
- **Purpose:** IFUNC dispatch for 4-lane `log2`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN4v_log2`, hidden version plumbing.
- **Dependencies/integration:** `ifunc-mathvec-avx2.h`.
- **Risks/study notes:** CPU-feature gating must match available AVX2/SSE implementations.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log24_core_avx2.S`
- **Purpose:** AVX2 4-lane `log2` kernel (`_ZGVdN4v_log2_avx2`).
- **Key symbols/config:** `__svml_dlog2_data_internal` tables and offset macros (`Log_*`, `poly_coeff`, `Bias*`, etc.).
- **Dependencies/integration:** `<sysdep.h>`; scalar lane fallback to `log2@PLT` for out-of-range/special values.
- **Risks/study notes:** Numeric path relies on approximate reciprocal + table lookup; fragile index extraction and hand-unpacked lane addressing.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log28_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `log2`.
- **Key symbols/config:** `_ZGVeN8v_log2` mapped to `_ZGVeN8v_log2_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_d_log28_core.S`.
- **Risks/study notes:** Wrapper indirection only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log28_core.c`
- **Purpose:** IFUNC dispatch for 8-lane `log2`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_log2`; hidden shared alias.
- **Dependencies/integration:** `ifunc-mathvec-avx512-skx.h`.
- **Risks/study notes:** Dispatch must remain synchronized with AVX2 wrapper and AVX-512 core naming.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log28_core_avx512.S`
- **Purpose:** AVX-512 SKX 8-lane `log2` kernel (`_ZGVeN8v_log2_skx`).
- **Key symbols/config:** `__svml_dlog2_data_internal_avx512` (`Log_tbl`, `poly_coeff9..1`, `C075`); `vgetmantpd/vgetexppd/vrcp14pd`.
- **Dependencies/integration:** `<sysdep.h>`; exceptional lanes use scalar `log2@PLT`.
- **Risks/study notes:** `vfpclasspd`-based nonpositive detection is central for correctness; polynomial/table constants must stay numerically paired.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane natural `log`.
- **Key symbols/config:** `_ZGVbN2v_log` remapped to `_ZGVbN2v_log_sse2`.
- **Dependencies/integration:** Includes `../svml_d_log2_core.S`.
- **Risks/study notes:** Wrapper-level only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log2_core.c`
- **Purpose:** IFUNC dispatch for 2-lane natural `log`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_log`, `libc_ifunc_redirected`, hidden alias for shared libc.
- **Dependencies/integration:** `ifunc-mathvec-sse4_1.h`.
- **Risks/study notes:** Dispatch/header selection governs which ISA path is chosen.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log2_core_sse4.S`
- **Purpose:** SSE4 2-lane natural `log` implementation (`_ZGVbN2v_log_sse4`).
- **Key symbols/config:** Uses external data layout via `svml_d_log_data.h` (`_LogRcp_lookup`, `_poly_coeff_*`, `_Bias*`, etc.); `JUMPTARGET(log)` fallback.
- **Dependencies/integration:** `<sysdep.h>` + GOT access to `__svml_dlog_data`; integrates with SVML data headers rather than inline tables.
- **Risks/study notes:** Complex prologue/epilogue and manual per-lane fallback loop; correctness depends on shared data object ABI.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane natural `log`.
- **Key symbols/config:** `_ZGVdN4v_log` -> `_ZGVdN4v_log_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_d_log4_core.S`.
- **Risks/study notes:** Thin indirection file.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log4_core.c`
- **Purpose:** IFUNC dispatch for 4-lane natural `log`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN4v_log`; hidden version export for shared build.
- **Dependencies/integration:** `ifunc-mathvec-avx2.h`.
- **Risks/study notes:** Must track available AVX2/SSE backends.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log4_core_avx2.S`
- **Purpose:** AVX2 4-lane natural `log` kernel (`_ZGVdN4v_log_avx2`).
- **Key symbols/config:** Uses shared `svml_d_log_data.h`; vector gather from `_LogRcp_lookup`; polynomial `_poly_coeff_1..4`; `_L2`.
- **Dependencies/integration:** `<sysdep.h>`, `JUMPTARGET(log)` scalar fallback with saved YMM state and `vzeroupper`.
- **Risks/study notes:** Large stack frame and state spill logic are maintenance hotspots; fallback path is expensive but necessary for exceptional lanes.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane natural `log`.
- **Key symbols/config:** `_ZGVeN8v_log` -> `_ZGVeN8v_log_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_d_log8_core.S`.
- **Risks/study notes:** Wrapper only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane natural `log`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_log`; hidden aliasing in shared builds.
- **Dependencies/integration:** `ifunc-mathvec-avx512.h`.
- **Risks/study notes:** Must coordinate with dual AVX-512 entries (KNL/SKX) in implementation file.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_log8_core_avx512.S`
- **Purpose:** AVX-512 natural `log` kernels for both KNL and SKX (`_ZGVeN8v_log_knl`, `_ZGVeN8v_log_skx`).
- **Key symbols/config:** Shared SVML data (`svml_d_log_data.h`), wrapper helpers (`svml_d_wrapper_impl.h`), large polynomial/table path with gathers.
- **Dependencies/integration:** `<sysdep.h>`; per-lane scalar fallback to `log` through `JUMPTARGET(log)`.
- **Risks/study notes:** Two ISA-tuned algorithms in one file increase maintenance burden; KNL uses `vrcp28pd` while SKX uses `vrcp14pd`, so regression testing must cover both.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane vector `pow`.
- **Key symbols/config:** `_ZGVbN2vv_pow` remapped to `_ZGVbN2vv_pow_sse2`.
- **Dependencies/integration:** Includes `../svml_d_pow2_core.S`.
- **Risks/study notes:** No algorithm here; symbol wiring only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow2_core.c`
- **Purpose:** IFUNC dispatch for 2-lane vector `pow`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2vv_pow`; shared hidden alias.
- **Dependencies/integration:** `ifunc-mathvec-sse4_1.h`.
- **Risks/study notes:** Runtime selector correctness is essential because `pow` corner cases are extensive.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow2_core_sse4.S`
- **Purpose:** SSE4 2-lane `pow` implementation (`_ZGVbN2vv_pow_sse4`) using staged `log2` then `exp2`.
- **Key symbols/config:** Data from `svml_d_pow_data.h`; many masks/tables (`_iIndexMask`, reciprocal/log tables, `_cev_*` exp polynomial constants).
- **Dependencies/integration:** `<sysdep.h>`; special lanes delegated to scalar `pow` via `JUMPTARGET(pow)`.
- **Risks/study notes:** Very high algorithmic complexity and table dependence; corner-case behavior (domain/range, NaN/Inf/sign rules) is handled via bitmask logic + scalar fallback.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane vector `pow`.
- **Key symbols/config:** `_ZGVdN4vv_pow` -> `_ZGVdN4vv_pow_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_d_pow4_core.S`.
- **Risks/study notes:** Thin wrapper.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow4_core.c`
- **Purpose:** IFUNC dispatch for 4-lane vector `pow`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN4vv_pow`, hidden alias in shared libc.
- **Dependencies/integration:** `ifunc-mathvec-avx2.h`.
- **Risks/study notes:** Must align with AVX2 backend symbol availability.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow4_core_avx2.S`
- **Purpose:** AVX2 4-lane `pow` kernel (`_ZGVdN4vv_pow_avx2`) using log2-decompose + exp2-recompose approach.
- **Key symbols/config:** `svml_d_pow_data.h` tables/constants (`_iIndex*`, `_clv_*`, `_cev_*`, masks, lookup tables).
- **Dependencies/integration:** `<sysdep.h>`; scalar `pow` fallback per exceptional lane with `vzeroupper`.
- **Risks/study notes:** Large state-save path and mixed integer/fp bit manipulations are fragile; any constant/table mismatch can silently degrade accuracy.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane vector `pow`.
- **Key symbols/config:** `_ZGVeN8vv_pow` mapped to `_ZGVeN8vv_pow_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_d_pow8_core.S`.
- **Risks/study notes:** Wrapper-only file.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow8_core.c`
- **Purpose:** IFUNC dispatch for 8-lane vector `pow`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8vv_pow`; hidden shared alias.
- **Dependencies/integration:** `ifunc-mathvec-avx512.h`.
- **Risks/study notes:** Dispatch must correctly select among AVX2 wrapper and AVX-512 KNL/SKX cores.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_pow8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `pow` kernels for KNL and SKX (`_ZGVeN8vv_pow_knl`, `_ZGVeN8vv_pow_skx`).
- **Key symbols/config:** Uses `svml_d_pow_data.h` and `svml_d_wrapper_impl.h`; extensive multi-stage tables/polynomials for `log2` and `exp2` parts.
- **Dependencies/integration:** `<sysdep.h>`; scalar correction path calls `pow` for flagged lanes.
- **Risks/study notes:** Highest complexity in this group; dual-implementation divergence risk (KNL vs SKX), huge spill frames, and dense mask logic demand careful regression testing.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane vector `sin`.
- **Key symbols/config:** `_ZGVbN2v_sin` remapped to `_ZGVbN2v_sin_sse2`.
- **Dependencies/integration:** Includes `../svml_d_sin2_core.S`.
- **Risks/study notes:** No local algorithm logic.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_sin2_core.c`
- **Purpose:** IFUNC dispatch for 2-lane vector `sin`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_sin`; shared hidden alias via `__hidden_ver1`.
- **Dependencies/integration:** `ifunc-mathvec-sse4_1.h`.
- **Risks/study notes:** Standard multiarch dispatch glue; correctness mostly in selected backend implementations.

