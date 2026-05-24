# Research: sources/multimedia/ffmpeg/libavcodec/h264_mb_template.c

Source group: `group-023337-6ecca322d797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/h264_cavlc.c`
- **Purpose:** Implements H.264 CAVLC path for macroblock parsing and residual decoding (`ff_h264_decode_mb_cavlc`), including VLC table bootstrap (`ff_h264_decode_init_vlc`).
- **Important symbols/config:** Large static VLC code-length/code-bit tables; `cavlc_level_tab`; `pred_non_zero_count`; `decode_residual`; `decode_luma_residual`; `CABAC(h)=0` compile-time path marker; `UNCHECKED_BITSTREAM_READER`.
- **Dependencies:** `h264dec.h`, `h264_mvpred.h` (motion/intra helpers and write-back), `h264data.h` (mb type maps), `golomb.h`, `mpegutils.h`, VLC init helpers.
- **Integration role:** This is the CAVLC macroblock frontend for entropy decoding; it fills `non_zero_count_cache`, motion/ref caches, CBP/QP, then relies on later reconstruction/deblock stages.
- **Risks:** Dense bit parsing with many edge cases (level prefix, run/zeros), macro-heavy store logic with `pixel_shift` type-punning, many invalid-data exits where malformed streams can desync state.
- **Study notes:** Trace `ff_h264_decode_mb_cavlc -> decode_residual -> write_back_*` and compare with CABAC path to understand cache/state invariants.

### `sources/multimedia/ffmpeg/libavcodec/h264_direct.c`
- **Purpose:** Implements B-slice direct motion prediction (spatial and temporal) and scaling/map preparation.
- **Important symbols/config:** `get_scale_factor`; `ff_h264_direct_dist_scale_factor`; `fill_colmap`; `ff_h264_direct_ref_list_init`; `pred_spatial_direct_motion`; `pred_temp_direct_motion`; `ff_h264_pred_direct_motion`.
- **Dependencies:** Slice/reference lists and POC state in `H264SliceContext`, MB type flags/macros, thread progress waits (`ff_thread_await_progress`).
- **Integration role:** Called during B direct MB decode; writes `ref_cache`, `mv_cache`, and can reshape mb/sub-mb type to match inferred direct partitioning.
- **Risks:** MBAFF/field parity branches are complex; wrong parity/map handling can corrupt motion vectors subtly; temporal mode relies on valid colocated ref metadata.
- **Study notes:** Validate spatial vs temporal outputs on the same stream; inspect `col_parity`, `col_fieldoff`, and `map_col_to_list0` generation first.

### `sources/multimedia/ffmpeg/libavcodec/h264_levels.c`
- **Purpose:** Level-constraint lookup/selection utility for H.264 stream parameters.
- **Important symbols/config:** `h264_levels[]` (Table A-1 constraints), `h264_br_factors[]` (profile bitrate multipliers), `ff_h264_guess_level`.
- **Dependencies:** `h264_levels.h` descriptor type, `FF_ARRAY_ELEMS`, `FFMIN`.
- **Integration role:** Used when deriving/validating announced or implied level against bitrate, frame size, fps, DPB buffering.
- **Risks:** It is a best-fit guesser; unknown inputs set to zero are ignored, which can under-constrain results if caller omits key fields.
- **Study notes:** Cross-check returned level against SPS level_idc/constraints in muxing or validation codepaths.

### `sources/multimedia/ffmpeg/libavcodec/h264_levels.h`
- **Purpose:** Public descriptor/API for H.264 level guessing logic.
- **Important symbols/config:** `H264LevelDescriptor` fields (max MBPS/FS/DPB/BR/CPB, etc.); `ff_h264_guess_level` declaration.
- **Dependencies:** Standard integer types; consumed by encoder/parser-side logic.
- **Integration role:** Contract layer between generic callers and level-table implementation.
- **Risks:** Struct field semantics must remain aligned with A.1/A.2 interpretation; mismatched units at call sites are a common integration bug.
- **Study notes:** Confirm callers pass bitrate units consistent with `max_br * factor` expectation.

### `sources/multimedia/ffmpeg/libavcodec/h264_loopfilter.c`
- **Purpose:** Implements H.264 deblocking (loop filter) for luma/chroma, including fast and full paths and MBAFF handling.
- **Important symbols/config:** `alpha_table`, `beta_table`, `tc0_table`; per-edge filter helpers; `ff_h264_filter_mb_fast`; `ff_h264_filter_mb`; `check_mv`; `filter_mb_dir`.
- **Dependencies:** `h264dsp` function pointers, mb type/cbp/nnz/mv/ref caches, SPS/PPS offsets (`slice_alpha_c0_offset`, `slice_beta_offset`), chroma format macros.
- **Integration role:** Post-reconstruction in-loop stage; consumes motion/residual decisions and updates final pixel planes before reference use/output.
- **Risks:** Very branch-heavy correctness surface (intra/inter, 8x8dct, chroma formats, MBAFF). Incorrect bS or QP averaging causes visible blocking/ringing artifacts.
- **Study notes:** Debug with bS dumps and boundary cases (interlaced + mixed neighbor types); verify fast-path parity with full path.

