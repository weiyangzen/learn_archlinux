# Research: sources/gaming/wine/dlls/win32u/dibdrv/primitives.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/win32u/dibdrv/primitives.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/win32u/dibdrv/primitives.c/chunk-07ce6ceee731-00001-of-00002_research.md` |
| 2 | 262144-315826 | `Docs/researches/chunks/sources/gaming/wine/dlls/win32u/dibdrv/primitives.c/chunk-07ce6ceee731-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-07ce6ceee731-00001-of-00002`

## `sources/gaming/wine/dlls/win32u/dibdrv/primitives.c` (CHUNK 1/2, bytes 0-262144)

### Purpose
Implements core software raster primitives for Wine’s DIB driver across multiple pixel formats (32/24/16/8/4/1 bpp): ROP-based fills/lines/copies, pattern fills, format conversion, alpha blending, gradient fills, monochrome mask expansion, and glyph/subpixel text rendering.

### Important symbols and configuration
- **Pixel addressing/helpers**
  - `get_pixel_ptr_{32,24,24_dword,16,8,4,1}` for depth-specific pointer math.
  - Bit/nibble masks: `pixel_masks_4`, `pixel_masks_1`, `edge_masks_1`.
- **ROP infrastructure**
  - Macros: `ROPS_WITHOUT_COPY`, `ROPS_ALL`, `FILTER_DIBINDEX`.
  - Per-pixel ops: `do_rop_*`, `do_rop_codes_*`; line helpers incl. reverse direction for overlap-safe copies.
  - `get_rop_codes()` (external) drives decomposed ROP logic.
- **Primitive families**
  - Solid fills: `solid_rects_*`, lines: `solid_line_*`.
  - Pattern fills with brush origin wrapping: `pattern_rects_*`, `calc_brush_offset`.
  - BitBlt-like copies with overlap handling: `copy_rect_*` + many 1bpp bit-alignment specializations.
  - Pixel get/set conversion helpers and color conversion (`get_field`, `put_field`, `rgb_to_pixel_*`, `pixel_to_colorref_*`).
  - Full format converters: `convert_to_{8888,32,24,555,16,8,4,1}`.
  - Alpha blend paths: `blend_rects_*` + `blend_argb*`, `blend_rgb`.
  - Gradient fill paths: `gradient_rect_*`, triangle barycentric math (`triangle_det`, `triangle_weights`), Bayer dithering.
  - Glyph rendering: grayscale AA (`draw_glyph_*`) and subpixel/gamma (`draw_subpixel_glyph_*`).
  - 1bpp mask-to-color expansion: `mask_rect_*`.
  - Pattern-mask generation: `create_rop_masks_*`; starts `create_dither_masks_8` (chunk ends mid-function).
- **Static lookup data**
  - Bayer matrices (`4x4`, `8x8`, `16x16`) for dithering.
  - `field_masks[33]` for bitfield extraction/expansion.
  - `rgb_lookup_colortable_ctx` cache (32³ reduced-RGB buckets) for palette mapping speed.

### Dependencies
- Internal headers: `ntgdi_private.h`, `dibdrv.h`; debug channel via `wine/debug.h`.
- External types/constants: `dib_info`, `RECT`, `POINT`, `TRIVERTEX`, `BLENDFUNCTION`, `RGBQUAD`, `R2_*`, `AC_SRC_ALPHA`, `GRADIENT_FILL_*`, `BI_RGB`, overlap flags.
- External helpers/symbols used in this chunk: `get_dib_color_table`, `get_rop_codes`, `edge_coord`, `funcs_8888`, `funcs_555`, plus macros like `min/max/ARRAY_SIZE`.

### Integration role
This file is the low-level CPU raster backend for win32u DIB operations. Higher-level GDI paths likely dispatch into these format-specialized routines via function tables in `dib_info->funcs` (dispatch definitions are outside this chunk).

### Risks and correctness hotspots
- High branch/bit-manipulation density in 1bpp/4bpp paths; edge masking and alignment are error-prone.
- Overlap copy correctness relies on selecting forward vs reverse loops (`OVERLAP_RIGHT/BELOW`).
- Heavy duplication across bit depths increases maintenance/regression risk.
- Palette/index handling (`FILTER_DIBINDEX`, `color_tables_match`) has subtle semantics that can differ from naive RGB conversion.
- Triangle gradient determinant uses `int` (`triangle_det`), while weights use `INT64`; large coordinate ranges may stress intermediate arithmetic.
- Chunk is partial; some setup/dispatch/completion logic is not visible (notably end of `create_dither_masks_8`).

