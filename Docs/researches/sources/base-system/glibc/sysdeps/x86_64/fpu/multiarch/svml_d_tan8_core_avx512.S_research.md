# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan8_core_avx512.S

Source group: `group-003246-13bbcd98c3da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan8_core_avx512.S`
- **Purpose:** AVX-512/SKX 8-lane `double` `tan` kernel (`_ZGVeN8v_tan_skx`) with high-accuracy argument reduction and vector polynomial/table evaluation.
- **Important symbols/config:**  
  - Entry point: `_ZGVeN8v_tan_skx`.  
  - Main constants table: `__svml_dtan_data_internal` (offset macros like `_dInvPI_uisa`, `Th_tbl_uisa`, `_dPC*`, `_dReductionRangeVal`).  
  - Large-argument reduction table: `__svml_dtan_reduction_data_internal` (2048 entries, hi/med/lo chunks).  
  - Auxiliary literals `.FLT_16..34` drive bit-math reduction pipeline.
- **Dependencies:** `sysdep.h`; AVX-512+FMA instructions; scalar fallback `tan@PLT` for flagged lanes.
- **Integration role:** Performance backend for vector math ABI symbol, intended to be selected by multiarch dispatch in surrounding SVML/glibc machinery.
- **Risks / caveats:**  
  - Very complex control/data flow (main path, auxiliary large-arg path, special-lane scalar path).  
  - Manual CFI/stack discipline plus mask-bit lane loops increase maintenance risk.  
  - Source comment explicitly notes denorm handling concern in one significand step (“adding integer bit is wrong for denorms”), worth auditing.
- **Study notes:**  
  - Main path: reduce to small `R`, combine `tan(x0)` table + polynomial `tan(R)`, then reciprocal/NR-based quotient refinement.  
  - Auxiliary path: multi-precision integer-style reduction for very large inputs, then merged back to main evaluation.  
  - Special values processed lane-by-lane via scalar `tan`.

---

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh2_core-sse2.S`
- **Purpose:** Thin SSE2 wrapper for 2-lane vector `tanh`.
- **Important symbols/config:** `#define _ZGVbN2v_tanh _ZGVbN2v_tanh_sse2`, then includes shared core `../svml_d_tanh2_core.S`.
- **Dependencies:** Shared core assembly file provides implementation details.
- **Integration role:** Symbol-binding shim so the same core can be built under SSE2-specific exported name.
- **Risks:** Minimal locally; correctness/perf risks live in included core file.

---

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh2_core.c`
- **Purpose:** IFUNC dispatcher unit for 2-lane `tanh`.
- **Important symbols/config:**  
  - `SYMBOL_NAME` = `_ZGVbN2v_tanh`.  
  - Includes `ifunc-mathvec-sse4_1.h`.  
  - `libc_ifunc_redirected(...)` sets resolver-selected implementation.  
  - `__hidden_ver1` emits hidden alias in shared builds.
- **Dependencies:** glibc IFUNC framework/macros and resolver logic from included header.
- **Integration role:** Runtime CPU-feature selection front door for the vector symbol.
- **Risks:** Dispatch/header mismatch could select wrong backend; hidden alias behavior matters for internal calls/PLT avoidance.

---

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh2_core_sse4.S`
- **Purpose:** SSE4 2-lane `double` `tanh` implementation (`_ZGVbN2v_tanh_sse4`) using interval-indexed polynomial approximation on `|x|`, then reapplying sign.
- **Important symbols/config:**  
  - Data table: `__svml_dtanh_data_internal` with many per-interval polynomial coefficients (`P0..P10` split with hi/lo in places), plus `A/B` reduction terms.  
  - Masks/offsets: `_dbSignMask`, `_dbAbsMask`, `_iExpMantMask`, `_iExpMask`, `_iMinIdxOfsMask`, `_iMaxIdxMask`.  
  - Special branch uses per-lane mask and scalar `tanh@PLT`.
- **Dependencies:** `sysdep.h`; scalar `tanh@PLT`; SSE4 instruction set.
- **Integration role:** Fast vector backend likely chosen by the IFUNC selector in `svml_d_tanh2_core.c`.
- **Risks / caveats:**  
  - Table indexing/clamping is bit-level and fragile.  
  - Special-lane scalar loop has ABI/stack sensitivity.  
  - Large static coefficient table impacts code/data footprint and reviewability.
- **Study notes:**  
  - Index derived from exponent/mantissa bits; gather-like manual loads build lane-local polynomial state.  
  - Horner-style polynomial evaluation dominates main path.  
  - Saturation interval encoded directly in table (`PH0=1`, zeroed higher terms).

---

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh4_core-sse.S`
- **Purpose:** Thin SSE wrapper for 4-lane vector `tanh`.
- **Important symbols/config:** `#define _ZGVdN4v_tanh _ZGVdN4v_tanh_sse_wrapper`, then includes `../svml_d_tanh4_core.S`.
- **Dependencies:** Shared 4-lane core assembly.
- **Integration role:** Symbol remap layer for SSE-named wrapper entry.
- **Risks:** Minimal in this file; behavior inherited from included core.

---

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh4_core.c`
- **Purpose:** IFUNC dispatch unit for 4-lane vector `tanh`.
- **Important symbols/config:**  
  - `SYMBOL_NAME` = `_ZGVdN4v_tanh`.  
  - Includes `ifunc-mathvec-avx2.h` (resolver policy tied to AVX2-capable paths).  
  - `libc_ifunc_redirected(...)` + shared-build hidden alias via `__hidden_ver1`.
- **Dependencies:** glibc IFUNC infrastructure and AVX2-oriented resolver header.
- **Integration role:** Runtime implementation selection and symbol indirection for 4-lane ABI entry.
- **Risks:** Dispatch policy/header must stay consistent with available backend objects to avoid unresolved/incorrect target selection.

