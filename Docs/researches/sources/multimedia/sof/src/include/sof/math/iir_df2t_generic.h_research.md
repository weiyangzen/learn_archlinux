# Research: sources/multimedia/sof/src/include/sof/math/iir_df2t_generic.h

Source group: `group-025897-14ab1aeceded`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/sof/math/a_law.h`
- **Purpose:** Declares G.711 A-law companding helpers for `int16_t` PCM to 8-bit code and back.
- **Important symbols/config:** `sofm_a_law_encode(int16_t)`, `sofm_a_law_decode(int8_t)`; comments define SOF convention: use top 13 bits of s16.
- **Dependencies:** Only `<stdint.h>`.
- **Integration role:** Thin codec interface for telecom-style payload conversion in DSP/audio pipelines.
- **Risks:** Decode input uses `int8_t` (signed) while encoded data is typically byte-oriented; callers must handle sign/bit interpretation consistently.
- **Study notes:** Verify implementation matches ITU-T G.711 bit mapping and sign inversion rules.

### `sources/multimedia/sof/src/include/sof/math/auditory.h`
- **Purpose:** Psychoacoustic utilities: Mel-scale conversions, Mel filterbank generation, and Mel-energy extraction from FFT output.
- **Important symbols/config:** `psy_mel_filterbank` (packed triangle representation), `psy_hz_to_mel`, `psy_mel_to_hz`, `psy_apply_mel_filterbank_{16,32}`, `enum psy_mel_log_scale`.
- **Dependencies:** `<sof/math/fft.h>`, `<sof/math/log.h>`, fixed-point macro use (`Q_CONVERT_FLOAT`), `processing_module` allocator context.
- **Integration role:** Front-end feature extraction for speech/audio ML (Mel/log-Mel/dB) from complex spectra.
- **Risks:** Multiple Q-formats and `bitshift` compensation are error-prone; scratch buffer sizes must match `half_fft_bins` and packed-data needs.
- **Study notes:** Trace how `data` packing format is produced/consumed and validate Slaney normalization behavior.

### `sources/multimedia/sof/src/include/sof/math/cordic.h`
- **Purpose:** Provides static lookup tables for CORDIC angle iteration.
- **Important symbols/config:** `cordic_lookup[CORDIC_31B_TABLE_SIZE]`, `cordic_ilookup[CORDIC_30B_ITABLE_SIZE]`.
- **Dependencies:** `<stdint.h>`; relies on CORDIC size macros defined elsewhere (`trig.h`).
- **Integration role:** Shared constant tables for trig/inverse-trig/complex-exp CORDIC kernels.
- **Risks:** Header does not include `trig.h`; compile depends on include order or prior macro visibility.
- **Study notes:** Confirm table scaling/Q-format consistency with `cordic_approx()` and inverse routines.

### `sources/multimedia/sof/src/include/sof/math/dct.h`
- **Purpose:** Defines 16-bit DCT planning API based on matrix representation.
- **Important symbols/config:** `DCT_MATRIX_SIZE_MAX`, `enum dct_type` (`DCT_I`, `DCT_II`), `struct dct_plan_16`, init/free APIs.
- **Dependencies:** `<sof/math/matrix.h>`, `processing_module` type.
- **Integration role:** Precompute/store transform matrix for reusable DCT execution paths.
- **Risks:** Max-size guard tied to cosine argument precision; incorrect `ortho`/type config can produce incompatible coefficients.
- **Study notes:** Inspect implementation for matrix normalization and memory ownership around `matrix`.

### `sources/multimedia/sof/src/include/sof/math/decibels.h`
- **Purpose:** Declares fixed-point exponential and dB-to-linear conversion helpers.
- **Important symbols/config:** Q-format macros for input/output (`EXP_FIXED_*`, `DB2LIN_FIXED_*`), `exp_fixed`, `db2lin_fixed`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Legacy/simple API used by gain and dynamics code needing deterministic fixed-point math.
- **Risks:** Q-format mismatch at call sites can silently distort gain; saturation behavior not declared here.
- **Study notes:** Compare with newer `sofm_exp_fixed`/`sofm_db2lin_fixed` APIs for overlap/migration.

### `sources/multimedia/sof/src/include/sof/math/exp_fcn.h`
- **Purpose:** Architecture-selectable fixed-point exponential and dB-to-linear conversion API.
- **Important symbols/config:** Backend flags (`SOFM_EXPONENTIAL_HIFI{3,4,5}`/`EXPONENTIAL_GENERIC`), range limits (`SOFM_EXP_FIXED_INPUT_MAX`, `SOFM_DB2LIN_INPUT_MAX`), functions `sofm_exp_approx`, `sofm_exp_fixed`, `sofm_db2lin_fixed`.
- **Dependencies:** `<stdint.h>`, Xtensa ISA headers when `__XCC__`.
- **Integration role:** Central math primitive for level scaling and psychoacoustic transforms with predictable saturation/range.
- **Risks:** Backend selection depends on compiler/ISA macros; runtime expectations rely on strict input Q-format/range constraints.
- **Study notes:** Validate wrapper behavior for large-magnitude inputs and saturation threshold around +66 dB.

### `sources/multimedia/sof/src/include/sof/math/fft.h`
- **Purpose:** FFT planning/execution interfaces for 16/32-bit complex data, including non-power-of-two support via multi-plan decomposition.
- **Important symbols/config:** `FFT_SIZE_{MIN,MAX}`, `FFT_MULTI_COUNT_MAX`, `fft_plan`, `fft_multi_plan`, plan constructors/free, `fft_execute_*`, `dft3_32`.
- **Dependencies:** module adapter generic API, format headers, complex types (`icomplex16/32`), feature macros for HiFi vs generic.
- **Integration role:** Core spectral transform service used by analysis, feature extraction, and frequency-domain effects.
- **Risks:** Buffer ownership/lifetime split between plan internals and caller buffers; non-power-of-two paths add complexity and scaling differences.
- **Study notes:** Follow how `len` exponent and bit-reverse tables are generated; check scaling between FFT/IFFT branches.

### `sources/multimedia/sof/src/include/sof/math/fir_config.h`
- **Purpose:** Build-time FIR tap-length constraint for certain Xtensa/non-XCC builds.
- **Important symbols/config:** `FIR_MAX_LENGTH_BUILD_SPECIFIC` set to `80` under `__XTENSA__` and not `__XCC__`.
- **Dependencies:** preprocessor environment only.
- **Integration role:** Prevents unsupported long filters on constrained targets/toolchains.
- **Risks:** Conditional is narrow and toolchain-specific; missing or mismatched defines may bypass safety limit.
- **Study notes:** Cross-check where this macro is enforced in FIR init/config parsing.

### `sources/multimedia/sof/src/include/sof/math/fir_generic.h`
- **Purpose:** Generic C FIR 32x16 state and processing API.
- **Important symbols/config:** `struct fir_state_32x16`, init/reset helpers, scalar and 2x processing (`fir_32x16`, `fir_32x16_2x`).
- **Dependencies:** enabled under `SOF_USE_HIFI(NONE, FILTER)`; includes stream/format/user FIR config types.
- **Integration role:** Fallback FIR backend where no HiFi-optimized path is selected.
- **Risks:** Same struct/function names as HiFi headers require mutually exclusive compile guards.
- **Study notes:** Confirm expected coefficient format and `out_shift` semantics from `user/fir.h`.

### `sources/multimedia/sof/src/include/sof/math/fir_hifi2ep.h`
- **Purpose:** HiFi2EP-optimized FIR declarations with Xtensa circular-buffer support.
- **Important symbols/config:** `fir_state_32x16` with `ae_*` pointer types; `fir_hifiep_setup_circular`; shift helper `fir_get_lrshifts`.
- **Dependencies:** `SOF_USE_HIFI(2, FILTER)`, Xtensa HiFi2 headers, buffer/audio headers.
- **Integration role:** SIMD/intrinsic FIR path for performance-critical embedded DSP targets.
- **Risks:** Requires proper circular begin/end register setup before processing; wrong setup can corrupt memory.
- **Study notes:** Audit call order: init delay -> setup circular -> compute shifts -> process.

### `sources/multimedia/sof/src/include/sof/math/fir_hifi3.h`
- **Purpose:** HiFi3+ optimized FIR declarations with intrinsic types and circular buffers.
- **Important symbols/config:** `fir_state_32x16` (`ae_int32`, `ae_f16x4`), `fir_core_setup_circular`, `fir_comp_setup_circular`, `fir_32x16{,_2x}`.
- **Dependencies:** `SOF_USE_MIN_HIFI(3, FILTER)`, Xtensa HiFi3 headers, audio stream/buffer APIs.
- **Integration role:** Primary accelerated FIR backend on newer Xtensa DSP cores.
- **Risks:** Circular setup for both FIR delay and stream buffers is required; incorrect shift parametering affects gain/headroom.
- **Study notes:** Compare shift behavior with HiFi2EP/generic to ensure identical numeric output envelopes.

### `sources/multimedia/sof/src/include/sof/math/icomplex16.h`
- **Purpose:** 16-bit fixed-point complex type plus inline arithmetic helpers.
- **Important symbols/config:** `struct icomplex16`, `add/sub/mul/conj/shift`; Q1.15 assumptions and rounding (`Q_SHIFT_RND`).
- **Dependencies:** `<sof/audio/format.h>`, `<sof/common.h>`, `<stdint.h>`.
- **Integration role:** Lightweight math primitive for 16-bit FFT and related kernels.
- **Risks:** Operations are minimally guarded (except explicit saturation sites); comments note packing/alignment caveats for intrinsic use.
- **Study notes:** Check where helpers are used beyond FFT to ensure Q-format assumptions hold.

### `sources/multimedia/sof/src/include/sof/math/icomplex32.h`
- **Purpose:** 32-bit fixed-point complex/polar types and conversion helpers.
- **Important symbols/config:** `struct icomplex32`, `struct ipolar32`, inline arithmetic (`adds` saturating variant), conversion APIs `sofm_icomplex32_to_polar` / `sofm_ipolar32_to_complex`.
- **Dependencies:** format/common headers plus `exp_fcn.h`, `log.h`, `trig.h`.
- **Integration role:** Core representation for 32-bit FFT, spectral manipulation, and polar-domain operations.
- **Risks:** Non-saturating add/sub/mul are optimized for expected ranges; misuse outside FFT assumptions can overflow.
- **Study notes:** Inspect conversion implementation for angle wrapping and magnitude precision losses.

### `sources/multimedia/sof/src/include/sof/math/iir_df1.h`
- **Purpose:** Direct Form I IIR state/API with specialized 4th-order fast path.
- **Important symbols/config:** `IIR_DF1_NUM_STATE`, `SOF_IIR_DF1_4TH_NUM_BIQUADS`, `iir_state_df1`, `iir_df1`, `iir_df1_4th`, format helper inlines via backend include.
- **Dependencies:** `<sof/common.h>`, architecture-specific include switch to `iir_df1_hifi3.h` or generic.
- **Integration role:** Parametric biquad cascade for EQ/filter components.
- **Risks:** `iir_df1_4th` explicitly omits checks; invalid struct setup can produce undefined behavior.
- **Study notes:** Verify coefficient layout/order expected by `iir_init_coef_df1`.

### `sources/multimedia/sof/src/include/sof/math/iir_df1_generic.h`
- **Purpose:** Generic inline wrappers converting between sample formats around `iir_df1`.
- **Important symbols/config:** `iir_df1_s16`, `iir_df1_s24`, `iir_df1_s32_s16`, `iir_df1_s32_s24`.
- **Dependencies:** fixed-point macros (`Q_SHIFT_RND`, `sat_int*`) and `iir_df1` symbol from parent header.
- **Integration role:** Simplifies format adaptation at call sites without duplicating scaling logic.
- **Risks:** Left shifts on input (`<<16`, `<<8`) assume valid input widths; misuse can overflow before filtering.
- **Study notes:** Confirm rounding/saturation equivalence with HiFi3 wrappers for bit-exactness goals.

### `sources/multimedia/sof/src/include/sof/math/iir_df1_hifi3.h`
- **Purpose:** HiFi3 intrinsic wrappers for DF1 IIR format conversion.
- **Important symbols/config:** Same wrapper names as generic version but using `ae_f32x2` and Xtensa rounding/saturation intrinsics.
- **Dependencies:** `<xtensa/tie/xt_hifi3.h>`, `iir_df1` implementation.
- **Integration role:** Faster sample-format adapters on HiFi3 targets.
- **Risks:** Type expectations (`iir_df1` returning intrinsic-compatible value) are architecture-coupled.
- **Study notes:** Compare numeric edge behavior against generic wrappers on saturation boundaries.

### `sources/multimedia/sof/src/include/sof/math/iir_df2t.h`
- **Purpose:** Direct Form II Transposed IIR API with mute/unmute/reset lifecycle controls.
- **Important symbols/config:** `IIR_DF2T_NUM_DELAYS`, `iir_state_df2t` (64-bit delay), init/delay helpers, runtime functions `iir_df2t`, mute APIs, backend inline switch.
- **Dependencies:** `<sof/common.h>`, backend choice (`iir_df2t_hifi3.h` vs generic).
- **Integration role:** Alternative biquad topology, often preferred for state-memory layout/stability tradeoffs.
- **Risks:** Muting state handling can affect transients; delay precision and coefficient scaling must stay consistent.
- **Study notes:** Inspect how mute/unmute manipulate delay to avoid pops and denorm-like artifacts.

### `sources/multimedia/sof/src/include/sof/math/iir_df2t_generic.h`
- **Purpose:** Generic inline sample-format wrappers for DF2T processing.
- **Important symbols/config:** `iir_df2t_s16/s24/s32_s16/s32_s24`.
- **Dependencies:** `iir_df2t` core plus saturation/shift macros.
- **Integration role:** Standardized conversion glue across components using DF2T.
- **Risks:** Same scaling overflow caveats as DF1 wrappers.
- **Study notes:** Validate wrapper behavior in chained processing where cumulative headroom is tight.

### `sources/multimedia/sof/src/include/sof/math/iir_df2t_hifi3.h`
- **Purpose:** HiFi3 intrinsic wrappers for DF2T format conversions.
- **Important symbols/config:** Same function names as generic; uses Xtensa intrinsic round/truncate patterns.
- **Dependencies:** `<xtensa/tie/xt_hifi3.h>`, `iir_df2t`.
- **Integration role:** Optimized format adaptation on HiFi3/HiFi4 builds.
- **Risks:** Architecture-specific intrinsic semantics can diverge subtly from generic saturation rules.
- **Study notes:** Check regression tests for format-conversion parity across backends.

### `sources/multimedia/sof/src/include/sof/math/log.h`
- **Purpose:** Fixed-point logarithm interface (base-2 core plus ln/log10 wrappers).
- **Important symbols/config:** `ONE_OVER_LOG2_10` and `ONE_OVER_LOG2_E` in Q1.43, functions `base2_logarithm`, `ln_int32`, `log10_int32`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared primitive for dB conversions and psychoacoustic features.
- **Risks:** Public API omits explicit Q-format docs for return values, increasing misuse risk.
- **Study notes:** Locate implementation comments/tests to pin exact output scaling and valid input domain.

### `sources/multimedia/sof/src/include/sof/math/lut_trig.h`
- **Purpose:** Declares LUT-based sine approximation function.
- **Important symbols/config:** `sofm_lut_sin_fixed_16b(int32_t w)` with Q4.28 input and Q1.15 output.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Alternative trig path (likely cheaper than full CORDIC) for 16-bit needs.
- **Risks:** Only sine exposed; callers needing cosine/phase handling must compose carefully.
- **Study notes:** Compare precision/cost with `sin_fixed_16b` CORDIC function.

### `sources/multimedia/sof/src/include/sof/math/matrix.h`
- **Purpose:** 16-bit matrix container plus allocation, access, and multiplication APIs.
- **Important symbols/config:** `struct mat_matrix_16b` (flexible array), alloc helpers (`mat_matrix_alloc_16b`, `mod_mat_matrix_alloc_16b`), copy/set/get, `mat_multiply`, `mat_multiply_elementwise`.
- **Dependencies:** module adapter generic API, RTOS allocator, topology headers, `memcpy_s`.
- **Integration role:** Shared math backbone for DCT and potentially other linear transforms.
- **Risks:** Size computed with `int`; very large dimensions could overflow size calculation.
- **Study notes:** Verify fraction-handling conventions in `mat_multiply` implementation.

### `sources/multimedia/sof/src/include/sof/math/mu_law.h`
- **Purpose:** Declares G.711 μ-law encode/decode helpers.
- **Important symbols/config:** `sofm_mu_law_encode(int16_t)`, `sofm_mu_law_decode(int8_t)`; SOF uses top 14 bits of s16.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Telecom companding interface for US/Japan-oriented μ-law payloads.
- **Risks:** Same signed-byte handling caveat as A-law decode path.
- **Study notes:** Confirm exact bias/segment behavior vs ITU-T reference vectors.

### `sources/multimedia/sof/src/include/sof/math/numbers.h`
- **Purpose:** General numeric utilities/macros (min/max/sign/abs, gcd hook, vector helpers, CRC, constants).
- **Important symbols/config:** `MIN/MAX/ROUND_DOWN` (non-Zephyr), `ABS`, `SGN`, `ceil_divide`, `cross_product_s16`, `norm_int32`, `crc32`, bit-merge macros, `SPEED_OF_SOUND`.
- **Dependencies:** `<stdint.h>`; conditional behavior if Zephyr provides equivalents (`gcd` guard).
- **Integration role:** Common low-level helper header reused broadly across DSP and geometry/math code.
- **Risks:** Macro side effects and GNU statement-expression reliance reduce portability/safety.
- **Study notes:** Check call sites for assumptions around `ceil_divide` sign behavior and `norm_int32(0)=31`.

### `sources/multimedia/sof/src/include/sof/math/power.h`
- **Purpose:** Declares integer power function.
- **Important symbols/config:** `int32_t power_int32(int32_t b, int32_t e)`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Utility function likely supporting fixed-point math building blocks.
- **Risks:** No contract in header for negative exponents/overflow handling.
- **Study notes:** Inspect implementation for exponent domain and saturation policy.

### `sources/multimedia/sof/src/include/sof/math/sqrt.h`
- **Purpose:** Declares fixed-point square-root functions for 16-bit and 32-bit domains.
- **Important symbols/config:** `sofm_sqrt_int16` (Q4.12 in/out), `sofm_sqrt_int32` (Q2.30 in/out, non-positive returns 0).
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Fundamental magnitude/norm primitive for complex and signal-energy calculations.
- **Risks:** Strict input domain assumptions; callers passing other Q-formats will get incorrect magnitude scaling.
- **Study notes:** Validate precision/error profile near low amplitudes where quantization dominates.

### `sources/multimedia/sof/src/include/sof/math/trig.h`
- **Purpose:** Fixed-point trigonometric API and inline wrappers built on CORDIC plus polynomial `atan2`.
- **Important symbols/config:** PI constants/Q-formats, CORDIC table/iteration size macros, `cordic_cfg`, `cordic_approx`, inverse trig helpers, inline `sin/cos/cmpx_exp` for 16/32-bit, `sofm_atan2_32b`.
- **Dependencies:** `<stdint.h>` plus saturation/shift macros expected from broader SOF headers.
- **Integration role:** Core angle/rotation/oscillator support for DSP algorithms and complex-domain transforms.
- **Risks:** Many format transitions (Q4.28/Q2.30/Q1.31/Q1.15) make misuse easy; convergence/range assumptions must be respected.
- **Study notes:** Map each API’s exact input range and output scale into a quick reference table for safer reuse.

### `sources/multimedia/sof/src/include/sof/math/window.h`
- **Purpose:** Declares window-generation functions (rectangular, Blackman, Hann, Hamming, Povey) for 16/32-bit fixed-point coefficients.
- **Important symbols/config:** `WIN_BLACKMAN_A0_Q15/Q31`, function set `win_*_{16b,32b}` and `win_povey_16b`.
- **Dependencies:** `<sof/audio/format.h>`, `<stdint.h>`.
- **Integration role:** Front-end preprocessing for FFT/STFT/filterbank workflows.
- **Risks:** Window length and coefficient Q-format mismatches can skew spectral amplitude calibration.
- **Study notes:** Check implementation normalization (peak vs energy) and symmetry handling for even/odd lengths.

