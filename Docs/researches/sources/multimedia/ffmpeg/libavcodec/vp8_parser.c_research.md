# Research: sources/multimedia/ffmpeg/libavcodec/vp8_parser.c

Source group: `group-023397-a2845990050e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vp8.c`
- **Purpose:** Main VP7/VP8 decoder implementation: frame header parsing, entropy/mode/MV/coefficient decoding, prediction, IDCT, loop filtering, frame reference management, threading, and hwaccel handoff.
- **Important symbols/config:** `VP8Context`, `VP8Frame`, `update_dimensions()`, `vp7_decode_frame_header()`, `vp8_decode_frame_header()`, `decode_mb_row_no_filter()`, `filter_mb_row()`, `vp78_decode_frame()`, `CONFIG_VP7_DECODER`, `CONFIG_VP8_DECODER`, `CONFIG_VP8_*_HWACCEL`, `HAVE_THREADS`.
- **Dependencies:** `vp8.h` state/types, `vp8data.h` probability/lookup tables, `vp89_rac.h` + `vpx_rac.h` arithmetic decoding, `vp8dsp`/`videodsp`/`h264pred` function tables, FFmpeg threading/progressframe/hwaccel APIs.
- **Integration role:** Core codec backend behind `ff_vp7_decoder` and `ff_vp8_decoder`; plugs into FFmpeg codec lifecycle (`init`, `decode`, `flush`, `close`, thread context update).
- **Risks:** High complexity and many stateful branches; ref/probability persistence across frames can desync on damaged streams; concurrency ordering relies on atomic+cond protocols; explicit `abort()` in `vp8_find_free_buffer()` is a hard-fail path.
- **Study notes:** Follow flow as `*_decode_frame()` -> `*_decode_frame_header()` -> MB mode/MV parse -> row decode -> prediction/IDCT/filter -> reference updates; compare VP7 vs VP8 branches for spec differences (quant, MV, filter, fade behavior, scan updates).

### `sources/multimedia/ffmpeg/libavcodec/vp8.h`
- **Purpose:** Decoder-private API/state definition for VP7/VP8 decode path.
- **Important symbols/config:** `VP8FrameType`, `VP8Macroblock`, `VP8ThreadData`, `VP8Frame`, `VP8Context`, `MAX_THREADS`, `EDGE_EMU_LINESIZE`, function pointers `decode_mb_row_no_filter` and `filter_mb_row`.
- **Dependencies:** FFmpeg core types (`AVCodecContext`, `AVFrame`, parser/pred/dsp/progress structs), `vpx_rac.h`, `vp8dsp.h`, atomic/thread primitives.
- **Integration role:** Shared contract between parser/decoder/dsp code; centralizes persistent entropy probabilities, segmentation, loop-filter deltas, reference frames, and threading work buffers.
- **Risks:** Large mutable context increases accidental state-carryover risk; alignment/array-size assumptions are performance-critical and error-prone if altered.
- **Study notes:** Map each `VP8Context` field to where it is written/read in `vp8.c` to understand lifetime and inter-frame persistence guarantees.

### `sources/multimedia/ffmpeg/libavcodec/vp89_rac.h`
- **Purpose:** Thin VP8/VP9 common range-decoder helpers wrapping VPX arithmetic decoder primitives.
- **Important symbols/config:** `vp89_rac_get()`, `vp89_rac_get_uint()`, `vp89_rac_get_tree()`.
- **Dependencies:** `vpx_rac.h` low-level coder operations.
- **Integration role:** Used throughout header and symbol decoding paths to express VPx bit decisions and tree traversal concisely.
- **Risks:** Inline wrappers are tiny but semantically critical; changing rounding/branch semantics can break bitexactness.
- **Study notes:** Keep mental distinction between raw probability-bit fetch (`vpx_rac_get_prob`) and tree decoding (`vp89_rac_get_tree`).

