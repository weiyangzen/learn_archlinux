# Research: sources/multimedia/sof/src/include/sof/audio/coefficients/fft/twiddle_3072_32.h

Source group: `group-025878-3aa4ae6fe68b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/sof/audio/coefficients/fft/twiddle_16.h`

- **Purpose**: Precomputed fixed-point FFT twiddle factors for a 1024-point base (`Q1.15`), split into real/imag lookup tables.
- **Important symbols/config**:
  - `#define FFT_SIZE_MAX 1024`
  - `const int16_t twiddle_real_16[FFT_SIZE_MAX]` from `cos(i * 2π / FFT_SIZE_MAX)`
  - `const int16_t twiddle_imag_16[FFT_SIZE_MAX]` from `sin(i * 2π / FFT_SIZE_MAX)` with negative progression first (FFT-style sign convention).
- **Dependencies**: only `<stdint.h>`.
- **Integration role**: Shared coefficient source for 16-bit fixed-point FFT paths in SOF audio DSP code; avoids runtime trig generation and keeps deterministic numeric behavior.
- **Risks/observations**:
  - Header defines large global arrays directly; if included by multiple C translation units, can create duplicate-definition/link or binary-size issues depending on linkage/build pattern.
  - Quantization (`Q1.15`) introduces rounding error; acceptable for fixed-point FFT but affects SNR/noise floor.
  - Table is tied to size 1024; misuse with other FFT lengths can produce incorrect spectra.
- **Study notes**:
  - Imag table aligns with `e^{-j2πk/N}` convention (negative sine direction).
  - Symmetry/repetition pattern can be used to sanity-check regeneration scripts.

---

## `sources/multimedia/sof/src/include/sof/audio/coefficients/fft/twiddle_3072_32.h`

- **Purpose**: Precomputed 32-bit fixed-point twiddle set (`Q1.31`) for a “multi twiddle” path (likely mixed-radix/multi-size FFT support associated with 3072 workflows).
- **Important symbols/config**:
  - `#define FFT_MULTI_TWIDDLE_SIZE 2048`
  - `const int32_t multi_twiddle_real_32[FFT_MULTI_TWIDDLE_SIZE]`
  - `const int32_t multi_twiddle_imag_32[FFT_MULTI_TWIDDLE_SIZE]`
  - Comments indicate generation from `cos/sin(i * 2π / FFT_SIZE_MAX)`; this file itself exposes only `FFT_MULTI_TWIDDLE_SIZE`.
- **Dependencies**: only `<stdint.h>`.
- **Integration role**: Coefficient backend for higher-precision/multi-size FFT execution where a larger twiddle bank is needed than the 1024 baseline tables.
- **Risks/observations**:
  - Name/comment mismatch potential: file name implies `3072`, arrays use size `2048`; correctness depends on external index/decomposition logic.
  - Large ROM footprint (~16 KB for two int32 arrays).
  - Same header-defined-global risk as above if included broadly across C units.
- **Study notes**:
  - `Q1.31` gives better numeric fidelity than `Q1.15`.
  - Confirm in call sites how indices map from 3072 FFT stages into this 2048-entry table.

---

## `sources/multimedia/sof/src/include/sof/audio/coefficients/fft/twiddle_32.h`

- **Purpose**: Standard 1024-point twiddle tables in `Q1.31` for 32-bit fixed-point FFT computation.
- **Important symbols/config**:
  - `#define FFT_SIZE_MAX 1024`
  - `const int32_t twiddle_real_32[FFT_SIZE_MAX]`
  - `const int32_t twiddle_imag_32[FFT_SIZE_MAX]`
- **Dependencies**: only `<stdint.h>`.
- **Integration role**: Primary high-precision fixed-point twiddle source for FFT kernels needing 32-bit coefficient precision.
- **Risks/observations**:
  - Same direct-definition-in-header linkage/bloat risk.
  - Hardcoded to 1024 twiddle phase resolution; requires careful stride/index logic for smaller/larger FFT modes.
  - Although high precision, fixed-point multiply/accumulate paths still need overflow/scaling discipline in consuming kernels.
- **Study notes**:
  - Values match expected full-cycle cosine/sine lattice for 1024 points.
  - Compare against `twiddle_16.h` when analyzing precision/performance tradeoffs across DSP paths.

