# Research: sources/multimedia/sof/tools/tune/dmic/dmic_fir_export_alsa.m

Source group: `group-026228-6afff4bc328a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/tune/dmic/dmic_batch.m`
- **Purpose:** Batch driver script that sets DMIC platform/mic defaults and runs multiple FIFO sample-rate pairs through `dmic_init` to generate FIR/config headers.
- **Important symbols/configuration:** `prm` struct (ABI version, duty limits, FIFO bit depth, PDM controller mic enables/polarity/edge/skew); design clock window `pdmclk_min=2.4MHz`, `pdmclk_max=4.8MHz`; curated `(fifo_a_fs, fifo_b_fs)` combinations.
- **Dependencies:** Calls `dmic_init`; uses filesystem ops `exist`, `rmdir`.
- **Integration role:** Entry-point for offline coefficient/config generation into `include/` and ALSA-oriented `include_alsa_utils/`.
- **Risks:** Deletes `include_alsa_utils` recursively each run; hardcoded test matrix may miss needed rate pairs; commented “duplicate FIR” assumptions can drift if design specs change.
- **Study notes:** Comments after each run encode expected `(clkdiv, mcic, mfira, mfirb)` outcomes; useful baseline when validating future tuning changes.

## FILE: `sources/multimedia/sof/tools/tune/dmic/dmic_fir.m`
- **Purpose:** Designs FIR equalizer/decimator stage for DMIC by compensating CIC5 response and iterating toward passband/stopband targets.
- **Important symbols/configuration:** Main API returns `coef`, `shift`, achieved pass/stop/ripple metrics, and `pass` flag; iterative relaxation controls `cpb/csb/rs`; `ni_max=200`; `rs_min=90`; linear-phase path only (`linph==1` required in current implementation).
- **Dependencies:** MATLAB DSP functions (`firpm`, `firpmord`, `freqz`, `interp1`); explicitly rejects Octave.
- **Integration role:** Core numerical designer consumed by `dmic_init/get_fir`, feeding integer quantization/export pipeline.
- **Risks:** If no preferred mode is found by convergence loop, fallback restoration depends on tracked minima; non-linear-phase branch is partially scaffolded but runtime-blocked; no explicit NaN/Inf guarding on response math.
- **Study notes:** `filter_spec()` constructs tilted passband bands (16 segments) to inverse-equalize CIC droop; stopband/passband are progressively relaxed only when order growth stalls.

## FILE: `sources/multimedia/sof/tools/tune/dmic/dmic_fir_export.m`
- **Purpose:** Exports one FIR design into its own C header file with coefficient array and `struct pdm_decim` instance.
- **Important symbols/configuration:** Filename encodes decimation/spec tuple (`m`, `cp`, `cs`, `rp`, `rs`) via rounded integers (`pbi/sbi/rpi/rsi`); writes `int32_t` coefficient table.
- **Dependencies:** MATLAB file I/O (`mkdir`, `fopen`, `fprintf`, `fclose`).
- **Integration role:** Produces per-design artifacts under `include/` for firmware/source inclusion.
- **Risks:** No `fopen` failure handling; assumes `struct pdm_decim` definition is available from include context.
- **Study notes:** Output naming scheme is deterministic and can be used as cache key for generated filters.

## FILE: `sources/multimedia/sof/tools/tune/dmic/dmic_fir_export_alsa.m`
- **Purpose:** Exports FIR definitions into a single shared ALSA-facing header (`pdm-decim-fir.h`), appending unique filters.
- **Important symbols/configuration:** Dedup key is symbol name `vfn`; previous exported names tracked in `prev_vfn_arr`; pretty-prints 5 coefficients per line.
- **Dependencies:** MATLAB file I/O, `ismember`-based duplicate check.
- **Integration role:** Consolidates all generated FIRs into one header for `alsa-utils`-style consumption.
- **Risks:** Duplicate avoidance relies on in-memory `prev_vfn_arr` (not parsing existing file content); in provided snippet, include guard opener exists but closing `#endif` is not shown.
- **Study notes:** First call initializes header + struct definition, subsequent calls append only new coefficient/struct blocks.

## FILE: `sources/multimedia/sof/tools/tune/dmic/dmic_init.m`
- **Purpose:** Main DMIC configuration orchestrator: finds valid clock/decimation modes, selects one, computes CIC settings, designs FIR(s), and exports headers.
- **Important symbols/configuration:**  
  - Hardware constraints: word lengths, shift ranges, `fir_max_length=250`, `ioclk=19.2MHz`, controller counts.  
  - Filter spec defaults: `linear_phase=1`, `rp=0.1dB`, `cp=0.4375`, `cs=0.5100`, `rs=95dB`.  
  - Mode preference: `mpref=[2 4 6 8 3 5 7 9 10 11 12 13 14 15]`.
- **Dependencies:** Internal helpers (`find_modes`, `match_modes`, `select_mode`, `get_cic_config`, `get_fir`, `get_cfg`), plus external `dmic_fir`, `dmic_fir_export`, `dmic_fir_export_alsa`.
- **Integration role:** Central glue between requested FIFO rates and emitted coefficient/config blobs; used directly by `dmic_batch.m`.
- **Risks:** `select_mode` can leave `n` undefined if no preferred `mfir` in `mpref`; mixed `fprintf+return` vs `error` handling can produce inconsistent failure behavior; mode search skips `clkdiv<=4` by platform assumption.
- **Study notes:** `find_modes` enforces PDM duty-cycle and OSR limits; `match_modes` enforces shared `clkdiv/mcic` across FIFO A/B (hardware coupling); `get_fir` validates degraded designs and aborts if quality drops too far.