### `sources/multimedia/ffmpeg/libavcodec/vp8_parser.c`
- **Purpose:** Lightweight VP8 parser to extract frame metadata (type/profile/dimensions) for demux/decode pipeline setup.
- **Important symbols/config:** `parse()`, `ff_vp8_parser`, sync code `0x2a019d`, profile check `<=3`.
- **Dependencies:** `avcodec.h`, `parser_internal.h`, endian helpers (`AV_RL*`).
- **Integration role:** Supplies keyframe flag, picture type, progressive frame structure, and coded dimensions before full decode.
- **Risks:** Minimal validation by design; invalid data mostly logged and passed through, so robustness depends on decoder-stage checks.
- **Study notes:** Parser and decoder both validate sync/profile; parser is metadata-oriented, not entropy/partition aware.

### `sources/multimedia/ffmpeg/libavcodec/vp8data.c`
- **Purpose:** Defines non-header static probability data arrays used by entropy decoding updates.
- **Important symbols/config:** `ff_vp8_dct_cat_prob`, `ff_vp8_token_update_probs`.
- **Dependencies:** Consumed by `vp8.c` token coefficient update logic.
- **Integration role:** Data-only module separating large constant tables from decode logic.
- **Risks:** Table corruption/mismatch causes silent decode drift; no runtime guard beyond compile-time shape.
- **Study notes:** Pair these constants with `vp78_update_probability_tables()` and DCT cat decoding paths.

### `sources/multimedia/ffmpeg/libavcodec/vp8data.h`
- **Purpose:** Core VP7/VP8 spec tables: trees, mode contexts, split patterns, quant lookup, mv probs, scan-band mappings, feature trees.
- **Important symbols/config:** `vp8_pred16x16_tree_*`, `vp8_pred4x4_tree`, `vp8_mbsplits`, `vp8_mode_contexts`, `vp8_token_default_probs`, `vp8_dc_qlookup`, `vp8_ac_qlookup`, `vp8_mv_*`, VP7 feature tables.
- **Dependencies:** Included by `vp8.c`; depends on prediction mode enums from `h264pred.h` and VP8 structs.
- **Integration role:** Encodes bitstream syntax/probability model constants enabling branchy decode code to stay table-driven.
- **Risks:** Dense static data is hard to audit; subtle index coupling (e.g., coeff bands/indexes) can break decode if edited inconsistently.
- **Study notes:** Treat as normative mapping layer between bitstream tokens and decoder decisions; verify index relationships first when debugging entropy bugs.

### `sources/multimedia/ffmpeg/libavcodec/vp8dsp.c`
- **Purpose:** C reference/fallback DSP for VP7/VP8: transforms, IDCT add paths, loop filters, subpel/bilinear MC, and architecture-dispatch init.
- **Important symbols/config:** `ff_vp78dsp_init()`, `ff_vp7dsp_init()`, `ff_vp8dsp_init()`, generated filter/mc functions via macros (`LOOP_FILTERS`, `VP8_EPEL_*`, `VP8_BILINEAR`).
- **Dependencies:** `vp8dsp.h` ABI, `ff_crop_tab`, arch-specific init hooks (`*_x86`, `*_arm`, etc.).
- **Integration role:** Provides function pointers consumed by decoder hot paths in `vp8.c`; arch backends may replace C implementations.
- **Risks:** Macro-generated code is compact but harder to reason about; bitexact behavior vs libvpx is sensitive (comments note intentional deviations/clamping).
- **Study notes:** Read init functions first to understand which kernels are active, then inspect one representative path each for IDCT, loop filter, and MC.

### `sources/multimedia/ffmpeg/libavcodec/vp8dsp.h`
- **Purpose:** DSP interface contract for VP7/VP8 decode kernels and motion-comp function tables.
- **Important symbols/config:** `VP8DSPContext`, `vp8_mc_func`, epel/bilinear function tables `[3][3][3]`, `IS_VP7`, `IS_VP8`.
- **Dependencies:** Used by decoder core and all arch-specific DSP init units.
- **Integration role:** Decouples codec control flow from per-architecture optimized pixel math.
- **Risks:** Function signature/table-index contract must stay stable; incorrect table indexing causes wrong interpolation/filter choice.
- **Study notes:** Keep the table-dimension semantics handy; many call sites compute indices from fractional MV bits.

