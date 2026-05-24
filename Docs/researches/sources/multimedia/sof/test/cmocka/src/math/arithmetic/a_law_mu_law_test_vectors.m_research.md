# Research: sources/multimedia/sof/test/cmocka/src/math/arithmetic/a_law_mu_law_test_vectors.m

Source group: `group-026115-aa3c44cb2393`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/CMakeLists.txt`
- **Purpose:** Registers arithmetic-focused cmocka unit-test binaries.
- **Key symbols/config:** `cmocka_test(...)` targets: `scalar_power`, `base2_logarithm`, `exponential`, `square_root`, `base_10_logarithm`, `base_e_logarithm`, `a_law_codec`, `mu_law_codec`.
- **Dependencies:** Pulls implementation files from `${PROJECT_SOURCE_DIR}/src/math/...` into each test target.
- **Integration role:** Central wiring point that ensures test sources and math production sources are compiled together.
- **Risks/study notes:** Build coupling is file-path-sensitive; moving math source files will silently break tests until CMake is updated.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/a_law_codec.c`
- **Purpose:** Bit-exact regression tests for A-law encode/decode.
- **Key symbols/config:** `test_a_law_encode`, `test_a_law_decode`, `REF_DATA_SAMPLE_COUNT`, `sofm_a_law_encode`, `sofm_a_law_decode`.
- **Dependencies:** `sof/math/a_law.h`, generated vectors from `ref_chirp_mono_8k_s16.h` and `a_law_codec.h`, cmocka.
- **Integration role:** Verifies codec behavior against frozen golden vectors for 4000 samples.
- **Risks/study notes:** Strict equality is good for deterministic fixed-point behavior but brittle if algorithm/spec changes intentionally.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/a_law_codec.h`
- **Purpose:** Golden A-law test vectors (encoded bytes + decoded PCM).
- **Key symbols/config:** `ref_alaw_enc_data[4000]`, `ref_alaw_dec_data[4000]`; generated comment includes source script and timestamp.
- **Dependencies:** Included by `a_law_codec.c`.
- **Integration role:** Serves as static oracle data for round-trip correctness checks.
- **Risks/study notes:** Large static arrays increase compile unit size; vectors can become stale if generation method changes.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/a_law_mu_law_test_vectors.m`
- **Purpose:** Generates `ref_chirp_mono_8k_s16.h`, `a_law_codec.h`, `mu_law_codec.h`.
- **Key symbols/config:** `sox`, `alaw`, `mulaw`, `bits=16`, `ts=0.5`, `fs=8e3`; local G.711-ish `alaw_enc/dec` and `mulaw_enc/dec`; header exporters.
- **Dependencies:** MATLAB/Octave functions (`chirp`, plotting), helper exports (`export_*`), optional `sox`, optional `../../../m` utilities.
- **Integration role:** Source-of-truth generation pipeline for reproducible codec test fixtures.
- **Risks/study notes:** In `sox` branch, `sox_mulaw_enc/dec` use `a-law` encoding strings (copy/paste issue), so enabling `sox=1` may generate incorrect μ-law fixtures.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/base2_logarithm.c`
- **Purpose:** Accuracy test for fixed-point base-2 logarithm.
- **Key symbols/config:** `CMP_TOLERANCE`, `uv[100]` test vector (Q32.0), `log2_lookup_table`, `base2_logarithm`.
- **Dependencies:** `sof/math/log.h`, `log2_tables.h`, format macros (`Q_CONVERT_QTOF`), cmocka.
- **Integration role:** Guards numeric quality of `base2_logarithm` against precomputed references.
- **Risks/study notes:** Coverage uses 100 fixed samples; edge/corner cases outside this sweep rely on other tests.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/base_10_logarithm.c`
- **Purpose:** Accuracy test for fixed-point `log10_int32`.
- **Key symbols/config:** `CMP_TOLERANCE`, `common_log10_ref_table` (UQ4.28), `uv[100]`.
- **Dependencies:** `sof/math/log.h`, cmocka, libc `fabs`.
- **Integration role:** Confirms fixed-point base-10 log implementation tracks reference table within tight error.
- **Risks/study notes:** Uses static reference data and scale assumptions (`/ (1<<28)`); any Q-format contract change will fail broadly.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/base_e_logarithm.c`
- **Purpose:** Accuracy test for fixed-point natural log (`ln_int32`).
- **Key symbols/config:** `CMP_TOLERANCE`, `natural_log_lookup_table` (UQ5.27), `uv[100]`.
- **Dependencies:** `sof/math/log.h`, cmocka.
- **Integration role:** Validates `ln_int32` against precomputed references.
- **Risks/study notes:** Same fixed sampling/tight-format coupling pattern as log10 test; robust for regression, limited for exploratory coverage.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/exponential.c`
- **Purpose:** Multi-function validation for exponential math: `sofm_exp_approx`, `sofm_exp_fixed`, `sofm_db2lin_fixed`.
- **Key symbols/config:** Tolerances (`ULP_TOLERANCE`, `ABS_DELTA_*`, `REL_DELTA_*`), ranges (`SOFM_EXP_FIXED_ARG_MIN/MAX`), helpers `saturate32`, `gen_testvector_linspace_int32`, `ref_exp`, `ref_db2lin`.
- **Dependencies:** `sof/math/exp_fcn.h`, cmocka, libc `exp/pow/fabs`.
- **Integration role:** Main numeric QA harness for exponential and dB-to-linear conversion kernels.
- **Risks/study notes:** Very high relative tolerances near zero can hide practical regressions there; tests are deterministic linspace sweeps, not randomized/stress-based.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/mu_law_codec.c`
- **Purpose:** Bit-exact regression tests for μ-law encode/decode.
- **Key symbols/config:** `test_mu_law_encode`, `test_mu_law_decode`, `sofm_mu_law_encode`, `sofm_mu_law_decode`.
- **Dependencies:** `sof/math/mu_law.h`, generated vectors from `ref_chirp_mono_8k_s16.h` and `mu_law_codec.h`, cmocka.
- **Integration role:** Ensures μ-law codec stays aligned with frozen golden vectors.
- **Risks/study notes:** Equality-based assertions are precise but unforgiving for intentional algorithmic tweaks.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/mu_law_codec.h`
- **Purpose:** Golden μ-law test vectors (encoded and decoded).
- **Key symbols/config:** `ref_mulaw_enc_data[4000]`, `ref_mulaw_dec_data[4000]`; generated metadata comment.
- **Dependencies:** Included by `mu_law_codec.c`.
- **Integration role:** Reference corpus for μ-law regression.
- **Risks/study notes:** Large embedded data; regeneration process quality directly determines trustworthiness.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/ref_chirp_mono_8k_s16.h`
- **Purpose:** Shared 4000-sample int16 chirp stimulus for A-law and μ-law tests.
- **Key symbols/config:** `REF_DATA_SAMPLE_COUNT 4000`, `chirp_mono_8k_s16[4000]`.
- **Dependencies:** Generated by MATLAB script; consumed by both codec tests.
- **Integration role:** Common deterministic input vector enabling consistent cross-codec comparison.
- **Risks/study notes:** Fixture is static; any intended waveform change requires coordinated regeneration of all dependent headers.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/scalar_power.c`
- **Purpose:** Accuracy regression for fixed-point scalar power (`power_int32`).
- **Key symbols/config:** `CMP_TOLERANCE`, nested sweep over `b[]` and `e[]` from `power_tables.h`, compares against `power_table`.
- **Dependencies:** `sof/math/power.h`, `power_tables.h`, cmocka.
- **Integration role:** Verifies base/exponent grid behavior and protects against numeric regressions.
- **Risks/study notes:** Table-driven coverage is only as broad as `power_tables.h`; non-tabulated edge behavior not directly exercised.

### FILE: `sources/multimedia/sof/test/cmocka/src/math/arithmetic/square_root.c`
- **Purpose:** Accuracy test for fixed-point sqrt (`sofm_sqrt_int16`).
- **Key symbols/config:** `CMP_TOLERANCE`, `sqrt_ref_table[]`, `uv[252]` (Q4.12 input), conversion via `Q_CONVERT_QTOF`.
- **Dependencies:** `sof/math/sqrt.h`, `rtos/string.h` (`memcpy_s`), cmocka.
- **Integration role:** Checks sqrt kernel output against dense reference table including high-end saturation inputs (`UINT16_MAX` entries).
- **Risks/study notes:** Relies on hardcoded reference precision; format/scale contract changes will trigger widespread mismatch.

