# Research: sources/multimedia/ffmpeg/libavcodec/h264chroma_template.c

Source group: `group-023338-6f679cadd9fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/h264_parser.c`
- **Purpose:** Packet-level H.264 parser used before full decode; finds access-unit/frame boundaries and extracts lightweight stream metadata (type, keyframe hints, dimensions, format, POC/timing-derived DTS/PTS deltas).
- **Important symbols/config:** `H264ParseContext`, `h264_find_frame_end()`, `parse_nal_units()`, `scan_mmco_reset()`, `h264_parse()`, `ff_h264_parser`; supports Annex B and AVC length-prefixed (`is_avc`, `nal_length_size`), SEI timing, MMCO reset detection, `PARSER_FLAG_*`.
- **Dependencies:** `h264_ps`, `h264_sei`, `h2645_parse`, `h264dsp` startcode candidate scan, Golomb/bit readers, parser core (`ff_combine_frame`).
- **Integration role:** Feeds decoder with frame-aligned payload and early properties (`width/height/pix_fmt/profile/level/repeat_pict/field_order`) and parser-level timestamp reconstruction.
- **Risks:** Heuristic/partial slice parsing (explicit FIXME for MMCO in non-first slice), malformed AVC NAL size handling, “missing picture in access unit” hard-fail paths.
- **Study notes:** Trace `parse_nal_units()` with streams containing interlaced fields + SEI pic_timing + non-IDR recovery points; verify DTS reference behavior when source DTS is absent.

### `sources/multimedia/ffmpeg/libavcodec/h264_picture.c`
- **Purpose:** Lifetime and copy semantics for decoded `H264Picture` objects and end-of-field/frame finalization.
- **Important symbols/config:** `ff_h264_unref_picture()`, `ff_h264_ref_picture()`, `ff_h264_replace_picture()`, `ff_h264_set_erpic()`, `ff_h264_field_end()`.
- **Dependencies:** thread frame APIs, `av_refstruct`, film grain (`h274`), hwaccel end-frame callback, error resilience integration.
- **Integration role:** Core DPB object management shared by decode, threading, and reference handling; applies film grain for software path.
- **Risks:** Refcount/resource leaks if partial copy fails; field-end ordering bugs can corrupt reference state; film grain side-data absence handled as soft failure.
- **Study notes:** Follow failure paths in `ff_h264_ref_picture()`/`replace_picture()` and confirm cleanup correctness under OOM and thread buffer errors.

### `sources/multimedia/ffmpeg/libavcodec/h264_ps.c`
- **Purpose:** Parses and validates SPS/PPS, builds derived decode tables (dequant, chroma QP), and stores active parameter sets.
- **Important symbols/config:** `ff_h264_decode_seq_parameter_set()`, `ff_h264_decode_picture_parameter_set()`, `decode_vui_parameters()`, `decode_scaling_matrices()`, `init_dequant_tables()`, `ff_h264_ps_uninit()`.
- **Dependencies:** Golomb/bit parsing, VUI helper (`h2645_vui`), static quant tables from `h264data`, `av_refstruct`.
- **Integration role:** Authoritative source of geometry, bit depth/chroma mode, timing, HRD/VUI, scaling/dequant data used by parser + slice decode.
- **Risks:** Many malformed-bitstream edges (overread, illegal ranges, unsupported profiles/FMO); compatibility path differences (`ignore_truncation`, strict compliance).
- **Study notes:** Map each validation guard to H.264 clauses; review how SPS updates trigger decoder reinit downstream.

### `sources/multimedia/ffmpeg/libavcodec/h264_ps.h`
- **Purpose:** Public/internal definitions for SPS, PPS, and `H264ParamSets`, plus decode/uninit APIs.
- **Important symbols/config:** `SPS`, `PPS`, `H264ParamSets`, `MAX_SPS_COUNT`, `MAX_PPS_COUNT`, `MAX_LOG2_MAX_FRAME_NUM`.
- **Dependencies:** `h2645_vui.h`, `h264.h`, `get_bits.h`, AVCodec types.
- **Integration role:** Shared schema for parser, slice decoder, SEI processing, and thread context transfer.
- **Risks:** Large structs with many derived fields increase stale-state risk if partially updated.
- **Study notes:** Keep a field-level map of “bitstream-signaled” vs “derived/cached” members to reason about reinit boundaries.

