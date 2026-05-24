# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_lpf_sao_lsx.c

Source group: `group-023432-656dcf2cc21b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_lpf_sao_lsx.c`

**Purpose**
- LoongArch LSX SIMD implementation of HEVC in-loop filtering for 8-bit pixels.
- Covers two HEVC post-process stages:
  - Deblocking loop filter (luma/chroma, horizontal/vertical).
  - SAO edge-offset filtering (`eo` directions 0/90/45/135 degrees).
- Optimized for block-width variants (`4`, `8`, and `16-multiple`) to reduce scalar fallback work.

**Important symbols / configuration**
- Public entry points:
  - `ff_hevc_loop_filter_luma_h_8_lsx`
  - `ff_hevc_loop_filter_luma_v_8_lsx`
  - `ff_hevc_loop_filter_chroma_h_8_lsx`
  - `ff_hevc_loop_filter_chroma_v_8_lsx`
  - `ff_hevc_sao_edge_filter_8_lsx`
- Internal SAO kernels by direction and width:
  - `hevc_sao_edge_filter_{0,90,45,135}degree_{4width,8width,16multiple}_lsx`.
- Decision/control inputs:
  - `beta`, `tc[]`, `p_is_pcm[]`, `q_is_pcm[]` for deblocking strength and PCM bypass.
  - `eo`, `sao_offset_val`, `width`, `height` for SAO dispatch.
- Uses saturating arithmetic and clip logic (`__lsx_vclip_h`, `__lsx_vclip255_h`, `__lsx_vsadd_b`) to stay in valid pixel range.

**Dependencies**
- `libavutil/loongarch/loongson_intrinsics.h` for LSX intrinsics.
- `hevcdsp_lsx.h` for DSP/transpose/macro helpers (`DUP*`, `LSX_TRANSPOSE*`).
- HEVC constants/macros from surrounding FFmpeg build (e.g., `MAX_PB_SIZE`, `AV_INPUT_BUFFER_PADDING_SIZE`).

**Integration role**
- Architecture-specific backend for `HEVCDSPContext`-style function pointers (selected when LSX is available).
- Replaces generic C filtering paths in hot loops of decode reconstruction.
- `ff_hevc_sao_edge_filter_8_lsx` is the dispatch layer selecting direction and tail-width strategy.

**Risks / correctness sensitivities**
- Heavy pointer arithmetic around block boundaries (`src -= 1/2/4`, negative indices like `p3[-3]`): relies on caller-provided halo/padding.
- Tail and loop structure assumes HEVC-compatible block geometry; many loops process 2 or 4 rows per iteration with epilogues.
- Mixed strong/weak deblock branches are complex; regression risk is highest in mask composition (`cmp2/cmp3`, `vbitsel` selection).
- PCM/no-filter masks are inverted multiple times (`vnor`); easy to break if refactoring.
- One visible snippet anomaly: missing semicolon after a `DUP2_ARG2(...)` line in `hevc_sao_edge_filter_45degree_8width_lsx`; likely transcription issue, but worth compile-checking.

**Study notes**
- Read in this order:
  1. `ff_hevc_sao_edge_filter_8_lsx` (dispatcher shape).
  2. One direction family (`0degree`) across `4/8/16multiple` to see scaling pattern.
  3. Luma deblock horizontal path, then vertical (vertical adds transpose/load-store complexity).
- Key SIMD idiom: build edge class as `{-1,0,1}` sums, shift to `[0..4]`, then shuffle-select SAO offsets via `edge_idx` + `vshuf_b`.
- The `xori 128` + signed saturating add pattern is central for applying signed byte offsets safely on unsigned pixels.

