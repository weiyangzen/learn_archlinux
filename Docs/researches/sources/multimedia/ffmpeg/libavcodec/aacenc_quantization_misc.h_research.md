# Research: sources/multimedia/ffmpeg/libavcodec/aacenc_quantization_misc.h

Source group: `group-023298-83ea3d7dd56a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/aacenc.c`
- **Purpose:** Main AAC encoder implementation: init, per-frame encode loop, bitstream writing, rate/quality iteration, cleanup.
- **Important symbols/config:** `AACEncContext`, `aac_pce_configs` (layout→PCE/channel mapping), `put_audio_specific_config()`, `aac_encode_frame()`, `apply_window_and_mdct()`, stereo tools (`apply_intensity_stereo`, `apply_mid_side_stereo`), options (`aac_ms`, `aac_is`, `aac_pns`, `aac_tns`, `aac_pce`), `ff_aac_encoder`.
- **Dependencies:** psycho model (`psymodel.h`), coder vtable (`ff_aac_coders`), MDCT via `av_tx`, float DSP, AAC tables (`aactab`, `aacenctab`), TNS/PNS/IS helper modules.
- **Integration role:** Orchestrates the full encode pipeline from PCM queueing + channel reorder through psycho analysis, quantizer search, syntax packing, and bitrate control loop.
- **Risks:** Complex iterative lambda control; many coupled tools (MS/IS/TNS/PNS) can interact badly; channel layout/PCE mapping errors affect decode compatibility; NaN/Inf guard exists but only after transform.
- **Study notes:** Trace order in `aac_encode_frame()`; inspect how `common_window` gates MS/IS signaling; verify the restore-coefficients path in iterative re-encode (`pcoeffs` copy-back).

### `sources/multimedia/ffmpeg/libavcodec/aacenc.h`
- **Purpose:** Core encoder data model and interfaces shared across AAC encoder modules.
- **Important symbols/config:** `AACEncContext`, `SingleChannelElement`, `ChannelElement`, `IndividualChannelStream`, `TemporalNoiseShaping`, `AACCoefficientsEncoder` vtable, `AACPCEInfo`, `AACEncOptions`, quantize cost cache types.
- **Dependencies:** `aac.h`, `aacenctab.h`, `psymodel.h`, LPC, tx, float DSP, bit writer.
- **Integration role:** Contract surface between main loop and specialized modules (quantization, IS, TNS, coder backends).
- **Risks:** Fixed-size arrays (bands/windows/channels) assume AAC limits; misuse of `cur_channel`/`cur_type` state can corrupt cross-module behavior.
- **Study notes:** Understand field ownership: psycho model fills thresholds, coder fills band types/sf/coeff decisions, main loop serializes syntax.

### `sources/multimedia/ffmpeg/libavcodec/aacenc_is.c`
- **Purpose:** Intensity Stereo decision logic and RD-based acceptance test.
- **Important symbols/config:** `INT_STEREO_LOW_LIMIT`, `aac_is_encoding_err()`, `ff_aac_search_for_is()`, `cpe->is_mask`, `cpe->ms_mask`, `INTENSITY_BT/BT2`.
- **Dependencies:** quantization cost API, psycho bands (`s->psy.ch[..].psy_bands`), utility helpers (`ff_init_nextband_map`, SF delta checks).
- **Integration role:** Runs before final syntax writing; marks eligible high-frequency bands for IS and updates stereo masks/energy factors.
- **Risks:** Heuristic threshold scales with lambda; depends on SF-delta legality; phase/CB flipping logic can be fragile across adjacent bands.
- **Study notes:** Follow pass criteria `dist2 <= dist1`; inspect how IS forces right-channel coefficients to zero later in `aacenc.c`.

### `sources/multimedia/ffmpeg/libavcodec/aacenc_is.h`
- **Purpose:** Public declaration for AAC intensity stereo search routine.
- **Important symbols/config:** `ff_aac_search_for_is(...)`.
- **Dependencies:** `aacenc.h`.
- **Integration role:** Hook target in coder vtables / main encode pipeline.
- **Risks:** None beyond ABI coupling.
- **Study notes:** Minimal API header.

