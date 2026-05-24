# Research: sources/multimedia/sof/src/audio/drc/tune/sof_drc_generate_config.m

Source group: `group-025751-e1d2f3585aa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/drc/tune/sof_drc_build_blob.m`
- **Purpose:** Serializes a quantized DRC config struct into a byte blob with SOF ABI header for IPC3/IPC4 control transport.
- **Important symbols/config:**
  - `endian` (`little` default) controls byte packing shift table `sh`.
  - `ipc_ver` (`3` default) selects ABI format via `sof_get_abi(data_size, ipc_ver)`.
  - `data_size = 4 * (1 + 4 + num_coefs)` encodes size field + 4 reserved words + coefficient words.
  - Ordered field packing is explicit (22 config words), not reflection-based.
  - `word2byte()` does 32-bit word-to-4-byte conversion with bitshift/bitand.
- **Dependencies:** `sof_get_abi()` (external), MATLAB/Octave bit ops; implicit struct contract from `sof/src/include/user/drc.h` comment.
- **Integration role:** Final binary emission step before writing `.bin/.txt/.m4/.conf` artifacts used by topology/control tooling.
- **Risks:**
  - `num_coefs` uses `fieldnames(blob_struct)` count, but packing order is hardcoded; mismatch can corrupt `data_size`.
  - Missing field validation/type/range checks; absent fields fail at runtime.
  - Endianness typo in error text (`endiannes`) and no fallback.
- **Study notes:** Verify packed field order and Q-format alignment against runtime C struct; this is the critical ABI boundary.

### `sources/multimedia/sof/src/audio/drc/tune/sof_drc_gen_coefs.m`
- **Purpose:** Computes floating-point DRC coefficients from user-facing compressor params and sample rate.
- **Important symbols/config:**
  - Static curve: `db_threshold`, `db_knee`, `ratio`, `linear_threshold`, `slope`.
  - Knee model: `K` from `k_at_slope()` bisection-like geometric search (15 iterations), then `knee_alpha/beta/threshold`, `ratio_base`.
  - Makeup/temporal terms: `master_linear_gain`, `one_over_attack_frames`, `sat_release_frames_inv_neg`, `sat_release_rate_at_neg_two_db`.
  - Adaptive release polynomial coefficients `kA..kE` from `release_zone .* release_frames`.
  - Debug prints: raw `params` and final `coefs`.
- **Dependencies:** `db2mag`, `mag2db`, optional Octave `control` pkg load, local helpers (`k_at_slope`, `slope_at`, `knee_curve`).
- **Integration role:** Primary DSP-design stage feeding quantization (`sof_drc_generate_config`) and plotting.
- **Risks:**
  - No input validation for `release_zone` length/shape, negative/zero times, extreme ratio/knee.
  - Hardcoded iteration count may underfit edge cases.
  - `for i=1:100` assumptions in downstream plot code couple to vector length expectations.
- **Study notes:** This file contains the core compressor tuning math; review against WebAudio dynamics compressor references and SOF runtime behavior for equivalence.

### `sources/multimedia/sof/src/audio/drc/tune/sof_drc_generate_config.m`
- **Purpose:** Quantizes float coefficients into fixed-point integer config fields expected by firmware ABI.
- **Important symbols/config:**
  - Uses `sof_eq_coef_quant(value, 32, frac_bits)` with per-field Q formats:
    - Q8.24: thresholds/ratio/gain-like dB-linear terms.
    - Q2.30: time/slope/normalized terms.
    - Q12.20: `K`.
    - Q20.12: release polynomial `kA..kE`.
  - `kSpacingDb` is copied without quantization helper.
  - Prints `config` for inspection.
- **Dependencies:** `sof_eq_coef_quant` from shared tuning utilities.
- **Integration role:** ABI preparation layer between float design (`gen_coefs`) and byte packing (`build_blob`).
- **Risks:**
  - Potential overflow/saturation behavior depends entirely on `sof_eq_coef_quant`; not checked here.
  - Mixed handling of `kSpacingDb` may create type inconsistency if non-integer/out-of-range.
- **Study notes:** Q-format choices are key to firmware compatibility and numeric stability; confirm with DRC C struct field definitions.

### `sources/multimedia/sof/src/audio/drc/tune/sof_drc_paths.m`
- **Purpose:** Adds/removes required relative MATLAB/Octave paths for common SOF tuning helpers.
- **Important symbols/config:**
  - Relative paths: `../../../../tools/tune/common` and `../../eq_iir/tune`.
  - `enable` boolean gates `addpath` vs `rmpath`.
- **Dependencies:** Filesystem layout assumptions of SOF repo.
- **Integration role:** Lightweight environment bootstrap/teardown used by example script.
- **Risks:**
  - Fragile relative paths if invoked from unexpected working directory or moved files.
  - No existence checks or idempotence guards.
- **Study notes:** Keep path management near entrypoints; migration to absolute paths (`fileparts(mfilename('fullpath'))`) would reduce invocation fragility.

### `sources/multimedia/sof/src/audio/drc/tune/sof_drc_plot_db_curve.m`
- **Purpose:** Visualizes DRC static transfer curve in dB domain for sanity-checking tuning results.
- **Important symbols/config:**
  - Plot window centered around threshold/knee with half-range `max(coefs.db_knee, 20)`.
  - `db_curve()` piecewise: below threshold (`y=x` offset), knee region (`db_knee_curve`), above knee (slope line).
  - `db_knee_curve()` uses `knee_alpha + knee_beta * exp(-K*x)` in magnitude then converts to dB.
  - Draws reference lines for threshold, knee threshold, and unity line.
- **Dependencies:** MATLAB/Octave plotting; `db2mag`/`mag2db`; optional Octave `control`.
- **Integration role:** Diagnostic output in `sof_example_drc` flow, not part of exported control data.
- **Risks:**
  - `for i = 1:100` hardcodes sample count; breaks if `db_xs` length changes.
  - No figure lifecycle handling (reuse/hold state side effects possible in batch runs).
- **Study notes:** Useful for quick visual regression checks when changing knee/ratio math.

### `sources/multimedia/sof/src/audio/drc/tune/sof_example_drc.m`
- **Purpose:** End-to-end example/export driver generating multiple DRC presets and writing IPC3/IPC4 artifacts.
- **Important symbols/config:**
  - Defines baseline params (`threshold`, `knee`, `ratio`, `attack`, `release`, `pre_delay`, `release_zone`, `release_spacing`, `post_gain`).
  - Exports four profiles: `passthrough`, `enabled`, `speaker_default`, `dmic_default`.
  - Output targets across topology/control trees:
    - topology1 m4, topology2 conf
    - IPC3/IPC4 binary blobs and ALSA text
  - Fixed `sample_rate = 48000`, `endian = "little"`.
- **Dependencies:** `sof_drc_paths`, `sof_drc_gen_coefs`, `sof_drc_generate_config`, `sof_drc_build_blob`, and writers `sof_tplg_write`, `sof_tplg2_write`, `sof_ucm_blob_write`, `sof_alsactl_write`.
- **Integration role:** Practical recipe for producing deployable DRC config files consumed by SOF topology and `sof-ctl` workflows.
- **Risks:**
  - Assumes repository-relative output directories exist/writable.
  - No error handling around writer calls.
  - Mutable `params` reused across presets; easy to accidentally carry unintended values between profiles.
- **Study notes:** This is the best execution trace to understand full pipeline: params -> coefs -> quantized config -> ABI blob -> deployment artifacts + plot.

