# Research: sources/multimedia/sof/src/audio/src/tune/sof_src_small_int32.m

Source group: `group-025810-df98d98afb55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/src/tune/README`
- **Purpose:** High-level guide for SOF SRC setup/tuning scripts: choose rate pairs, tune quality, and validate objective audio quality.
- **Important symbols/config:** Names core entry scripts (`sof_src_std_int32.m`, `sof_src_tiny_int16.m`, `sof_src_generate.m`) and points to `src_param.m` as quality control point.
- **Dependencies:** GNU Octave `>=4.0.0` and `octave-signal`.
- **Integration role:** Documents generation flow from MATLAB/Octave scripts to C header outputs under `include`, then copy into SOF coefficient include tree.
- **Risks:** Manual copy step can drift from generated artifacts; int16 profile explicitly degrades quality.
- **Study notes:** Treat this as the map of profiles plus where quality/size tradeoffs are centralized.

## `sources/multimedia/sof/src/audio/src/tune/sof_src_generate.m`
- **Purpose:** Main orchestration function that computes SRC stages for selected rate pairs, validates THD+N, deduplicates filters, and exports C headers + reports.
- **Important symbols/config:** `cfg` (`ctype`, `profile`, `quality`, `speed`, `gain`, `thdn`), `fs_inout` conversion mask, `defs` memory/runtime limits, `tbl` unique converter table.
- **Dependencies:** `src_paths`, Octave `signal` package, and local helpers (`src_factor2_lm`, `src_param`, `src_get`, `src_export_coef`, `src_export_table_2s`, `src_export_defines`, plus THD helpers using `multitone`, `stdlpf`, `stdnotch`, `level_dbfs` from added paths).
- **Integration role:** Produces profile-specific coefficient headers and lookup tables consumed by SOF SRC runtime; emits `reports/src_2stage.txt` for tuning visibility.
- **Risks:** Relative-path dependency in `src_paths`; iterative attenuation search may be slow; `print_ratios()` zero-check uses `l1+m2+l2+m2` (likely typo, `m1` expected), so report formatting can be wrong for edge cases.
- **Study notes:** Two-pass design is key: pass 1 designs/exports unique stage filters, pass 2 assembles per-conversion tables and memory maxima.

## `sources/multimedia/sof/src/audio/src/tune/sof_src_ipc4_int32.m`
- **Purpose:** Profile script for IPC4 full conversion coverage using int32 coefficients.
- **Important symbols/config:** `fs1` has 16 input rates (includes 18.9k/37.8k), `fs2` has 13 output rates, `fs_matrix` explicitly gates allowed conversions, `cfg.profile='ipc4'`, `cfg.thdn=-92`, `cfg.gain=0`.
- **Dependencies:** Calls `sof_src_generate`.
- **Integration role:** Defines IPC4-specific SRC capability matrix and quality target.
- **Risks:** Matrix maintenance is manual and dense; unusual rates increase chance of accidental unsupported pair regressions.
- **Study notes:** Good reference when auditing IPC4 rate-policy decisions versus algorithmic capability.

## `sources/multimedia/sof/src/audio/src/tune/sof_src_lite_int32.m`
- **Purpose:** Minimal “src-lite” profile generator.
- **Important symbols/config:** Inputs `[32, 44.1, 48]k`, outputs `[16, 48]k`, full 3x2 support matrix, int32, THD target `-92 dB`, unity gain.
- **Dependencies:** `sof_src_generate`.
- **Integration role:** Small footprint profile for constrained use cases.
- **Risks:** Narrow rate set may hide issues when reused outside intended pipeline.
- **Study notes:** Useful baseline profile for fast generation and smaller tables.

## `sources/multimedia/sof/src/audio/src/tune/sof_src_small_int32.m`
- **Purpose:** “small” profile with moderate rate coverage and constrained matrix.
- **Important symbols/config:** Symmetric in/out rates `[8..50]k` (incl. 44.1/48/50), selective `fs_matrix`, `thdn=-90`, int32.
- **Dependencies:** `sof_src_generate`.
- **Integration role:** Compromise between coverage and coefficient/table size.
- **Risks:** Asymmetric support decisions in matrix require careful product-level validation.
- **Study notes:** Compare against `std` and `tiny` to understand coverage-vs-size profile strategy.