### `sources/multimedia/ffmpeg/libavcodec/aacenc_quantization.h`
- **Purpose:** Quantization + encode-cost interface and inline wrappers.
- **Important symbols/config:** `ff_quantize_and_encode_band_cost()`, `quantize_band_cost()`, `quantize_band_cost_bits()`.
- **Dependencies:** `AACEncContext`, `PutBitContext`, misc quantization helpers.
- **Integration role:** Central RD primitive used by coder search, IS/TNS decisions, and bit estimation.
- **Risks:** Caller must pass coherent `scale_idx/cb/lambda/uplim`; misuse skews psycho/bitrate behavior.
- **Study notes:** `pb==NULL` path is cost-only; same primitive underlies many heuristics.

### `sources/multimedia/ffmpeg/libavcodec/aacenc_quantization_misc.h`
- **Purpose:** Cached quantize-cost helper keyed by `(scale_idx, band, cb, rtz, generation)`.
- **Important symbols/config:** `quantize_band_cost_cached()`, `quantize_band_cost_cache_generation`.
- **Dependencies:** quantization API + `AACEncContext` cache storage.
- **Integration role:** Reduces repeated RD evaluations during search loops.
- **Risks:** Cache validity depends on generation discipline; stale cache if generation not bumped when inputs semantically change.
- **Study notes:** See `ff_quantize_band_cost_cache_init()` in `aacenc.c`.

### `sources/multimedia/ffmpeg/libavcodec/aacenc_tns.c`
- **Purpose:** Temporal Noise Shaping search, filtering, and bitstream encoding.
- **Important symbols/config:** `TNS_Q_BITS`, gain thresholds, `ff_aac_search_for_tns()`, `ff_aac_apply_tns()`, `ff_aac_encode_tns_info()`, coefficient compression helper.
- **Dependencies:** LPC (`ff_lpc_calc_ref_coefs_f`), TNS tables (`tns_min_sfb`, quant maps), AAC utils.
- **Integration role:** Optional spectral shaping stage between quantizer search and final coding.
- **Risks:** Numerically sensitive LPC/gain thresholds; coefficient compression noted as decoder-problematic in comments.
- **Study notes:** Track `tns.present` gating and per-window `n_filt/order/length` generation.

### `sources/multimedia/ffmpeg/libavcodec/aacenc_tns.h`
- **Purpose:** TNS module interface declarations.
- **Important symbols/config:** `ff_aac_encode_tns_info`, `ff_aac_apply_tns`, `ff_aac_search_for_tns`.
- **Dependencies:** `aacenc.h`.
- **Integration role:** Called via coder hooks and main loop.
- **Risks:** API misuse if TNS state not initialized.
- **Study notes:** Thin header.

### `sources/multimedia/ffmpeg/libavcodec/aacenc_utils.h`
- **Purpose:** Shared math/util macros and inline helpers for AAC encoder modules.
- **Important symbols/config:** quant math (`pos_pow34`, `quant`, `find_min_book`), SF-delta chain helpers, random LCG, logging macros `ERROR_IF/WARN_IF`.
- **Dependencies:** `aacenctab`, `aactab`, ffmath.
- **Integration role:** Utility backbone for quantizer/IS/TNS and initialization checks.
- **Risks:** Many magic constants and table index math; off-by-one/index misuse can silently break coding decisions.
- **Study notes:** SF-delta helper trio is important for legal scalefactor transitions.

### `sources/multimedia/ffmpeg/libavcodec/aacencdsp.h`
- **Purpose:** AAC encoder DSP abstraction (power-3/4 and quant band kernels) with arch overrides.
- **Important symbols/config:** `AACEncDSPContext`, `abs_pow34`, `quant_bands`, default C implementations, `ff_aacenc_dsp_init`.
- **Dependencies:** arch config macros and optional ISA init functions.
- **Integration role:** Performance-critical primitives used heavily in quantization/search loops.
- **Risks:** Precision differences across arch-specific kernels can affect bit-exactness/quality tuning.
- **Study notes:** Bitexact mode influences float DSP elsewhere; compare with platform overrides when debugging drift.

