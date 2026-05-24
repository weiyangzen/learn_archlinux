# Research: sources/multimedia/sof/src/math/iir_df2t_generic.c

Source group: `group-025911-3bd51b712d65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/math/CMakeLists.txt`
- **Purpose:** Build wiring for SOF math sources; conditionally includes files/subdirs by Kconfig options.
- **Key config gates:** `CONFIG_CORDIC_FIXED`, `CONFIG_MATH_ATAN2`, `CONFIG_MATH_EXP`, `CONFIG_MATH_FIR`, `CONFIG_MATH_IIR`, `CONFIG_MATH_FFT`, etc. `BUILD_LIBRARY` short-circuits to only `numbers.c`.
- **Integration role:** Chooses Zephyr path (`zephyr_library_sources`) vs non-Zephyr (`add_local_sources`). Supports modular FIR/IIR via LLEXT (`CONFIG_* STREQUAL "m"` + `CONFIG_LLEXT`).
- **Risks/notes:** Feature behavior is highly build-config dependent; FIR/IIR may be compiled in-tree or as extension modules, affecting symbol/link expectations.

### `sources/multimedia/sof/src/math/Kconfig`
- **Purpose:** Defines selectable math capabilities (trig/log/exp/filter/window/matrix/codec/etc.) and dependency graph.
- **Key symbols:** `CORDIC_FIXED`, `MATH_ATAN2`, `MATH_FIR`, `MATH_IIR[_DF1/_DF2T]`, `MATH_FFT[_MULTI]`, `MATH_WINDOW`, `MATH_DCT`, `MATH_A_LAW_CODEC`, `MATH_MU_LAW_CODEC`.
- **Integration role:** Encodes transitive dependencies (e.g., `MATH_COMPLEX` selects trig/atan2/sqrt; `MATH_DCT` selects matrix+cordic). Controls code inclusion in `CMakeLists.txt`.
- **Risks/notes:** Tristate FIR/IIR plus SIMD selection can create complex build matrices; help text includes fixed-point ranges that should be treated as contract assumptions.

### `sources/multimedia/sof/src/math/Kconfig.simd`
- **Purpose:** Alternate/legacy SIMD-level choice menu for filter module optimization.
- **Key symbols:** `FILTER_HIFI_MAX/5/4/3/2/NONE`.
- **Integration role:** Governs which filter backend (`generic` vs HiFi intrinsics) is preferred.
- **Risks/notes:** Uses `depends on COMP_FIR` and `depends on COMP_IIR` (AND semantics), stricter than main `Kconfig` choice (`OR`); potential config mismatch/confusion.

### `sources/multimedia/sof/src/math/a_law.c`
- **Purpose:** G.711 A-law encode/decode for `int16_t` audio samples.
- **Key symbols:** `sofm_a_law_encode()`, `sofm_a_law_decode()`, lookup `alaw_encode_shifts[128]`, bit masks/toggles.
- **Dependencies/integration:** Uses fixed-point audio conventions from `format.h`; enabled by `CONFIG_MATH_A_LAW_CODEC`.
- **Risks/notes:** Assumes 13-bit effective sample path (s16 shifted by 3). Sign/ones-complement behavior and bit-toggle constants must match standard framing exactly.

### `sources/multimedia/sof/src/math/atan2.c`
- **Purpose:** Fixed-point 4-quadrant `atan2` (`Q1.31` inputs → `Q3.29` angle).
- **Key symbols:** `sofm_atan2_32b()`, degree-9 Remez coefficients `SOFM_ATAN2_C0..C4`, constants `PI_Q3_29`, `PI_DIV2_Q3_29`.
- **Dependencies/integration:** Uses `sat_int32` and trig constants from SOF headers; exported symbol for other modules (e.g., complex conversion).
- **Risks/notes:** Handles `INT32_MIN` abs edge explicitly; accuracy claim depends on coefficient/Q-format consistency and saturation behavior.

