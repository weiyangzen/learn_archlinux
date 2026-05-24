# Research: sources/multimedia/ffmpeg/libavcodec/motionpixels_tablegen.c

Source group: `group-023357-f86c6245d116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/motion_est.c`
- Purpose: Main motion-estimation implementation for MPEG-style encoders (P/B frames), including fullpel search, subpel refinement, direct/bidir/interlaced/4MV paths, and MV post-fixing helpers.
- Important symbols/configuration: `FLAG_QPEL/CHROMA/DIRECT`, `get_limits()`, `ff_me_init()`, `ff_me_init_pic()`, `ff_estimate_p_frame_motion()`, `ff_estimate_b_frame_motion()`, `ff_get_best_fcode()`, `ff_fix_long_*`; `ME_MAP_*` controls map hashing/generation.
- Dependencies: `motion_est.h`, `mpegvideoenc.h`, `h263.h`, DSP function tables (`hdsp/qdsp`), compare callbacks from `MECmpContext`.
- Integration role: Runtime ME core used by encoder macroblock decision logic; sets MV tables, candidate MB types, and complexity stats (`mb_var`, `mc_mb_var`, `scene_change_score`).
- Risks: Heavy macro/branch complexity, many codec-conditional paths, boundary math and clipping are error-prone; several `FIXME` comments indicate known weak spots (chroma/direct correctness, heuristics).
- Study notes: Trace one MB through `ff_estimate_p_frame_motion()` and one B-MB through `ff_estimate_b_frame_motion()`; map where `pred_x/pred_y`, penalties, and `sub_motion_search` alter decisions.

## `sources/multimedia/ffmpeg/libavcodec/motion_est.h`
- Purpose: Public ME context/types/API contract for encoder-side motion estimation.
- Important symbols/configuration: `MotionEstContext`, `MAX_MV/MAX_DMV`, `ME_MAP_SIZE`, algorithm IDs `FF_ME_ZERO/EPZS/XONE`, function pointers for cmp/sub-search.
- Dependencies: `avcodec.h`, `hpeldsp.h`, `qpeldsp.h`, `me_cmp.h`.
- Integration role: Shared state holder across frame-level and MB-level ME; exported APIs consumed by MPEG video encoder modules.
- Risks: Large mutable struct with many cross-coupled fields; incorrect initialization/order can silently degrade quality/perf.
- Study notes: Use this header as index for fields touched in `motion_est.c`/`motion_est_template.c`.

## `sources/multimedia/ffmpeg/libavcodec/motion_est_template.c`
- Purpose: Template body for EPZS and search-pattern logic included by `motion_est.c`.
- Important symbols/configuration: `epzs_motion_search_internal()`, `ff_epzs_motion_search()`, `epzs_motion_search2()`, `diamond_search()` family (`small`, `var`, `hex`, `umh`, `sab`, `full`), `hpel_motion_search()`, `qpel_motion_search()`, `get_mb_score()`.
- Dependencies: uses cmp wrappers and ME maps from `MotionEstContext`; `AV_QSORT`; MPEG encoder context.
- Integration role: Supplies candidate generation/refinement heuristics and map-based duplicate suppression that dominate encoder speed/quality tradeoff.
- Risks: Macro-heavy code (`CHECK_MV*`) obscures control flow; map key packing (`ME_MAP_MV_BITS`) can overflow edge cases; heuristic tables sensitive to regression.
- Study notes: Start with `ff_epzs_motion_search()` wrapper, then expand macros to understand evaluation + penalty pipeline.

## `sources/multimedia/ffmpeg/libavcodec/motionpixels.c`
- Purpose: Decoder for Motion Pixels video into `AV_PIX_FMT_RGB555`.
- Important symbols/configuration: `MotionPixelsContext`, change-map parsing (`mp_read_changes_map`), adaptive Huffman code parsing (`mp_read_codes_table`, `mp_get_code`), line/frame reconstruction (`mp_decode_line`, `mp_decode_frame_helper`).
- Dependencies: `get_bits`, `bswapdsp` (endianness fix for LE32/MSB parsing), generated RGB↔YUV lookup (`motionpixels_tablegen.h`), VLC helpers.
- Integration role: Packet decode callback (`ff_motionpixels_decoder`) with DR1 buffer handling and codec lifecycle init/close.
- Risks: Bitstream-driven rectangle updates can cause subtle bounds mistakes; code-table inconsistencies guarded but still complex; dynamic VLC setup per frame.
- Study notes: Focus on how `changes_map` gates copied/updated pixels, then how gradient-coded deltas reconstruct Y/U/V.