### `sources/multimedia/ffmpeg/libavcodec/aacenctab.c`
- **Purpose:** Static scalefactor-band-size tables by sample-rate family (1024/128 windows).
- **Important symbols/config:** `ff_aac_swb_size_1024[]`, `ff_aac_swb_size_128[]`.
- **Dependencies:** consumed by encoder init/psy setup.
- **Integration role:** Defines spectral band partitioning used in analysis and coding.
- **Risks:** Table errors propagate widely (TNS bounds, quant loops, syntax limits).
- **Study notes:** Cross-check with `ff_aac_num_swb_*` usage in init path.

### `sources/multimedia/ffmpeg/libavcodec/aacenctab.h`
- **Purpose:** Encoder-side AAC constants and static maps (channel configs, codebook metadata, run-length bits, TNS min SFB).
- **Important symbols/config:** `aac_normal_chan_layouts`, `aac_chan_configs`, `aac_chan_maps`, `run_value_bits`, `tns_min_sfb`, `aac_cb_*`, `aacenc_profiles`.
- **Dependencies:** channel layout API and AAC defs.
- **Integration role:** Canonical static configuration for layout handling and entropy coding decisions.
- **Risks:** Layout arrays include disabled/zero entries; callers must match index assumptions carefully.
- **Study notes:** Distinguish “normal” chan config path from PCE-forced path in `aacenc.c`.

### `sources/multimedia/ffmpeg/libavcodec/aacps.c`
- **Purpose:** Core Parametric Stereo (PS) decoding processing (hybrid analysis/synthesis, decorrelation, stereo mixing).
- **Important symbols/config:** hybrid split functions, `decorrelation()`, `stereo_processing()`, band-remap helpers, `AAC_RENAME(ff_ps_apply)`.
- **Dependencies:** `aacps_tablegen*` tables, `PSDSPContext`, fixed/float macro plumbing.
- **Integration role:** SBR/HE-AAC decode stage that reconstructs stereo from parametric side info.
- **Risks:** Very stateful temporal buffers; fixed-point and float behavior must match expected ranges; envelope remap path is complex.
- **Study notes:** Follow pipeline: hybrid analysis → decorrelation → mixing/interpolation → hybrid synthesis.

### `sources/multimedia/ffmpeg/libavcodec/aacps.h`
- **Purpose:** PS decoder context definitions and API.
- **Important symbols/config:** `PSCommonContext`, `PSContext`, limits/macros, `ff_ps_read_data`, `ff_ps_apply`, init helpers.
- **Dependencies:** `aacpsdsp.h`, `get_bits.h`, type macros from AAC defines.
- **Integration role:** Shared state container between PS bitstream parsing and signal processing stages.
- **Risks:** Large aligned state arrays; improper reset across band-mode changes can create artifacts.
- **Study notes:** `is34bands`/`is34bands_old` transitions are important for remapping and history reset.

### `sources/multimedia/ffmpeg/libavcodec/aacps_common.c`
- **Purpose:** PS bitstream parsing and VLC setup shared by float/fixed decode paths.
- **Important symbols/config:** `READ_PAR_DATA` macro-generated readers, `ff_ps_read_data()`, `ff_ps_init_common()`, Huffman table wiring.
- **Dependencies:** `aacpsdata.c` tables, VLC init helpers, bit reader.
- **Integration role:** Decodes IID/ICC/IPD/OPD envelopes and prepares `PSCommonContext` for processing in `aacps.c`.
- **Risks:** Malformed stream handling is complex; envelope fix-up path can mask upstream issues; careful bit budget accounting required.
- **Study notes:** Inspect fallback/error path: zeroing params and consuming declared PS bits.

### `sources/multimedia/ffmpeg/libavcodec/aacps_fixed.c`
- **Purpose:** Fixed-point instantiation wrapper for `aacps.c`.
- **Important symbols/config:** `#define USE_FIXED 1` then include `aacps.c`.
- **Dependencies:** compile-time macro templating.
- **Integration role:** Builds integer PS decode variant.
- **Risks:** Shared-source include pattern can hide fixed/float divergence.
- **Study notes:** Behavior differences mostly from table/dsp macros, not this file itself.