### `sources/multimedia/sof/src/math/base2log.c`
- **Purpose:** Table/interpolation-based `log2(u)` for `uint32_t`.
- **Key symbols:** `base2_logarithm()`, LUTs `iv1[129]` and `iv[256]`, manual leading-zero normalization pipeline.
- **Dependencies/integration:** Base primitive used by `ln_int32` and `log10_int32`.
- **Risks/notes:** Heavy bit-manipulation and index arithmetic; off-by-one/LUT-bound safety is critical. Input contract is positive (`u>=1`).

### `sources/multimedia/sof/src/math/complex.c`
- **Purpose:** Convert between Cartesian complex (`icomplex32`) and polar (`ipolar32`) formats.
- **Key symbols:** `sofm_icomplex32_to_polar()`, `sofm_ipolar32_to_complex()`.
- **Dependencies/integration:** Depends on `sofm_sqrt_int32`, `sofm_atan2_32b`, `cmpx_exp_32b`; selected by `MATH_COMPLEX`.
- **Risks/notes:** Precision/rounding across Q2.62→Q2.30 and angle Q3.29→Q2.28 conversions can accumulate error.

### `sources/multimedia/sof/src/math/dct.c`
- **Purpose:** Build orthonormal DCT-II transform matrix (16-bit), plus free helper.
- **Key symbols:** `mod_dct_initialize_16()`, `mod_dct_free_16()`, constants like `PI_Q29`, `ONE_OVER_SQRT_TWO`.
- **Dependencies/integration:** Uses matrix allocator/setter and trig/sqrt helpers; selected by `MATH_DCT`.
- **Risks/notes:** Explicit size/format limits in comments (`DCT_MATRIX_SIZE_MAX` practical constraints); overflow risk if expanded without revisiting Q formats.

### `sources/multimedia/sof/src/math/decibels.c`
- **Purpose:** Legacy fixed-point `db2lin_fixed()` + `exp_fixed()` implementation.
- **Key symbols:** `exp_small_fixed()`, `exp_fixed()`, `db2lin_fixed()`.
- **Dependencies/integration:** Uses fixed-point macros; functionally overlaps with newer `sofm_exp_*` path.
- **Risks/notes:** Uses repeated multiplication loop (`1<<n`) for reconstruction; runtime/overflow constraints and clipping thresholds are hard-coded.

### `sources/multimedia/sof/src/math/exp_fcn.c`
- **Purpose:** Generic exponential/DB conversion backend (`sofm_exp_approx/fixed`, `sofm_db2lin_fixed`) under `EXPONENTIAL_GENERIC`.
- **Key symbols:** Range-reduction constants, `sofm_exp_3bit_lookup`, Taylor coeffs, dynamic term truncation based on exponent `e`.
- **Dependencies/integration:** Exported symbols for broader SOF use; selected at compile-time by macro path.
- **Risks/notes:** Multiple Q-domain transitions (Q4.28/Q13.19/Q12.20). Branch-based term truncation changes accuracy across range.

### `sources/multimedia/sof/src/math/exp_fcn_hifi.c`
- **Purpose:** HiFi3/4/5 intrinsic-optimized implementation of same API as `exp_fcn.c`.
- **Key symbols:** Same public functions; Xtensa AE intrinsic math replaces generic scalar operations.
- **Dependencies/integration:** Compiled under `SOFM_EXPONENTIAL_HIFI*` and architecture headers (`xt_hifi3/4/5.h`).
- **Risks/notes:** Semantics parity with generic path must be preserved; intrinsic rounding/shift behavior differences are a regression hotspot.

### `sources/multimedia/sof/src/math/fir.toml`
- **Purpose:** Declares FIR as a loadable module entry.
- **Key symbols:** `name="FIR"`, `uuid=UUIDREG_STR_FIR`, `load_type="3"`.
- **Integration role:** Module registry metadata for runtime loading/dispatch.
- **Risks/notes:** UUID/load type mismatch with firmware/module loader expectations would break dynamic loading.

### `sources/multimedia/sof/src/math/fir_generic.c`
- **Purpose:** Generic C FIR implementation (`32x16`, single and 2-sample variants) plus init/reset utilities.
- **Key symbols:** `fir_reset`, `fir_delay_size`, `fir_init_coef`, `fir_init_delay`, `fir_32x16`, `fir_32x16_2x`.
- **Dependencies/integration:** Active when `SOF_USE_HIFI(NONE, FILTER)`; shares API with HiFi backends.
- **Risks/notes:** Requires tap count multiple-of-4 and minimum length; circular buffer math and shift scaling are key correctness points.

