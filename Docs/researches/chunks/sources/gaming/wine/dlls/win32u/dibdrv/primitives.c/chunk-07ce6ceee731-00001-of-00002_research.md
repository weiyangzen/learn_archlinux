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