### `sources/multimedia/ffmpeg/libavcodec/aacps_fixed_tablegen.c`
- **Purpose:** Fixed-point PS table generator compilation unit.
- **Important symbols/config:** `USE_FIXED 1`, includes `aacps_tablegen_template.c`.
- **Dependencies:** template generator.
- **Integration role:** Produces hardcoded fixed tables during table build process.
- **Risks:** Build-time only; runtime impact via generated headers.
- **Study notes:** Not part of normal decode hot path.

### `sources/multimedia/ffmpeg/libavcodec/aacps_fixed_tablegen.h`
- **Purpose:** Fixed-point PS tables (or runtime generation fallback when hardcoded tables disabled).
- **Important symbols/config:** `ps_tableinit()`, large static arrays (`HA/HB`, filters, allpass tables), fixed-point trig/math generation.
- **Dependencies:** `CONFIG_HARDCODED_TABLES`, softfloat utilities, AAC fixed macros.
- **Integration role:** Supplies constants used by fixed PS decode core.
- **Risks:** Very large generated constants and intricate fixed-point scaling/rounding; easy source of subtle mismatch.
- **Study notes:** Compare with float version to understand intended math before fixed quantization.

### `sources/multimedia/ffmpeg/libavcodec/aacps_float.c`
- **Purpose:** Float instantiation wrapper for `aacps.c`.
- **Important symbols/config:** `#define USE_FIXED 0`.
- **Dependencies:** macro templating include.
- **Integration role:** Builds float PS decode variant.
- **Risks:** Same include-based maintenance caveat as fixed wrapper.
- **Study notes:** Logic lives in shared file.

### `sources/multimedia/ffmpeg/libavcodec/aacps_tablegen.c`
- **Purpose:** Float PS table generator compilation unit.
- **Important symbols/config:** `USE_FIXED 0`, includes template.
- **Dependencies:** tablegen template.
- **Integration role:** Generates float hardcoded tables.
- **Risks:** Build tooling only.
- **Study notes:** Paired with `aacps_tablegen.h`.

### `sources/multimedia/ffmpeg/libavcodec/aacps_tablegen.h`
- **Purpose:** Float PS table definitions/runtime generation logic.
- **Important symbols/config:** `ps_tableinit()`, arrays (`pd_*`, `HA/HB`, `Q_fract_allpass`, filters), generation from analytic formulas.
- **Dependencies:** math/libm and aligned memory macros.
- **Integration role:** Data source for float PS decode.
- **Risks:** Runtime generation path can differ slightly from precomputed tables; numerical precision assumptions matter.
- **Study notes:** Useful reference for interpreting fixed-point tablegen intent.

### `sources/multimedia/ffmpeg/libavcodec/aacps_tablegen_template.c`
- **Purpose:** Shared executable template that emits C headers for PS tables (float/fixed).
- **Important symbols/config:** `main()`, `ps_tableinit()`, `tableprint` writers, `ARRAY_RENAME` macros.
- **Dependencies:** chosen tablegen header via `USE_FIXED`.
- **Integration role:** Build-time codegen bridge to produce `aacps_tables.h` / `aacps_fixed_tables.h`.
- **Risks:** Generator and runtime formulas must stay aligned.
- **Study notes:** Good entry point for understanding table file provenance.

### `sources/multimedia/ffmpeg/libavcodec/aacpsdata.c`
- **Purpose:** Static PS Huffman/codebook tables and band index maps.
- **Important symbols/config:** `aacps_huff_tabs`, `huff_sizes`, `huff_offset`, `ff_k_to_i_20`, `ff_k_to_i_34`.
- **Dependencies:** consumed by `aacps_common.c` and `aacps.c`.
- **Integration role:** Provides decoding tables for PS parameter entropy coding and band remapping.
- **Risks:** Table corruption breaks parser correctness immediately.
- **Study notes:** `k_to_i` maps are central to parameter-band interpolation in stereo mixing.