## `sources/multimedia/ffmpeg/libavcodec/motionpixels_tablegen.c`
- Purpose: Standalone generator for hardcoded Motion Pixels RGB→YUV table.
- Important symbols/configuration: `main()`, `motionpixels_tableinit()`, `write_int8_t_2d_array`.
- Dependencies: `motionpixels_tablegen.h`, `tableprint.h`.
- Integration role: Build-time utility to emit `motionpixels_tables.h` when hardcoded tables are used.
- Risks: Tool/runtime divergence if generator logic and checked-in table differ.
- Study notes: Compare generated output expectations with `CONFIG_HARDCODED_TABLES` path in header.

## `sources/multimedia/ffmpeg/libavcodec/motionpixels_tablegen.h`
- Purpose: Shared conversion/table-building logic for Motion Pixels RGB555↔internal YUV-like domain.
- Important symbols/configuration: `YuvPixel`, `mp_yuv_to_rgb()`, `mp_build_rgb_yuv_table()`, `motionpixels_tableinit()`, `mp_set_zero_yuv()`.
- Dependencies: crop table symbols (`ff_crop_tab`, `MAX_NEG_CROP`), `CONFIG_HARDCODED_TABLES`.
- Integration role: Runtime includes precomputed table or builds one at init; decoder uses table for fast color mapping.
- Risks: Integer conversion/clip behavior defines visual fidelity; fallback fill (`mp_set_zero_yuv`) for unmapped entries can affect color accuracy.
- Study notes: Verify signed ranges (`y,v,u`) and sentinel behavior (`1<<15`) for out-of-range RGB.

## `sources/multimedia/ffmpeg/libavcodec/movtextdec.c`
- Purpose: 3GPP Timed Text (`mov_text`) decoder to ASS subtitle events.
- Important symbols/configuration: box parsers (`styl`, `hlit`, `hclr`, `twrp`), default style parse from tx3g extradata (`mov_text_tx3g`), UTF-8 stepping (`get_utf8_length_at`), text conversion (`text_to_ass`).
- Dependencies: ASS helpers (`ass.h`), bytestream readers, AVOptions (`width/height`).
- Integration role: Produces ASS header in init and ASS rects per packet in decode callback.
- Risks: Malformed box sizing/order can invalidate parsing; style overlap checks are strict; UTF-8 error fallback is byte-wise.
- Study notes: Track lifecycle of `box_flags` and style arrays per packet (`mov_text_cleanup` before/after decode).

## `sources/multimedia/ffmpeg/libavcodec/movtextenc.c`
- Purpose: 3GPP Timed Text encoder from ASS subtitle input.
- Important symbols/configuration: sample-description builder (`encode_sample_description`), style aggregation (`mov_text_style_start`), ASS override callbacks (`mov_text_callbacks`), box emitters (`encode_styl/hlit/hclr`).
- Dependencies: ASS split parser (`ass_split.h`), bytestream writers, AVOptions (`height`).
- Integration role: Converts styled ASS dialogs into mov_text payload with style/highlight boxes and tx3g-like extradata.
- Risks: Buffer-capacity handling and style state transitions are subtle; only subset of ASS styling maps to mov_text, potential semantic loss.
- Study notes: Follow `mov_text_encode_frame()` end-to-end with one styled ASS line to see text length, UTF-8 char count, and style spans.

