# Research: sources/multimedia/ffmpeg/libavcodec/apv_entropy.c

Source group: `group-023307-8512e1ec7357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/apv_decode.c`
- **Purpose:** Main APV video decoder implementation (packet->CBS units->tile/component decode->frame), plus metadata extraction and optional HW accel path.
- **Important symbols/config:** `apv_format_table`, global `ff_apv_decode_lut`, `apv_decode_check_format()`, `apv_decode_tile_component()`, `apv_decode()`, `apv_receive_frame()`, `ff_apv_decoder`.
- **Dependencies:** CBS APV (`ff_cbs_*`), APV entropy/DSP (`ff_apv_entropy_decode_block`, `ff_apv_dsp_init`), threading (`execute2`, atomics), hwaccel hooks (`start_frame/decode_slice/end_frame`), libavutil mastering/content-light metadata helpers.
- **Integration role:** Registers `ff_apv_decoder`; bridges bitstream-level APV units to FFmpeg `AVFrame` output and codec metadata (`color_*`, SAR, profile/level).
- **Risks:** Unsupported combinations explicitly fail (`AVERROR_PATCHWELCOME`), metadata decode return value is ignored in `apv_receive_frame_internal()`, tile decode is highly stateful (entropy desync makes whole component invalid), many assumptions rely on CBS validation.
- **Study notes:** Trace control flow from `apv_receive_frame()` to `apv_decode()` and compare SW tile-parallel path vs HW accel path; check how `tile_errors` + `AV_CODEC_FLAG_OUTPUT_CORRUPT` changes behavior.

## `sources/multimedia/ffmpeg/libavcodec/apv_decode.h`
- **Purpose:** Decoder-side APV shared types/state for entropy decode, tile layout, and per-instance context.
- **Important symbols/config:** `APV_VLC_LUT_BITS`/`APV_VLC_LUT_SIZE`, `APVSingleVLCLUTEntry`, `APVMultiVLCLUTEntry`, `APVVLCLUT`, `APVEntropyState`, `APVDerivedTileInfo`, `APVDecodeContext`.
- **Dependencies:** `apv.h`, `apv_dsp.h`, `cbs_apv.h`, `get_bits.h`, `AVFrame`/`AVPacket`.
- **Integration role:** Contract between `apv_decode.c` and `apv_entropy.c`; declares LUT builder and block entropy decoder.
- **Risks:** LUT size/perf tradeoff is compile-time fixed; larger tables improve speed but increase footprint.
- **Study notes:** Read this first before `apv_entropy.c`; it explains state variables (`prev_dc`, `prev_k_*`) used across blocks.

## `sources/multimedia/ffmpeg/libavcodec/apv_dsp.c`
- **Purpose:** Reference C dequant + inverse transform + sample reconstruction for APV 8x8 blocks.
- **Important symbols/config:** `apv_trans_matrix`, `apv_decode_transquant_c()`, `ff_apv_dsp_init()` with optional x86 override.
- **Dependencies:** APV coefficient bounds (`APV_MIN_TRANS_COEFF`/`MAX`), clipping helpers, architecture config (`HAVE_X86ASM`).
- **Integration role:** Called from block decode path via `APVDSPContext.decode_transquant`.
- **Risks:** Heavy integer math in nested loops; correctness relies on clipping/rounding steps and bit-depth shifts.
- **Study notes:** Verify dequant scaling path (`qp_shift`, `bd_shift`) against APV spec before optimizing.

## `sources/multimedia/ffmpeg/libavcodec/apv_dsp.h`
- **Purpose:** DSP interface for APV decode transform stage.
- **Important symbols/config:** `APVDSPContext` function pointer `decode_transquant`, init functions (`ff_apv_dsp_init`, `ff_apv_dsp_init_x86_64`).
- **Dependencies:** minimal (`stddef.h`, `stdint.h`).
- **Integration role:** Enables runtime dispatch between C and arch-specific implementations.
- **Risks:** ABI contract is strict; mismatched function signature breaks decode.
- **Study notes:** Keep this header in sync with any SIMD implementations.