## `sources/multimedia/sof/src/audio/src/tune/sof_src_std_int32.m`
- **Purpose:** Default “standard” int32 profile generator.
- **Important symbols/config:** Larger input set up to 192k; outputs capped at 50k; sparse conversion matrix with strong focus on paths to/from 48k.
- **Dependencies:** `sof_src_generate`.
- **Integration role:** Primary legacy/default profile described in README.
- **Risks:** Matrix is non-intuitive and hand-curated; licensing header differs from newer SPDX-only files.
- **Study notes:** Best starting point for understanding historical/default supported conversions.

## `sources/multimedia/sof/src/audio/src/tune/sof_src_tiny_int16.m`
- **Purpose:** “tiny” low-memory profile using int16 coefficients and aggressive simplification.
- **Important symbols/config:** Mostly conversions to/from 48k; `cfg.quality=0.40`, `cfg.speed=1` (favor fewer stages/MCPS tradeoff), int16 quantization.
- **Dependencies:** `sof_src_generate`.
- **Integration role:** Extreme footprint profile for constrained platforms.
- **Risks:** README warns quality degradation; int16 quantization caps achievable THD+N.
- **Study notes:** Key artifact for studying intentional quality sacrifice and speed/size tradeoffs.

## `sources/multimedia/sof/src/audio/src/tune/src_export_coef.m`
- **Purpose:** Writes per-converter FIR coefficient headers and corresponding `struct src_stage` definitions.
- **Important symbols/config:** Filename key uses `(profile, ctype, L, M, pbi, sbi)`; `print_int_coef()` handles fixed-point; `coef_quant()` includes 16-bit optimization path and polyphase reordering.
- **Dependencies:** Octave DSP functions (`freqz`), generated `src` struct fields from `src_get`.
- **Integration role:** Creates concrete C include units referenced by the generated table header.
- **Risks:** Error path references undefined `nmax` when checking negative overflow (`min_fix < nmin`), which can mask root cause; overwrite behavior is silent beyond log print.
- **Study notes:** Reordering logic at end of `coef_quant()` is critical for runtime polyphase layout compatibility.

## `sources/multimedia/sof/src/audio/src/tune/src_export_defines.m`
- **Purpose:** Exports profile-level compile-time constants (`MAX_*`, `NUM_*`, stage limits, coefficient count) to a header.
- **Important symbols/config:** Include guard derived from uppercased `profile` and `ctype`; consumes `defs` aggregate from generator.
- **Dependencies:** None beyond standard Octave I/O.
- **Integration role:** Bridges generator-computed memory/runtime bounds into C build/runtime configuration.
- **Risks:** Guard string contains doubled `SRC_SRC_...`; harmless but stylistically odd and easy to mismatch if copied elsewhere.
- **Study notes:** This file carries memory sizing contract to firmware code.

## `sources/multimedia/sof/src/audio/src/tune/src_export_table_2s.m`
- **Purpose:** Generates master table header mapping each `(out_fs, in_fs)` to two `src_stage*` pointers.
- **Important symbols/config:** Deduplicates include list via `unique(all_modes(:,1:4))`; emits identity (`1_1_0_0`) and null (`0_0_0_0`) stage objects per ctype; returns sum of filter lengths.
- **Dependencies:** Generated per-converter headers from `src_export_coef`.
- **Integration role:** Central dispatch table consumed by SRC runtime to pick stage chain for each rate pair.
- **Risks:** Assumes consistent naming/typing contracts with exported coefficient headers; formatting index counters (`i`, `j`) are reused and could be fragile for readability edits.
- **Study notes:** This is the key integration artifact; rate arrays plus `src_table1/src_table2` encode the runtime routing graph.

