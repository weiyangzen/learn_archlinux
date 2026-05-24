# Research: sources/multimedia/sof/tools/test/audio/sof_test_perf_README.txt

Source group: `group-026168-ddba9b1f973b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/test/audio/README.md`
- **Purpose:** Entry documentation for SOF audio component objective-quality tests (`process_test.m`, `src_test.m`, TDFB scripts).
- **Important symbols/config:** Supported metrics (Gain, FR, THD+N, DR, AAP/AIP, LDLG), component IDs for IPC4 vs IPC3, `fulltest/show_plots` behavior, reports in `reports/`, plots in `plots/`.
- **Dependencies:** GNU Octave or Matlab, SOF testbench binaries/topologies, optional SoX/AES17 guidance references.
- **Integration role:** Maps which script to run for each component family and how wrapper shell scripts (`src_test.sh`, `src_run.sh`) fit.
- **Risks:** Explicitly says criteria are provisional and not formally calibrated/compliant; results are developer-screening quality, not certification-grade.
- **Study notes:** Good index to start from; cross-check component naming (`eqiir` vs `eq-iir`, etc.) before running benches.

## `sources/multimedia/sof/tools/test/audio/asrc_run.sh`
- **Purpose:** Thin CLI wrapper to run ASRC via `comp_run.sh`.
- **Important symbols/config:** Requires 6 args (`bits in/out`, `rate in/out`, `input`, `output`), sets `COMP=asrc`, `DIRECTION=playback`.
- **Dependencies:** `comp_run.sh` in same directory.
- **Integration role:** Standardized entry point for ASRC one-shot conversions.
- **Risks:** Uses plain `exit` on bad args (likely exits with status of previous command, often 0), so CI may miss usage failures.
- **Study notes:** Behavior is almost entirely delegated to `comp_run.sh`.

## `sources/multimedia/sof/tools/test/audio/comp_run.sh`
- **Purpose:** Core shell runner for component testbench execution (IPC3/IPC4, host/xt-run, optional valgrind).
- **Important symbols/config:**  
  - Args or `-t` sourced config file set `COMP`, `DIRECTION`, sample formats/rates, files.  
  - Defaults: `TESTBENCH=sof-testbench4`, `VALGRIND=true`, stereo channels.  
  - Topology selection logic differs for `sof-testbench4` vs legacy naming.  
  - `-e` captures stderr trace.
- **Dependencies:** Built topologies, built testbench binary, optional `valgrind`, optional xtensa `xtrun_env.sh`.
- **Integration role:** Common execution backend for all `*_run.sh` wrappers and MATLAB/Octave test helpers that call `test_run`.
- **Risks:**  
  - `source "${OPTARG}"` executes arbitrary shell config content.  
  - Command strings (`$VALGRIND_CMD $CMD`) rely on shell splitting; fragile with spaces/special chars in paths.  
  - Hardcoded relative paths can break if called from different CWD.
- **Study notes:** Most runtime/environment failures usually originate here (topology not built, wrong testbench path, xt-run mismatch).

## `sources/multimedia/sof/tools/test/audio/dcblock_run.sh`
- **Purpose:** Wrapper to run DC blocker test through `comp_run.sh`.
- **Important symbols/config:** 5 args (`bits in/out`, single `rate`, `input`, `output`), duplicates rate for in/out, `COMP=dcblock`.
- **Dependencies:** `comp_run.sh`.
- **Integration role:** Component-specific convenience command.
- **Risks:** Bad-arg path uses `exit` without explicit nonzero code.
- **Study notes:** Pattern matches other simple wrappers (`eqfir_run.sh`, `tdfb_run.sh`, `volume_run.sh`).

## `sources/multimedia/sof/tools/test/audio/eqfir_run.sh`
- **Purpose:** Wrapper for FIR EQ component execution.
- **Important symbols/config:** Uses `COMP=eq-fir`, playback direction, single rate duplicated to in/out.
- **Dependencies:** `comp_run.sh`, matching topology/component name.
- **Integration role:** Normalizes FIR EQ invocation to the common runner.
- **Risks:** Nonzero exit not guaranteed on usage error due to plain `exit`.
- **Study notes:** Uses IPC3-style dashed component name (`eq-fir`).