### `sources/multimedia/sof/src/math/fir_hifi2ep.c`
- **Purpose:** HiFi2 EP optimized FIR implementation.
- **Key symbols:** Same API surface; exports suffixed symbols for compute kernels (`fir_32x16_hifiep`, `fir_32x16_2x_hifiep`).
- **Dependencies/integration:** Xtensa HiFi2 intrinsics and backend selection macros.
- **Risks/notes:** Delay sizing differs slightly from generic comments/path; register-pressure assumptions documented in comments.

### `sources/multimedia/sof/src/math/fir_hifi3.c`
- **Purpose:** HiFi3/4 intrinsic FIR backend.
- **Key symbols:** Same core FIR API; uses AE vectorized MAC instructions.
- **Dependencies/integration:** Enabled for `SOF_USE_HIFI(3, FILTER)` or `(4, FILTER)`.
- **Risks/notes:** Alignment/packed-load behavior (`AE_LA*`) is performance-critical; must preserve same numerical shift behavior as generic.

### `sources/multimedia/sof/src/math/fir_hifi5.c`
- **Purpose:** HiFi5/min-HiFi5 optimized FIR backend.
- **Key symbols:** Same API; improved dual-sample kernel with HiFi5-specific fused ops.
- **Dependencies/integration:** Guarded by `SOF_USE_MIN_HIFI(5, FILTER)`.
- **Risks/notes:** Slightly different output rounding path (`shift + 1` in 2x variant) must remain intentional and validated.

### `sources/multimedia/sof/src/math/gcc-builtins.c`
- **Purpose:** Exports libgcc/compiler runtime builtins as SOF symbols for LLEXT modules.
- **Key symbols:** Large list (`__divsi3`, `__muldi3`, `__addsf3`, etc.), guarded by `!CONFIG_64BIT`.
- **Dependencies/integration:** Bridges toolchain runtime routines into firmware symbol table for extension modules.
- **Risks/notes:** Architecture-specific completeness note in comments; missing/extra exports can cause runtime unresolved symbols.

### `sources/multimedia/sof/src/math/iir.toml`
- **Purpose:** Declares IIR loadable module metadata.
- **Key symbols:** `name="IIR"`, fixed UUID, `load_type="3"`.
- **Integration role:** Module catalog entry for dynamic loading.
- **Risks/notes:** UUID stability is critical for compatibility with existing topology/config artifacts.

### `sources/multimedia/sof/src/math/iir_df1.c`
- **Purpose:** DF1 IIR state/config helper layer (size/init/reset), no filter compute kernel.
- **Key symbols:** `iir_delay_size_df1`, `iir_init_coef_df1`, `iir_init_delay_df1`, `iir_reset_df1`.
- **Dependencies/integration:** Shared by generic and HiFi DF1 processing implementations.
- **Risks/notes:** Delay size assumes 4 states/biquad; mismatch with backend assumptions would corrupt state memory.

### `sources/multimedia/sof/src/math/iir_df1_generic.c`
- **Purpose:** Generic C DF1 runtime kernels (`iir_df1`, `iir_df1_4th`).
- **Key symbols:** Coefficient order contract `{a2,a1,b2,b1,b0,shift,gain}`, state order contract.
- **Dependencies/integration:** Enabled for non-HiFi filter path.
- **Risks/notes:** Q-format pipeline (`Q3.61` accumulators etc.) and per-biquad shift/gain handling are sensitive; wrong coefficient layout breaks all output.

### `sources/multimedia/sof/src/math/iir_df1_hifi3.c`
- **Purpose:** HiFi3 optimized DF1 runtime kernels.
- **Key symbols:** Same public API as generic, using AE MAC intrinsics and vectorized loads.
- **Dependencies/integration:** `SOF_USE_HIFI(3, FILTER)` selection path.
- **Risks/notes:** Manual delay update through pointer backtracking is fragile; parity testing vs generic implementation is essential.

