# Research: sources/multimedia/sof/test/cmocka/src/math/fft/ref_ifft_multi_1536_32.h

Source group: `group-026120-98d2bb835b6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/cmocka/src/math/fft/ref_ifft_multi_1024_32.h`

- **Purpose**: Auto-generated Q31 reference vectors for one 1024-point IFFT test case in SOF cmocka math/FFT tests.
- **Key symbols/config**:
  - `REF_SOFM_IFFT_MULTI_1024_NUM_TESTS` = `1`
  - `ifft_in_real_1024_q31[1024]`, `ifft_in_imag_1024_q31[1024]` (frequency-domain input)
  - `ifft_ref_real_1024_q31[1024]`, `ifft_ref_imag_1024_q31[1024]` (expected time-domain output)
  - Provenance comment shows generator script/version: `ref_fft_multi.m v1.9-rc1...`
- **Dependencies**: Requires `int32_t` (`<stdint.h>` via including test code). No functions; data-only header consumed by test sources.
- **Integration role**: Golden dataset for regression of 32-bit fixed-point IFFT implementation at size 1024 (power-of-two path).
- **Risks**:
  - Very large static tables increase compile/object size.
  - Regeneration drift (script/version change) can alter expected values.
  - Fixed-point scaling/saturation mismatches can cause false failures.
- **Study notes**:
  - `ifft_ref_imag_1024_q31` is all zeros, indicating expected real-only reconstruction.
  - Input looks Hermitian-structured (consistent with real time-domain output checks).

## `sources/multimedia/sof/test/cmocka/src/math/fft/ref_ifft_multi_1536_32.h`

- **Purpose**: Auto-generated Q31 reference vectors for one 1536-point IFFT test case.
- **Key symbols/config**:
  - `REF_SOFM_IFFT_MULTI_1536_NUM_TESTS` = `1`
  - `ifft_in_real_1536_q31[1536]`, `ifft_in_imag_1536_q31[1536]`
  - `ifft_ref_real_1536_q31[1536]`, `ifft_ref_imag_1536_q31[1536]`
- **Dependencies**: Same pattern: `int32_t` type and consuming cmocka FFT test harness.
- **Integration role**: Golden data for non-power-of-two length (1536 = 3×2^9), useful for mixed-radix/extended IFFT path coverage.
- **Risks**:
  - Non-power-of-two path is algorithmically more fragile; this vector is high-value but only single-case.
  - Any Q-format normalization difference across implementations will show large numeric divergence.
- **Study notes**:
  - Imaginary reference output is entirely zero again, confirming real-signal reconstruction target.
  - Large magnitude variation in `ifft_ref_real` stresses headroom and saturation behavior.

## `sources/multimedia/sof/test/cmocka/src/math/fft/ref_ifft_multi_24_32.h`

- **Purpose**: Small 24-point Q31 IFFT reference set for one test case.
- **Key symbols/config**:
  - `REF_SOFM_IFFT_MULTI_24_NUM_TESTS` = `1`
  - `ifft_in_real_24_q31[24]`, `ifft_in_imag_24_q31[24]`
  - `ifft_ref_real_24_q31[24]`, `ifft_ref_imag_24_q31[24]`
- **Dependencies**: Data-only header; `int32_t` and test harness integration.
- **Integration role**: Exercises tiny non-power-of-two transform (24 = 3×2^3), good for corner behavior and indexing correctness.
- **Risks**:
  - Single vector may not catch all small-size edge cases.
  - Near-peak Q31 values in reference real output can expose saturation/rounding policy differences.
- **Study notes**:
  - Compact file makes it useful for manual sanity checks and debugging expected-vs-actual dumps.
  - `ifft_ref_imag_24_q31` all zeros confirms real-output expectation.

## `sources/multimedia/sof/test/cmocka/src/math/fft/ref_ifft_multi_256_32.h`

- **Purpose**: Auto-generated 256-point Q31 IFFT golden vectors for one test.
- **Key symbols/config**:
  - `REF_SOFM_IFFT_MULTI_256_NUM_TESTS` = `1`
  - `ifft_in_real_256_q31[256]`, `ifft_in_imag_256_q31[256]`
  - `ifft_ref_real_256_q31[256]`, `ifft_ref_imag_256_q31[256]`
- **Dependencies**: `int32_t` plus consumer test code in cmocka FFT suite.
- **Integration role**: Mid-size power-of-two coverage for common radix-2/4 style implementation paths.
- **Risks**:
  - Reference arrays are static snapshots; upstream generator or math-library changes require coordinated refresh.
  - Performance-oriented FFT changes may pass numerically only if scaling conventions stay identical.
- **Study notes**:
  - Imaginary reference output is all zeros; test likely validates real reconstruction from conjugate-symmetric spectrum.
  - Good “middle” case between tiny (`24`) and large (`1024`/`1536`) vectors for bisecting regressions.