## `sources/multimedia/sof/tools/test/audio/eqiir_run.sh`
- **Purpose:** Wrapper for IIR EQ execution.
- **Important symbols/config:** `set -e`, `COMP=eq-iir`, 5-arg interface with shared in/out rate.
- **Dependencies:** `comp_run.sh`.
- **Integration role:** IIR test entrypoint consistent with other wrappers.
- **Risks:** Better than some wrappers: usage error explicitly `exit 1`.
- **Study notes:** Uses dashed form (`eq-iir`), while higher-level MATLAB also supports alias (`eqiir`).

## `sources/multimedia/sof/tools/test/audio/process_test.m`
- **Purpose:** Main objective-quality automation for generic processing components across bit-depth matrices.
- **Important symbols/config:**  
  - Function signature: `process_test(comp, bits_in_list, bits_out_list, fs, fulltest, show_plots, xtrun)`.  
  - Runs up to 6 tests: chirp, gain, DR, THD+N, FR, LDLG.  
  - Criteria defaults: gain tol 0.1 dB, DR min 80 dB, FR ripple max 0.5 dB.  
  - EQ-specific expected gain/FR masks derived from blob decode via `sof_eq_blob_plot`.
- **Dependencies:** `std_utils`, `test_utils`, `../../tune/common`, `.../eq_iir/tune`; multiple helper functions (`*_test_input`, `*_measure`, `test_run`) not in this file.
- **Integration role:** Primary developer regression harness for non-SRC components using SOF testbench.
- **Risks:**  
  - Heavy reliance on external helper path correctness.  
  - Commented FIXME: report filenames not uniquely timestamped (overwrites across runs).  
  - `print_pf(t.comp', ...)` contains suspicious transpose quote on string argument.
- **Study notes:** Pass/fail encoding is meaningful: `>0 fail`, `0 pass`, `-1 skipped`, `-2 N/A`; useful when aggregating matrices.

## `sources/multimedia/sof/tools/test/audio/sof-test-perf.sh`
- **Purpose:** Shell launcher for remote-device audio performance tests.
- **Important symbols/config:** Runs `octave --no-gui sof_test_perf_top.m`; maps Octave exit code to shell pass/fail.
- **Dependencies:** Octave, `sof_test_perf_top.m` and downstream scripts.
- **Integration role:** CI/manual one-command entrypoint for remote playback/capture validation.
- **Risks:** Minimal; mostly wrapper reliability depends on Octave script.
- **Study notes:** Explicit exit code handling makes it automation-friendly.

## `sources/multimedia/sof/tools/test/audio/sof_test_perf.m`
- **Purpose:** Objective audio quality test runner for an actual SOF device via playback/capture chain (local/SSH).
- **Important symbols/config:**  
  - Loads config script via `get_config`; validates `play.user` not default placeholder when SSH mode.  
  - Executes gain first; FR and THD+N only if gain passes.  
  - Generates report file `reports/<test.id>.txt` and plots.
- **Dependencies:** `std_utils`, `test_utils`, config file content (`play`, `rec`, `test` structs), remote runner `remote_test_run`.
- **Integration role:** Hardware-in-the-loop complement to pure testbench simulations.
- **Risks:**  
  - `eval(cfg)` on config text is code-execution by design.  
  - `for i=1:length(play.ch)` used when printing `rec.ch`; can mismatch if channel counts differ.  
  - Calibration/attenuation assumptions strongly affect verdicts.
- **Study notes:** Uses `sample_format_bits()` normalization; format strings must match expected ALSA-style names.

## `sources/multimedia/sof/tools/test/audio/sof_test_perf_README.txt`
- **Purpose:** Operational guide for remote SOF audio-quality measurements.
- **Important symbols/config:** Hardware topology (PC + USB interface + SOF DUT), preparatory steps (`~/.octaverc`, ALSA setup, SSH), config tuning (`test.att_rec_db`, device/channel fields).
- **Dependencies:** Linux tools, Octave packages (`signal`, `io`), working ALSA routing and mixer setup.
- **Integration role:** Procedure-level documentation for obtaining meaningful data from `sof_test_perf.m`.
- **Risks:** Results are explicitly non-calibrated and device-dependent; improper PC audio stack/mixer settings can invalidate outcomes.
- **Study notes:** Strong emphasis on disabling audio-server processing and setting capture headroom before interpreting gain/THD results.