## `sources/multimedia/ffmpeg/libavcodec/apv_entropy.c`
- **Purpose:** Builds APV VLC LUTs and decodes entropy-coded 8x8 coefficient blocks.
- **Important symbols/config:** `apv_read_vlc()`, `ff_apv_entropy_build_decode_lut()`, `ff_apv_entropy_decode_block()` state machine (`first_level`, `next_is_run`, `next_is_level`).
- **Dependencies:** `GetBitContext`/`PutBitContext`, `ff_zigzag_direct`, APV decode LUT structs.
- **Integration role:** Core entropy engine used per block in `apv_decode_block()`.
- **Risks:** High-complexity manual bit parsing; edge cases near buffer end and long-code paths are error-prone; relies on strict scan position bounds.
- **Study notes:** Focus on two-layer LUT design (single-symbol + multi-symbol) and `k_run/k_level` adaptation logic.

## `sources/multimedia/ffmpeg/libavcodec/apv_parser.c`
- **Purpose:** APV parser for frame boundary detection and basic stream parameter extraction.
- **Important symbols/config:** `find_frame_end()` using `APV_SIGNATURE`, parser `parse()`, `decompose_unit_types` (primary frame only), `ff_apv_parser`.
- **Dependencies:** generic parser framework (`ParseContext`, `ff_combine_frame`), CBS APV parse (`ff_cbs_read`).
- **Integration role:** Supplies demux/decoder pipeline with packetized APV frame units and parser-side width/height/format hints.
- **Risks:** Pixel-format lookup table includes suspicious `AV_PIX_FMT_GRAY14` entries in chroma formats; parser metadata may diverge from decoder support matrix.
- **Study notes:** Compare parser `apv_format_table` against decoder `apv_format_table` for consistency.

## `sources/multimedia/ffmpeg/libavcodec/arbc.c`
- **Purpose:** Decoder for Gryphon’s Anim Compressor using hierarchical tile masks and previous-frame propagation.
- **Important symbols/config:** `fill_tile4()`, `fill_tileX()`, `decode_frame()`, `prev_frame` state.
- **Dependencies:** bytestream reader, RGB24 writes (`AV_WB24`), frame copy/replace helpers.
- **Integration role:** Registers `ff_arbc_decoder`; outputs `AV_PIX_FMT_RGB24`.
- **Risks:** Invalid tile-count checks return zero-updates rather than hard errors in some paths; keyframe detection is heuristic (`prev_pixels` count).
- **Study notes:** Understand bottom-up coordinate mapping (`h - j`) and multi-resolution mask application order.

## `sources/multimedia/ffmpeg/libavcodec/argo.c`
- **Purpose:** Argonaut Games video decoder supporting multiple chunk codecs (`PAL8`, `MAD1`, `AVCF/ALCD`, `RLEF/RLED`) in 8-bit and 24-bit modes.
- **Important symbols/config:** `decode_mad1()`, `decode_mad1_24()`, `decode_avcf()`, `decode_alcd()`, `decode_rle()`, motion-vector tables `mv0`/`mv1`.
- **Dependencies:** bytestream API, frame buffer reuse, palette handling.
- **Integration role:** Registers `ff_argo_decoder`; maintains persistent frame/palette state across packets.
- **Risks:** Complex legacy bitstream branches; one subtype path returns `AVERROR_PATCHWELCOME` (`type 3`), so partial format coverage.
- **Study notes:** Chunk tag switch is the top-level map; then inspect mode-specific copy/predict logic.

