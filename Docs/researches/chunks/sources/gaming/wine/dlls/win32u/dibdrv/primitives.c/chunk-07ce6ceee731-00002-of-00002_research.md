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