## `sources/multimedia/sof/tools/test/audio/sof_test_perf_config.m`
- **Purpose:** Template config defining playback/capture endpoints and pass criteria for remote quality tests.
- **Important symbols/config:**  
  - `play.*`, `rec.*` transport/device/channel/sample-format settings.  
  - `test.*` metadata and thresholds (`g_db_tol`, `fr_rp_max_db`, `thdnf_max`, plot axes).
- **Dependencies:** Loaded and executed by `sof_test_perf.m`.
- **Integration role:** Per-lab/per-board customization point; intended to copy/edit.
- **Risks:** Default `play.user='user@host.domain'` intentionally invalid until edited; wrong channel/sample format mapping causes false failures.
- **Study notes:** `rec.sft='S24_3LE'` with `rec.nch=8` indicates multichannel capture front-end assumptions.

## `sources/multimedia/sof/tools/test/audio/sof_test_perf_top.m`
- **Purpose:** Top-level orchestrator running one or more remote perf configs and setting process exit status.
- **Important symbols/config:** `configs` cell array, cumulative `n_fail_tot/n_pass_tot`, `quit(1)` on any failure or no-pass condition.
- **Dependencies:** `sof_test_perf.m` and listed config files.
- **Integration role:** Batch runner used by `sof-test-perf.sh`.
- **Risks:** If multiple configs are added, failures aggregate but per-config diagnostics remain in downstream logs/reports.
- **Study notes:** Easiest place to fan out hardware matrix testing by expanding `configs`.

## `sources/multimedia/sof/tools/test/audio/src_run.sh`
- **Purpose:** Wrapper to run SRC conversion through `comp_run.sh`.
- **Important symbols/config:** 6 args with independent input/output rates; sets `COMP=src`, `DIRECTION=playback`, `set -e`.
- **Dependencies:** `comp_run.sh`.
- **Integration role:** Direct SRC execution entry for manual tests.
- **Risks:** None unusual; usage path exits nonzero (`exit 1`).
- **Study notes:** Symmetric with `asrc_run.sh`, differing only `COMP`.

## `sources/multimedia/sof/tools/test/audio/src_test.m`
- **Purpose:** Comprehensive SRC/ASRC quality matrix tester across many sample-rate pairs and bit depths.
- **Important symbols/config:**  
  - Signature allows custom rates, component (`src`/`asrc`), xt-run mode.  
  - Seven tests: chirp, gain, FR, THD+N, DR, alias attenuation (AAP), image attenuation (AIP).  
  - Default rate matrices span 8 kHz to 192 kHz; criteria vary for >16-bit vs 16-bit.
- **Dependencies:** `std_utils`, `test_utils`, `../../../src/audio/src/tune`, `src_param`, and many helper measure/input/run functions.
- **Integration role:** Main automated objective verifier for SRC algorithm quality/per-rate support.
- **Risks:**  
  - Potentially very long runtime due to dense rate matrix.  
  - Hardcoded report names (`*_src.txt`) overwrite prior runs.  
  - AAP/AIP applicability depends on direction (`fs1>fs2` or `fs1<fs2`), producing `-2` N/A outcomes that must be interpreted correctly.
- **Study notes:** Uses `test.extra_opts='-C 300000'` to bound simulated runtime; good clue for scheduler assumptions.

## `sources/multimedia/sof/tools/test/audio/src_test.sh`
- **Purpose:** Shell launcher for SRC matrix tests.
- **Important symbols/config:** Executes `src_test_top.m`, propagates pass/fail by exit code.
- **Dependencies:** Octave + `src_test_top.m`.
- **Integration role:** CI/manual command wrapper.
- **Risks:** Minimal.
- **Study notes:** Useful for automation because of explicit shell exit semantics.

