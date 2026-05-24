# Research: sources/multimedia/ffmpeg/libavcodec/g728_template.c

Source group: `group-023334-0e5260d61f9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g723_1.c`
- **Purpose:** Shared G.723.1 core tables + fixed-point helper routines used by both encoder and decoder.
- **Important symbols/configuration:** Large static codebooks/tables (`ff_g723_1_cos_tab`, `ff_g723_1_lsp_band{0,1,2}`, `ff_g723_1_combinatorial_table`, fixed/adaptive CB gain tables), plus DSP helpers (`ff_g723_1_scale_vector`, `ff_g723_1_dot_product`, `ff_g723_1_gen_acb_excitation`, `ff_g723_1_inverse_quant`, `ff_g723_1_lsp_interpolate`).
- **Dependencies:** `acelp_vectors.h`, `celp_math.h`, `libavutil` saturation/log helpers, and constants/types from `g723_1.h`.
- **Integration role:** Provides bitexact math primitives and reference tables that the codec logic in `g723_1dec.c` and `g723_1enc.c` relies on.
- **Risks:** Heavy fixed-point arithmetic is sensitive to scaling/overflow; many index-driven lookups depend on validated bitstream fields; LSP stability repair loop can fall back to previous LSP when unstable.
- **Study notes:** Track Q-format transitions in LSP/LPC paths and adaptive codebook generation; `lsp2lpc()` is a bitexact polynomial path (not generic lsp.c).

