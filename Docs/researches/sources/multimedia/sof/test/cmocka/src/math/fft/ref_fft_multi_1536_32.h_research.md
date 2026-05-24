# Research: sources/multimedia/sof/test/cmocka/src/math/fft/ref_fft_multi_1536_32.h

Source group: `group-026118-4367c3ad1c4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/src/math/fft/CMakeLists.txt`
- **Purpose:** Declares three cmocka test executables: `fft`, `dft3`, `fft_multi`.
- **Important symbols/config:** `cmocka_test(<name> ...)` lists each test source plus required SOF math/audio/IPC/pipeline sources.
- **Dependencies:** FFT core (`fft_common`, `fft_16/32`, `fft_multi*`), audio buffer/component stack, IPC helpers, and cmocka mocks.
- **Integration role:** Test wiring layer; ensures math tests link against enough runtime scaffolding to run outside full firmware runtime.
- **Risks:** Large link surface increases coupling; unrelated platform/runtime changes can break math tests.

### `sources/multimedia/sof/test/cmocka/src/math/fft/dft3.c`
- **Purpose:** Accuracy test for `dft3_32()` against precomputed Q31 reference vectors.
- **Important symbols/config:**  
  - `SOFM_DFT3_MAX_ERROR_ABS=3.1`, `SOFM_DFT3_MAX_ERROR_RMS=1.1`  
  - `DFT_SIZE=3`, `REF_SOFM_DFT3_NUM_TESTS` from generated header.
- **Dependencies:** `sof/math/fft.h` (`dft3_32`), `ref_dft3_32.h`, cmocka, `sqrt` from libm.
- **Integration role:** Validates fixed-point 3-point DFT kernel precision and regression stability.
- **Risks:** Only one transform size/path (N=3); no allocation/error-path coverage.
- **Study notes:** Compare tolerance choice to kernel quantization design in FFT implementation docs/code.

### `sources/multimedia/sof/test/cmocka/src/math/fft/fft.c`
- **Purpose:** End-to-end FFT/IFFT tests for 16-bit and 32-bit paths, including mono and 2-channel packed-real usage.
- **Important symbols/config:**  
  - SNR thresholds: `FFT_DB_TH`, `FFT_DB_TH_16`, `MIN_SNR_*`  
  - Test sine settings (`SINE_FS=48000`, `SINE_FREQ=4*(48000/256)`).
  - Helper wrappers: `fft_real`, `ifft_complex`, `fft_real_2`, plus 16-bit variants.
- **Dependencies:** SOF module FFT plan APIs (`mod_fft_plan_new/free`, `fft_execute_16/32`), buffer/audio stream APIs, cmocka, libm.
- **Integration role:** Exercises FFT API in realistic SOF buffer/component context, not just raw math calls.
- **Risks:**  
  - `buffer_new()` return values are not checked before dereference.  
  - Helper functions silently `return` on bad channel/size, which can hide setup errors.  
  - Uses fixed thresholds tied to current implementation/noise behavior.
- **Study notes:** Inspect `mod_fft_plan_new` scaling conventions; FFT/IFFT SNR assertions depend on exact normalization.

### `sources/multimedia/sof/test/cmocka/src/math/fft/fft_multi.c`
- **Purpose:** Validates `fft_multi_execute_32()` for multiple non-power-of-two/power-of-two sizes and IFFT mode.
- **Important symbols/config:**  
  - Error limits: `FFT_MAX_ERROR_*`, `IFFT_MAX_ERROR_*`  
  - Sizes tested: FFT `{96,512,768,1024,1536,3072}`; IFFT `{24,256,1024,1536,3072}`.
- **Dependencies:** `mod_fft_multi_plan_new/free`, `fft_multi_execute_32`, many generated reference headers, cmocka/libm.
- **Integration role:** Regression gate for generalized “multi-size” FFT planner/backend (generic + HiFi3).
- **Risks:**  
  - Debug files `debug_fft_multi_in.txt/out.txt` always written; can affect CI cleanliness/perf.  
  - `fopen()` results are unchecked before `fprintf`.  
  - Duplicate 3072 FFT test invocation appears intentional or accidental redundancy.  
  - `assert_true(false)` on alloc failure may skip cleanup paths.
- **Study notes:** Verify why 3072 FFT is run twice and whether file I/O should be guarded behind debug flags.

