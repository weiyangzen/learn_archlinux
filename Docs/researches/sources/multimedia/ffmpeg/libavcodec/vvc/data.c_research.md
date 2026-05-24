# Research: sources/multimedia/ffmpeg/libavcodec/vvc/data.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/vvc/data.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/vvc/data.c/chunk-2c6f7e3194f5-00001-of-00002_research.md` |
| 2 | 262144-383858 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/vvc/data.c/chunk-2c6f7e3194f5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2c6f7e3194f5-00001-of-00002`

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

### Chunk 2: `chunk-2c6f7e3194f5-00002-of-00002`

## `sources/multimedia/ffmpeg/libavcodec/vvc/data.c` (chunk `2c6f7e3194f5-00002-of-00002`)

- **Purpose (from visible chunk):** this region is almost entirely large, static numeric lookup-table data (dense integer arrays), not executable logic.
- **Observed structure:** repeated long rows of small integers, mostly in range `0..8`, with strong patterns:
  - long plateaus of `8`
  - ramps like `0,1,2,3,...,7,8`
  - shifted/diagonal-like repetitions across successive rows
  - some blocks with all-`0`/all-`8` behavior
- **Important symbols/configuration:** symbol names are not visible in this partial chunk, but the shape strongly indicates one or more multidimensional `const` tables used by VVC codec math/decision paths.
- **Dependencies:** no runtime dependency in this segment beyond C static data initialization; functional dependency is on consumers elsewhere in VVC decode code that index these tables.
- **Integration role:** likely provides precomputed bounded metrics/penalties/offset classes (or similar codec decision helpers) to avoid runtime computation in hot loops.
- **Risks:**
  - index-bound correctness is critical; any caller mismatch can silently produce wrong decode behavior.
  - table corruption/reformatting errors are hard to detect by review because of size/pattern density.
  - high maintenance cost: intent is opaque without nearby comments/spec references.
  - cache footprint can matter if many such tables are accessed in tight paths.
- **Study notes:**
  - inspect lines just before this chunk to capture exact symbol declarations and dimensions.
  - map each table symbol to all references in `libavcodec/vvc/*` to recover semantic meaning.
  - verify whether values are spec-derived constants (then cross-check against VVC spec tables) versus generated approximations.
  - if touching this area, prefer regenerating from a script/source-of-truth rather than manual edits.