### Study notes
- Read this file by subsystem, not top-to-bottom: ROP core -> copy/fill -> conversion -> blend/gradient -> glyph/mask.
- For bug tracing, first identify bit depth path, then check its specialized routine (many are independent).
- Verify any behavior change against 1bpp/4bpp edge cases and overlapping copy cases; these are the most fragile paths.

### Chunk 2: `chunk-07ce6ceee731-00002-of-00002`

## `sources/gaming/wine/dlls/win32u/dibdrv/primitives.c` (chunk `...00002-of-00002`)

### Purpose
This chunk implements the lower half of Wine `dibdrv` pixel primitives focused on:
- Dither-mask generation for low bit-depth targets (`4bpp`, `1bpp`).
- Horizontal scaling row kernels (`stretch_row_*`, `shrink_row_*`) across `32/24/16/8/4/1` bpp with ROP-aware compositing.
- Halftone (bilinear-style) resampling (`halftone_*`) for each output format.
- Final dispatch tables (`funcs_*`) wiring per-format primitive implementations.

### Important symbols and configuration
- `create_dither_masks_4`, `create_dither_masks_1`: build 8x8 Bayer-thresholded AND/XOR masks; assume `dib->width == 8` and `dib->height == 8`.
- `mapping[27]` in `create_dither_masks_4`: hardcoded RGB quantization mapping to default 16-color table indices.
- `rop_codes_from_stretch_mode`: maps `STRETCH_*` mode to `R2_COPYPEN`/`R2_MERGEPEN`/`R2_MASKPEN`.
- `stretch_row_*` vs `shrink_row_*`: error-accumulator stepping (`err_start`, `err_add_1`, `err_add_2`, `src_inc`, `dst_inc`) for non-integer scaling.
- `keep_dst`: controls whether non-copy modes initialize/accumulate into existing destination pixels.
- `calc_halftone_params`: computes clipped src/dst rects, mirroring, and 32.32 fixed-point increments.
- `linear_interpolate`, `bilinear_interpolate`, `clamp`, `clamp64`: core interpolation helpers.
- `halftone_*`: format-specific neighbor fetch + interpolation + destination encode.
- `funcs_8888`, `funcs_32`, `funcs_24`, `funcs_555`, `funcs_16`, `funcs_8`, `funcs_4`, `funcs_1`, `funcs_null`: per-bit-depth vtable registration of all primitives.

### Dependencies
- Internal helpers/types used but defined elsewhere: `dib_info`, `bitblt_coords`, `primitive_funcs`, `get_pixel_ptr_*`, `get_rop_codes`, `do_rop_codes_*`, `do_rop_codes_mask_8`, `do_rop_mask_8`, `rgb_to_pixel_*`, `pixel_masks_1`, `bayer_8x8`, `get_dib_color_table`, `get_field`, `rgb_to_pixel_masks`, `rgb_to_pixel_colortable`, `rgb_to_pixel_mono`, `FILTER_DIBINDEX`.
- Windows/Wine constants and types: `COLORREF`, `RGBQUAD`, `RECT`, `POINT`, `R2_*`, `STRETCH_*`.

### Integration role
- This is the backend execution layer for format-specific raster ops.
- Higher-level blit/stretch paths can stay generic by selecting the relevant `funcs_*` table for destination format.
- Halftone/stretcher kernels provide scaling behavior consistency across many pixel encodings, including palettized and packed formats.

### Risks and edge cases
- Heavy bit-level packing logic in `4bpp/1bpp` stretch/shrink/halftone paths is error-prone (nibble/bit addressing, byte-crossing increments).
- `create_dither_masks_*` assumes exactly 8x8 masks; misuse outside that contract would be invalid.
- Non-copy shrink paths depend on correct `new_pix` initialization semantics; subtle bugs can appear when `keep_dst` and scan merge modes interact.
- Palettized halftone paths fall back to black when color table is absent (`r=g=b=0`), which may be surprising but deterministic.
- `FIXME` in `*_null` functions indicates unsupported bit counts still route to no-op/log path.

### Study notes
- Read this chunk alongside the first half of `primitives.c` to connect helper definitions and upstream callers.
- For understanding behavior, trace one full pipeline per format: `create_rop_masks_*` + `stretch/shrink` + `halftone` + `funcs_*` dispatch selection.
- Validate mental model with packed formats first (`4bpp`, `1bpp`), since they encode most of the tricky pointer/mask arithmetic.
