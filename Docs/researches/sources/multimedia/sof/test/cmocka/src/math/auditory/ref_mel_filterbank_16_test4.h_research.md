# Research: sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_16_test4.h

Source group: `group-026116-9f2c32adc5f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/CMakeLists.txt`
- **Purpose:** Defines one `cmocka` test target `auditory`.
- **Important symbols/configuration:** `cmocka_test(auditory ...)` compiles test harness plus production auditory/math sources directly.
- **Dependencies:** `auditory.c`, auditory implementation, mel filterbank tables (16/32), and math helpers (`log_e`, `base2log`, `decibels`, `numbers`).
- **Integration role:** Ensures unit test binary links exactly the DSP math code paths under test.
- **Risks/study notes:** Direct source inclusion can diverge from normal library link flags/options used in other builds.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/auditory.c`
- **Purpose:** Main CMocka test harness for auditory math: Hz↔Mel conversion and Mel filterbank (16-bit and 32-bit paths).
- **Important symbols/configuration:** Error thresholds (`HZ_TO_MEL_*`, `MEL_TO_HZ_*`, `MEL_FB16_*`, `MEL_FB32_*`), `struct processing_module dummy`, `filterbank_16_test()`, `filterbank_32_test()`, 10 unit tests in `main()`.
- **Dependencies:** `cmocka`, SOF math APIs (`psy_hz_to_mel`, `psy_mel_to_hz`, `mod_psy_get_mel_filterbank`, `psy_apply_mel_filterbank_16/32`, `mod_psy_free_mel_filterbank`), generated reference headers.
- **Integration role:** Validates fixed-point DSP behavior against offline-generated references across multiple parameter sets (FFT size, mel bins, normalization, log scale, shift).
- **Risks/study notes:** Uses hardcoded frontend config (`samplerate=16000`, `100..7500 Hz`), exits process on allocation/setup failure (not a soft test failure), and tolerance-based checks may hide small regressions.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/mfcc_get_mel_filterbank.m`
- **Purpose:** MATLAB/Octave helper to construct Mel triangular filterbank and select log output scale.
- **Important symbols/configuration:** `param.high_freq/low_freq/num_mel_bins/norm_slaney/mel_log`, `state.fft_padded_size/half_fft_size`, output `state.triangles` and `state.log_scale`.
- **Dependencies:** `mfcc_hz_to_mel`, `mfcc_mel_to_hz`; optional MATLAB `designAuditoryFilterBank` for comparison plots.
- **Integration role:** Core reference-generation step for expected Mel band behavior used by C unit tests.
- **Risks/study notes:** Frequency-range validation exists, but optional MATLAB comparison uses `[0 fn]` range (can confuse comparison if low/high limits are expected); plotting toggles are manual debug aids.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/mfcc_hz_to_mel.m`
- **Purpose:** Converts Hz to Mel using natural-log formula.
- **Important symbols/configuration:** Constant `1126.9941805389` (`2595/log(10)`), equation `mel = c * log(1 + hz/700)`.
- **Dependencies:** None beyond MATLAB math functions.
- **Integration role:** Shared reference primitive for filterbank geometry and Hz↔Mel unit vectors.
- **Risks/study notes:** Assumes this specific Mel convention; alternate definitions would shift reference baselines.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/mfcc_mel_to_hz.m`
- **Purpose:** Inverse Mel-to-Hz conversion.
- **Important symbols/configuration:** `hz = 700 * (exp(mel / 1126.9941805389) - 1)`.
- **Dependencies:** None beyond MATLAB math functions.
- **Integration role:** Used in roundtrip reference generation and Slaney normalization boundary conversion.
- **Risks/study notes:** Must stay numerically paired with `mfcc_hz_to_mel.m` constant to avoid drift.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/mfcc_power_to_mel_log.m`
- **Purpose:** Converts complex FFT half-spectrum into log Mel-band energies.
- **Important symbols/configuration:** `p_lin = s_half .* conj(s_half)`, weighted sum with `state.triangles`, floor `param.pmin`, shift compensation `-2*shift*log(2)`, optional `top_db` clipping from peak.
- **Dependencies:** `state.triangles`, `state.log_scale` from filterbank setup.
- **Integration role:** Produces reference Mel-log outputs later quantized into C headers.
- **Risks/study notes:** `top_db` clipping can mask low-energy detail; shift compensation assumes power-domain scaling semantics.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/plot_filterbank_test.m`
- **Purpose:** Debug visualizer for C test output vs reference output.
- **Important symbols/configuration:** Loads `mel_filterbank_16.txt` and `mel_filterbank_32.txt`, applies `Q8.7` scale (`1/2^7`), plots absolute traces and residuals.
- **Dependencies:** Debug files emitted only if `DEBUGFILES` is enabled in `auditory.c`.
- **Integration role:** Human inspection tool for diagnosing mismatch patterns.
- **Risks/study notes:** Hardcoded build path (`build_ut/...`) and assumes debug files exist with exact two-column format.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_auditory.m`
- **Purpose:** Master generator for all auditory reference headers used by unit tests.
- **Important symbols/configuration:** Defines test matrix (tests 1–4, bits 16/32, FFT sizes 128/512/1024, Slaney on/off, `MEL_LOG`/`MEL_LOG10`/`MEL_DB`, shifts 0..3) and conversion test vectors.
- **Dependencies:** `mfcc_*` helpers plus external export helpers (`export_quant_qxy`, `export_vector`, `export_headerfile_open`, etc.).
- **Integration role:** Produces the golden datasets consumed by `auditory.c` CMocka tests.
- **Risks/study notes:** Random-input tests are generated from `rand` without explicit seed; in `get_ref_hz_to_mel`, `qrevhz` is quantized from `hz` (not computed `revhz`), which looks like a likely reference-generation bug or shortcut.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_hz_to_mel.h`
- **Purpose:** Golden vectors for Hz→Mel and Mel→Hz conversion tests.
- **Important symbols/configuration:** `HZ_TO_MEL_NPOINTS=100`, `ref_hz[100]`, `ref_mel[100]`, `ref_revhz[100]`.
- **Dependencies:** Included by `auditory.c`.
- **Integration role:** Baseline data for `test_hz_to_mel` and `test_mel_to_hz`.
- **Risks/study notes:** `ref_revhz` numerically matches `ref_hz` exactly in this header, consistent with the generator’s likely `qrevhz` issue.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_16_test1.h`
- **Purpose:** 16-bit golden dataset, test case 1.
- **Important symbols/configuration:** `FFT_SIZE=512`, `NUM_MEL_BINS=23`, `NORM_SLANEY=0`, `MEL_LOG=MEL_DB`, `SHIFT=0`; full-scale `real/imag` vectors (`32767`) and expected `mel_log[23]`.
- **Dependencies:** Consumed by `test_mel_filterbank_16_test1`.
- **Integration role:** Stresses high-level deterministic input for baseline behavior.
- **Risks/study notes:** Saturated input may hide dynamic-range corner cases.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_16_test2.h`
- **Purpose:** 16-bit golden dataset, test case 2.
- **Important symbols/configuration:** `FFT_SIZE=512`, `NUM_MEL_BINS=23`, `NORM_SLANEY=1`, `MEL_LOG=MEL_LOG`, `SHIFT=1`; randomized `real/imag`, expected negative `mel_log`.
- **Dependencies:** Consumed by `test_mel_filterbank_16_test2`.
- **Integration role:** Exercises Slaney normalization + natural-log mode under nontrivial spectrum.
- **Risks/study notes:** Single random snapshot; may not generalize coverage without additional seeds.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_16_test3.h`
- **Purpose:** 16-bit golden dataset, test case 3.
- **Important symbols/configuration:** `FFT_SIZE=128`, `NUM_MEL_BINS=10`, `NORM_SLANEY=0`, `MEL_LOG=MEL_LOG10`, `SHIFT=2`.
- **Dependencies:** Consumed by `test_mel_filterbank_16_test3`.
- **Integration role:** Covers small FFT and reduced band count with log10 scale.
- **Risks/study notes:** Smaller FFT changes bin resolution; good for detecting indexing/geometry issues not visible at 512-point FFT.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_16_test4.h`
- **Purpose:** 16-bit golden dataset, test case 4.
- **Important symbols/configuration:** `FFT_SIZE=1024`, `NUM_MEL_BINS=23`, `NORM_SLANEY=1`, `MEL_LOG=MEL_DB`, `SHIFT=3`.
- **Dependencies:** Consumed by `test_mel_filterbank_16_test4`.
- **Integration role:** Largest FFT scenario; validates scaling and accumulation at higher resolution.
- **Risks/study notes:** Large static arrays increase compile size/time and can obscure manual inspection.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_32_test1.h`
- **Purpose:** 32-bit golden dataset, test case 1.
- **Important symbols/configuration:** `FFT_SIZE=512`, `NUM_MEL_BINS=23`, `NORM_SLANEY=0`, `MEL_LOG=MEL_DB`, `SHIFT=0`; full-scale `int32` inputs (`INT32_MAX`) with 16-bit reference mel-log targets.
- **Dependencies:** Consumed by `test_mel_filterbank_32_test1`.
- **Integration role:** Baseline for 32-bit pipeline and Q-format conversion check (`Q9.23 >> 16` in test code).
- **Risks/study notes:** Saturated constant input is useful for determinism but limited spectral diversity.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_32_test2.h`
- **Purpose:** 32-bit golden dataset, test case 2.
- **Important symbols/configuration:** `FFT_SIZE=512`, `NUM_MEL_BINS=23`, `NORM_SLANEY=1`, `MEL_LOG=MEL_LOG`, `SHIFT=1`; randomized Q1.31-style vectors.
- **Dependencies:** Consumed by `test_mel_filterbank_32_test2`.
- **Integration role:** Validates normalized natural-log path in higher-precision arithmetic.
- **Risks/study notes:** Expected outputs are quantized to int16 reference domain; conversion truncation may hide tiny 32-bit differences.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_32_test3.h`
- **Purpose:** 32-bit golden dataset, test case 3.
- **Important symbols/configuration:** `FFT_SIZE=128`, `NUM_MEL_BINS=10`, `NORM_SLANEY=0`, `MEL_LOG=MEL_LOG10`, `SHIFT=2`.
- **Dependencies:** Consumed by `test_mel_filterbank_32_test3`.
- **Integration role:** Small-FFT 32-bit counterpart to 16-bit test3 for cross-width consistency.
- **Risks/study notes:** Short vectors improve test speed and isolate mapping logic.

### `sources/multimedia/sof/test/cmocka/src/math/auditory/ref_mel_filterbank_32_test4.h`
- **Purpose:** 32-bit golden dataset, test case 4.
- **Important symbols/configuration:** `FFT_SIZE=1024`, `NUM_MEL_BINS=23`, `NORM_SLANEY=1`, `MEL_LOG=MEL_DB`, `SHIFT=3`; large randomized 32-bit complex vectors and 16-bit mel-log references.
- **Dependencies:** Consumed by `test_mel_filterbank_32_test4`.
- **Integration role:** High-load scenario for precision, scaling, and accumulation behavior in 32-bit path.
- **Risks/study notes:** Largest fixture; any regeneration drift (tool versions, RNG state, quantizer behavior) can produce wide diffs and noisy review churn.