### `sources/multimedia/ffmpeg/libavcodec/aacpsdsp.h`
- **Purpose:** DSP vtable definition for PS kernels.
- **Important symbols/config:** `PSDSPContext` function pointers (`add_squares`, `hybrid_analysis`, `decorrelate`, stereo interpolation), arch init declarations.
- **Dependencies:** AAC scalar types/macros.
- **Integration role:** Abstraction used by `aacps.c` for platform-optimized kernels.
- **Risks:** ABI mismatch or wrong function semantics causes hard-to-debug artifacts.
- **Study notes:** Distinguish interpolation with and without IPD/OPD (`stereo_interpolate[2]`).

### `sources/multimedia/ffmpeg/libavcodec/aacpsdsp_fixed.c`
- **Purpose:** Fixed-point instantiation wrapper for PS DSP template.
- **Important symbols/config:** `USE_FIXED 1` include template.
- **Dependencies:** `aacpsdsp_template.c`.
- **Integration role:** Compiles fixed-point kernel implementations.
- **Risks:** Macro-based shared source can conceal fixed-specific edge cases.
- **Study notes:** Actual code in template.

### `sources/multimedia/ffmpeg/libavcodec/aacpsdsp_float.c`
- **Purpose:** Float instantiation wrapper for PS DSP template.
- **Important symbols/config:** `USE_FIXED 0`.
- **Dependencies:** template.
- **Integration role:** Compiles float kernel implementations (with optional arch overrides).
- **Risks:** Same wrapper caveat.
- **Study notes:** See template + arch-specific files for performance behavior.

### `sources/multimedia/ffmpeg/libavcodec/aacpsdsp_template.c`
- **Purpose:** Reference C implementations of PS DSP kernels and init dispatcher.
- **Important symbols/config:** `ps_hybrid_analysis_c`, `ps_decorrelate_c`, stereo interpolation variants, `AAC_RENAME(ff_psdsp_init)`.
- **Dependencies:** AAC fixed/float arithmetic macros, config arch switches.
- **Integration role:** Baseline execution path and fallback when no SIMD override.
- **Risks:** Precision/rounding depend on `USE_FIXED`; decorrelator has deep recursive state.
- **Study notes:** Good place to validate algorithmic behavior independent of assembly optimizations.

### `sources/multimedia/ffmpeg/libavcodec/aacpsy.c`
- **Purpose:** AAC encoder psychoacoustic model (3GPP-inspired + LAME-style window switching elements).
- **Important symbols/config:** large PSY constants, `AacPsyContext`, `psy_lame_window()`, `psy_3gpp_analyze_channel()`, bit-demand and PE computations, exported `ff_aac_psy_model`.
- **Dependencies:** `psymodel.h`, AAC band tables from context init, encoder bitrate/quality settings.
- **Integration role:** Supplies window decisions and per-band thresholds/entropy/bit allocation hints to encoder core.
- **Risks:** Highly heuristic; tuning constants strongly affect quality/bitrate stability; complex dependence on reservoir and quality mode.
- **Study notes:** Separate concerns: block switching (`psy_lame_window`) vs threshold/PE model (`psy_3gpp_analyze_*`).

### `sources/multimedia/ffmpeg/libavcodec/aacsbr.c`
- **Purpose:** Float SBR decoding core (HF generation, inverse filtering, chirp, gain/noise assembly), with PS integration hooks.
- **Important symbols/config:** `USE_FIXED 0`, `exp2fi`, `sbr_dequant`, `sbr_hf_inverse_filter`, `sbr_chirp`, `sbr_gain_calc`, `sbr_hf_assemble`, includes `aacsbr_template.c`.
- **Dependencies:** AAC/SBR headers/data/DSP, `aacps.h`, math/libm, internal assertions/memory helpers.
- **Integration role:** HE-AAC decode stage reconstructing high bands and combining with low-band core decode; interacts with PS path for stereo enhancement.
- **Risks:** Numerical stability (comment warns on inverse filtering), many stateful indices and envelope boundaries; overflow/NaN guard handling is partial.
- **Study notes:** Track lifecycle: dequant params → HF prediction/filtering → gain/noise shaping → final assembly per envelope.