## `sources/multimedia/sof/src/audio/src/tune/src_factor1_lm.m`
- **Purpose:** Reduces `fs2/fs1` to irreducible fraction `L/M`.
- **Important symbols/config:** Uses `gcd(fs1, fs2)` directly.
- **Dependencies:** Built-in `gcd`.
- **Integration role:** Fundamental ratio reduction used by filter design path.
- **Risks:** Assumes integer-representable sample rates; non-integer inputs would undermine gcd assumptions.
- **Study notes:** Simple but foundational primitive for all later stage calculations.

## `sources/multimedia/sof/src/audio/src/tune/src_factor2_lm.m`
- **Purpose:** Splits one conversion ratio into two stage ratios (`l1/m1` and `l2/m2`) with heuristics.
- **Important symbols/config:** `factor2()` helper near sqrt factor; manual overrides for 44.1/48-family ratios; chooses intermediate `fs3` near source/target depending on up/down conversion.
- **Dependencies:** `gcd`, internal `factor2`.
- **Integration role:** Drives two-stage architecture that balances reuse and complexity.
- **Risks:** Hand-tuned exceptions are brittle and policy-laden; floating comparisons and heuristic selection can be sensitive at boundary cases.
- **Study notes:** Understand this file first when investigating why a specific rate pair gets a particular two-stage decomposition.

## `sources/multimedia/sof/src/audio/src/tune/src_find_l0m0.m`
- **Purpose:** Finds integer `l0,m0` satisfying `-l0*L + m0*M = 1` for polyphase indexing math.
- **Important symbols/config:** Fast paths for `M==1` and `L==1`; brute-force search up to `4*L`; selects minimal `l0+m0`.
- **Dependencies:** None external.
- **Integration role:** Supplies `idm/odm` parameters required in `src_stage` metadata.
- **Risks:** Brute-force bound is heuristic (`4*L`), though likely sufficient for expected rate factors.
- **Study notes:** This is a small number-theory helper supporting runtime delay/index calculations.

## `sources/multimedia/sof/src/audio/src/tune/src_get.m`
- **Purpose:** Designs one SRC FIR stage from conversion parameters and returns full stage metadata + coefficients.
- **Important symbols/config:** Design mode (`firpm`/`remez`/`kaiser`), iterative order growth until stopband target met, passband/stopband specs from `cnv`, gain/shift scaling for fixed-point headroom.
- **Dependencies:** `src_factor1_lm`, `src_find_l0m0`, DSP functions (`kaiserord`, `firpmord`, `firpm`/`remez`, `fir1`, `freqz`, `kaiser`).
- **Integration role:** Core DSP synthesis engine feeding exporter modules.
- **Risks:** Heuristic multipliers (`0.60`, `0.70`, etc.) and stop condition logic can affect determinism/performance; high order falls back to `fir1`; failure if `cnv.rs > cnv.rs_max`.
- **Study notes:** Most critical algorithmic file; inspect here for quality/performance regressions before touching profile scripts.

## `sources/multimedia/sof/src/audio/src/tune/src_param.m`
- **Purpose:** Produces baseline converter spec (`cnv`) from `(fs1, fs2, coef_bits, quality, gain)`.
- **Important symbols/config:** Defaults to Kaiser design, normalized passband `c_pb`, stopband start `c_sb=0.5`, initial `rs=63`, ripple `rp=0.1`, `filter_length_mult=4`, high-rate exception for 24 kHz bandwidth.
- **Dependencies:** None external.
- **Integration role:** Central quality-policy template used before per-conversion adjustments in generator.
- **Risks:** Global heuristics may not suit all profiles; sanity limits can hard-fail atypical configurations.
- **Study notes:** Primary tuning choke point for global quality/complexity tradeoffs.

## `sources/multimedia/sof/src/audio/src/tune/src_paths.m`
- **Purpose:** Adds/removes auxiliary audio test utility paths used during generation/testing.
- **Important symbols/config:** Relative base path `../../../../tools/test/audio/`; toggled by `enable` boolean.
- **Dependencies:** Expects `std_utils` and `test_utils` directories at that relative location.
- **Integration role:** Enables helper functions used by THD test flow in `sof_src_generate`.
- **Risks:** Relative path is workspace-location sensitive; generation can fail if invoked from unexpected working directory.
- **Study notes:** If THD/test helper symbols are unresolved, this path setup is first place to check.