### `sources/multimedia/sof/src/math/iir_df1_hifi4.c`
- **Purpose:** HiFi4 optimized DF1 runtime kernels.
- **Key symbols:** Similar algorithm with aligned read/write streams (`AE_LA*`, `AE_SA*`).
- **Dependencies/integration:** `SOF_USE_HIFI(4, FILTER)`.
- **Risks/notes:** Uses separate read/write align states over shared delay buffer; misalignment bugs can be subtle and platform-dependent.

### `sources/multimedia/sof/src/math/iir_df1_hifi5.c`
- **Purpose:** HiFi5 optimized DF1 runtime kernels (128-bit align primitives).
- **Key symbols:** `AE_LA32X2X2_IP`, `AE_SA32X2X2_IP` based data paths.
- **Dependencies/integration:** `SOF_USE_MIN_HIFI(5, FILTER)`.
- **Risks/notes:** Type reinterpretation to `ae_int32x4*` increases alignment sensitivity; must match memory allocation/alignment guarantees.

### `sources/multimedia/sof/src/math/iir_df2t.c`
- **Purpose:** DF2T IIR helper layer (delay sizing/init/reset), analogous to DF1 helper file.
- **Key symbols:** `iir_delay_size_df2t`, `iir_init_coef_df2t`, `iir_init_delay_df2t`, `iir_reset_df2t`.
- **Dependencies/integration:** Used by DF2T runtime kernels.
- **Risks/notes:** Delay uses `int64_t` elements (`2 * biquads`), so memory footprint and alignment differ from DF1.

### `sources/multimedia/sof/src/math/iir_df2t_generic.c`
- **Purpose:** Generic C DF2T runtime kernel `iir_df2t`.
- **Key symbols:** Uses same coefficient block contract and per-section parallel/series processing scheme.
- **Dependencies/integration:** Active under `SOF_USE_HIFI(NONE, FILTER)`.
- **Risks/notes:** State update order (d0/d1) is algorithm-critical; saturation and shift handling determine stability and clipping behavior.

### `sources/multimedia/sof/src/math/iir_df2t_hifi3.c`
- **Purpose:** HiFi3+ optimized DF2T runtime kernel.
- **Key symbols:** Intrinsic-based implementation with packed coefficient loading and manual pointer rewind (`coefp - 1 int32`).
- **Dependencies/integration:** `SOF_USE_MIN_HIFI(3, FILTER)`.
- **Risks/notes:** Odd-sized coefficient block handling via pointer rewind is easy to break during refactors.

### `sources/multimedia/sof/src/math/log_10.c`
- **Purpose:** Fixed-point base-10 log wrapper built from `base2_logarithm`.
- **Key symbols:** `log10_int32()`, multiplier `ONE_OVER_LOG2_10`.
- **Dependencies/integration:** Depends on `log.h` constants and base2 implementation.
- **Risks/notes:** Very compact wrapper; correctness entirely inherits base2 LUT path and constant scaling.

### `sources/multimedia/sof/src/math/log_e.c`
- **Purpose:** Fixed-point natural log wrapper built from `base2_logarithm`.
- **Key symbols:** `ln_int32()`, multiplier `ONE_OVER_LOG2_E`.
- **Dependencies/integration:** Used by higher-level math like Povey window generation.
- **Risks/notes:** Same dependency risk profile as `log_10.c`; input domain remains strictly positive integer.

### `sources/multimedia/sof/src/math/lut_trig.c`
- **Purpose:** Fast LUT-based sine (`sofm_lut_sin_fixed_16b`) with quarter-wave table + interpolation.
- **Key symbols:** `sofm_lut_sine_table_s16[513]`, `SOFM_LUT_SINE_NQUART=512`.
- **Dependencies/integration:** Enabled by `CONFIG_MATH_LUT_SINE_FIXED`; designed for hot code paths.
- **Risks/notes:** Memory/performance tradeoff (table in binary), and index folding logic must preserve periodicity/sign correctness.

### `sources/multimedia/sof/src/math/matrix.c`
- **Purpose:** 16-bit matrix multiply (standard and elementwise) with configurable fractional bits.
- **Key symbols:** `mat_multiply`, `mat_multiply_elementwise`, `fractions`-derived shift logic.
- **Dependencies/integration:** Core utility for DCT and other matrix-based routines.
- **Risks/notes:** Result stored as `int16_t` without explicit saturation path; overflow/wrap risk if caller misconfigures Q formats.