### `sources/multimedia/ffmpeg/libavcodec/h264_refs.c`
- **Purpose:** Reference picture list construction, ref list reordering decode, and MMCO/ref-marking execution for DPB maintenance.
- **Important symbols/config:** `ff_h264_build_ref_list()`, `ff_h264_decode_ref_pic_list_reordering()`, `ff_h264_decode_ref_pic_marking()`, `ff_h264_execute_ref_pic_marking()`, `generate_sliding_window_mmcos()`.
- **Dependencies:** `H264Context` DPB arrays (`short_ref`, `long_ref`, `delayed_pic`), slice headers/MMCO ops, error-recognition flags.
- **Integration role:** Central correctness point for prediction references, random access recovery behavior, and corruption resilience.
- **Risks:** Complex field/frame parity logic; reorder failure fallbacks can hide severe corruption unless `AV_EF_EXPLODE`; DPB overflow handling is defensive but lossy.
- **Study notes:** Step through MMCO opcode transitions with field pictures and long-term refs; verify invariants on `short_ref_count + long_ref_count`.

### `sources/multimedia/ffmpeg/libavcodec/h264_sei.c`
- **Purpose:** Decodes H.264 SEI payloads (picture timing, recovery point, buffering period, green metadata, and common H264/5 SEI extensions).
- **Important symbols/config:** `ff_h264_sei_decode()`, `ff_h264_sei_uninit()`, `ff_h264_sei_process_picture_timing()`, `ff_h264_sei_stereo_mode()`.
- **Dependencies:** byte/bitstream readers, SPS availability from `H264ParamSets`, generic `ff_h2645_sei_message_decode`.
- **Integration role:** Supplies timing, recovery, stereo/layout, and side-data info consumed by parser and frame property export.
- **Risks:** Payload truncation/overread handling; partial success model (`master_ret`) can keep decode running with missing timing dependencies.
- **Study notes:** Check how `AVERROR_PS_NOT_FOUND` propagates and how downstream code behaves when SEI arrives before SPS activation.

### `sources/multimedia/ffmpeg/libavcodec/h264_sei.h`
- **Purpose:** Type definitions for H.264 SEI context and payload-specific structs/enums.
- **Important symbols/config:** `H264SEIPictureTiming`, `H264SEIRecoveryPoint`, `H264SEIBufferingPeriod`, `H264SEIGreenMetaData`, `H264SEIContext`, `H264_SEI_PicStructType`.
- **Dependencies:** `h2645_sei.h`, `h264_ps.h`, `sei.h`.
- **Integration role:** Shared contract between SEI parser and decode/parser consumers.
- **Risks:** Fixed payload buffer sizes (`payload[40]`) rely on upstream size guards.
- **Study notes:** Correlate `pic_struct` enum values with repeat/interlace logic in parser and frame export paths.

### `sources/multimedia/ffmpeg/libavcodec/h264_slice.c`
- **Purpose:** Main slice decode orchestration: context init/reinit, frame/field start, slice header parse, ref setup, MB decode loops (CABAC/CAVLC), deblocking, threading sync, and output selection.
- **Important symbols/config:** `h264_slice_header_parse()`, `h264_field_start()`, `h264_slice_init()`, `decode_slice()`, `ff_h264_execute_decode_slices()`, `h264_select_output_frame()`, `ff_h264_update_thread_context()`.
- **Dependencies:** Nearly all H.264 subsystems (`ps`, `refs`, `sei`, DSP, chroma/qpel/pred, threadframe, hwaccel, ER).
- **Integration role:** Decoder control-plane and hot-path execution center; owns dynamic reinit and slice/field state transitions.
- **Risks:** High complexity + many state machines (threading, field pairing, frame_num gaps, delayed output); subtle bugs often manifest as desync/corruption rather than immediate crash.
- **Study notes:** Build a state diagram for `first_field`, `picture_structure`, `cur_pic_ptr`, and `setup_finished`; then trace one IDR and one non-IDR B-frame sequence.

