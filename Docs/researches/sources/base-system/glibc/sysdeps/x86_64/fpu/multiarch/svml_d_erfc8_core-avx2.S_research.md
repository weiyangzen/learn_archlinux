# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc8_core-avx2.S

Source group: `group-003241-0be18f91dabf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc4_core_avx2.S`

- **Purpose:** Implements `_ZGVdN4v_erfc_avx2`, a 4-lane double-precision `erfc` kernel using AVX2/FMA.
- **Core method:** Uses table-based range reduction (`x0` grid) plus polynomial correction in `D = x - x0`, matching the file’s algorithm comment. Main path is fully vectorized; special lanes fall back to scalar `erfc`.
- **Important symbols/config:**
  - Data table `__svml_derfc_data_internal` with:
    - `_erfc_tbl` (pretabulated high/low parts and exponential-related values),
    - masks/constants (`_AbsMask`, `_SgnMask`, `_One`, `_TwoM128`, `_SRound`, `_Mask32`),
    - thresholds (`_MaxThreshold`, `_UF_Threshold`),
    - polynomial coefficient blocks (`_poly1_*`, `_poly3_*`, `_poly5_*`).
  - Function label/ABI symbol: `_ZGVdN4v_erfc_avx2`.
- **Dependencies:**
  - `sysdep.h` for `ENTRY/END` and ABI glue.
  - Scalar fallback `erfc@PLT` for exceptional lanes.
  - x86-64 AVX2/FMA instruction availability in selected code path.
- **Integration role:** This is a performance-critical mathvec backend implementation; dispatch/selection is handled elsewhere (ifunc/multiarch plumbing).
- **Risks/maintenance concerns:**
  - Very large embedded table and hand-written assembly are fragile to manual edits.
  - Correct exception/flag behavior depends on the special-lane mask/branch path.
  - Threshold tuning and polynomial/table coherence must stay synchronized.
- **Study notes:**
  - Follow lane flow: absolute/clamp → index extraction via bit ops → table loads → polynomial FMAs → sign/negative-side adjustment.
  - Compare special-branch behavior with scalar libm for NaN/Inf/very-large values and floating-point flags.
  - Validate against vector ABI expectations for `_ZGVdN4v_*` symbols.

---

## FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc8_core-avx2.S`

- **Purpose:** Thin AVX2 instantiation wrapper for the 8-lane `erfc` core.
- **Important symbols/config:**
  - Defines `_ZGVeN8v_erfc` as `_ZGVeN8v_erfc_avx2_wrapper`.
  - Includes shared implementation source: `../svml_d_erfc8_core.S`.
- **Dependencies:** Entire behavior comes from included shared `.S`; this file only supplies naming/configuration via macro.
- **Integration role:** Binds the shared core template to an AVX2-specific exported wrapper symbol.
- **Risks/maintenance concerns:**
  - Macro/name mismatch would silently break symbol wiring.
  - Behavior changes are indirect (must inspect included core file, not this wrapper).
- **Study notes:** To understand real execution logic, inspect `svml_d_erfc8_core.S` and verify how this wrapper symbol is consumed by dispatch code.

---

## FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc8_core.c`

- **Purpose:** Multiarch dispatch entry for 8-lane vector `erfc` (`_ZGVeN8v_erfc`) using IFUNC.
- **Important symbols/config:**
  - `SYMBOL_NAME` set to `_ZGVeN8v_erfc`.
  - Includes `ifunc-mathvec-avx512-skx.h`.
  - `libc_ifunc_redirected (REDIRECT_NAME, SYMBOL_NAME, IFUNC_SELECTOR ());`
  - Hidden alias in shared builds: `__GI__ZGVeN8v_erfc`.
- **Dependencies:** IFUNC selector framework/macros from `ifunc-mathvec-avx512-skx.h`; glibc shared-library symbol/versioning machinery.
- **Integration role:** Runtime ISA-based resolver layer choosing the concrete implementation (e.g., AVX512/other enabled variants) while preserving stable public symbol names.
- **Risks/maintenance concerns:**
  - Dispatch correctness depends on selector logic and available compiled variants.
  - Hidden/public alias consistency is critical for internal calls and ABI stability.
- **Study notes:**
  - Trace `IFUNC_SELECTOR()` in the included header to see actual CPU-feature routing.
  - Cross-check that all expected backend symbols (including AVX2 wrappers) are present and linked into the dispatch set.

