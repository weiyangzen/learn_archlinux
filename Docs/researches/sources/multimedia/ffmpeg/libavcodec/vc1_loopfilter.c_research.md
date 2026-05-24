# Research: sources/multimedia/ffmpeg/libavcodec/vc1_loopfilter.c

Source group: `group-023390-ea97336b9826`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vc1_block.c`

- **Purpose**: Core VC-1/WMV3 block and macroblock decode engine. It decodes residuals, motion vectors, MB modes, quantization, transform types, and dispatches overlap/loop filtering plus pixel output for I/P/B frames across progressive, interlaced-frame, and interlaced-field modes.
- **Important symbols/configuration**:
  - `GET_MQUANT`, `GET_MVDATA` macros: central MB-level quantizer/MV differential parsing.
  - `vc1_decode_*_mb*` family: per-picture/per-mode MB decoding (`p`, `b`, `intfr`, `intfi`).
  - `vc1_decode_i_block*`, `vc1_decode_intra_block`, `vc1_decode_p_block`: residual/DC/AC decode and inverse-transform prep.
  - `vc1_put_blocks_clamped`: delayed writeback logic (aware of overlap filter pipeline and interlace mode).
  - Ring-buffer block indices (`cur_blk_idx`, `left_blk_idx`, `top_blk_idx`, `topleft_blk_idx`) with `inc_blk_idx`.
- **Dependencies**:
  - Bitstream + VLC tables from `vc1data.h`, `vc1acdata.h`, `msmpeg4_vc1_data.h`, unary helpers.
  - Motion compensation/prediction helpers (`ff_vc1_mc_*`, `ff_vc1_pred_*`) and DSP callbacks (`idsp`, `vc1dsp`).
  - Error-resilience bookkeeping (`ff_er_add_slice`).
- **Integration role**:
  - Entry point `ff_vc1_decode_blocks()` selects I/P/B path and profile-specific decode path.
  - Produces MB metadata (`cbp`, `ttblk`, `is_intra`, `qscale_table`, motion fields) consumed by loop filtering and later prediction.
- **Risks / fragile areas**:
  - Heavy macro use and deeply nested mode branches make control flow easy to break.
  - Extensive neighbor indexing (`block_index - offsets`) is sensitive to edge conditions.
  - Mixed behavior on malformed streams (some paths return errors, some log and continue).
  - Interlaced/frame-field special cases (`fieldtx`, `blk_mv_type`, `numref`) are correctness hot spots.
- **Study notes**:
  - Read top-down in this order: `vc1_decode_ac_coeff` → block decoders → `vc1_decode_*_mb*` → `vc1_decode_*_blocks` → `ff_vc1_decode_blocks`.
  - Track three parallel states while reading: bitstream decisions, motion path, and residual/transform path.

## `sources/multimedia/ffmpeg/libavcodec/vc1_common.h`

- **Purpose**: Shared VC-1 constants and tiny inline helpers for marker scanning and Annex-style unescaping.
- **Important symbols/configuration**:
  - `enum VC1Code` start-code markers (`FRAME`, `FIELD`, `SEQHDR`, `ENTRYPOINT`, etc.).
  - `enum Profile` (`SIMPLE`, `MAIN`, `COMPLEX`, `ADVANCED`).
  - `find_next_marker()`: uses `avpriv_find_start_code`.
  - `vc1_unescape_buffer()`: removes emulation-prevention pattern `00 00 03 xx` (`xx < 4`).
- **Dependencies**:
  - `startcode.h` and `avutil/attributes.h`.
- **Integration role**:
  - Used by parser/decoder front-end to split and sanitize VC-1 unit payloads before bit parsing.
- **Risks / fragile areas**:
  - Unescape logic relies on byte-neighbor checks and can be misread; off-by-one mistakes would corrupt headers.
  - Marker detection assumes 32-bit prefix form; incorrect caller boundaries can miss markers.
- **Study notes**:
  - Keep this file in mind when validating parser behavior: parser state-machine correctness depends on these marker/unescape rules.

## `sources/multimedia/ffmpeg/libavcodec/vc1_loopfilter.c`

- **Purpose**: Implements VC-1 overlap filtering and loop filtering for I/P/B, including progressive and interlaced variants, with MB-delayed scheduling.
- **Important symbols/configuration**:
  - Overlap: `ff_vc1_i_overlap_filter`, `ff_vc1_p_overlap_filter`, plus `vc1_h_overlap_filter`/`vc1_v_overlap_filter`.
  - Loop filter entry points: `ff_vc1_i_loop_filter`, `ff_vc1_p_loop_filter`, `ff_vc1_p_intfr_loop_filter`, `ff_vc1_b_intfi_loop_filter`.
  - Edge flags: `LEFT_EDGE`, `RIGHT_EDGE`, `TOP_EDGE`, `BOTTOM_EDGE`.
  - Uses `cbp`, `ttblk`, `is_intra`, motion vectors/field flags to choose 8px vs 4px boundary filtering.
- **Dependencies**:
  - VC1 DSP callbacks (`vc1_h/v_loop_filter*`, overlap ops), `MpegEncContext` geometry/stride metadata.
- **Integration role**:
  - Called from block decode loop after residual reconstruction/MC; applies deblocking in a pipeline offset from decode order.
- **Risks / fragile areas**:
  - Pointer arithmetic across delayed MB rows/cols is complex and error-prone.
  - Filtering conditions combine transform type, coded-pattern bits, intra/inter decisions, and motion mismatch checks.
  - Interlaced `fieldtx` path has many mode-specific offsets/strides.
- **Study notes**:
  - First understand the timing comments (filter trails decode by rows/columns); then map each function’s source-buffer offsets against that schedule.

## `sources/multimedia/ffmpeg/libavcodec/vc1_mc.c`

- **Purpose**: Motion compensation implementation for VC-1: 1-MV, 4-MV luma, 4-MV chroma, interlaced chroma split MC, and B-frame interpolation.
- **Important symbols/configuration**:
  - Main entry points: `ff_vc1_mc_1mv`, `ff_vc1_mc_4mv_luma`, `ff_vc1_mc_4mv_chroma`, `ff_vc1_mc_4mv_chroma4`, `ff_vc1_interp_mc`.
  - MV aggregation helpers: `get_luma_mv`, `get_chroma_mv`, `popcount4`.
  - Range/intensity compensation helpers: `vc1_scale_*`, `vc1_lut_scale_*`.
  - Uses `mspel`/hpel luma paths and qpel bilinear chroma paths.
- **Dependencies**:
  - `vc1dsp`, `hdsp`, `vdsp`, `h264chroma` for actual pixel interpolation/filter kernels.
  - Frame refs from `last_pic`, `next_pic`, and current-field handling metadata.
- **Integration role**:
  - Invoked by MB decode logic in `vc1_block.c` immediately after MV prediction parsing; writes predictor blocks to `s->dest`.
- **Risks / fragile areas**:
  - Many clipping and edge-emulation branches; subtle differences by profile/interlace/field mode.
  - Field parity adjustments (`ref_field_type`, `cur_field_type`) are easy to get wrong.
  - Grayscale and missing-reference handling are defensive but scattered across paths.
- **Study notes**:
  - Trace one case at a time (e.g., progressive P 1-MV) before interlaced/B-frame variants.
  - Pay attention to when source is scaled (range reduction/intensity comp) before interpolation.

## `sources/multimedia/ffmpeg/libavcodec/vc1_parser.c`

- **Purpose**: FFmpeg parser for VC-1 stream boundaries and lightweight header parsing (sequence, entry-point, frame headers) with partial unescaping.
- **Important symbols/configuration**:
  - Threshold constants: `UNESCAPED_THRESHOLD` (37 bytes parsed), `UNESCAPED_LIMIT` (144 bytes safe cache for bitreader operations).
  - `VC1ParseContext`: parse state (`prev_start_code`, `bytes_to_skip`, unescape/search state, embedded `VC1Context`).
  - `vc1_parse()`: combined start-code search + bounded unescape + frame boundary detection.
  - `vc1_extract_header()`: dispatches to `ff_vc1_decode_sequence_header`, `ff_vc1_decode_entry_point`, frame-header parsers.
- **Dependencies**:
  - FF parser framework (`parser.h`, `parser_internal.h`), VC-1 decode-header routines, `vc1dsp.startcode_find_candidate`.
- **Integration role**:
  - Produces `pict_type`, `repeat_pict`, `field_order`, coded dimensions/format for demux/decode pipeline before full decode.
- **Risks / fragile areas**:
  - Stateful byte-level search/unescape logic (`search_state`, `bytes_to_skip`) is subtle and sensitive to buffer boundaries.
  - Interaction with `PARSER_FLAG_COMPLETE_FRAMES` changes control flow significantly.
  - EOF and combined-buffer rewind handling can regress frame boundary correctness if modified carelessly.
- **Study notes**:
  - Validate logic with corner cases: start-code split across buffers, emulation-prevention bytes near threshold, EOF after partial header.

