# Research: sources/multimedia/sof/src/math/auditory/mel_filterbank_16.c

Source group: `group-025912-3be61c39a3bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/math/auditory/CMakeLists.txt`
- **Purpose**: Defines which auditory math sources are built, with optional inclusion of 16-bit and/or 32-bit Mel filterbank implementations.
- **Important symbols/config**:
  - `base_files` starts with `auditory.c`.
  - `CONFIG_MATH_16BIT_MEL_FILTERBANK` gates `mel_filterbank_16.c`.
  - `CONFIG_MATH_32BIT_MEL_FILTERBANK` gates `mel_filterbank_32.c`.
  - `is_zephyr(zephyr)` switches build wiring:
    - Zephyr: `zephyr_library_sources(...)`
    - Non-Zephyr (testbench/plugin): `add_local_sources(sof ...)`
- **Dependencies**: Build system macros/functions (`is_zephyr`, `zephyr_library_sources`, `add_local_sources`) provided by broader SOF/Zephyr CMake environment.
- **Integration role**: Central selector that controls whether runtime has 16-bit path, 32-bit path, or both.
- **Risks**:
  - Mis-set configs can compile out required runtime functions.
  - Dual-enable may increase footprint; single-enable may break callers expecting the other API.
- **Study notes**: Verify where these `CONFIG_MATH_*` flags are defined and which modules call `_16` vs `_32` APIs.

---

### `sources/multimedia/sof/src/math/auditory/auditory.c`
- **Purpose**: Core auditory helpers: Hz↔Mel conversion and Mel filterbank table generation/freeing.
- **Important symbols/config**:
  - Conversion constants for fixed-point log/exp (`LOG_MULT_HZMEL_Q20`, `ONE_OVER_HZDIV_Q31`, etc.).
  - `psy_hz_to_mel()`, `psy_mel_to_hz()` implement Mel scale formulas in fixed-point.
  - `mod_psy_get_mel_filterbank()` builds packed triangle-bank metadata+coefficients into `fb->data`.
  - `mel_log_scale` selects output basis via `fb->log_mult`: `MEL_LOG`, `MEL_LOG10`, `MEL_DB`.
  - `slaney_normalize` applies area normalization and stores compensation in `fb->scale_log2`.
- **Dependencies**:
  - SOF math primitives (`ln_int32`, `exp_fixed`, `base2_logarithm`, Q-format macros).
  - Memory/module APIs (`mod_zalloc`, `mod_free`), safe copy (`memcpy_s`).
  - `psy_mel_filterbank` struct contract from `auditory.h`.
- **Integration role**: Precompute phase used before per-frame Mel application (`mel_filterbank_16/32.c`); runtime application depends on packed format `[next_idx, start_bin, len, coeffs...]`.
- **Risks**:
  - Scratch buffer sizing errors (`scratch_length1/2`) return failures.
  - `mel_step = (mel_end - mel_start)/(mel_bins+1)` can collapse if span too small.
  - Potential divide-by-zero in slope calculations if adjacent Mel points equal.
  - `base_idx`/index packing correctness is critical; corruption breaks runtime reads.
- **Study notes**: Trace `psy_mel_filterbank` field initialization upstream (especially `fft_bins`, `half_fft_bins`, freq bounds, scratch buffers) to validate preconditions.

---

### `sources/multimedia/sof/src/math/auditory/mel_filterbank_16.c`
- **Purpose**: Apply precomputed Mel filterbank to `icomplex16` FFT bins and emit per-band log energies (`int16_t`, Q8.7).
- **Important symbols/config**:
  - `psy_apply_mel_filterbank_16(...)`.
  - Builds `power_spectra` as normalized Q2.30 (`norm_int32(pmax)` + left shift).
  - Iterates packed filterbank data from `fb->data` (`next_idx/start_bin/num_bins/coeffs`).
  - Log conversion path:
    - Clamp with `AUDITORY_EPS_Q31`.
    - `base2_logarithm` minus `AUDITORY_LOG2_2P25_Q16`.
    - Compensation via `fb->scale_log2` and `bitshift`.
    - Scale by `fb->log_mult` to requested log basis.
- **Dependencies**: Fixed-point helpers/macros and `psy_mel_filterbank` layout from `auditory.h`.
- **Integration role**: Runtime 16-bit inference/extraction path after FFT, likely used in low-footprint pipelines.
- **Risks**:
  - If `fb->data` malformed, indexing can read invalid bins/coefficients.
  - `lshift`/`bitshift` mismatch causes level bias in log output.
  - Output saturation to `int16_t` can clip extreme energies.
- **Study notes**: Confirm caller-provided `power_spectra` length equals `half_fft_bins`; inspect where `bitshift` is derived in FFT stage.

---

### `sources/multimedia/sof/src/math/auditory/mel_filterbank_32.c`
- **Purpose**: 32-bit FFT variant of Mel filterbank application; outputs higher-precision log energies (`int32_t`, Q9.23).
- **Important symbols/config**:
  - `psy_apply_mel_filterbank_32(...)`.
  - Uses 64-bit intermediate power (`Q2.62`) then rescales to Q2.30.
  - Same packed filter traversal and log-domain corrections as 16-bit path.
  - Final scaling uses Q9.23 output (no saturation to int16).
- **Dependencies**: `icomplex32`, fixed-point math/log macros, shared `psy_mel_filterbank` data contract.
- **Integration role**: Higher dynamic-range/precision runtime path parallel to 16-bit implementation; selected by build config and caller type.
- **Risks**:
  - Same packed-data integrity dependency as 16-bit.
  - Conversion from Q2.62 to Q2.30 relies on normalization; wrong scaling propagates systematic error.
  - No final sat clamp may expose overflow concerns only if upstream invariants are violated.
- **Study notes**: Compare call sites choosing 16 vs 32 path and downstream consumers expecting Q9.23 scaling.

