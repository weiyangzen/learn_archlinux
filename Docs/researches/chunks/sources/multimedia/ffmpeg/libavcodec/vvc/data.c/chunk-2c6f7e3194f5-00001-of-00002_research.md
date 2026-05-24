## `sources/multimedia/ffmpeg/libavcodec/vvc/data.c` (CHUNK: bytes 0-262144)

### Purpose
This chunk is a large static-data module for VVC in FFmpeg: it defines normative lookup tables and fixed transform/filter coefficients used by VVC decoding tools (scan order, transforms, prediction, interpolation, ALF, GPM, etc.), plus a small selector function (`ff_vvc_get_mip_matrix`).

### Important Symbols / Configuration
- `ff_vvc_diag_scan_x`, `ff_vvc_diag_scan_y`: diagonal scan coordinate LUTs for multiple block sizes.
- `ff_vvc_scaling_pred_8`, `ff_vvc_scaling_pred_16`, `ff_vvc_scaling_list0`: default scaling-list related matrices.
- `mip_matrix_4x4/8x8/16x16` + `ff_vvc_get_mip_matrix(size_id, mode_id)`: matrix-based intra prediction coefficients and selector.
- `ff_vvc_dct8_*`, `ff_vvc_dst7_*`: transform matrices generated via macros (`DEFINE_DCT8_*`, `DEFINE_DST7_*`).
- `ff_vvc_lfnst_8x8`, `ff_vvc_lfnst_4x4`, `ff_vvc_lfnst_tr_set_index`: LFNST coefficient sets and mapping index.
- `ff_vvc_alf_fix_filt_coeff`, `ff_vvc_alf_class_to_filt_map`, `ff_vvc_alf_aps_class_to_filt_map`: ALF fixed filters and class mappings.
- `ff_vvc_inter_luma_filters`, `ff_vvc_inter_chroma_filters`, `ff_vvc_inter_luma_dmvr_filters`, `ff_vvc_intra_luma_filter`: interpolation filters (comments reference VVC spec table numbers).
- GPM tables: `ff_vvc_gpm_angle_idx`, `ff_vvc_gpm_distance_idx`, `ff_vvc_gpm_distance_lut`, `ff_vvc_gpm_angle_to_mirror`, `ff_vvc_gpm_angle_to_weights_idx`, `ff_vvc_gpm_weights_offset_x/y`, `ff_vvc_gpm_weights`.
- `ff_vvc_default_scale_m[64*64]`: writable global buffer (unlike most read-only tables).

### Dependencies
- C types: `<stdint.h>`.
- Assertion: `libavutil/avassert.h` (`av_assert0` used in `ff_vvc_get_mip_matrix`).
- Local constants/macros from `data.h` (dimension macros like `VVC_INTER_*`, `VVC_GPM_*`).

### Integration Role
- Central ROM-like data source for multiple VVC codec paths (transform, intra/inter prediction, filtering, partition blending).
- Keeps hot-path code branch-light by replacing runtime derivation with table lookups.
- `ff_vvc_get_mip_matrix` is a runtime entry point into static MIP tables.

### Risks / Review Notes
- Bounds safety depends on callers:
  - `ff_vvc_get_mip_matrix` asserts `size_id < 3` but does not assert `mode_id` range.
- Sentinel encoding nuance:
  - `#define INV -1` used in `uint8_t` table (`ff_vvc_gpm_angle_to_weights_idx`) means stored value is `255`; consumers must handle that explicitly.
- High fragility to manual edits:
  - table shape/sign errors can silently break conformance.
- Memory footprint:
  - very large static arrays increase `.rodata` size and cache pressure.
- Mixed constness:
  - `ff_vvc_default_scale_m` is mutable global; requires controlled initialization/use.

### Study Notes
- This chunk is only a partial view; tail content is truncated inside `ff_vvc_gpm_weights`.
- To understand behavior end-to-end, cross-check:
  - where each table is consumed in VVC decode pipeline,
  - `mode_id` validation at call sites,
  - initialization path for `ff_vvc_default_scale_m`,
  - handling of `255` sentinel in GPM weight-index logic.
