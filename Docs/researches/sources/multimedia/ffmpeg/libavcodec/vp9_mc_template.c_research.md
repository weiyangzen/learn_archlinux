# Research: sources/multimedia/ffmpeg/libavcodec/vp9_mc_template.c

Source group: `group-023398-b8a1395f60df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vp9.c`
- **Purpose:** Main VP9 decoder implementation for FFmpeg: frame-header parsing, buffer/lifetime management, tile decode orchestration, threading, hwaccel path, and codec registration.
- **Important symbols/config:** `VP9_SYNCCODE`; frame helpers (`vp9_frame_alloc/unref/replace`); size/realloc path (`update_size`, `update_block_buffers`); entropy/prob update (`update_prob`); header parser (`decode_frame_header`); tile decode (`decode_tiles`, `decode_tiles_mt`, `loopfilter_proc`); top-level decode (`vp9_decode_frame`); threaded sync (`vp9_report_tile_progress`, `vp9_await_tile_progress`); `ff_vp9_decoder` descriptor with many `CONFIG_VP9_*_HWACCEL` gates.
- **Dependencies:** FFmpeg core decode APIs (`avcodec`, `progressframe`, `thread`, `get_bits`), VP9-specific tables/structs (`vp9data.h`, `vp9dec.h`), VPX range coder (`vp89_rac`, `vpx_rac`), DSP init (`ff_vp9dsp_init`, `ff_videodsp_init`), CBS parser (`ff_cbs_*`), hwaccel hooks.
- **Integration role:** Central coordinator between bitstream parsing and block-level decode (`ff_vp9_decode_block` in `vp9block.c`), managing reference frames/prob contexts across frames and exposing decoded frames/side-data to libavcodec.
- **Risks:** Very stateful and branch-heavy; threading correctness depends on atomic/condvar sequencing; frequent dynamic realloc on resolution/format changes; many codec-compatibility edge cases (comments note libvpx behavior quirks); malformed bitstreams can stress header/tile size checks.
- **Study notes:** Trace `vp9_decode_frame` end-to-end first, then drill into `decode_frame_header`, pass-1/pass-2 logic, and slice-thread path separately; keep a map of ref-frame updates (`refs`, `next_refs`, `ref_frames`).

## `sources/multimedia/ffmpeg/libavcodec/vp9.h`
- **Purpose:** Shared VP9 enum definitions for transform modes/types, intra prediction modes, and interpolation filter modes.
- **Important symbols/config:** `enum TxfmMode`, `enum TxfmType`, `enum IntraPredMode`, `enum FilterMode` (including `TX_SWITCHABLE`, `FILTER_SWITCHABLE`).
- **Dependencies:** Pure header-level constants; consumed by decoder/recon code and probability tables.
- **Integration role:** Canonical symbolic values used across parse/decode/recon code paths to keep table indexing and bitstream semantics aligned.
- **Risks:** Enum ordering is ABI/logic-sensitive; any reorder breaks table lookups and bitstream interpretation.
- **Study notes:** Keep this open while reading `vp9.c` and `vp9block.c`; many branches compare directly against these enum values.

## `sources/multimedia/ffmpeg/libavcodec/vp9_mc_template.c`
- **Purpose:** Template implementation of VP9 inter prediction (motion compensation), specialized by compile-time macros (e.g., scaling/bpp/function-name templating).
- **Important symbols/config:** `ROUNDED_DIV_MVx2`, `ROUNDED_DIV_MVx4`; `FN(inter_pred)`; heavy branching by block size (`BS_*`), compound refs (`b->comp`), subsampling (`ss_h/ss_v`), and scaled/unscaled code paths (`SCALED`).
- **Dependencies:** Uses `VP9TileData/VP9Block` state, ref frames from `ProgressFrame`, MC dispatch (`mc_luma_dir`, `mc_chroma_dir`, `mc[...]` tables), geometry tables (`ff_vp9_bwh_tab`).
- **Integration role:** Performs pixel prediction for inter blocks during reconstruction (`ff_vp9_inter_recon_*` path), feeding decoded residual add-back and final frame output.
- **Risks:** Extremely branch-dense coordinate math; subtle chroma-subsampling offset handling; explicit compatibility workarounds for known libvpx quirks can look counterintuitive but are intentional.
- **Study notes:** Read by block-size families (`8x4/4x8/4x4/other`) and separately for luma vs chroma; verify how compound prediction writes second reference (`..., 1` flag paths).

## `sources/multimedia/ffmpeg/libavcodec/vp9_parser.c`
- **Purpose:** Lightweight VP9 parser to derive stream metadata for demux/decode pipeline (`profile`, keyframe vs inter frame, picture type).
- **Important symbols/config:** `parse()` reads marker/profile bits and keyframe flag; updates `avctx->profile`, `ctx->pict_type`, `ctx->key_frame`; `ff_vp9_parser` registration.
- **Dependencies:** `GetBitContext` (`get_bits.h`), parser framework (`parser_internal.h`), codec context structures.
- **Integration role:** Pre-decode classification helper; does not fully parse VP9 headers or tiles.
- **Risks:** Intentionally permissive (parser cannot return hard errors); malformed payloads may still pass through with minimal classification.
- **Study notes:** This is metadata extraction only; real validation/decoding is in `vp9.c::decode_frame_header` and downstream.

## `sources/multimedia/ffmpeg/libavcodec/vp9block.c`
- **Purpose:** Core per-block decode/recon engine: mode parsing, segmentation/ref decisions, coefficient decoding, reconstruction dispatch, and loopfilter mask/level setup.
- **Important symbols/config:** `decode_mode`; `decode_coeffs_b_generic` and 8bpp/16bpp wrappers; `decode_coeffs`; `mask_edges`; entrypoint `ff_vp9_decode_block`; many perf macros (`SPLAT_CTX`, `MERGE_CTX`, etc.) and `HAVE_FAST_64BIT` fast paths.
- **Dependencies:** VPX entropy coder (`vp89_rac`, `vpx_rac`), VP9 tables (`vp9data.h` scans/probs), motion-vector helpers (`ff_vp9_fill_mv`), recon functions (`ff_vp9_intra_recon_*`, `ff_vp9_inter_recon_*`), progress-frame synchronization for segmentation prediction reuse.
- **Integration role:** Called recursively from `vp9.c` superblock walkers (`decode_sb`/`decode_sb_mem`); updates context/state for later blocks, accumulates probability counts, writes MV/segmentation maps and loopfilter metadata.
- **Risks:** Highest complexity surface in decode path; dense context updates and pointer arithmetic are OOB-prone if dimensions/state drift; two-pass buffer cursor increments must stay perfectly aligned; emulated-edge copy path is sensitive to stride/math mistakes.
- **Study notes:** Follow one block through phases: `decode_mode` -> coeff decode/skip handling -> recon path -> loopfilter masking -> pointer/context advancement; keep track of `row/col` in 4x4 units vs pixel offsets.

