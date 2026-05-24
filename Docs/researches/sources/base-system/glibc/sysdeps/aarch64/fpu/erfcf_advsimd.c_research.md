# Research: sources/base-system/glibc/sysdeps/aarch64/fpu/erfcf_advsimd.c

Source group: `group-002624-1aeed0f84d68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/aarch64/fpu/erf_data.c`
- **Purpose:** Defines `const struct v_erf_data __v_erf_data`, a lookup table for vector `erf` on AArch64.
- **Important symbols/config:** Table stores pairs `(erf(r), 2/sqrt(pi)*exp(-r^2))` for `r` on a `1/128` grid from `0` to `6` (`769` entries). Comments note indices `0` and `1` are not used by the algorithm.
- **Dependencies:** Includes `vecmath_config.h`; consumed by vector erf implementations (notably SVE code in this work item).
- **Integration role:** Supplies precomputed anchors for local series expansion around rounded `r`.
- **Risks:** Any mismatch between table layout and gather-index logic in compute kernels causes silent wrong results; this file is effectively data-coupled ABI for the kernels.
- **Study notes:** Treat as generated/reference data; verify only monotonic/endpoint behavior and index mapping, not individual literals manually.

## `sources/base-system/glibc/sysdeps/aarch64/fpu/erf_sve.c`
- **Purpose:** SVE double-precision vector `erf` kernel (`SV_NAME_D1(erf)`).
- **Important symbols/config:**  
  - `data.max = 5.9921875` (`6 - 1/128`), `data.shift = 0x1p45` for grid rounding.  
  - Uses degree-5-in-`d` local expansion around rounded `r` with preloaded `erfr`/`scale`.  
  - `SignMask` and final bitwise sign copy implement odd symmetry.
- **Dependencies:** `sv_math.h`; reads `__v_erf_data.tab[*].erf/scale`.
- **Integration role:** High-throughput SVE backend for libmvec vector erf entrypoints on AArch64.
- **Risks:** NaN/Inf behavior depends on predicate/select flow (`a_ge_max`, `a_lt_max`) and masked gathers; table/index assumptions must stay aligned with `erf_data.c`.
- **Study notes:** The key mechanism is “round to nearest `1/128`, lookup, then short correction polynomial”; the measured max error is documented as `2.29 ULP`.

## `sources/base-system/glibc/sysdeps/aarch64/fpu/erfc_advsimd.c`
- **Purpose:** Advanced SIMD (NEON) double-precision vector `erfc` kernel (`V_NAME_D1(erfc)`).
- **Important symbols/config:**  
  - Saturating-index scheme with `offset`/`Off` clamps to 3488-table domain (`r` up to `3487/128`).  
  - Uses table values scaled by `2^128`; rescales in final FMA using `table_scale` bit tricks.  
  - Polynomial includes terms through `d^10`; `p6..p10` are generated via recurrence (`Qi`, `Ri` constants `qr5..qr9`).
- **Dependencies:** `v_math.h`, `vecmath_config.h`, and `__v_erfc_data`.
- **Integration role:** Main NEON FP64 `erfc` vector backend with explicit handling of `erfc(-x)=2-erfc(x)`.
- **Risks:** Very tight coupling between table scaling, sign-bit manipulation, and final FMA; easy to break with “small” refactors. Saturating index math must exactly match table bounds.
- **Study notes:** Understand final `off`/`fac` construction first; it simultaneously applies sign symmetry and `2^-128` rescale.

## `sources/base-system/glibc/sysdeps/aarch64/fpu/erfc_data.c`
- **Purpose:** Defines `const struct v_erfc_data __v_erfc_data`, the FP64 vector `erfc` lookup table.
- **Important symbols/config:**  
  - Grid is `1/128` from `0` to about `27` (`3488` entries).  
  - Stores `(erfc(r), 2/sqrt(pi)*exp(-r^2))`, both pre-scaled by `2^128` to avoid subnormal-table values.
- **Dependencies:** `vecmath_config.h`; used by both AdvSIMD and SVE FP64 erfc kernels.
- **Integration role:** Shared precomputed backbone enabling accurate tails without runtime underflow issues.
- **Risks:** Layout/order must remain exactly `(erfc, scale)` interleaved; index offsets in kernels depend on this binary layout.
- **Study notes:** Validate with structural checks (entry count, endpoints, monotonic decay, scaling convention), not manual literal inspection.

## `sources/base-system/glibc/sysdeps/aarch64/fpu/erfc_sve.c`
- **Purpose:** SVE double-precision vector `erfc` kernel (`SV_NAME_D1(erfc)`), algorithmically parallel to AdvSIMD FP64 version.
- **Important symbols/config:**  
  - `off_idx`/`off_arr` encode saturating index and table base adjustment.  
  - Same high-order local polynomial (`d^10`) with recurrence-based `p6..p10`.  
  - Uses `table_scale = asuint64(2^-128)` and sign-bit composition in final FMA for symmetry + rescale.
- **Dependencies:** `sv_math.h`, `vecmath_config.h`, and `__v_erfc_data`.
- **Integration role:** Scalable-vector backend for FP64 erfc in libmvec on SVE-capable AArch64.
- **Risks:** Reliance on SVE gather semantics plus packed-table pointer arithmetic (`p = ... - 2*off_arr`) is subtle and brittle if table or offsets change.
- **Study notes:** Compare with `erfc_advsimd.c` to confirm mathematical equivalence; differences are mostly ISA idioms.

## `sources/base-system/glibc/sysdeps/aarch64/fpu/erfcf_advsimd.c`
- **Purpose:** Advanced SIMD single-precision vector `erfcf` kernel (`V_NAME_F1(erfc)`).
- **Important symbols/config:**  
  - Uses `1/64` grid (not `1/128`), range clamped to `644/64 = 10.0625`.  
  - Polynomial stops at `d^4` (lower degree than FP64 kernels).  
  - Table is scaled by `2^47`; final bitwise/FMA path uses `table_scale` to rescale and apply `2 - erfc(|x|)` for negative inputs.
- **Dependencies:** `v_math.h` and `__v_erfcf_data` table (not shown here), plus `libmvec_hidden_def` / `HALF_WIDTH_ALIAS_F1`.
- **Integration role:** FP32 NEON erfc backend, with exported aliasing for full/half-width vector entrypoints.
- **Risks:** Per-lane scalar gathers in `lookup` are latency-heavy and tightly bound to table format; offset constants must match `shift` and table span exactly.
- **Study notes:** For FP32 review, focus on range clamp, scale factor (`2^47`/`2^-47`), and signed reconstruction path; documented max error is `1.63 ULP`.