## `sources/multimedia/ffmpeg/libavcodec/mpc.c`
- Purpose: Shared Musepack decode core: dequantization and synthesis filterbank output.
- Important symbols/configuration: `ff_mpc_dequantize_and_synth()`, `mpc_synth()`, scale tables `mpc_CC`/`mpc_SCF`.
- Dependencies: `mpegaudiodsp` synthesis (`ff_mpa_synth_filter_fixed`), `mpcdata.h`.
- Integration role: Called by SV7/SV8 decoders after entropy decode to produce planar S16 PCM.
- Risks: Float→int32 clipping and mid/side reconstruction correctness directly affect audio distortion.
- Study notes: Inspect dequant loops by subband segment (3 scale-factor regions per 36 samples).

## `sources/multimedia/ffmpeg/libavcodec/mpc.h`
- Purpose: Shared Musepack types/constants/context declarations.
- Important symbols/configuration: `Band`, `MPCContext`, `BANDS`, `SAMPLES_PER_BAND`, `MPC_FRAME_SIZE`.
- Dependencies: `bswapdsp`, `mpegaudio`, `mpegaudiodsp`, RNG (`AVLFG`).
- Integration role: Common state for `mpc7.c`, `mpc8.c`, and core `mpc.c`.
- Risks: Fixed-size arrays assume stereo/32-band model; misuse of `oldDSCF`/`Q` indexing can corrupt decode.
- Study notes: Map each field to the stage that owns it (bitstream parse vs synthesis).

## `sources/multimedia/ffmpeg/libavcodec/mpc7.c`
- Purpose: Musepack SV7 decoder frontend (entropy/scalefactor/quant decode + core synth call).
- Important symbols/configuration: static VLC init (`mpc7_init_static`), `idx_to_quant()`, `get_scale_idx()`, main decode `mpc7_decode_frame()`.
- Dependencies: `mpc7data.h` VLC tables, `MPCContext`, bitreader, bswapdsp.
- Integration role: AVCodec decode implementation `ff_mpc7_decoder`; outputs planar S16 stereo.
- Risks: Bit accounting strictness (`bits_used` vs `bits_avail`) can reject borderline streams; assumes stereo only.
- Study notes: Validate frame header handling (`skip`, `last_frame`) and `frames_to_skip` behavior after flush.

## `sources/multimedia/ffmpeg/libavcodec/mpc7data.h`
- Purpose: Static codebooks/tables for SV7 entropy and quant decode.
- Important symbols/configuration: `mpc7_idx*` reconstruction maps, `mpc7_*_SIZE/BITS`, large `mpc7_quant_vlcs`.
- Dependencies: consumed only by SV7 decoder init/decode.
- Integration role: Data-only performance-critical constants for VLC construction.
- Risks: Table corruption/misalignment would catastrophically break decode; hard to audit manually.
- Study notes: Pair each table with its use site in `mpc7.c` to reduce cognitive load.

## `sources/multimedia/ffmpeg/libavcodec/mpc8.c`
- Purpose: Musepack SV8 decoder frontend with combinatorial (enumerative) coding + VLC quant decode.
- Important symbols/configuration: combinatorial helpers (`mpc8_dec_base`, `mpc8_dec_enum`, `mpc8_get_mask`), static VLC builder (`build_vlc`, `mpc8_init_static`), frame decode `mpc8_decode_frame`.
- Dependencies: `mpc8data.h` (combinatorics/quant maps), `mpc8huff.h` (symbol/length stats), shared MPC core.
- Integration role: AVCodec decode path `ff_mpc8_decoder`; supports channel-conf capability, but implementation only up to stereo.
- Risks: Bit-precise combinatorial decode is fragile; frame packing via `last_bits_used` can desync if error recovery is weak.
- Study notes: Understand keyframe vs subframe path (`cur_frame`, `frames`) first; then follow one `res` case branch.