## `sources/multimedia/ffmpeg/libavcodec/ass.c`
- **Purpose:** Shared ASS/SSA utility functions for header generation, dialogue string creation, subtitle rect insertion, and text escaping.
- **Important symbols/config:** `ff_ass_subtitle_header_full()`, `ff_ass_add_rect2()`, `ff_ass_bprint_text_event()`, default style constants usage.
- **Dependencies:** `AVBPrint`, string/memory alloc helpers, subtitle structs.
- **Integration role:** Used by multiple subtitle codecs/mux paths that need ASS-compliant payloads.
- **Risks:** Allocation error paths around rect/dialog creation require careful ownership expectations from caller/framework.
- **Study notes:** `ff_ass_bprint_text_event()` is key for safe escaping (`{`, `\`, CR/LF handling).

## `sources/multimedia/ffmpeg/libavcodec/ass.h`
- **Purpose:** Public/shared ASS helper API and default style constants.
- **Important symbols/config:** `ASS_DEFAULT_*`, `FFASSDecoderContext`, header/dialog/escape helper declarations.
- **Dependencies:** `AVCodecContext`, `AVBPrint`.
- **Integration role:** Contract header for ASS utility usage across decoders/encoders.
- **Risks:** None in header itself; behavior details live in `ass.c`.
- **Study notes:** Use this as API map before diving into ASS codec implementations.

## `sources/multimedia/ffmpeg/libavcodec/ass_split.c`
- **Purpose:** Parses ASS script/header/dialog sections into structured C objects and parses inline override codes via callbacks.
- **Important symbols/config:** `ass_sections` schema table, `ASSSplitContext`, `ff_ass_split()`, `ff_ass_split_dialog()`, `ff_ass_split_override_codes()`, `ff_ass_style_get()`.
- **Dependencies:** table-driven field conversion, dynamic arrays, `sscanf`-based token parsing.
- **Integration role:** Enables downstream processing/render/transcode tools to consume structured ASS metadata/events.
- **Risks:** Parser is permissive and string-heavy; conversion return codes are mostly ignored; malformed override blocks can return `AVERROR_INVALIDDATA`.
- **Study notes:** Understand section/format-header logic first; override parser is separate and callback-driven.

## `sources/multimedia/ffmpeg/libavcodec/ass_split.h`
- **Purpose:** Data model and API declarations for ASS split parser and override-code callbacks.
- **Important symbols/config:** `ASSScriptInfo`, `ASSStyle`, `ASSDialog`, `ASSSplitContext`, `ASSCodesCallbacks`.
- **Dependencies:** none beyond standard FFmpeg headers.
- **Integration role:** Type contract consumed by demuxers/filters/subtitle converters using ASS parsing.
- **Risks:** Caller must manage lifecycle (`ff_ass_split_free`, `ff_ass_free_dialog`) correctly.
- **Study notes:** Callback surface in `ASSCodesCallbacks` defines exactly which ASS inline controls are exposed.

## `sources/multimedia/ffmpeg/libavcodec/assdec.c`
- **Purpose:** Minimal ASS/SSA subtitle decoder: copies extradata to subtitle header and packet text into one ASS rect.
- **Important symbols/config:** `ass_decode_init()`, `ass_decode_frame()`, `ff_ssa_decoder`, `ff_ass_decoder`.
- **Dependencies:** ASS helpers + subtitle allocation helpers.
- **Integration role:** Codec wrappers for both `"ssa"` and `"ass"` names, same codec id/path.
- **Risks:** No semantic validation of ASS payload; assumes input packet already contains proper ASS event text.
- **Study notes:** Very thin adapter; most ASS semantics are outside this decoder.

## `sources/multimedia/ffmpeg/libavcodec/assenc.c`
- **Purpose:** Minimal ASS/SSA subtitle encoder: exports subtitle header as extradata and writes one ASS rect string per packet.
- **Important symbols/config:** `ass_encode_init()`, `ass_encode_frame()`, one-rect/type checks.
- **Dependencies:** ASS helper APIs, string copy (`av_strlcpy`).
- **Integration role:** Encoder wrappers for `"ssa"`/`"ass"` producing text-based ASS events.
- **Risks:** Strict constraints (`num_rects==1`, `SUBTITLE_ASS` only); buffer-size failures return `AVERROR_BUFFER_TOO_SMALL`.
- **Study notes:** Good reference for expected `AVSubtitle` shape before ASS encoding.

## `sources/multimedia/ffmpeg/libavcodec/asv.c`
- **Purpose:** Shared constants/tables and common init for ASUS V1/V2 codecs.
- **Important symbols/config:** `ff_asv_scantab`, VLC tables (`ff_asv_*_tab`), `ff_asv_common_init()`.
- **Dependencies:** `BswapDSPContext`, codec context dimensions.
- **Integration role:** Base data for both `asvdec.c` and `asvenc.c`.
- **Risks:** Table correctness is critical; no runtime validation here.
- **Study notes:** Scan order/table definitions explain coefficient traversal used by both encode/decode.

## `sources/multimedia/ffmpeg/libavcodec/asv.h`
- **Purpose:** Shared ASV context and table declarations.
- **Important symbols/config:** `ASVCommonContext` (`mb_width`, `mb_height`, exact/rounded variants), extern table declarations.
- **Dependencies:** `avcodec.h`, `bswapdsp.h`.
- **Integration role:** Common include for ASV encoder/decoder modules.
- **Risks:** None in header; state assumptions enforced in callers.
- **Study notes:** `mb_width2/mb_height2` distinction drives edge-MB handling logic.

## `sources/multimedia/ffmpeg/libavcodec/asvdec.c`
- **Purpose:** ASUS V1/V2 video decoder (entropy decode + dequant + IDCT per macroblock).
- **Important symbols/config:** static VLC init (`init_vlcs()` + `AVOnce`), `asv1_decode_block()`, `asv2_decode_block()`, `decode_mb()`, `idct_put()`, `decode_frame()`.
- **Dependencies:** `blockdsp`, `idctdsp`, `get_bits` (BE and LE variants), MPEG intra matrix, bswap for ASV1.
- **Integration role:** Registers `ff_asv1_decoder` and `ff_asv2_decoder`; outputs YUV420P.
- **Risks:** Corrupted bitstreams can fail mid-MB; consumed-byte reporting rounds to 32-bit words; ASV1 byte-swap buffer allocation required.
- **Study notes:** Compare ASV1 vs ASV2 entropy paths (different VLCs + bit endianness).

## `sources/multimedia/ffmpeg/libavcodec/asvenc.c`
- **Purpose:** ASUS V1/V2 encoder (DCT, quantization, entropy writing, edge MB replication).
- **Important symbols/config:** `asv1_encode_block()`, `asv2_encode_block()`, `handle_partial_mb()`, `encode_frame()`, `encode_init()` quant matrix derivation.
- **Dependencies:** FDCT/Pixblock DSP, put_bits BE/LE, MPEG intra matrix, optional AAN scaling path.
- **Integration role:** Registers `ff_asv1_encoder` and `ff_asv2_encoder`; writes codec extradata including qscale + `"ASUS"` tag.
- **Risks:** Level clipping for ASV2 escape path can reduce fidelity; packet size bound relies on conservative `MAX_MB_SIZE`.
- **Study notes:** Edge handling (`handle_partial_mb`) is important for non-multiple-of-16 dimensions.

## `sources/multimedia/ffmpeg/libavcodec/atrac.c`
- **Purpose:** Shared ATRAC math/tables: scalefactors, QMF window, gain compensation, IQMF synthesis.
- **Important symbols/config:** `ff_atrac_generate_tables()`, `ff_atrac_init_gain_compensation()`, `ff_atrac_gain_compensation()`, `ff_atrac_iqmf()`.
- **Dependencies:** `pow/powf`, `AVOnce`, overlap/delay buffer semantics.
- **Integration role:** Core DSP utility used by ATRAC1/3 family decoders.
- **Risks:** Numerical precision and buffer-size assumptions are critical; wrong delay buffer handling causes audible artifacts.
- **Study notes:** Gain compensation + overlap is central to ATRAC reconstruction quality.

## `sources/multimedia/ffmpeg/libavcodec/atrac.h`
- **Purpose:** Shared ATRAC structures and function declarations.
- **Important symbols/config:** `AtracGainInfo`, `AtracGCContext`, `ff_atrac_sf_table`.
- **Dependencies:** none beyond basic C.
- **Integration role:** Common contract for ATRAC decoders.
- **Risks:** Caller-managed buffer sizes/shape must match function expectations.
- **Study notes:** Read together with `atrac.c` to map fields to runtime behavior.

## `sources/multimedia/ffmpeg/libavcodec/atrac1.c`
- **Purpose:** ATRAC1 decoder pipeline: parse sound unit, dequant BFUs, IMDCT per band/block mode, stacked QMF synthesis.
- **Important symbols/config:** `AT1SUCtx`, `AT1Ctx`, `at1_parse_bsm()`, `at1_unpack_dequant()`, `at1_imdct_block()`, `at1_subband_synthesis()`, `ff_atrac1_decoder`.
- **Dependencies:** `atrac.c` utilities, `atrac1data.h` tables, `av_tx` MDCT contexts (32/128/256), sine windows, float DSP.
- **Integration role:** Decodes fixed-size ATRAC1 sound units (`AT1_SU_SIZE=212`) into `AV_SAMPLE_FMT_FLTP`.
- **Risks:** Strict bit-budget checks can reject malformed streams; limited block-align tolerance (`PATCHWELCOME` for unsupported cases).
- **Study notes:** The BFU table-driven unpack stage is the most format-specific piece.

## `sources/multimedia/ffmpeg/libavcodec/atrac1data.h`
- **Purpose:** Constant tables for ATRAC1 BFU counts, per-band layout, and spectrum start positions (long/short modes).
- **Important symbols/config:** `bfu_amount_tab*`, `bfu_bands_t`, `specs_per_bfu`, `bfu_start_long`, `bfu_start_short`.
- **Dependencies:** consumed by `atrac1.c`.
- **Integration role:** Encodes codec format layout; no runtime logic.
- **Risks:** Any table mismatch directly corrupts spectral reconstruction.
- **Study notes:** Use to validate unpack/dequant indexing and mode switching.

## `sources/multimedia/ffmpeg/libavcodec/atrac3.c`
- **Purpose:** ATRAC3 / ATRAC3AL decoder, including extradata parsing, optional RM descrambling, spectral + tonal decode, gain compensation, joint-stereo reconstruction, IQMF.
- **Important symbols/config:** `ATRAC3Context`, `decode_spectrum()`, `decode_tonal_components()`, `decode_channel_sound_unit()`, `reverse_matrixing()`, `channel_weighting()`, `decode_frame()/al_decode_frame()`.
- **Dependencies:** `atrac.c` common DSP, `atrac3data.h` Huffman/scalefactor tables, VLC + MDCT (`av_tx`), float DSP.
- **Integration role:** Registers `ff_atrac3_decoder` and `ff_atrac3al_decoder`; handles container-specific setup (WAV/RM/AL).
- **Risks:** Complex multi-mode bit parsing; joint-stereo path does byte reversal and side-info interpolation, making edge-case bugs likely; strict extradata validation can reject unusual encoders.
- **Study notes:** Follow one channel-unit decode first, then layer on joint-stereo matrix/weighting path.

## `sources/multimedia/ffmpeg/libavcodec/atrac3data.h`
- **Purpose:** ATRAC3 static data: Huffman tables, CLC/VLC helpers, quant scaling, subband boundaries, matrix coefficients.
- **Important symbols/config:** `atrac3_hufftabs`, `huff_tab_sizes`, `clc_length_tab`, `mantissa_*_tab`, `inv_max_quant`, `subband_tab`, `matrix_coeffs`.
- **Dependencies:** used by `atrac3.c` static init and decode math.
- **Integration role:** Defines codec bitstream coding tables for runtime VLC initialization and inverse quantization.
- **Risks:** Central correctness dependency; wrong constants break decode deterministically.
- **Study notes:** Cross-check selector indexes in `decode_spectrum()`/`read_quant_spectral_coeffs()` against these tables.

