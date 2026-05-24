# Research: sources/multimedia/ffmpeg/libavcodec/hevc/hevcdec.h

Source group: `group-023428-e6a7a1690251`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/hevcdec.c`
- **Purpose:** Core native HEVC decoder implementation: parameter export, slice header parsing, CTU/CU/TU decode, intra/inter prediction, SAO/deblock orchestration, WPP/slice threading, frame lifecycle, NAL dispatch, and codec registration.
- **Important symbols/config:** `HEVCContext`/`HEVCLayerContext` state flow; `hls_slice_header`, `hls_coding_quadtree`, `hls_coding_unit`; MC paths (`luma_mc_*`, `chroma_mc_*`); multilayer/alpha (`ff_hevc_is_alpha_video`, `setup_multilayer`, `map_to_alpha_format`); thread paths (`hls_decode_entry_wpp`, `wpp_progress_init`); options (`apply_defdispwin`, `view_ids`).
- **Dependencies:** Heavy coupling to `hevcdec.h`, `hevc.h`, `mvs.c` APIs, CABAC/residual/filter helpers, DSP (`hevcdsp`, `videodsp`, `pred`), H2645 packet splitting/parsing, SEI/Dolby Vision/film grain utilities, hwaccel hooks.
- **Integration role:** Central coordinator that binds parsed SPS/PPS/SEI + bitstream payload to decoded `AVFrame`s, DPB output policy, side-data export, and hw/sw decode paths.
- **Risks:** Very large state machine; many boundary-sensitive bitstream reads and dynamic allocations; WPP/thread progress correctness is critical; multilayer assumptions (e.g., linear dependency) may reject valid but unsupported streams; mixed strict/tolerant error behavior (`AV_EF_EXPLODE`) can hide corruption in non-strict mode.
- **Study notes:** Trace entry path `hevc_receive_frame -> decode_nal_units -> decode_nal_unit -> decode_slice -> decode_slice_data`; then follow per-CTU path (`hls_decode_entry* -> hls_coding_quadtree`). Keep `slice_initialized`, `cur_layer`, `layers_active_*`, and `tab_slice_address` invariants in mind.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/hevcdec.h`
- **Purpose:** Primary internal contract for HEVC decoder data model, constants/macros, and cross-module function declarations.
- **Important symbols/config:** Core structs (`SliceHeader`, `HEVCLocalContext`, `HEVCLayerContext`, `HEVCContext`, `HEVCFrame`), enums (`PartMode`, `PredMode`, `PredFlag`, scan/SAO modes), threading constants (`SHIFT_CTB_WPP`), interpolation margins (`EPEL_*`, `QPEL_*`), recovery macros (`HEVC_RECOVERY_*`).
- **Dependencies:** Includes codec/DSP/parsing primitives (`cabac`, `videodsp`, `h2645_parse`, `dovi_rpu`, `ps`, `sei`, `pred`).
- **Integration role:** Shared ABI across decode core (`hevcdec.c`), motion vectors (`mvs.c`), prediction (`pred.c`), filters/residual/CABAC modules; defines ownership/refcount semantics via refstruct comments.
- **Risks:** High-field-count structs are easy to misuse; bitmask/enums with implicit numeric assumptions; macro-heavy access (`SAMPLE_CTB`, IRAP/IDR checks) can hide context coupling.
- **Study notes:** Read struct layouts before function bodies; many correctness constraints are implicit in field naming and comments (especially threading/CABAC state sharing and DPB flags).

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/mvs.c`
- **Purpose:** Motion-vector candidate derivation for merge/MVP/temporal prediction per HEVC spec sections 6.4/8.5.3.1.x.
- **Important symbols/config:** `ff_hevc_set_neighbour_available`; merge candidate builder `derive_spatial_merge_candidates`; temporal colocated derivation `temporal_luma_motion_vector`; MVP path `ff_hevc_luma_mv_mvp_mode`; scaling helpers (`mv_scale`, `dist_scale`).
- **Dependencies:** Consumes decoder state from `HEVCContext`/`HEVCLocalContext` (`tab_mvf`, reference lists, collocated frame progress), PPS/SPS geometry, thread-progress waits.
- **Integration role:** Supplies predicted/merged MVs used by `hevcdec.c` inter-prediction path (`hls_prediction_unit`), directly affecting MC output and compression-tool correctness.
- **Risks:** Candidate availability logic is branch-heavy and spec-sensitive; subtle duplicate-candidate filtering and long-term vs short-term scaling rules can regress silently; dependence on CTB/tile boundaries and `log2_parallel_merge_level`.
- **Study notes:** Validate flow in order: neighbor availability -> spatial candidates -> temporal candidate -> bi-combination -> zero-fill; then compare with MVP mode path for non-merge inter CUs.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/parse.c`
- **Purpose:** Decode HEVC extradata (Annex B or hvcC) into VPS/SPS/PPS/SEI sets for decoder initialization/update.
- **Important symbols/config:** `ff_hevc_decode_extradata`; internal `hevc_decode_nal_units`; hvcC detection heuristic (`size >= 23` and version checks); temporary `nal_length_size=2` during hvcC array parsing.
- **Dependencies:** `bytestream`, `h2645_packet_split`, nal-level decoders (`ff_hevc_decode_nal_*`, `ff_hevc_decode_nal_sei`), shared `HEVCParamSets`/`HEVCSEI`.
- **Integration role:** Feeds parser/decoder with parameter sets before regular AU decode; used both at init and per-packet extradata updates.
- **Risks:** Container/extradata malformed length fields can desync parsing; tolerant mode masks errors unless `AV_EF_EXPLODE`; hvcC backward-compat heuristic may be edge-case sensitive.
- **Study notes:** Focus on hvcC loop semantics (array type/count/NAL size) and the switch back to true `nal_length_size` after extradata parsing.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/parse.h`
- **Purpose:** Public internal declaration for HEVC extradata decode helper.
- **Important symbols/config:** `ff_hevc_decode_extradata(...)` signature including error policy, display-window behavior, and NAL length-format outputs.
- **Dependencies:** `ps.h`, `sei.h` types.
- **Integration role:** Thin interface layer used by both parser (`parser.c`) and decoder core (`hevcdec.c`).
- **Risks:** None in logic; risk is API misuse (wrong `is_nalff`/`nal_length_size` lifecycle by callers).
- **Study notes:** Treat as contract reference for extradata flow, not implementation detail.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/parser.c`
- **Purpose:** FFmpeg bitstream parser for HEVC Annex B/length-prefixed streams: frame boundary detection and lightweight header extraction (POC/type/size/format/framerate hints).
- **Important symbols/config:** `HEVCParserContext`; `hevc_find_frame_end`; `hevc_parse_slice_header`; `parse_nal_units`; `hevc_parse`; NAL-classification macros (`IS_IRAP_NAL`, `IS_IDR_NAL`).
- **Dependencies:** Uses same param-set/SEI decoders as full decoder; parser framework (`AVCodecParserContext`, `ParseContext`, `ff_combine_frame`), H2645 splitter.
- **Integration role:** Upstream demux/parser stage for stream probing/splitting and decoder feed alignment.
- **Risks:** Frame boundary logic is start-code/state-machine sensitive; partial or malformed AUs can produce missing-picture errors; parser intentionally ignores multilayer (`nuh_layer_id > 0`) for metadata path.
- **Study notes:** Distinguish parser responsibilities (metadata + boundaries) from full decode; it does not execute full slice syntax decode.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/pred.c`
- **Purpose:** Bit-depth-specialized intra prediction function binding and architecture-specific override hookup.
- **Important symbols/config:** Multi-include `pred_template.c` for 8/9/10/12-bit variants; `ff_hevc_pred_init` function-pointer table fill; arch hooks `ff_hevc_pred_init_aarch64/mips`.
- **Dependencies:** `HEVCPredContext` from `pred.h`, called by decoder setup (`set_sps` in `hevcdec.c`).
- **Integration role:** Runtime dispatch layer selecting correct intra-pred implementation per SPS bit depth and CPU backend.
- **Risks:** Function-pointer table misbinding yields hard-to-debug visual corruption; non-covered bit depth defaults to 8-bit path.
- **Study notes:** Useful as entry point for optimization work; actual algorithms live in `pred_template.c` and arch-specific files.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/pred.h`
- **Purpose:** Interface for HEVC intra prediction context/function pointers.
- **Important symbols/config:** `HEVCPredContext` function tables (`intra_pred`, `pred_planar`, `pred_dc`, `pred_angular`, reference filters); init prototypes for generic and arch-specific backends.
- **Dependencies:** Forward declarations for local context/PPS; consumed by decoder core and prediction implementation.
- **Integration role:** Decouples high-level decode logic from concrete pixel-function implementations.
- **Risks:** ABI/layout changes affect all prediction backends; function signatures must stay in sync with template/asm implementations.
- **Study notes:** Read together with `pred.c` and `pred_template.c` to map call sites (`hpc.intra_pred[...]`) to concrete algorithms.

