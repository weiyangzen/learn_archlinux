# Research: sources/multimedia/ffmpeg/libavcodec/gsmdec_template.c

Source group: `group-023335-f8dd24701037`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/g729postfilter.c`
- **Purpose**: Implements G.729/G.729D postfilter stages: long-term postfilter, short-term formant postfilter, tilt compensation, and adaptive gain control.
- **Important symbols/config**: `ff_g729_postfilter()`, `ff_g729_adaptive_gain_control()`, interpolation tables (`ff_g729_interp_filt_short/long`), formant factors (`formant_pp_factor_*_pow`), fixed-point scaling via `FRAC_BITS`, `G729_*` constants.
- **Dependencies**: `AudioDSPContext` scalar products, CELP helpers (`ff_acelp_interpolate`, `ff_acelp_weighted_vector_sum`, `ff_celp_lp_synthesis_filter`), math helpers (`av_log2`, clipping, fixed-point macros).
- **Integration role**: Called by G.729 decoder pipeline per subframe; consumes/persists history buffers (`residual`, `res_filter_data`, `pos_filter_data`, `ht_prev_data`, `voicing`).
- **Risks**: Heavy fixed-point arithmetic and shift logic is fragile (overflow/precision regressions); correctness depends on caller-provided history padding; conditional `G729_BITEXACT` path can diverge behavior.
- **Study notes**: Read alongside G.729 spec sections 4.2.1–4.2.4 and follow Q-format comments `(3.12)/(0.15)` closely.

## `sources/multimedia/ffmpeg/libavcodec/g729postfilter.h`
- **Purpose**: Public interface/constants for G.729 postfilter implementation.
- **Important symbols/config**: Tilt/AGC constants, formant factors, interpolation lengths (`SHORT_INT_FILT_LEN`, `LONG_INT_FILT_LEN`), delay search size (`ANALYZED_FRAC_DELAYS`), history size (`RES_PREV_DATA_SIZE`), exported APIs.
- **Dependencies**: `acelp_pitch_delay.h` (`PITCH_DELAY_MAX`), `audiodsp.h`.
- **Integration role**: Contract between G.729 decoder core and postfilter module.
- **Risks**: Misunderstanding Q-format comments or buffer-size macros causes subtle corruption.
- **Study notes**: Treat macro values as spec-coupled; do not “simplify” without validating bit-exact behavior.

## `sources/multimedia/ffmpeg/libavcodec/gdv.c`
- **Purpose**: Decoder for Gremlin Digital Video (`AV_CODEC_ID_GDV`) with palette output.
- **Important symbols/config**: `GDVContext`, `PREAMBLE_SIZE`, `decompress_2/5/68()`, scaling helpers (`scaleup`, `scaledown`, `rescale`), `gdv_decode_frame()`.
- **Dependencies**: bytestream API, FFmpeg decode buffer API, palette helpers (`ff_copy_palette`).
- **Integration role**: Codec implementation registered as `ff_gdv_decoder`; produces `AV_PIX_FMT_PAL8`.
- **Risks**: Complex custom LZ-style copy paths (`lz_copy`) and mixed bitstream readers can be sensitive to malformed input; many offset/length calculations rely on strict bounds checks.
- **Study notes**: Trace each compression mode (0/1/2/3/5/6/8) separately; mode-specific semantics differ significantly.

## `sources/multimedia/ffmpeg/libavcodec/gemdec.c`
- **Purpose**: Decoder for GEM Raster image format with multiple tagged variants (`STTT`, `TIMG`, `XIMG`) and bitplane/byte layouts.
- **Important symbols/config**: `gem_color_palette`, `gem_gray`, `State`, `put_lines_bits/bytes()`, macro-driven RLE decode loop (`PUT`, `SKIP`), `count_scalar`.
- **Dependencies**: bytestream, frame allocation/dim validation, endian-aware pixel formats.
- **Integration role**: Single-frame decoder path writing either paletted or packed RGB/BGR outputs.
- **Risks**: Uses `avctx->priv_data` as temporary row storage (`av_reallocp_array`), so lifecycle assumptions are non-obvious; partial/truncated packet handling exits via `abort` label but still outputs frame.
- **Study notes**: Map header/planes/tag combinations first; output pixel mode changes dynamically based on header and tag.

## `sources/multimedia/ffmpeg/libavcodec/get_bits.h`
- **Purpose**: Core bitstream reader API used across many codecs (cached and non-cached implementations).
- **Important symbols/config**: `GetBitContext`, `init_get_bits*`, `get_bits*`, `show_bits*`, `skip_bits*`, VLC macros (`GET_VLC`, `GET_RL_VLC`), safety toggles `UNCHECKED_BITSTREAM_READER` and `CACHED_BITSTREAM_READER`.
- **Dependencies**: `mathops.h`, `intreadwrite.h`, `vlc.h`, compile-time endian/CPU config.
- **Integration role**: Foundational parsing utility for entropy decoding throughout `libavcodec`.
- **Risks**: Macro-heavy logic is easy to misuse; unchecked mode can overread if caller invariants break; signed/unsigned bit extraction edge cases matter.
- **Study notes**: Understand reader lifecycle macros (`OPEN/UPDATE/SKIP/CLOSE`) before touching codec-level bit parsing.

## `sources/multimedia/ffmpeg/libavcodec/get_buffer.c`
- **Purpose**: Default `avcodec_default_get_buffer2()` implementation for software/hardware frame allocation.
- **Important symbols/config**: `FramePool`, `update_frame_pool()`, `video_get_buffer()`, `audio_get_buffer()`, hardware path warning on fixed pool exhaustion.
- **Dependencies**: AVBufferPool, image/sample size helpers, HW frames API, internal codec context state.
- **Integration role**: Central allocation backend used when codec does not override buffer callback.
- **Risks**: Pool reuse keyed by format/dimensions/channels/samples; wrong assumptions here can cause stale pool mismatch; large size arithmetic guarded but critical.
- **Study notes**: Distinguish video per-plane pools vs audio shared plane pool behavior.

## `sources/multimedia/ffmpeg/libavcodec/gif.c`
- **Purpose**: GIF encoder with optional frame differencing, cropping, palette reuse/shrinking, and LZW output.
- **Important symbols/config**: `GIFContext`, flags `GF_OFFSETTING`/`GF_TRANSDIFF`, options `gifflags`, `gifimage`, `global_palette`; core writer `gif_image_write_image()`.
- **Dependencies**: LZW encoder (`ff_lzw_encode_*`), bytestream writer, palette/systematic palette helpers.
- **Integration role**: Encodes either animated frames or standalone images into GIF89a stream structures.
- **Risks**: Transparency index selection and palette remap logic can affect visual correctness; cropped-frame/disposal handling requires consistent previous-frame state.
- **Study notes**: Follow decision tree: global/local palette, transparency detection, crop mode, then LZW packetization.

## `sources/multimedia/ffmpeg/libavcodec/gif.h`
- **Purpose**: Shared GIF constants/signatures and block labels.
- **Important symbols/config**: `gif87a_sig`, `gif89a_sig`, disposal constants, extension/image/trailer markers.
- **Dependencies**: Used by GIF parser/encoder/decoder.
- **Integration role**: Keeps format magic values centralized.
- **Risks**: Minimal; mostly constants.
- **Study notes**: Useful as quick reference when reading GIF state machines elsewhere.

## `sources/multimedia/ffmpeg/libavcodec/gif_parser.c`
- **Purpose**: Byte-stream parser that frames GIF packet boundaries and extracts duration/keyframe hints.
- **Important symbols/config**: `GIFParseContext`, `gif_find_frame_end()`, parse states (`GIF_HEADER`, `GIF_EXTENSION`, etc.), `delay`, `keyframe`.
- **Dependencies**: generic parser framework (`ParseContext`, `ff_combine_frame`), `gif.h` markers.
- **Integration role**: Splits arbitrary input into decodable GIF frame chunks before `gifdec`.
- **Risks**: Stateful scanning across chunks is sensitive to boundary conditions; delay extraction only from GCE path.
- **Study notes**: Parser tracks container-ish GIF structure, not full decode semantics.

## `sources/multimedia/ffmpeg/libavcodec/gifdec.c`
- **Purpose**: GIF decoder with palette handling, LZW decode, transparency, and disposal-method compositing.
- **Important symbols/config**: `GifState`, `gif_read_header1()`, `gif_read_extension()`, `gif_read_image()`, disposal fields (`gce_prev_disposal`, stored rect/image).
- **Dependencies**: LZW decoder, bytestream API, frame buffer reuse (`ff_reget_buffer`).
- **Integration role**: Produces `AV_PIX_FMT_RGB32` frames and supports animated incremental rendering.
- **Risks**: Disposal/restore logic is stateful and easy to regress; malformed extension/data block lengths must stay guarded.
- **Study notes**: Read with GIF spec disposal semantics in mind; this file is canvas-compositing-heavy, not just per-frame decoding.

## `sources/multimedia/ffmpeg/libavcodec/golomb.c`
- **Purpose**: Stores static lookup tables used by Exp-Golomb/interleaved Golomb decoding.
- **Important symbols/config**: `ff_golomb_vlc_len`, `ff_ue_golomb_vlc_code`, `ff_se_golomb_vlc_code`, interleaved variants.
- **Dependencies**: Consumed by `golomb.h` inline readers.
- **Integration role**: Performance-critical table backend for many codecs.
- **Risks**: Table corruption would widely break bitstream parsing.
- **Study notes**: Data-only file; verify indexing assumptions in callers.

## `sources/multimedia/ffmpeg/libavcodec/golomb.h`
- **Purpose**: Inline Exp-Golomb/Rice/interleaved Golomb decoding API on top of `GetBitContext`.
- **Important symbols/config**: `get_ue_golomb*`, `get_se_golomb*`, `get_interleaved_*`, `get_ur_golomb*`, `INVALID_VLC`.
- **Dependencies**: `get_bits.h` and golomb tables from `golomb.c`.
- **Integration role**: Shared entropy decoding helpers used by H.264/HEVC/Dirac/FFV1/FLAC paths and others.
- **Risks**: Different fast paths for cached/non-cached readers must remain behaviorally identical; error returns vary by function family.
- **Study notes**: Pay attention to range guarantees in comments (e.g., `get_ue_golomb` up to 8190).

## `sources/multimedia/ffmpeg/libavcodec/gsm.h`
- **Purpose**: GSM codec shared constants and mode enum.
- **Important symbols/config**: block sizes (`GSM_BLOCK_SIZE`, `GSM_MS_BLOCK_SIZE`, `MSN_MIN_BLOCK_SIZE`), frame size (`GSM_FRAME_SIZE`), `GSMModes`.
- **Dependencies**: Used by parser/decoder/msgsm logic.
- **Integration role**: Shared ABI-like constants for GSM variants.
- **Risks**: Minimal, but block/frame constants are protocol-critical.
- **Study notes**: `GSMModes` maps bitrate variants used in template decode tables.

## `sources/multimedia/ffmpeg/libavcodec/gsm_parser.c`
- **Purpose**: Packet parser for GSM/GSM_MS that splits stream into fixed-size codec blocks.
- **Important symbols/config**: `GSMParseContext` (`block_size`, `duration`, `remaining`), `gsm_parse()`.
- **Dependencies**: parser framework, `gsm.h`.
- **Integration role**: Ensures decoder receives whole GSM blocks even from arbitrary packetization.
- **Risks**: Relies on correct `block_align` for GSM_MS; wrong values propagate framing errors.
- **Study notes**: Straightforward fixed-chunk parser with carry-over logic.

## `sources/multimedia/ffmpeg/libavcodec/gsmdec.c`
- **Purpose**: Decoder entry points for GSM and Microsoft GSM variants.
- **Important symbols/config**: `gsm_init()`, `gsm_decode_frame()`, `gsm_flush()`, codec registrations `ff_gsm_decoder`/`ff_gsm_ms_decoder`.
- **Dependencies**: `get_bits.h`, template decoder (`gsmdec_template.c`), `ff_msgsm_decode_block`.
- **Integration role**: Sets AVCodec parameters (mono/8k/S16), validates packet size/alignment, dispatches variant-specific decode.
- **Risks**: Invalid `block_align` for GSM_MS explicitly rejected; decoder state reset on flush is critical for continuity.
- **Study notes**: Core algorithm is in template/data files; this file is mostly wiring and validation.

## `sources/multimedia/ffmpeg/libavcodec/gsmdec_data.c`
- **Purpose**: Static tables for GSM dequantization and APCM bit allocation per mode.
- **Important symbols/config**: `ff_gsm_long_term_gain_tab`, `ff_gsm_requant_tab`, `ff_gsm_dequant_tab`, `ff_gsm_apcm_bits`.
- **Dependencies**: consumed by `gsmdec_template.c`.
- **Integration role**: Defines numeric behavior of synthesis/dequant stages.
- **Risks**: Any table mismatch causes audible artifacts/bitstream incompatibility.
- **Study notes**: `ff_gsm_apcm_bits` encodes per-subframe bit budgets for different GSM/MSN modes.

## `sources/multimedia/ffmpeg/libavcodec/gsmdec_data.h`
- **Purpose**: GSM decoder state struct and declarations for decode tables.
- **Important symbols/config**: `GSMContext` state (`ref_buf`, `v`, `lar`, `msr`) and extern table declarations.
- **Dependencies**: included by decoder/template.
- **Integration role**: Shared state contract between wrapper and template implementation.
- **Risks**: State layout assumptions impact flush/reset and decode continuity.
- **Study notes**: `ref_buf` comment explains long-term synthesis history organization.

## `sources/multimedia/ffmpeg/libavcodec/gsmdec_template.c`
- **Purpose**: Core GSM 06.10 synthesis/dequant pipeline implementation.
- **Important symbols/config**: `gsm_decode_block()`, `apcm_dequant_add()`, `long_term_synth()`, `short_term_synth()`, `postprocess()`.
- **Dependencies**: `GetBitContext`, GSM tables/context from `gsmdec_data.*`.
- **Integration role**: Shared algorithm body used by `gsmdec.c`.
- **Risks**: Fixed-point math and clipping are sensitive; wrong lag/gain handling quickly destabilizes output.
- **Study notes**: Decode flow is LAR decode -> per-subframe long-term synth + APCM add -> short-term synth -> post-emphasis.

## `sources/multimedia/ffmpeg/libavcodec/h261.c`
- **Purpose**: Shared H.261 utility: macroblock loop filter implementation.
- **Important symbols/config**: `h261_loop_filter()` and wrapper `ff_h261_loop_filter()`, `MB_TYPE_H261_FIL`.
- **Dependencies**: `MpegEncContext` destination pointers/strides.
- **Integration role**: Applied during reconstruction when FIL bit is set.
- **Risks**: In-place filtering with small temp buffer; wrong invocation conditions would blur unexpectedly.
- **Study notes**: Filter is separable-ish two-pass smoothing over 8x8 blocks.

## `sources/multimedia/ffmpeg/libavcodec/h261.h`
- **Purpose**: H.261 shared declarations and VLC/table externs.
- **Important symbols/config**: `MB_TYPE_H261_FIL`, table externs (`ff_h261_mba_*`, `ff_h261_mtype_*`, etc.), `ff_h261_loop_filter()`.
- **Dependencies**: RL/mpeg utility headers.
- **Integration role**: Interface across H.261 encoder/decoder/data files.
- **Risks**: Mostly declarative; table size consistency matters.
- **Study notes**: Use with `h261data.c` to understand syntax coding tables.

## `sources/multimedia/ffmpeg/libavcodec/h261_parser.c`
- **Purpose**: H.261 frame boundary parser via start-code bit-pattern scan.
- **Important symbols/config**: `h261_find_frame_end()`, `h261_parse()`.
- **Dependencies**: parser framework and `ParseContext` rolling state.
- **Integration role**: Produces complete frame packets for decoder.
- **Risks**: Bit-shifted start code detection is permissive by design; edge-chunk boundaries are state-sensitive.
- **Study notes**: Looks for `0x000100` pattern aligned at bit offsets.

## `sources/multimedia/ffmpeg/libavcodec/h261data.c`
- **Purpose**: H.261 VLC and run/level tables plus RL table object.
- **Important symbols/config**: MBA/mtype/mv/cbp tables, `ff_h261_tcoeff_*`, `ff_h261_rl_tcoeff`.
- **Dependencies**: consumed by encoder/decoder static VLC initialization.
- **Integration role**: Canonical coding tables for syntax elements.
- **Risks**: Table inaccuracies would break bitstream interoperability.
- **Study notes**: Includes special entries for MBA stuffing/startcode and escape in coefficient table.

## `sources/multimedia/ffmpeg/libavcodec/h261dec.c`
- **Purpose**: Full H.261 decoder (header parse, GOB/MB decode, motion/DCT reconstruction).
- **Important symbols/config**: `H261DecContext`, VLC caches (`h261_*_vlc`), `h261_decode_picture_header()`, `h261_decode_gob_header()`, `h261_decode_mb()`, `h261_decode_block()`.
- **Dependencies**: MPEG common decode framework (`ff_mpv_*`), get_bits/VLC, H.261 tables.
- **Integration role**: Registered decoder `ff_h261_decoder`; drives frame decode and error handling.
- **Risks**: Many bitstream corner cases (invalid mba/mtype/run overflow/qscale=0); macroblock skip/reconstruction order is intricate.
- **Study notes**: Track state variables (`current_mba`, `mba_diff`, `current_mv_*`, `gob_number`) carefully when debugging corruption.

## `sources/multimedia/ffmpeg/libavcodec/h261enc.c`
- **Purpose**: H.261 encoder built on MPEG video encoder core.
- **Important symbols/config**: `H261EncContext`, header/GOB writers, `h261_encode_mb()`, static LUT init (`vlc_lut`, `h261_mv_codes`, `uni_h261_rl_len*`), size restriction to QCIF/CIF.
- **Dependencies**: `mpegvideoenc` core, H.261 tables, put_bits.
- **Integration role**: Registered encoder `ff_h261_encoder`; supplies H.261-specific syntax emission and MB ordering.
- **Risks**: Tight coupling with MPEG core state (skip runs, last MV, qscale/dquant); nonstandard size rejected hard.
- **Study notes**: CIF GOB macroblock reordering (`ff_h261_reorder_mb_index`) is essential and non-obvious.

## `sources/multimedia/ffmpeg/libavcodec/h261enc.h`
- **Purpose**: Small encoder header exposing MB reorder helper.
- **Important symbols/config**: `ff_h261_reorder_mb_index()`.
- **Dependencies**: `MPVEncContext`.
- **Integration role**: Called from encoder flow to map scan order for H.261 GOB layout.
- **Risks**: Minimal.
- **Study notes**: Function exists due to H.261’s atypical CIF GOB arrangement.

## `sources/multimedia/ffmpeg/libavcodec/h263.c`
- **Purpose**: Shared H.263/MPEG-4 backend helpers for motion predictors, motion table updates, loop filtering, and RL init.
- **Important symbols/config**: `ff_h263_init_rl_inter()`, `ff_h263_update_motion_val()`, `ff_h263_loop_filter()`, `ff_h263_pred_motion()`.
- **Dependencies**: `MpegEncContext`, H.263 DSP (`h263dsp`), RL tables.
- **Integration role**: Common utility layer used by multiple H.263-family encoder/decoder paths.
- **Risks**: Predictor logic has many special cases (slice boundaries, resync); loop filter depends on neighboring MB skip/qscale states.
- **Study notes**: Useful to debug motion-vector mismatch and boundary artifacts across H.263/MPEG-4 implementations.

## `sources/multimedia/ffmpeg/libavcodec/h263.h`
- **Purpose**: Internal H.263 shared declarations and small helpers.
- **Important symbols/config**: `FF_ASPECT_EXTENDED`, `H263_GOB_HEIGHT()`, `ff_h263_round_chroma()`, function prototypes.
- **Dependencies**: `mpegvideo.h`.
- **Integration role**: Common header for H.263-related modules.
- **Risks**: `ff_h263_round_chroma` table behavior is codec-specific; changing it breaks motion compensation parity.
- **Study notes**: Keep this header in sync with caller assumptions about motion/chroma rounding.

## `sources/multimedia/ffmpeg/libavcodec/h263_parser.c`
- **Purpose**: Parser for H.263 frame boundaries using picture start code detection.
- **Important symbols/config**: `h263_find_frame_end()`, 22-bit start-code check (`state>>(32-22)==0x20`).
- **Dependencies**: parser framework.
- **Integration role**: Feeds complete H.263 frames to decoder from arbitrary packet splits.
- **Risks**: Start-code search sensitivity at chunk boundaries; parser state must persist accurately.
- **Study notes**: Simple parser, but frame splitting quality directly affects decoder robustness.

## `sources/multimedia/ffmpeg/libavcodec/h263data.c`
- **Purpose**: H.263/H.263+ coding tables (MCBPC/CBPY/MV/RL), format tables, quant/chroma tables, aspect presets.
- **Important symbols/config**: `ff_h263_inter_MCBPC_*`, `ff_h263_cbpy_tab`, `ff_mvtab`, `ff_h263_rl_inter`, `ff_rl_intra_aic`, `ff_h263_format`, `ff_h263_chroma_qscale_table`, `ff_h263_pixel_aspect`.
- **Dependencies**: `rl.h`, `h263data.h`.
- **Integration role**: Data backbone for H.263 entropy coding/decoding and format interpretation.
- **Risks**: Shared by many paths; table mistakes have wide impact.
- **Study notes**: Separate “inter” RL and “intra AIC” RL tables; both include escape handling conventions.

## `sources/multimedia/ffmpeg/libavcodec/h263data.h`
- **Purpose**: Declarations and constants for H.263 data tables.
- **Important symbols/config**: extern table declarations and RL-related constants (`H263_RL_NB_ELEMS`, `H263_ESCAPE_CODE_LENGTH`).
- **Dependencies**: `AVRational`, `RLTable`.
- **Integration role**: Interface for encoder/decoder/backend to consume shared syntax tables.
- **Risks**: Mostly declarative; mismatched constants vs data tables would be catastrophic.
- **Study notes**: Good starting index to locate which table is used for which syntax element.

