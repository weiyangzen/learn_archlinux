# Research: sources/multimedia/sof/test/cmocka/src/math/window/ref_window_rectangular.h

Source group: `group-026123-abb3c0c009b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/CMakeLists.txt`
- **Purpose:** Defines a single cmocka test target `window` for window-function validation.
- **Important symbols/config:** `cmocka_test(window ...)`; explicit source list includes test file plus math implementations.
- **Dependencies:** Pulls in `window.c` test harness and DSP math sources: `window.c`, `trig.c`, `log_e.c`, `base2log.c`, `decibels.c`.
- **Integration role:** Ensures window tests are built with the same low-level math code paths used by SOF math routines.
- **Risks/study notes:** Manual source enumeration can drift if window implementation dependencies change.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/mfcc_blackman.m`
- **Purpose:** MATLAB/Octave reference generator for Blackman-like MFCC window coefficients.
- **Important symbols/config:** `mfcc_blackman(win_length, a0)`; default `a0=0.42` (Kaldi-aligned comment); computes `alpha`, `a1`, `a2`.
- **Dependencies:** Uses built-in `cos`, `pi`, vector construction.
- **Integration role:** Supplies reference behavior for producing fixed-point header fixtures via `ref_window.m`.
- **Risks/study notes:** Formula uses `cos(2 * a * n / win_length)` (nonstandard vs common Blackman forms with `N-1` denominator), so matching C implementation likely relies on this exact definition rather than textbook Blackman.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/mfcc_povey.m`
- **Purpose:** MATLAB/Octave reference generator for Povey window used in MFCC pipelines.
- **Important symbols/config:** `mfcc_povey(win_length)`; formula `(0.5 - 0.5*cos(a*n))^0.85`.
- **Dependencies:** Built-in trig/power operations.
- **Integration role:** Produces reference coefficients later quantized into test headers.
- **Risks/study notes:** Exponent `0.85` is algorithm-defining; even small numeric differences across implementations can affect fixed-point rounding near edges.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/ref_window.m`
- **Purpose:** Generates C header fixtures for multiple window types.
- **Important symbols/config:** `ref_window()` calls `get_ref_window()` for rectangular/blackman/hamming/povey; lengths are hardcoded (16/160/256/200).
- **Dependencies:** MATLAB functions `boxcar`, `hamming`, local `mfcc_blackman`, `mfcc_povey`; helper functions `quant_s16`, `export_headerfile`.
- **Integration role:** Bridge from floating-point reference definitions to int16 lookup arrays consumed by cmocka tests.
- **Risks/study notes:** `quant_s16` saturates to Q15 range; regeneration year in header is dynamic (`datestr(now,'yyyy')`), so byte-for-byte diffs may include metadata-only changes.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/ref_window_blackman.h`
- **Purpose:** Frozen int16 reference vector for Blackman window test case.
- **Important symbols/config:** `LENGTH_BLACKMAN 160`, `static const int16_t ref_blackman[...]`.
- **Dependencies:** Consumed by `window.c`.
- **Integration role:** Golden dataset for RMS error comparison against `win_blackman_16b`.
- **Risks/study notes:** Tail includes slight negative value (`-8`), indicating quantization/definition specifics; any implementation using a different Blackman variant may fail despite being mathematically “reasonable.”

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/ref_window_hamming.h`
- **Purpose:** Frozen int16 reference vector for Hamming window.
- **Important symbols/config:** `LENGTH_HAMMING 256`, symmetric Q15-scaled array peaking at `32767`.
- **Dependencies:** Included by `window.c`.
- **Integration role:** Golden reference for `win_hamming_16b` correctness.
- **Risks/study notes:** Strict fixture locks exact rounding behavior; alternate rounding policies can trigger small but test-relevant RMS deltas.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/ref_window_povey.h`
- **Purpose:** Frozen int16 reference vector for Povey window.
- **Important symbols/config:** `LENGTH_POVEY 200`, symmetric array from `0` at ends to near full-scale center.
- **Dependencies:** Included by `window.c`.
- **Integration role:** Golden reference for `win_povey_16b`.
- **Risks/study notes:** Pow-based window shape is sensitive to numeric precision; fixed fixture ensures deterministic validation across toolchains.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/ref_window_rectangular.h`
- **Purpose:** Frozen int16 reference for rectangular window.
- **Important symbols/config:** `LENGTH_RECTANGULAR 16`, all values `32767`.
- **Dependencies:** Included by `window.c`.
- **Integration role:** Baseline sanity case for trivial window generation.
- **Risks/study notes:** Limited to one short length; does not stress length-scaling edge cases for rectangular path.

## FILE: `sources/multimedia/sof/test/cmocka/src/math/window/window.c`
- **Purpose:** cmocka test harness validating int16 window generators against reference headers using RMS error.
- **Important symbols/config:** `MAX_ERR_RMS=1.0` LSB threshold; `test_window()` dispatches by string to `win_rectangular_16b`, `win_blackman_16b(...WIN_BLACKMAN_A0_Q15)`, `win_hamming_16b`, `win_povey_16b`; `window_delta_rms()` computes metric.
- **Dependencies:** `cmocka`, `math.h` (`sqrt`), SOF API `<sof/math/window.h>`, four reference headers; linked math backend via CMake.
- **Integration role:** Regression guard for fixed-point DSP window behavior and coefficient consistency.
- **Risks/study notes:** String-based dispatch/`exit()` in helper is unusual for unit tests (hard exit on bad name); `MAX_STR_SIZE` and `MAX_WIN_LENGTH` are unused; reference lengths are fixed so coverage is narrow (no parameter sweep).