### `sources/multimedia/sof/src/math/mu_law.c`
- **Purpose:** G.711 µ-law encode/decode for telephony-style 8-bit companding.
- **Key symbols:** `sofm_mu_law_encode`, `sofm_mu_law_decode`, `mulaw_encode_shifts[128]`, bias/sign/toggle constants.
- **Dependencies/integration:** Enabled by `CONFIG_MATH_MU_LAW_CODEC`.
- **Risks/notes:** Uses 14-bit effective sample path (s16 shifted by 2). Decode function parameter uses `int8_t` but bitwise ops assume raw byte semantics.

### `sources/multimedia/sof/src/math/numbers.c`
- **Purpose:** Misc integer utilities: optional `gcd`, vector find/min/maxabs, optional normalization, always `crc32`.
- **Key symbols/config:** `USE_SOF_GCD`, `CONFIG_NUMBERS_VECTOR_FIND`, `CONFIG_NUMBERS_NORM`; functions `find_equal_int16`, `norm_int32`, `crc32`.
- **Dependencies/integration:** Baseline helper module; `crc32` useful broadly across firmware tooling/data checks.
- **Risks/notes:** `find_equal_int16` writes indices until `max_results`; caller must size `idx` properly. `gcd` and norm compiled conditionally.

### `sources/multimedia/sof/src/math/power.c`
- **Purpose:** Fixed-point power function `power_int32` with limited domain and tracing.
- **Key symbols:** `POWER_MAX_LIMIT`, loop count `i = e >> 29`, reciprocal path for negative exponents.
- **Dependencies/integration:** Uses trace UUID/context; enabled by `CONFIG_POWER_FIXED`.
- **Risks/notes:** Comment explicitly states fractional exponents unsupported; `b==0` with negative exponent logs divide-by-zero and saturates multiplier.

### `sources/multimedia/sof/src/math/sqrt_int16.c`
- **Purpose:** LUT/interpolation square root for 16-bit fixed-point domain.
- **Key symbols:** `sofm_sqrt_int16`, LUTs `iv1[193]` and `iv[256]`, normalization via leading-zero logic.
- **Dependencies/integration:** Used where small-footprint sqrt is needed.
- **Risks/notes:** Complex normalization/index flow; correctness depends on careful bit shifts and LUT ranges.

### `sources/multimedia/sof/src/math/sqrt_int32.c`
- **Purpose:** 32-bit fractional sqrt via LUT initial guess + two Newton iterations.
- **Key symbols:** `sqrt_int32_lut[64]`, `sofm_sqrt_int32`, even-shift normalization using `__builtin_clz`.
- **Dependencies/integration:** Used directly by complex polar conversion and other Q2.30 computations.
- **Risks/notes:** Handles non-positive input by returning 0; Newton/division path relies on nonzero initial LUT guess and normalized range.

### `sources/multimedia/sof/src/math/trig.c`
- **Purpose:** CORDIC-based trig/inverse-trig/complex exponential helpers.
- **Key symbols:** `cordic_approx`, `is_scalar_cordic_acos`, `is_scalar_cordic_asin`, `cmpx_cexp`, constants for π scalings.
- **Dependencies/integration:** Uses `cordic_lookup`/`cordic_ilookup` tables from headers; foundational for `sin/cos/asin/acos/cexp`.
- **Risks/notes:** Many Q-format transitions and range reductions; edge behavior near convergence limits is accuracy-sensitive.

### `sources/multimedia/sof/src/math/window.c`
- **Purpose:** Window function generators (rectangular, Blackman, Hann, Hamming, Povey) in 16-bit and/or 32-bit forms.
- **Key symbols:** `win_*` APIs, Hamming constants, Povey path using `ln_int32` + `exp_fixed`.
- **Dependencies/integration:** Requires trig/log/decibel math components; selected by `MATH_WINDOW`.
- **Risks/notes:** For `length-1` denominators, very short lengths are problematic unless caller validates. Povey chain compounds approximation errors from log/exp paths.

