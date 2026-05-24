# Research: sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_uniw_msa.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_uniw_msa.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_uniw_msa.c/chunk-85fd869104a6-00001-of-00002_research.md` |
| 2 | 262144-287850 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_uniw_msa.c/chunk-85fd869104a6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-85fd869104a6-00001-of-00002`

## `sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_uniw_msa.c` (chunk 1/2)

### Purpose
Implements MIPS MSA-optimized HEVC **unidirectional weighted motion compensation** kernels. This chunk covers many width/tap/direction specializations for copy, horizontal, vertical, and horizontal+vertical filtering.

### Important symbols / configuration
- `ff_hevc_mask_arr` (aligned 64B): byte-shuffle masks used to build sliding tap windows for 4/6/8/12/... width paths.
- Core helper macros:
  - `HEVC_UNIW_RND_CLIP2_MAX_SATU_H` / `...4...`: apply weight, rounding shift, offset add, clamp to `[0,255]`.
  - `HEVC_FILT_8TAP_4W_SH`: vectorized 8-tap dot-product on 4-wide lanes.
- Naming pattern:
  - `hevc_[copy|hz|vt|hv]_uniwgt_[8t|4t]_[width/shape]_msa`
  - `8t` paths correspond to luma-style filters; `4t` to chroma-style filters (inferred from HEVC tap conventions).
- Fixed-point behavior is consistent: intermediate left-shifts (`<< 6` in copy paths), weighted multiply, `SRAR` rounding, offset, clipping.

### Dependencies
- Headers:
  - `libavutil/mips/generic_macros_msa.h`
  - `libavcodec/mips/hevcdsp_mips.h`
  - `libavcodec/mips/hevc_macros_msa.h`
- Heavy reliance on MSA intrinsics (`__msa_*`) plus FFmpeg MSA helper macros (`LD_*`, `ST_*`, `VSHF_*`, `PCKEV_*`, etc.).
- Assumes caller provides valid border-extended source when code does `src -= 1`, `src -= 3`, or `src -= 3*src_stride`.

### Integration role
This file is a low-level DSP backend slice for HEVC decode on MIPS+MSA. These static kernels are intended to be wired into HEVC DSP function tables (likely elsewhere in file/chunk 2). Width-specific functions reduce branching in hot decode loops.

### Risks / gotchas
- **Boundary safety depends on caller**: pointer rewinds before loads require padded/extended reference samples.
- **Strong coupling to allowed block sizes/heights**: several routines use hardcoded loop counts or specialized tails (e.g., `res` handling), so wrong dispatcher mapping can miscompute.
- **Maintenance risk**: many near-duplicate width variants; bug fixes must be propagated carefully.
- **Portability risk**: MSA-only intrinsics/macros; not portable without scalar/SIMD fallbacks.

### Study notes
- Start by tracing one family end-to-end: `copy -> hz 8t -> vt 8t -> hv 8t`, then `4t` equivalents.
- Build a quick map of width coverage (4/6/8/12/16/24/32/48/64) and which functions are wrappers vs real kernels.
- The chunk ends mid-function (`hevc_hv_uniwgt_4t_8multx4mult_msa`), so registration/dispatch details are likely in chunk 2.

### Chunk 2: `chunk-85fd869104a6-00002-of-00002`

## `sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_uniw_msa.c` (chunk `...00002-of-00002`)

### Purpose
This chunk implements MIPS MSA-optimized HEVC **unidirectional weighted motion compensation** paths, especially HV (horizontal+vertical) filtering for 4-tap (epel) and wrapper/export functions for many block widths.

### Important Symbols and Configuration
- `hevc_hv_uniwgt_4t_8w_msa`, `...12w...`, `...16w...`, `...24w...`, `...32w...`
  - Width-specialized HV kernels.
  - Use 4-tap filters in X/Y, then weighted post-processing (`weight`, `offset`, `rnd_val`).
- Internal helpers invoked:
  - `hevc_hv_uniwgt_4t_8x2_msa`, `8x6`, `8multx4_msa`, `8multx4mult_msa` (dispatch based on height/width packing).
- Macro-generated public entry points:
  - `UNIWGT_MC_COPY(WIDTH)` -> `ff_hevc_put_hevc_uni_w_pel_pixels{W}_8_msa`
  - `UNI_W_MC(...)` -> horizontal/vertical qpel+epel functions
  - `UNI_W_MC_HV(...)` -> HV qpel+epel functions
- Runtime config math:
  - `shift = denom + 14 - 8` (i.e., `denom + 6`) passed as rounding/shift control.
  - `filter_x = ff_hevc_{qpel|epel}_filters[mx]`, `filter_y = ...[my]`.

### Dependencies
- HEVC filter tables:
  - `ff_hevc_qpel_filters`, `ff_hevc_epel_filters`
- MSA shuffle mask table:
  - `ff_hevc_mask_arr`
- MSA vector intrinsics/macros:
  - Load/shuffle/pack/store and filter ops (`LD_SB*`, `VSHF_*`, `HEVC_FILT_4TAP*`, `SRA_*`, `MUL2`, `SRAR_*`, `CLIP_*`, `PCKEV_*`, `ST_*`).
- Relies on earlier file-local helper kernels (not fully shown in this chunk).

### Integration Role
- Provides the concrete exported symbols (`ff_hevc_put_hevc_uni_w_*_msa`) that HEVC DSP initialization can bind on MIPS/MSA targets.
- Bridges codec-level motion-comp params (`mx/my`, `denom`, `weight`, `offset`) to low-level SIMD kernels.

### Risks / Edge Cases
- Height handling is selective in some wrappers (`8w` explicitly handles `2/4/6` and multiples of 4); unexpected heights depend on caller guarantees.
- Pointer biasing (`src -= (src_stride + 1)`) and heavy lane shuffling require strict border/padding assumptions from MC framework.
- `mx/my` index validity is assumed; bad indices could select invalid filters.
- Numerical correctness depends on exact shift/round/clip ordering; small refactors can break bit-exact decoding.

### Study Notes
- Dataflow pattern is: horizontal tap filter -> vertical tap filter -> arithmetic shift -> apply weight -> rounding shift -> add offset -> clip to 8-bit.
- Width-specific kernels combine an 8-wide core plus tail handling (notably in `12w` path).
- Macro expansion is central: most externally visible API surface is generated, not handwritten.
