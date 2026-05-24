# Research: sources/multimedia/sof/tools/test/audio/test_utils/dither_and_quantize.m

Source group: `group-026170-45199b0264f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/chirp_test_analyze.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/chirp_test_analyze.m)
- **Purpose:** Post-processes captured chirp output, finds marker-bounded test segment, validates basic signal health, and plots a spectrogram.
- **Important symbols/config:** `test.fail`; marker extraction via `find_test_signal`; checks: duration error `et > 0.05`, min level `< -6 dB` (conditional on `fs2/fs1`), DC offset `> -40 dB`, channel-sum RMS `> -80 dB` for even `nch`.
- **Dependencies:** `load_test_output`, `find_test_signal`, `specgram`, `kaiser`, MATLAB plotting.
- **Integration role:** Analysis endpoint for chirp-based playback/capture validation from `chirp_test_input`/`mix_chirp` pipelines.
- **Risks:** Heavy reliance on fixed thresholds; uses only first analyzed channel for spectrogram; nested `else if` style is brittle/readability-poor; failure path sets `-1` for both “no data” and “no marker”.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/chirp_test_input.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/chirp_test_input.m)
- **Purpose:** Initializes chirp-test parameters, allocates input/output filenames, and generates test input via `mix_chirp`.
- **Important symbols/config:** `a_db=-0.1`, `f_min=20`, `f_max=0.99*fs/2`, `cl=2.0`; marker search params (`sm`,`em`,`mt`,`is`,`ie`); `ch==0` expands to all channels.
- **Dependencies:** `mix_chirp`, `rand`, formatted I/O.
- **Integration role:** Front door for chirp stimulus generation and expected marker/analysis metadata.
- **Risks:** Default-path sets `test.bits` but logs/uses `test.bits_in`, which can break if caller omitted `bits_in`; random filenames are non-deterministic for reproducibility.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/delete_check.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/delete_check.m)
- **Purpose:** Conditional file deletion helper.
- **Important symbols/config:** `delete_check(really, f)`; deletes only when `really` is true and file exists.
- **Dependencies:** `exist`, `delete`, `fullfile`.
- **Integration role:** Safe cleanup utility used by test scripts.
- **Risks:** No error handling/reporting if delete fails (permissions/locks).

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/dither_and_quantize.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/dither_and_quantize.m)
- **Purpose:** Scales float signal to integer range, applies TPDF dither, rounds, and saturates.
- **Important symbols/config:** `bits` range enforced `[1..32]`; `scale=2^(bits-1)`; saturation to `[ -2^(bits-1), 2^(bits-1)-1 ]`.
- **Dependencies:** `rand`, `round`, `int32`.
- **Integration role:** Core quantization primitive used by signal mixers before file write.
- **Risks:** Always outputs `int32` (even for 16-bit flow); no seed control for reproducibility; implicit assumption input is normalized near `[-1,1)`.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/find_test_signal.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/find_test_signal.m)
- **Purpose:** Detects start/end sync chirps in captured data and computes usable tone window.
- **Important symbols/config:** Uses strongest-RMS channel; xcorr threshold `0.1*max(r^2)`; expected length `mark_t + nf*na*tl` within `mt`; outputs `d`, `nt`, `nt_use`, `nt_skip`.
- **Dependencies:** `sync_chirp`, `xcorr`, nested `select_channel`/`get_rms`.
- **Integration role:** Synchronization backbone for downstream analyzers (`chirp_test_analyze` and sweep-style analyzers).
- **Risks:** No guard if `idx` empty after thresholding (can index error); `return` before `d=[]` in one branch leaves dead code; threshold may be fragile under low SNR.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/load_test_input.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/load_test_input.m)
- **Purpose:** Reuses output loader for input files by remapping fields.
- **Important symbols/config:** Sets `tmp.fn_out=test.fn_in`, `tmp.bits_out=test.bits_in`.
- **Dependencies:** `load_test_output`.
- **Integration role:** Small adapter to avoid duplicated parse/deinterleave logic.
- **Risks:** Inherits all `load_test_output` assumptions and format constraints.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/load_test_output.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/load_test_output.m)
- **Purpose:** Loads captured output from `txt`/`raw`/`wav`, scales integer PCM, and extracts selected channels.
- **Important symbols/config:** `bits_out` precedence: `bits_out` > `bits` > `bits_in`; binary format mapping (`16->int16`, `24/32->int32`); scale `1/2^(bits_out-1)`.
- **Dependencies:** `fopen/fread`, `load`, `audioread`.
- **Integration role:** Canonical ingest path for analysis scripts.
- **Risks:** Error text omits supported `wav`; assumes 24-bit packed in 32-bit container; no explicit warning on missing file (returns empty array).

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/mix_chirp.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/mix_chirp.m)
- **Purpose:** Builds marker + chirp + idle test program and writes it to disk.
- **Important symbols/config:** `idle_t=0.5s`; start/end markers from `sync_chirp`; chirp via `chirp(...,'linear',90)`; alternating channel sign to test phase/cancellation.
- **Dependencies:** `sync_chirp`, `dither_and_quantize`, `write_test_data`, MATLAB `chirp`.
- **Integration role:** Primary chirp stimulus generator for transfer/phase sanity tests.
- **Risks:** Idle dithering uses linear indexing (`x(1:n_idle)` / tail) so may not dither all channels as intended; sign alternation behavior depends on channel ordering/selection.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/mix_sweep.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/mix_sweep.m)
- **Purpose:** Generates discrete multitone sweep blocks over amplitude/frequency grids, with sync markers and ramps.
- **Important symbols/config:** `nf=length(f)`, `na=length(a)`; per-tone fade `tr` via linear ramp window; sequence length `nf*na*nt`.
- **Dependencies:** `sync_chirp`, `multitone`, `dither_and_quantize`, `write_test_data`.
- **Integration role:** Stimulus builder for matrixed frequency-response/distortion testing.
- **Risks:** Same idle dithering indexing issue as `mix_chirp`; no clipping checks for combined tones before quantization; `debug` hardcoded off.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/mkdir_check.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/mkdir_check.m)
- **Purpose:** Creates directory if absent.
- **Important symbols/config:** `mkdir_check(d)` returns `d`.
- **Dependencies:** `exist`, `mkdir`.
- **Integration role:** Simple filesystem prep helper.
- **Risks:** No error propagation/reporting on mkdir failure.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/mls_calc_resp.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/mls_calc_resp.m)
- **Purpose:** Estimates frequency response from MLS reference vs measured waveforms and exports CSV.
- **Important symbols/config:** Cross-correlation alignment per channel; shared impulse-center alignment by average index; Hanning window with `t_tot`; response sampled on log-spaced `f_lo..f_hi` (`np` points) using `freqz`.
- **Dependencies:** `audioread`, `xcorr`, `hanning`, `freqz`, file I/O.
- **Integration role:** Offline acoustic/electroacoustic response extraction utility.
- **Risks:** Window bounds (`p1/p2`) are unchecked and can under/overflow; averaging impulse indices may blur per-channel timing differences; assumes enough SNR for stable xcorr peak.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/multitone.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/multitone.m)
- **Purpose:** Synthesizes one or multiple sine tones for specified duration.
- **Important symbols/config:** `n=round(fs*tlength)`; first tone zero phase, additional tones random phase; sums into mono output.
- **Dependencies:** `sin`, `rand`.
- **Integration role:** Tone primitive used by sweep generation.
- **Risks:** `amp` length must match `f`; first component phase is deterministic while others are random (mixed reproducibility characteristics).

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/print_fr.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/print_fr.m)
- **Purpose:** Emits frequency-response summary matrix (CSV + console echo via `type`).
- **Important symbols/config:** Integer/float parameter formatting auto-detected; masked entries when `pf(a,b,1)<0`; value formatting as `X.XX (Y.Y)` where Y uses `fr_hz(:,:,2)/1e3`.
- **Dependencies:** `fopen/fprintf/fclose`, `type`.
- **Integration role:** Reporting layer for response-width metrics across parameter sweeps.
- **Risks:** Hardcoded `fr_hz(...,2)` assumes specific tensor layout; console `type` is side-effect-heavy for large files.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/print_pf.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/print_pf.m)
- **Purpose:** Prints pass/fail matrix (possibly multi-criterion) to CSV.
- **Important symbols/config:** `pf` 3rd dimension serialized as `a/b/c`; masked with `x` for invalid cells.
- **Dependencies:** file I/O and `type`.
- **Integration role:** Standardized regression result reporting.
- **Risks:** String width can get crowded with many criteria; no schema/version tag in output.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/print_val.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/print_val.m)
- **Purpose:** Prints scalar metric matrix with pass/fail masking.
- **Important symbols/config:** `NaN` shown as `-`; hidden cells when `pf<0`; integer/float header formatting detection.
- **Dependencies:** file I/O and `type`.
- **Integration role:** Generic numeric report writer for sweep experiments.
- **Risks:** Fixed `%8.2f` may truncate large values; relies on aligned `val`/`pf` shapes without explicit checks.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/remote_test_run.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/remote_test_run.m)
- **Purpose:** Runs end-to-end playback/capture using local or SSH remote ALSA tools.
- **Important symbols/config:** `tcap=floor(3+length_t)`; operations: copy input -> start capture -> play -> wait -> copy captured output.
- **Dependencies:** Shell tools (`scp`, `ssh`, `aplay`, `arecord`, `cp`, `rm`) via `system`.
- **Integration role:** Hardware-in-the-loop bridge between generated vectors and captured DUT output.
- **Risks:** `remote_copy_playback()` builds commands but never calls `system(cmd)` (likely functional bug); no return-code checks; command construction is injection-prone if config fields are untrusted.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/sync_chirp.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/sync_chirp.m)
- **Purpose:** Creates short windowed chirp markers for robust start/end synchronization.
- **Important symbols/config:** `mark.t=0.2s`, `mark.a_db=-10`, `f0/f1` are `200↔3500 Hz` depending on `direction`.
- **Dependencies:** `chirp`, `hanning`.
- **Integration role:** Shared marker generator used by mixers and marker finders.
- **Risks:** Fixed band may be less robust on highly band-limited paths/noisy environments.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/test_run.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/test_run.m)
- **Purpose:** Writes a temporary shell config and invokes component runner (`comp_run.sh` by default).
- **Important symbols/config:** Auto-fills `fs_in/bits_in/nch_in`; conditionally emits `*_OUT`; supports `extra_opts`, trace file, and `xtrun`.
- **Dependencies:** filesystem I/O, `system`, external script `test.ex`.
- **Integration role:** Software-simulation execution wrapper between vector generation and result analysis.
- **Risks:** Temp config is deleted only on success (leftovers on failure); no quoting hardening for all fields; assumes external runner semantics remain stable.

## FILE: [sources/multimedia/sof/tools/test/audio/test_utils/write_test_data.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/test/audio/test_utils/write_test_data.m)
- **Purpose:** Serializes test signals to `wav`, `raw`, or `txt`, including interleaving for multichannel.
- **Important symbols/config:** `wav` path scales from integer to float and uses `BitsPerSample`; `raw/txt` use `bits`→`bfmt` mapping (`16`, `24`, `32`).
- **Dependencies:** `audiowrite`, `fopen/fwrite/fprintf`.
- **Integration role:** Final sink for generated test vectors (`mix_chirp`, `mix_sweep`).
- **Risks:** 24-bit handled as `int32` container (format compatibility depends on consumers); no explicit clipping validation before write.