### `sources/multimedia/sof/test/cmocka/src/math/fft/input.h`
- **Purpose:** Provides static input waveform data (`input_samples`) for FFT tests.
- **Important symbols/config:** `int input_samples[FFT_SIZE_MAX]` containing Q31-like sine samples (`freq=1000Hz` comment).
- **Dependencies:** Requires `FFT_SIZE_MAX` definition from included test/FFT headers.
- **Integration role:** Deterministic test vector source for the 2-channel FFT test path.
- **Risks:** Non-`static` global symbol can cause ODR/link collisions if included in multiple translation units.
- **Study notes:** Confirm `FFT_SIZE_MAX` matches current largest test consumption to avoid silent truncation assumptions.

### `sources/multimedia/sof/test/cmocka/src/math/fft/ref_dft3.m`
- **Purpose:** MATLAB/Octave generator for `dft3` Q31 input/reference header.
- **Important symbols/config:** `N=3`, `num_tests=100`, explicit max/min int32 stress cases in first two tests.
- **Dependencies:** Helper export functions (`export_*`), MATLAB `fft`, repo `../../../m` scripts.
- **Integration role:** Source-of-truth generator for golden vectors used by `dft3.c`.
- **Risks:**  
  - Random vectors are not seeded; regeneration is non-reproducible unless externally controlled.  
  - Uses current git describe (may embed `-dirty`) into header comments.
- **Study notes:** If reproducibility matters in CI, add deterministic RNG seed (as done in `ref_fft_multi.m`).

### `sources/multimedia/sof/test/cmocka/src/math/fft/ref_dft3_32.h`
- **Purpose:** Generated golden data for DFT3 Q31 tests.
- **Important symbols/config:** `REF_SOFM_DFT3_NUM_TESTS 100`; arrays for input real/imag and reference real/imag (length `300` each).
- **Dependencies:** Consumed directly by `dft3.c`.
- **Integration role:** Locks numerical behavior of `dft3_32` to known outputs.
- **Risks:** Regeneration drift (toolchain/RNG/script changes) can change baselines without algorithm changes.
- **Study notes:** Header timestamp/git describe is useful for provenance; keep script+header in sync during updates.

### `sources/multimedia/sof/test/cmocka/src/math/fft/ref_fft_multi.m`
- **Purpose:** Generates multi-size FFT/IFFT Q31 golden vectors.
- **Important symbols/config:**  
  - Deterministic RNG: `rand('twister', 0)`  
  - Config toggles: `opt.ifft`, `opt.sine`, `opt.rand`, `opt.dc`, `opt.num_tests=1`  
  - FFT sizes and IFFT sizes match `fft_multi.c`.
  - For IFFT inputs, enforces Hermitian symmetry.
- **Dependencies:** MATLAB `fft/ifft/kaiser`, export helper scripts.
- **Integration role:** Produces all reference headers used by `fft_multi` cmocka tests.
- **Risks:**  
  - Uses only one test per size, mostly sine-based; limited coverage of pathological/random spectra.  
  - Numeric behavior tied to MATLAB function versions/window behavior.
- **Study notes:** Expand `opt.num_tests`/`opt.rand` for broader regression coverage if runtime budget allows.

### `sources/multimedia/sof/test/cmocka/src/math/fft/ref_fft_multi_1024_32.h`
- **Purpose:** Generated Q31 vectors for 1024-point FFT multi test.
- **Important symbols/config:** `REF_SOFM_FFT_MULTI_1024_NUM_TESTS 1`; includes `fft_in_real_1024_q31`, `fft_in_imag_1024_q31` (all zeros), and reference real/imag outputs.
- **Dependencies:** Included by `fft_multi.c`.
- **Integration role:** Golden dataset for one deterministic 1024-point forward FFT case.
- **Risks:** Single-case coverage; all-zero imag input means mostly real-input scenario, less complex-valued stress.
- **Study notes:** Good for deterministic regression; pair with random complex input vectors for stronger bug detection.

### `sources/multimedia/sof/test/cmocka/src/math/fft/ref_fft_multi_1536_32.h`
- **Purpose:** Generated Q31 vectors for 1536-point FFT multi test.
- **Important symbols/config:** `REF_SOFM_FFT_MULTI_1536_NUM_TESTS 1`; contains real input, zero imag input, and reference real/imag spectra.
- **Dependencies:** Included by `fft_multi.c`.
- **Integration role:** Validates non-power-of-two large-size forward FFT path.
- **Risks:** Same baseline limits as 1024 header (single deterministic real-input case).
- **Study notes:** 1536 is especially useful to catch planner/radix-mix issues; consider adding additional phase/random complex cases.

