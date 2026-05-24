# Research: sources/multimedia/sof/tools/test/audio/std_utils/thdnf_test_measure.m

Source group: `group-026169-d0c34a277f7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/aap_test_input.m`
- Purpose: Builds alias-product test stimulus (AES17 6.6.6) as a swept-tone sequence plus marker framing.
- Important symbols/configuration: `test.f` starts with fixed 997 Hz reference, then `logspace(f_start..f_end)` with at least `max(1/3-oct steps, 50)` points; tone config `is/ie=20 ms`, `tr=10 ms`, `tc=20`, `a_db=-20`, `tl=max(tc/min(f), 0.2)`.
- Dependencies: `mix_sweep()` for signal generation/file output; struct fields such as `fmt`, `fs`, `bits_in`, `nch`, `ch`.
- Integration role: Input-side companion for `aap_test_measure`; defines timing/frequency grid the measurement logic assumes.
- Risks: `ch==0` randomization reduces reproducibility; no validation for nonpositive frequencies before `logspace/log`; argument error string has typo.
- Study notes: 997 Hz is the normalization anchor reused across multiple tests; marker/search timing (`sm/em/mt`) is central to robust capture alignment.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/aap_test_measure.m`
- Purpose: Measures alias attenuation from captured sweep and reports worst-case alias level relative to 997 Hz.
- Important symbols/configuration: Per-tone windowed RMS (`hamming(nt_use)` + `level_dbfs`); `test.m = m0(2:end)-m0(1)`; `test.aap = max(test.m)`; pass/fail via `aap_max`.
- Dependencies: `load_test_output`, `find_test_signal`, `level_dbfs`, plotting (`semilogx`).
- Integration role: Analysis-side companion to `aap_test_input`; emits sorted frequency/response vectors for reporting/plots.
- Risks: Assumes sync and segmenting are valid; `m_ref` assigned but unused; no explicit handling if `find_test_signal` returns empty.
- Study notes: Sorting after removing reference reorders output for plotting while preserving relative metric definition.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/aip_test_input.m`
- Purpose: Builds image-product test sweep input (AES17 6.6.7).
- Important symbols/configuration: Forces `test.f_start = 20`; sets `test.fu = max(f_start,f_end)` for later LPF/HPF design; uses 997 Hz reference + 1/3-octave-like sweep (`steps=n_thirdoct`); `tl=3 s`, `a_db=-20`.
- Dependencies: `mix_sweep`; runtime fields (`fmt`, `fs`, `ch`, `nch`, `bits_in`).
- Integration role: Provides stimulus and key config (`fu`, timing) consumed by `aip_test_measure`.
- Risks: Overwrites caller-provided `f_start`; random channel selection if `ch==0`; no lower bound on `steps` unlike AAP.
- Study notes: `fu` is a cross-file contract used to separate fundamental and image/noise energy in measurement.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/aip_test_measure.m`
- Purpose: Estimates image attenuation by removing fundamental and low-band content, then measuring remaining high-frequency energy.
- Important symbols/configuration: For each tone: LPF (`stdlpf_get`), notch (`stdnotch_get`), HPF (`stdhpf_get`); uses `t_skip=1.0 s`; metric `test.m = mn(2:end)-ml(1)` and `test.aip=max(test.m)`.
- Dependencies: `load_test_output`, `find_test_signal`, `stdlpf_get`, `stdhpf_get`, `stdnotch_get`, `level_dbfs`.
- Integration role: Output-side companion to `aip_test_input`; checks `aip_max` threshold and plots semilog response.
- Risks: Requires usable tone duration after 1 s skip; if too short, indexing can underflow; assumes `fu` was set upstream.
- Study notes: Reference normalization uses the LPF-measured 997 Hz point (`ml(1)`), not per-frequency fundamentals.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/dr_test_input.m`
- Purpose: Creates low-level single-tone input for dynamic range testing (AES17 6.2.3 framing, DR-style measurement).
- Important symbols/configuration: 997 Hz at `-60 dBFS`, `tl=3 s`, long start ignore `is=1 s`, plus marker/sync settings.
- Dependencies: `mix_sweep`; input struct fields (`fmt`, `fs`, `bits_in`, `ch`, `nch`).
- Integration role: Feeds `dr_test_measure` with known low-level tone suitable for notch+weighting noise floor extraction.
- Risks: Random channel when `ch==0`; minimal field validation in default/non-default paths.
- Study notes: Large `is` helps suppress startup artifacts before DR extraction.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/dr_test_measure.m`
- Purpose: Computes dynamic range by removing tone, applying weighting, and comparing residual vs output tone level.
- Important symbols/configuration: `stdnotch(x,f,fs)` then `stdweight(...)`; `dr_db = level_out - level_final - test.a_db`; pass if `dr_db >= dr_db_min`.
- Dependencies: `load_test_output`, `find_test_signal`, `stdnotch`, `stdweight`, `level_dbfs`.
- Integration role: DR result generator in the AES17-style suite.
- Risks: `level_in` variable unused; weighting/notch transient handling depends on prior trim quality; no empty-sync guard after `find_test_signal`.
- Study notes: CCIR/ITU weighting (`stdweight`) materially affects residual noise metric and must match standard intent.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/fr_test_input.m`
- Purpose: Produces dense swept-tone stimulus for frequency-response characterization (AES17 6.2.3).
- Important symbols/configuration: Unique random file IDs; `f_ref=997`, `f_min=20`; density `6 pts/oct` in quick mode or `35 pts/oct` otherwise; downward extension below 997 by multiplicative ratio.
- Dependencies: `mix_sweep`; requires fields including `quick`, `f_max`, `fmt`, `bits_in`.
- Integration role: Defines frequency grid and timing assumptions consumed by `fr_test_measure`.
- Risks: Missing `test.quick` field can error; random filenames impact deterministic artifact naming.
- Study notes: High-density non-quick mode is intended to resolve cutoff behavior (e.g., -3 dB point).

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/fr_test_measure.m`
- Purpose: Measures per-channel frequency response, ripple/mask compliance, and `-3 dB` bandwidth.
- Important symbols/configuration: Two validation modes (ripple window via `fr_lo/fr_hi/fr_rp_max_db` or mask arrays); per-tone windowed `level_dbfs(...)-a_db`, normalized at nearest 997 Hz; `fr3db_hz` from last bin above `-3 dB`.
- Dependencies: `load_test_output`, `find_test_signal`, `level_dbfs`, `interp1`, plotting stack.
- Integration role: Core FR validator/plotter with support for multi-channel combined displays.
- Risks: Indexing bug risk in ripple range (`idx1` computed on subset but reused as global indices); mask failure frequency reporting index can mismatch subset; some mask variables used from last loop during plotting.
- Study notes: Channel loop maps `x(:,j)` while iterating `channel=test.ch`; verify capture channel ordering matches this assumption.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/g_test_input.m`
- Purpose: Generates single-tone gain test input (AES17 6.2.2).
- Important symbols/configuration: 997 Hz, `-20 dBFS`, `tl=0.5 s`, marker/sync timing; random-ID filenames.
- Dependencies: `mix_sweep`; fields `fmt`, `fs`, `bits_in`, `ch`, `nch`.
- Integration role: Stimulus side for `g_test_measure`.
- Risks: Default branch sets `test.bits` (not `bits_in`), but later prints `bits_in`; can break default path.
- Study notes: Short tone length implies sync and settle settings are important for robust measured gain.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/g_test_measure.m`
- Purpose: Computes gain error per channel against expected values.
- Important symbols/configuration: Applies standard LPF (`stdlpf`) before sync search; computes `g_db = level_out - a_db + att_rec_db`; checks `abs(g_db_expect-g_db) <= g_db_tol`.
- Dependencies: `load_test_output`, `stdlpf`, `find_test_signal`, `level_dbfs`.
- Integration role: Pass/fail gain compliance evaluator for configured channels.
- Risks: Requires externally defined `fu`, `att_rec_db`, `g_db_expect`, `g_db_tol`; failure reporting indexes `test.ch(i)` while iterating failed indices can misreport channel when sparse failures.
- Study notes: Pre-LPF aligns with AES-style band-limiting expectations before level measurement.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/ldlg_test_input.m`
- Purpose: Creates amplitude sweep for level-dependent logarithmic gain testing (AES17 8.1).
- Important symbols/configuration: 997 Hz tones with amplitudes `0:-1:-60 dBFS`; `tl=250 ms`; sync/marker config adjusted (`is=30 ms`).
- Dependencies: `mix_sweep`; runtime fields (`fmt`, `bits_in`, `ch`, `nch`).
- Integration role: Input generator for `ldlg_test_measure` gain-vs-level curve extraction.
- Risks: Default branch sets `test.bits` instead of `bits_in`; random channel selection if `ch==0`.
- Study notes: Fine 1 dB stepping gives detailed transfer-curve characterization around compression/expansion knees.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/ldlg_test_measure.m`
- Purpose: Measures output level and gain across input amplitude sweep, with optional combined-channel plotting.
- Important symbols/configuration: 1/3-oct Butterworth bandpass around `test.f`; per-step `level_dbfs` on filtered segments; `gain_db = level_out - level_in + att_rec_db`.
- Dependencies: `load_test_output`, `find_test_signal`, Signal Processing Toolbox (`butter`, `filter`), plotting.
- Integration role: Produces transfer curve data (`level_in_db`, `level_out_db`, `gain_db`) for level-dependent gain behavior.
- Risks: No threshold-based pass/fail logic beyond load/sync success (`test.fail` remains 0); assumes filter design valid for all `fs`.
- Study notes: Sync detection uses raw `x` while measurement uses filtered `y0`, reducing tone leakage in level estimation.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/level_dbfs.m`
- Purpose: Utility to compute RMS-based dBFS level with AES17 sine scaling.
- Important symbols/configuration: `10*log10(mean(x.^2)+1e-20) + 20*log10(sqrt(2))`.
- Dependencies: None beyond base MATLAB math ops.
- Integration role: Shared scalar/vector level primitive used by almost all measure scripts.
- Risks: Fixed epsilon introduces floor; behavior on matrix input depends on MATLAB `mean` dimension semantics.
- Study notes: `+20log10(sqrt(2))` converts RMS full-scale sine reference to 0 dBFS convention used here.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/stdhpf.m`
- Purpose: Applies AES17-style standard high-pass filter to a signal.
- Important symbols/configuration: Coefficients from `stdhpf_get(fu,fs)` then `filter(b,1,x)`.
- Dependencies: `stdhpf_get`.
- Integration role: Reusable wrapper for high-pass conditioning in image/noise measurements.
- Risks: Re-designing FIR on each call can be expensive for repeated use.
- Study notes: Stateless convenience function; coefficient caching could optimize repeated runs.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/stdhpf_get.m`
- Purpose: Designs FIR coefficients for the standard high-pass response (AES17 5.2.6 intent).
- Important symbols/configuration: `rp=0.5 dB`, `rs=-50 dB`; transition from `fu` to `fc=min(1.3*fu,0.99*fs/2)`; Kaiser design via `kaiserord` + `fir1`.
- Dependencies: Signal Processing Toolbox (`kaiserord`, `fir1`, `kaiser`).
- Integration role: Shared coefficient source for HPF use in test metrics.
- Risks: Near-Nyquist `fu` can force narrow transition/high order; no explicit guard for invalid `fu`.
- Study notes: Uses conservative stopband margin (`-50 dB`) versus nominal requirement.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/stdlpf.m`
- Purpose: Applies AES17-style standard low-pass filter.
- Important symbols/configuration: Designs `b = stdlpf_get(fu,fs)` then `filter(b,1,x)`.
- Dependencies: `stdlpf_get`.
- Integration role: Shared front-end conditioning in gain/THD+N/image pipelines.
- Risks: Recomputes coefficients on each invocation.
- Study notes: Thin wrapper; behavior and compliance mainly live in `stdlpf_get`.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/stdlpf_get.m`
- Purpose: Designs FIR low-pass coefficients for standard-compliant measurement filtering (AES17 5.2.5).
- Important symbols/configuration: Very low passband ripple `rp=0.001 dB`, stopband `rs=-65 dB`; `fc=min(1.2*fu,0.99*fs/2)`; Kaiser FIR design.
- Dependencies: Signal Processing Toolbox (`kaiserord`, `fir1`, `kaiser`).
- Integration role: Core LPF design utility reused across multiple measurements.
- Risks: Strict ripple can produce long FIRs and heavy CPU; comments note potential spec ambiguity in `fc-fu` interpretation.
- Study notes: The `fu*1.2` choice is an explicit pragmatic interpretation to make digital design feasible.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/stdnotch.m`
- Purpose: Applies notch filtering at a target tone frequency.
- Important symbols/configuration: `[b,a]=stdnotch_get(fn,fs)` then `filter(b,a,x)`.
- Dependencies: `stdnotch_get`.
- Integration role: Fundamental rejection primitive for DR/THD+N/image analyses.
- Risks: Performance and stability depend on coefficient quality from `stdnotch_get`.
- Study notes: Keeps notch application simple; design choices are delegated.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/stdnotch_get.m`
- Purpose: Designs IIR notch coefficients around `fn` with AES17-oriented Q target.
- Important symbols/configuration: `target_q=2.1`, `bw=(2*fn/fs)/target_q`; tries `iirnotch`, else fallback `pei_tseng_notch`.
- Dependencies: `iirnotch` (if available) or `pei_tseng_notch` fallback.
- Integration role: Central notch design used by `stdnotch` and direct measurement code.
- Risks: Dependency detection uses `exist('iirnotch.m','file')` style that can be environment-sensitive; no explicit validation for `fn` range.
- Study notes: Debug block includes Q verification logic against AES17 acceptable range (1.2–3.0).

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/stdweight.m`
- Purpose: Applies AES17 CCIR-RMS/ITU-R 468-style noise weighting via FIR approximation.
- Important symbols/configuration: Computes analytical ITU weighting curve over dense frequency grid; `fir2` design with adaptive order (`400–4000` taps by `fs`); filters input with resulting FIR.
- Dependencies: `fir2`, `filter` (and optional `freqz` for debug).
- Integration role: Noise weighting stage used in dynamic range measurement.
- Risks: High-order FIR increases latency/CPU; no explicit group-delay compensation in this function.
- Study notes: Includes calibration tweak at 6300 Hz (or 3150 Hz at low `fs`) to hit canonical reference gain point.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/thdnf_test_input.m`
- Purpose: Builds THD+N-vs-frequency test stimulus at two levels (AES17 6.3.2).
- Important symbols/configuration: Log-frequency grid at octave spacing (`noct+1` points), amplitudes `[-1, -20] dBFS`, `tl=4 s`, notch settle time config `nst=2 s`.
- Dependencies: `mix_sweep`; fields `f_start`, `f_end`, `fmt`, `bits_in`, `ch`, `nch`.
- Integration role: Stimulus companion for `thdnf_test_measure`.
- Risks: Sparse octave grid may miss narrowband defects; comment says 3 s while code uses 4 s (documentation drift).
- Study notes: Two-level sweep supports checking both high-level distortion and low-level noise behavior.

## FILE: `sources/multimedia/sof/tools/test/audio/std_utils/thdnf_test_measure.m`
- Purpose: Computes THD+N across frequency for high/low input levels and validates against mask/limit.
- Important symbols/configuration: Mask setup supports either scalar `thdnf_max` or explicit `thdnf_mask_f/thdnf_mask_hi`; per tone: LPF then notch, `thdnf = mn - ml`; fail set only if both high and low traces violate mask.
- Dependencies: `load_test_output`, `stdlpf`, `find_test_signal`, `stdnotch`, `level_dbfs`, `interp1`, plotting.
- Integration role: Main THD+N evaluator with channel-combined plotting options.
- Risks: Mask index derivation uses chained `find` on subset and may mis-map indices; `test.thdnf` overwritten per channel loop; pass policy (`fail only if both levels fail`) may be stricter/looser than expected depending on spec intent.
- Study notes: `nst`-based sample skip is critical to avoid notch transient contamination of residual measurement.