### `sources/multimedia/ffmpeg/libavcodec/h264addpx_template.c`
- **Purpose:** Bit-depth-template pixel add-back kernels for residual application (`4x4`, `8x8`), then zeroing source coeffs.
- **Important symbols/config:** `FUNCC(ff_h264_add_pixels4)`, `FUNCC(ff_h264_add_pixels8)`, `bit_depth_template.c` macros (`pixel`, `dctcoef`).
- **Dependencies:** Template instantiation machinery across bit depths.
- **Integration role:** Low-level reconstruction primitive used by H.264 DSP paths.
- **Risks:** Assumes caller provides valid block sizes/strides; overflow/clipping behavior delegated to `pixel` type semantics.
- **Study notes:** Compare instantiated 8-bit vs high-bit-depth codegen and corresponding SIMD overrides.

### `sources/multimedia/ffmpeg/libavcodec/h264chroma.c`
- **Purpose:** Initializes chroma MC function tables with C fallbacks and architecture-specific overrides.
- **Important symbols/config:** `ff_h264chroma_init()`, `SET_CHROMA` macro, arch init hooks (`*_init_x86`, etc.).
- **Dependencies:** `h264chroma_template.c`, compile-time arch/config flags.
- **Integration role:** Dispatch layer selecting optimized chroma interpolation/averaging functions for active bit depth/platform.
- **Risks:** Wrong function-table selection can cause subtle quality or crash issues across bit-depth transitions.
- **Study notes:** Verify selected function pointers for 8/10-bit on each enabled hw target in your build config.

### `sources/multimedia/ffmpeg/libavcodec/h264chroma.h`
- **Purpose:** Declares chroma MC function type, context table, and init entry points.
- **Important symbols/config:** `h264_chroma_mc_func`, `H264ChromaContext`, `put_*`/`avg_*` table layout.
- **Dependencies:** stdint/ptrdiff types and per-arch implementations.
- **Integration role:** ABI-like interface between decode core and chroma MC backends.
- **Risks:** Function signature mismatch across implementations would be catastrophic.
- **Study notes:** Confirm table index semantics (`mc8/mc4/mc2` positions) match call sites.

### `sources/multimedia/ffmpeg/libavcodec/h264chroma_template.c`
- **Purpose:** Generic bilinear chroma MC kernels (`put` and `avg`) for 2/4/8-pixel widths, parameterized by bit depth.
- **Important symbols/config:** `H264_CHROMA_MC` macro expansion; coefficients `A/B/C/D` from subpel offsets `x,y`; `op_put`/`op_avg`.
- **Dependencies:** `bit_depth_template.c`, assertion helpers.
- **Integration role:** Baseline scalar implementation and fallback when no SIMD-specific routine is selected.
- **Risks:** Performance bottleneck on unsupported SIMD platforms; relies on caller-valid `x,y in [0,7]`.
- **Study notes:** Derive formula equivalence to H.264 1/8-pel chroma interpolation and inspect rounding path (`+32 >> 6`).

### `sources/multimedia/ffmpeg/libavcodec/h264data.c`
- **Purpose:** Houses static H.264 lookup/data tables used across parse/decode (mb type maps, scan maps, quant/dequant/chroma-QP tables).
- **Important symbols/config:** `ff_h264_golomb_to_pict_type`, MB type info arrays, `ff_h264_quant_div6/rem6`, `ff_h264_chroma_qp`, dequant init tables.
- **Dependencies:** `h264data.h`, `h264_parse.h`, `mpegutils`.
- **Integration role:** Shared constants for fast branchless table lookups in hot decode paths.
- **Risks:** Any table corruption/mismatch causes systemic decode artifacts; correctness depends on exact spec mapping.
- **Study notes:** Cross-check table dimensions against `QP_MAX_NUM` and macroblock mode parser expectations.

### `sources/multimedia/ffmpeg/libavcodec/h264data.h`
- **Purpose:** Exposes table declarations and MB info structs used by H.264 modules.
- **Important symbols/config:** `IMbInfo`, `PMbInfo`, external table declarations.
- **Dependencies:** `h264.h`, `libavutil/rational.h`.
- **Integration role:** Shared header glue for data-driven decode logic.
- **Risks:** Declaration/type drift from `h264data.c` would break linkage or introduce UB.
- **Study notes:** Keep this in sync with any table shape changes, especially around `QP_MAX_NUM` and sub-MB mode arrays.

