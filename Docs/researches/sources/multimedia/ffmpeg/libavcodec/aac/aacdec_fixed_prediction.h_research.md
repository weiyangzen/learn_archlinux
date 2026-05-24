# Research: sources/multimedia/ffmpeg/libavcodec/aac/aacdec_fixed_prediction.h

Source group: `group-023408-8799cf96735e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/Makefile`
- **Purpose:** Wires AAC decoder object files into `libavcodec` build targets.
- **Important symbols/config:** `OBJS-$(CONFIG_AAC_DECODER)` (float + USAC/LPD paths) and `OBJS-$(CONFIG_AAC_FIXED_DECODER)` (fixed-point path); `clean::` removes AAC-local generated artifacts.
- **Dependencies/integration:** Build-time switchboard for which AAC implementation is linked.
- **Risks/study notes:** Easy to accidentally omit an object when adding new AAC features; verify both float/fixed lists when touching shared templates.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec.c`
- **Purpose:** Core AAC decode control-plane: config parsing (ASC/PCE/ADTS), element mapping, frame decode dispatch, channel/output configuration, and codec registration glue.
- **Important symbols/config:** `AACDecContext`, `OutputConfiguration oc[2]`, `ff_aac_output_configure`, `ff_aac_get_che`, `decode_audio_specific_config_*`, `decode_frame_ga`, `spectral_to_sample`, AVOptions `dual_mono_mode` and `channel_order`.
- **Dependencies:** Uses tables from `aacdec_tab/aactab`, DSP/proc vtables from float/fixed init, SBR/USAC helpers, AVTX MDCT, `AVChannelLayout`, bitstream helpers, ADTS parser.
- **Integration role:** Central orchestrator between bitstream syntax decoding and per-architecture math kernels; exports `ff_aac_decoder` and `ff_aac_fixed_decoder` entries.
- **Risks:** Very stateful (`push/pop_output_configuration`), many heuristics for broken streams (7.1 remap, SCE/LFE swaps, mono/CPE hacks), unsupported tools return `PATCHWELCOME`, and subtle channel-order logic (`sniff_channel_order`) can regress layouts.
- **Study notes:** Trace lifecycle in order: `ff_aac_decode_init` → `aac_decode_frame` → `decode_frame_ga`/ER/USAC path → `spectral_to_sample` → frame finalize; watch invariants around `ac->oc[1].status` and `tags_mapped`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec.h`
- **Purpose:** Main type and interface definitions for AAC decoder internals.
- **Important symbols/config:** `AACDecContext`, `AACDecDSP`, `AACDecProc`, `OutputConfiguration`, `ChannelElement`/`SingleChannelElement`, `OCStatus`, `CouplingPoint`, float/fixed dual-type macros (`INTFLOAT_*`, `RENAME_FIXED`).
- **Dependencies:** Pulls codec/shared AAC definitions, channel layout, TX API, USAC/MPS data structures.
- **Integration role:** Contract layer between core control logic (`aacdec.c`) and implementation templates (`*_template.c`, float/fixed specializations).
- **Risks/study notes:** Large mutable context with many mode-dependent unions; correctness depends on matching function-pointer initialization to `is_fixed` and keeping struct layout assumptions consistent across templates.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_ac.c`
- **Purpose:** Arithmetic-coding helper implementation used by newer AAC/USAC tool paths.
- **Important symbols/config:** `ff_aac_ac_map_process`, `ff_aac_ac_get_context`, `ff_aac_ac_get_pk`, `ff_aac_ac_decode`, `ff_aac_ac_finish`.
- **Dependencies:** `ff_aac_ac_*` lookup/hash tables from `aactab`, `GetBitContext`.
- **Integration role:** Low-level entropy decode primitive feeding higher-level USAC spectral/LPD parsing.
- **Risks/study notes:** `cdf_len` switch assumes spec-limited set; malformed CDF lengths assert. Renormalization loop is sensitive to bitstream bounds/perf.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_ac.h`
- **Purpose:** Public internal header for arithmetic decoder state/API.
- **Important symbols/config:** `AACArithState`, `AACArith`, `FF_AAC_AC_ESCAPE`, function prototypes.
- **Dependencies/integration:** Included by AAC decode modules needing arithmetic-coded symbol parsing.
- **Risks/study notes:** Buffer sizing (`last[512+1]`) encodes frame assumptions; keep synchronized with callers’ `len/N` semantics.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_dsp_template.c`
- **Purpose:** Shared DSP transform/stereo/prediction pipeline template instantiated for float and fixed builds.
- **Important symbols/config:** `AAC_RENAME(...)` functions: `dequant_scalefactors`, `apply_mid_side_stereo`, `apply_intensity_stereo`, `apply_tns`, `apply_ltp`, `update_ltp`, IMDCT/windowing variants (`1024/960/768/LD/ELD`), `clip_output`.
- **Dependencies:** Relies on `AACDecDSP` function pointers, window tables, MDCT contexts, prediction helpers included per specialization.
- **Integration role:** Numeric hot path after bitstream parsing; wired into `AACDecDSP` by `aac_dsp_init`.
- **Risks/study notes:** Most regression-prone area for audio quality and architecture parity; window-transition logic and LTP/TNS ordering are particularly fragile.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_fixed.c`
- **Purpose:** Fixed-point AAC decoder specialization bootstrap.
- **Important symbols/config:** `USE_FIXED 1`, fixed window tables, `init_tables_fixed_fn`, `ff_aac_decode_init_fixed`, `cce_scale_fixed`.
- **Dependencies:** Fixed DSP allocator, fixed sine/KBD/cbrt/SBR table init, shared templates (`aacdec_dsp_template.c`, `aacdec_proc_template.c`).
- **Integration role:** Sets `ac->is_fixed`, sample format `S32P`, installs fixed DSP/proc vtables, then delegates common init.
- **Risks/study notes:** Scaling/quantization constants must stay coherent with template math; table init is one-time and thread-safe via `AVOnce`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_fixed_coupling.h`
- **Purpose:** Fixed-point implementations of dependent/independent channel coupling.
- **Important symbols/config:** `apply_dependent_coupling`, `apply_independent_coupling`, `cce_scale_fixed`, gain/shift handling.
- **Dependencies:** Coupling gains produced by `decode_cce`; fixed coefficient/output buffers.
- **Integration role:** Called from `spectral_to_sample` at coupling points.
- **Risks/study notes:** High overflow risk from shift/gain math; contains guard paths but still sensitive to malformed gain values and LTP incompatibility.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_fixed_dequant.h`
- **Purpose:** Fixed-point spectral dequant/scaling and Huffman unpack helpers.
- **Important symbols/config:** `vector_pow43`, `subband_scale`, `noise_scale`, `DEC_*` symbol unpack macros.
- **Dependencies:** `ff_cbrt_tab_fixed`, band/scalefactor metadata from decode pipeline.
- **Integration role:** Used by fixed proc template decode stage.
- **Risks/study notes:** Numeric range and rounding branches are dense; silent clipping/overflow can become audible artifacts.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_fixed_prediction.h`
- **Purpose:** Fixed-point AAC Main predictor math.
- **Important symbols/config:** `flt16_*` softfloat rounding helpers, `predict`, `reset_predict_state`.
- **Dependencies:** `PredictorState` soft-float representation.
- **Integration role:** Included by DSP template for `apply_prediction`.
- **Risks/study notes:** Bit-level softfloat emulation is subtle; tiny changes can destabilize long-term prediction behavior.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_float.c`
- **Purpose:** Float AAC decoder specialization bootstrap.
- **Important symbols/config:** `USE_FIXED 0`, float window/table init, `ff_aac_decode_init_float`, `cce_scale`.
- **Dependencies:** float DSP allocator, float sine/KBD/cbrt/SBR init, optional ARM overrides, shared templates.
- **Integration role:** Installs float DSP/proc vtables and delegates to common init; default `aac` decoder path.
- **Risks/study notes:** Must keep float and fixed behaviors aligned semantically despite different numeric codepaths.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_float_coupling.h`
- **Purpose:** Float implementations of channel coupling steps.
- **Important symbols/config:** `apply_dependent_coupling` (per-band accumulate), `apply_independent_coupling` (`vector_fmac_scalar`).
- **Dependencies:** float DSP context and coupling gains from CCE decode.
- **Integration role:** Post-parse stereo/multichannel reconstruction in float path.
- **Risks/study notes:** Simpler than fixed path but still performance-sensitive; dependent path notes missing SIMD optimization.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_float_prediction.h`
- **Purpose:** Float AAC Main predictor functions.
- **Important symbols/config:** `flt16_round/even/trunc`, `predict`, `reset_predict_state`.
- **Dependencies:** `PredictorState` float fields.
- **Integration role:** Used through DSP template’s `apply_prediction`.
- **Risks/study notes:** Uses truncated 16-bit mantissa emulation to match spec/reference behavior; altering rounding semantics can break bitexact-ish expectations.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_latm.h`
- **Purpose:** LATM/LOAS wrapper decoder around core AAC decode logic.
- **Important symbols/config:** `LATMContext`, `LOAS_SYNC_WORD`, `read_stream_mux_config`, `latm_decode_audio_specific_config`, `read_audio_mux_element`, `latm_decode_frame`.
- **Dependencies:** Reuses core AAC functions (`decode_audio_specific_config_gb`, `aac_decode_frame_int`, ER path) and extradata reconfiguration flow.
- **Integration role:** Demux-like syntax parser for LATM transport, then hands payload bits to AAC core.
- **Risks/study notes:** Supports only single-program/layer DVB-like subset; reconfiguration and mux-length validation are common failure points.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_lpd.c`
- **Purpose:** USAC LPD/FAC bitstream parsing helpers.
- **Important symbols/config:** `parse_qn`, `parse_codebook_idx`, `ff_aac_parse_fac_data`, `ff_aac_ldp_parse_channel_stream`.
- **Dependencies:** `GetBitContext`, unary coder, USAC config/state (`AACUsacElemData`, `AACUSACConfig`).
- **Integration role:** Auxiliary parser for USAC low-delay predictive tools.
- **Risks/study notes:** Multiple `PATCHWELCOME` exits and TODO range notes indicate partial implementation; stateful `last_lpd_mode` handling is easy to misuse.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_lpd.h`
- **Purpose:** Header for LPD/FAC parsing entry points.
- **Important symbols/config:** Prototypes for `ff_aac_parse_fac_data` and `ff_aac_ldp_parse_channel_stream`.
- **Dependencies/integration:** Included by USAC decode modules.
- **Risks/study notes:** Thin API; behavior details live entirely in `.c`, so callers must enforce bitstream preconditions.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_proc_template.c`
- **Purpose:** Shared bitstream-processing template for spectral decode/dequant and CCE decoding, instantiated for float/fixed.
- **Important symbols/config:** `decode_spectrum_and_dequant`, `decode_cce`, `lcg_random`, `aac_proc_init`.
- **Dependencies:** Huffman/VLC tables, scale/dequant helpers (different per specialization), SBR proc hooks via `AACDecProc`.
- **Integration role:** Bridges parsed section/scalefactor metadata to coefficient generation and coupling-gain extraction.
- **Risks/study notes:** Densest entropy + math path; escape-sequence handling and sign/nnz bit extraction are high-risk for bitstream edge cases and security hardening.