## `sources/multimedia/sof/tools/test/audio/src_test_top.m`
- **Purpose:** Simple top-level script running `src_test` for 16/24/32-bit paths.
- **Important symbols/config:** Sequential calls with fail-fast `quit(1)` on each bit depth.
- **Dependencies:** `src_test.m`.
- **Integration role:** Defines baseline coverage profile used by `src_test.sh`.
- **Risks:** Fixed coverage only; no custom rate subsets here.
- **Study notes:** Legacy license header differs style from newer SPDX-only files.

## `sources/multimedia/sof/tools/test/audio/tdfb_direction_test.m`
- **Purpose:** Visual/diagnostic test for TDFB direction estimation and beam pattern behavior.
- **Important symbols/config:**  
  - Array datasets list (`array_data_list`, `tdfb_name_list`).  
  - Trace parsing from `tdfb_direction.txt` with label `tdfb_dint`.  
  - Computes levels/azimuth from trace bitfields and plots.
- **Dependencies:** `std_utils`, `test_utils`, `../../tune/tdfb`, generated `.mat` and simulated capture `.raw` assets.
- **Integration role:** Specialized QA for directional features beyond generic objective metrics.
- **Risks:**  
  - No formal pass/fail logic; mostly visual interpretation.  
  - Custom parser (`str2num`, manual token indexing) can be brittle if trace format changes.
- **Study notes:** `test.extra_opts='-d 4'` and trace label coupling indicate dependence on specific debug trace format.

## `sources/multimedia/sof/tools/test/audio/tdfb_enable.sh`
- **Purpose:** Runtime control helper to configure TDFB ALSA controls via `amixer`.
- **Important symbols/config:** Sets track off, angle to 90, beam on for card `-c0`.
- **Dependencies:** ALSA controls named exactly as expected on target.
- **Integration role:** Invoked by TDFB test flows (via `-s tdfb_enable.sh` in `tdfb_test.m`) to set DSP state before run.
- **Risks:** Hardcoded card/control names; fails silently in broader automation unless checked externally.
- **Study notes:** This is board/topology-specific and likely needs adaptation per platform.

## `sources/multimedia/sof/tools/test/audio/tdfb_run.sh`
- **Purpose:** Wrapper for running TDFB component through common testbench launcher.
- **Important symbols/config:** 5-arg interface, shared rate in/out, `COMP=tdfb`.
- **Dependencies:** `comp_run.sh`.
- **Integration role:** Manual component execution utility.
- **Risks:** Uses plain `exit` on bad args (non-explicit failure code).
- **Study notes:** Mirrors dcblock/eqfir/volume wrapper structure.

## `sources/multimedia/sof/tools/test/audio/tdfb_test.m`
- **Purpose:** TDFB functional analysis script for beam pattern and noise suppression behavior.
- **Important symbols/config:**  
  - Accepts optional `xtrun` string.  
  - Loads array config/data from `../../../src/audio/tdfb/tune/data`.  
  - Runs beam pattern (`simcap_sinerot_*`) and two noise cases (`diffuse`, `random`), prints dBFS deltas.
- **Dependencies:** `std_utils`, `test_utils`, tune data `.mat`/`.raw`, `tdfb_enable.sh` via `extra_opts`.
- **Integration role:** Component-specific exploratory quality script complementing generic framework.
- **Risks:**  
  - Explicitly no automatic pass/fail; outputs require human interpretation.  
  - Single default array list currently limits coverage.
- **Study notes:** Good base for converting to thresholded CI tests if acceptance criteria are later formalized.

## `sources/multimedia/sof/tools/test/audio/volume_run.sh`
- **Purpose:** Wrapper to run volume/gain component through `comp_run.sh`.
- **Important symbols/config:** `COMP=volume`, playback direction, 5 args with equal in/out rate, `set -e`.
- **Dependencies:** `comp_run.sh`, matching topology component naming.
- **Integration role:** Component-specific convenience launcher.
- **Risks:** None unusual; usage path correctly `exit 1`.
- **Study notes:** README component table maps IPC4 “gain” vs IPC3 “volume”; wrapper uses `volume` naming.