### FILE: `sources/multimedia/ffmpeg/libavcodec/g723_1.h`
- **Purpose:** Central G.723.1 API/types/constants header.
- **Important symbols/configuration:** Frame geometry (`SUBFRAME_LEN=60`, `FRAME_LEN=240`), pitch/codebook sizes, `MULL2` bitexact macro, codec structs (`G723_1_Subframe`, `G723_1_ChannelContext`, `G723_1_Context`), static `frame_size`, `dc_lsp`, `pulses`.
- **Dependencies:** `libavutil/log.h`; exported symbols consumed by parser/encoder/decoder/common implementation files.
- **Integration role:** Defines shared memory layout and function contracts across all G.723.1 units.
- **Risks:** Any constant/layout drift breaks bitstream compatibility and cross-file assumptions.
- **Study notes:** Treat this file as the canonical spec mapping for internal FFmpeg G.723.1 implementation choices.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g723_1_parser.c`
- **Purpose:** Packet parser that splits G.723.1 input into frame-sized units.
- **Important symbols/configuration:** Uses `frame_size[buf[0] & 3]` and scales by channel count; sets `duration = 240`.
- **Dependencies:** FFmpeg parser framework (`ParseContext`, `ff_combine_frame`) and `g723_1.h`.
- **Integration role:** Ensures decoder receives complete per-frame payloads.
- **Risks:** Minimal semantic validation; malformed mode bits can mis-size frame boundaries.
- **Study notes:** Small but critical for container streams that do not already packetize exact codec frames.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g723_1dec.c`
- **Purpose:** Full G.723.1 decoder, including erasure recovery, CNG/SID handling, and optional postfiltering.
- **Important symbols/configuration:** `unpack_bitstream()`, `gen_fcb_excitation()`, pitch postfilter (`comp_ppf_*`), residual interpolation, formant postfilter, `postfilter` AVOption (default enabled), `CNG_RANDOM_SEED`.
- **Dependencies:** ACELP/CELP helpers, bitreader, `g723_1.c` tables/helpers, FFmpeg decode plumbing.
- **Integration role:** Main runtime decode path exposed as `ff_g723_1_decoder`.
- **Risks:** Complex state machine (ACTIVE/SID/UNTRANSMITTED + erased frames), many saturation/normalization steps, and branchy mode/rate logic increase regression risk.
- **Study notes:** Follow pipeline: unpack -> LSP inverse quant/interp -> excitation synthesis -> optional pitch/formant postfilter -> LPC synthesis.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g723_1enc.c`
- **Purpose:** G.723.1 encoder implementation (currently 6.3 kbps mode only).
- **Important symbols/configuration:** LPC/LSP analysis (`comp_lpc_coeff`, `lpc2lsp`, `lsp_quantize`), perceptual/harmonic filtering, adaptive/fixed codebook search (`acb_search`, `fcb_search`), bit packing; rejects 5300 bps (`AVERROR_PATCHWELCOME`).
- **Dependencies:** CELP math/helpers, G.723.1 shared tables/functions, put_bits.
- **Integration role:** Main encode path exposed as `ff_g723_1_encoder`; mono `AV_SAMPLE_FMT_S16`, 8 kHz.
- **Risks:** Search-heavy fixed-point loops are sensitive to scaling/precision; many moving memories (`prev_excitation`, perceptual/harmonic states) are easy to break.
- **Study notes:** Good reference for inverse relationship to decoder bitstream syntax and codebook usage.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g726.c`
- **Purpose:** Combined G.726 ADPCM encoder/decoder (and little-endian variant).
- **Important symbols/configuration:** `Float11` emulates spec’s 11-bit float; core quant/inverse-quant/predictor update in `g726_decode`; bitrate modes via table sets (16/24/32/40 kbps) mapped by `code_size` 2..5.
- **Dependencies:** FFmpeg bit IO, codec init/decode/encode framework, channel/sample format setup.
- **Integration role:** Implements both codec directions for `g726` and `g726le`.
- **Risks:** Stateful predictor math is brittle; bit-endianness handling must match mux/demux expectations; decoder assumes single-channel output.
- **Study notes:** Decoder function is also used by encoder loop for state-consistent reconstruction.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g728_template.c`
- **Purpose:** Shared helper template for G.728 hybrid-window convolution/filtering.
- **Important symbols/configuration:** `convolve()` and `do_hybrid_window()` with recursive attenuation (`ATTEN`) and white-noise correction factor.
- **Dependencies:** `ff_scalarproduct_float_c`, vector multiply callback (`vector_fmul`), compile-time size macros.
- **Integration role:** Included by `g728dec.c` to keep filter kernel code reusable/optimized.
- **Risks:** Assumes caller-provided bounds/order invariants; wrong order/length setup can corrupt buffers.
- **Study notes:** Core of backward-adaptation windowing (spec blocks 36/49) for LPC and gain predictor updates.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g728data.h`
- **Purpose:** Constants and static data tables for G.728 decoding.
- **Important symbols/configuration:** Fundamental sizes (`IDIM=5`, `LPC=50`, etc.), synthesis/log-gain hybrid windows (`g728_wnr`, `g728_wnrg`), bandwidth expansion table (`g728_facv`).
- **Dependencies:** Used directly by `g728dec.c`.
- **Integration role:** Encodes numeric model parameters required by decoder adaptation loops.
- **Risks:** Table/value mismatches would destabilize predictor adaptation and output quality.
- **Study notes:** This header is effectively part of codec “model weights”.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g728dec.c`
- **Purpose:** G.728 decoder (float-domain) with backward adaptive LPC and gain prediction.
- **Important symbols/configuration:** Static one-time init (`g728_init_static_data`), template inclusion (`g728_template.c`), per-frame decode in 5-byte units (`decode_frame`), float DSP use, output `AV_SAMPLE_FMT_FLT`.
- **Dependencies:** `ra288` codebooks (`amptable`, `codetable`), LPC functions, CELP synthesis filter, float DSP/vector ops, `g728data.h`.
- **Integration role:** Exposes `ff_g728_decoder`; converts packed indices into synthesized speech with ongoing adaptation.
- **Risks:** Floating-point path may vary slightly across platforms; relies on valid packet multiple-of-5 framing; adaptation state continuity is critical.
- **Study notes:** Decoder alternates short vector decode and periodic predictor re-estimation (`NUPDATE=4` vectors per 20-sample frame).

### FILE: `sources/multimedia/ffmpeg/libavcodec/g729.h`
- **Purpose:** Minimal shared G.729 constants.
- **Important symbols/configuration:** `SUBFRAME_SIZE=40`, block sizes (`G729_8K_BLOCK_SIZE=10`, `G729D_6K4_BLOCK_SIZE=8`).
- **Dependencies:** Used by parser/decoder and format selection logic.
- **Integration role:** Keeps frame sizing consistent across G.729 components.
- **Risks:** Small header but high impact if constants diverge from bitstream reality.
- **Study notes:** Annex D support is distinguished mainly by block size and decode tables downstream.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g729_parser.c`
- **Purpose:** Parser that splits G.729 (and ACELP.KELVIN) packets into codec blocks.
- **Important symbols/configuration:** Heuristic `block_size` from bitrate (<8000 => 6.4k mode), Kelvin extra byte handling, `remaining` state for partial packets, `duration = avctx->frame_size`.
- **Dependencies:** parser core + `g729.h`.
- **Integration role:** Prepares decoder-consumable block boundaries.
- **Risks:** Heuristic mode selection can be wrong if bitrate metadata is inaccurate; channels >2 disables parsing and passes through raw.
- **Study notes:** Important for streams where demuxer does not preserve exact frame chunking.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g729data.h`
- **Purpose:** Large codebook/table header for G.729 / Annex D decode math.
- **Important symbols/configuration:** LSP VQ tables (`cb_lsp_1st`, `cb_lsp_2nd`), gain codebooks (8k and 6.4k), MA predictor tables, postfilter phase responses, LSP init vectors.
- **Dependencies:** Consumed by `g729dec.c` and related ACELP/LSP helpers.
- **Integration role:** Supplies nearly all static model constants for bitstream parameter reconstruction.
- **Risks:** Table corruption or wrong Q-format interpretation directly breaks decode output.
- **Study notes:** Keep track of comments’ Q-format annotations; many decode equations assume exact scaling.

### FILE: `sources/multimedia/ffmpeg/libavcodec/g729dec.c`
- **Purpose:** Decoder for G.729, Annex D 6.4k, and Sipro ACELP.KELVIN variant.
- **Important symbols/configuration:** Frame format descriptors (`format_g729_8k`, `format_g729d_6k4`), LSF/LSP decode and restore, adaptive/fixed codebook reconstruction, gain decode/update, postfilter + HPF, erasure handling, per-channel context state.
- **Dependencies:** ACELP/CELP/LSP/postfilter helper modules, `g729data.h`, parser-provided framing.
- **Integration role:** Main decode runtime for two codec IDs (`g729`, `acelp.kelvin`), mono/stereo supported in this implementation.
- **Risks:** Many interdependent state variables (pitch, gains, quantizer history, periodicity); packet-type detection by size can fail on malformed streams; bitexact behavior has conditional paths.
- **Study notes:** Read in phases: format detect -> LSF/LSP path -> subframe excitation/gains -> synthesis/postfilter -> state roll-forward.