### `sources/multimedia/ffmpeg/libavcodec/h264_mb.c`
- **Purpose:** Core macroblock reconstruction orchestrator: motion compensation, intra prediction, transform/dequant/IDCT, and threading waits.
- **Important symbols/config:** `await_references`; `mc_dir_part`; `mc_part_std`; `mc_part_weighted`; `prefetch_motion`; `xchg_mb_border`; `hl_decode_mb_predict_luma`; `hl_decode_mb_idct_luma`; `ff_h264_hl_decode_mb`.
- **Dependencies:** `threadframe`, DSP ops (`h264dsp`, `h264qpel`, chroma MC), PPS/SPS dequant tables, scan tables, motion/ref caches.
- **Integration role:** Converts parsed MB syntax + caches into decoded pixels; central bridge between entropy decode and loopfilter/output.
- **Risks:** Pointer arithmetic across bit depth/chroma subsampling is fragile; threading waits must avoid deadlocks; weighted prediction path is easy to regress.
- **Study notes:** Follow one MB through `ff_h264_decode_mb_cavlc` state into `ff_h264_hl_decode_mb` output to internalize dataflow.

### `sources/multimedia/ffmpeg/libavcodec/h264_mb_template.c`
- **Purpose:** Compile-time template generating simple/complex and 8/16-bit MB decode variants, plus 4:2:0/4:2:2/4:4:4 specializations.
- **Important symbols/config:** `FUNC`/`PIXEL_SHIFT` macros; inclusion of `h264_mc_template.c` for `CHROMA_IDC` 1/2/3; `FUNC(hl_decode_mb)` and `FUNC(hl_decode_mb_444)`.
- **Dependencies:** Relies on helpers from `h264_mb.c` and h264 DSP/pred APIs; macro configuration (`SIMPLE`, `BITS`).
- **Integration role:** Performance-oriented codegen strategy to avoid runtime branching across common format/bitdepth cases.
- **Risks:** Template expansion complexity can hide divergences between generated variants; small macro edits can break multiple paths.
- **Study notes:** Inspect preprocessed output or symbol list to verify which generated functions map to runtime dispatch.

### `sources/multimedia/ffmpeg/libavcodec/h264_mc_template.c`
- **Purpose:** Template for inter-MB motion compensation dispatch by chroma format and block partition shape.
- **Important symbols/config:** `MCFUNC` mapping by `CHROMA_IDC`; `mc_part`; `MCFUNC(hl_motion)`; weighted vs unweighted MC selection.
- **Dependencies:** Calls `mc_part_std/mc_part_weighted`, `await_references`, `prefetch_motion`, qpel/chroma ops arrays, mb/submb type macros.
- **Integration role:** Executes partition-wise MC for inter MBs after motion/ref caches are ready; feeds reconstructed prediction buffers.
- **Risks:** Partition geometry and offsets must match scan/block conventions exactly; weighted prediction branching can cause subtle mismatch with spec.
- **Study notes:** Verify each sub-MB mode path (`8x8/8x4/4x8/4x4`) uses expected qpel/chroma kernel and delta.

### `sources/multimedia/ffmpeg/libavcodec/h264_mvpred.h`
- **Purpose:** Inline-heavy motion/intra prediction and cache write-back utilities shared by H.264 decode paths.
- **Important symbols/config:** `pred_intra_mode`; `write_back_intra_pred_mode`; `write_back_non_zero_count`; `write_back_motion`; `pred_motion`; `pred_16x8_motion`; `pred_8x16_motion`; `pred_pskip_motion`; `fill_decode_neighbors`; `fill_decode_caches`; `decode_mb_skip`.
- **Dependencies:** MB type macros, `scan8`, current picture motion/ref/nonzero tables, CABAC/CAVLC mode macros, slice boundary/slice_table rules.
- **Integration role:** Maintains neighbor-derived caches and persists decoded MB state to frame-level buffers; foundational for entropy decode + MC correctness.
- **Risks:** Header-implemented logic is performance-critical but hard to audit; MBAFF neighbor mapping and availability handling are major bug hotspots.
- **Study notes:** Treat `fill_decode_neighbors` + `fill_decode_caches` as invariants layer; many downstream failures stem from here.

### `sources/multimedia/ffmpeg/libavcodec/h264_parse.c`
- **Purpose:** Shared H.264 parser/decoder utilities for slice header tools, POC init, ref-count parsing, weighted pred parsing, and extradata SPS/PPS decode.
- **Important symbols/config:** `ff_h264_pred_weight_table`; intra pred validation helpers; `ff_h264_parse_ref_count`; `ff_h264_init_poc`; `ff_h264_decode_extradata`; `ff_h264_get_profile`; extradata fallback paths (`decode_extradata_ps_mp4`).
- **Dependencies:** bit/golomb readers, SPS/PPS structures, H2645 packet splitter, bytestream helpers.
- **Integration role:** Early-stage syntax/parameter normalization used by both parser and decoder before MB-level processing.
- **Risks:** Malformed extradata handling is permissive by design; fallback escaping may mask broken inputs; range checks are critical to avoid invalid table indexing later.
- **Study notes:** Focus on failure paths and error-recognition behavior (`AV_EF_EXPLODE`) when auditing robustness.

### `sources/multimedia/ffmpeg/libavcodec/h264_parse.h`
- **Purpose:** Shared H.264 parse-side definitions, constants, and API declarations used across parser/decoder modules.
- **Important symbols/config:** `scan8` compile-time table; `H264PredWeightTable`; `H264POCContext`; `MMCOOpcode`; parse helper declarations; `pack16to32`.
- **Dependencies:** `h264_ps.h`, `get_bits.h`, compile-time config/macros.
- **Integration role:** Central contract for parse/decode shared state layout and helper interfaces.
- **Risks:** `scan8` is deeply coupled to cache layout assumptions; any change has wide impact across mv/nnz/intra prediction logic.
- **Study notes:** Keep this file in sync mentally with `h264_mvpred.h` and cache indexing in CAVLC/CABAC decode paths.