## `sources/multimedia/ffmpeg/libavcodec/mpc8data.h`
- Purpose: SV8 numeric tables for quant symbol mapping, thresholds, Huffman adaptation hints, and combinatorial coefficients.
- Important symbols/configuration: `mpc8_idx50/51/52`, `mpc8_thres`, `mpc8_huffq2`, `mpc8_cnk`, `mpc8_cnk_len`, `mpc8_cnk_lost`.
- Dependencies: used by `mpc8.c`.
- Integration role: Enables efficient enumerative decode and sample reconstruction without runtime generation.
- Risks: Very large constant matrices; off-by-one indexing would be subtle and severe.
- Study notes: `cnk/cnk_len/cnk_lost` trio defines `mpc8_dec_base`; verify dimensions with decoder loops.

## `sources/multimedia/ffmpeg/libavcodec/mpc8huff.h`
- Purpose: SV8 Huffman symbol orders and per-bitlength count histograms.
- Important symbols/configuration: `MPC8_*_BITS`, symbol arrays (`*_syms`), length-count arrays (`*_len_counts`) for bands/scfi/dscf/res/q codebooks.
- Dependencies: consumed by `build_vlc()` in `mpc8.c`.
- Integration role: Indirect table representation for compact static VLC construction.
- Risks: Symbol/count mismatch causes invalid VLC tables at init.
- Study notes: Check each `len_counts` sum equals corresponding symbol-array span.

## `sources/multimedia/ffmpeg/libavcodec/mpeg12.c`
- Purpose: MPEG-1/2 decode-side common VLC initialization and intra block AC/DC decode logic.
- Important symbols/configuration: MB type tables (`table_mb_ptype/btype`, `ptype2mb_type`, `btype2mb_type`), global VLC/RL tables, `ff_mpeg12_init_vlcs()`, `ff_mpeg1_decode_block_intra()`.
- Dependencies: `mpeg12data.h`, `mpeg12dec.h`, `rl.h`, bitreader macros.
- Integration role: Shared decode primitives for MPEG-1/2 picture/slice decoders.
- Risks: Tight bitreader loops and escape/EOB handling are sensitive to malformed streams; wrong bounds on `i` can corrupt block output.
- Study notes: Step through `ff_mpeg1_decode_block_intra()` with one escaped coefficient path.

## `sources/multimedia/ffmpeg/libavcodec/mpeg12.h`
- Purpose: Minimal MPEG-1/2 common declarations and start-code constants.
- Important symbols/configuration: start code macros (`SEQ_START_CODE`, `PICTURE_START_CODE`, etc.), `ff_mpeg12_find_best_frame_rate()` declaration.
- Dependencies: `AVRational`.
- Integration role: Shared constants API across MPEG-1/2 modules.
- Risks: None significant; mostly interface-level consistency.
- Study notes: Use as quick reference for start code IDs while reading parser code.

## `sources/multimedia/ffmpeg/libavcodec/mpeg12data.c`
- Purpose: MPEG-1/2 static tables: quant matrices, VLC codewords, run/level maps, MB pattern/motion tables, frame-rate and aspect tables.
- Important symbols/configuration: `ff_mpeg1_default_*_matrix`, `ff_mpeg12_vlc_dc_*`, `ff_mpeg1_vlc_table`, `ff_mpeg2_vlc_table`, `ff_mpeg12_level/run`, `ff_mpeg12_mb*`, `ff_mpeg2_frame_rate_tab`, `ff_mpeg1_aspect`, `ff_mpeg2_aspect`.
- Dependencies: declared in `mpeg12data.h`; consumed by `mpeg12.c` and other MPEG decoders.
- Integration role: Central immutable spec tables for decode (and some encode utility choices).
- Risks: Data correctness is critical; accidental edits would cause systemic decode breakage.
- Study notes: Keep open side-by-side with `mpeg12.c` to map codebook index semantics.

## `sources/multimedia/ffmpeg/libavcodec/mpeg12data.h`
- Purpose: Extern declarations for MPEG-1/2 table data and frame/aspect ratio tables.
- Important symbols/configuration: externs for quant/VLC/MB/fps/aspect arrays.
- Dependencies: `stdint.h`, `AVRational`.
- Integration role: Stable link interface for MPEG-1/2 table consumers.
- Risks: Header/source declaration mismatch could fail link or cause ODR-like issues.
- Study notes: Use as dependency map when navigating MPEG-1/2 decoder compile units.

