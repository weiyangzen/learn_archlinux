# Research: sources/multimedia/ffmpeg/libswscale/yuv2rgb.c

Source group: `group-023614-06da5f06c904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libswscale/yuv2rgb.c`

### Purpose
Implements FFmpeg `libswscale` software fallback for YUV→RGB conversion, including:
- Colorspace coefficient selection (`ff_yuv2rgb_coeffs`, `sws_getCoefficients`).
- Table-driven pixel conversion kernels for many destination formats (1/4/8/12/15/16/24/30/32/48/64 bpp, planar GBRP, alpha variants).
- Runtime function selection (`ff_yuv2rgb_get_func_ptr`) with arch-optimized hooks first, then C fallback.
- Initialization of lookup tables and fixed-point coefficients (`ff_yuv2rgb_c_init_tables`).

### Important symbols / configuration
- `ff_yuv2rgb_coeffs[11][4]`: per-colorspace YCbCr→RGB constants `{crv,cbu,cgu,cgv}`.
- `sws_getCoefficients(int colorspace)`: validates index and maps invalid / YCgCo to default.
- Macro framework:
- `YUV2RGBFUNC`, `YUV420FUNC`, `YUV422FUNC`, `*_DITHER` generate many concrete converters.
- `PUTRGB*`/`PUTBGR*`/`PUTGBRP` define packing behavior per output format.
- `ff_yuv2rgb_get_func_ptr(SwsInternal *c)`:
- tries `ff_yuv2rgb_init_{ppc,x86,loongarch,aarch64}` by `ARCH_*`.
- emits warning when no accelerated path, then switches on `src_format`/`dst_format`.
- `ff_yuv2rgb_c_init_tables(...)`:
- applies range, brightness, contrast, saturation in fixed-point.
- fills `c->table_rV`, `c->table_gU`, `c->table_gV`, `c->table_bU`, and `c->yuvTable`.
- handles endian-specific table byte-swapping (`isNotNe`, `av_bswap16/32`).
- controlled by `CONFIG_SWSCALE_ALPHA`, `HAVE_BIGENDIAN`, pixel-format predicates (`isALPHA`, `isPlanar`).

### Dependencies
- Internal FFmpeg APIs/types:
- `SwsInternal`, `SwsFunc`, pixel-format enums/macros from `swscale_internal.h`, `swscale.h`, `pixdesc.h`.
- Utility functions/macros from `libavutil`: `av_malloc`, `av_freep`, `av_clip_*`, `av_log`, `av_get_pix_fmt_name`, `av_bswap*`.
- Global dither matrices: `ff_dither_*`.
- Compile-time config: `config.h` (`ARCH_*`, `CONFIG_SWSCALE_ALPHA`, endianness flags).

### Integration role
- Central C implementation for swscale colorspace conversion when SIMD/arch backends are unavailable or unsupported for a format pair.
- Also provides shared coefficient/table initialization used by conversion paths.
- Dispatch logic ties source/destination pixel formats to exact kernel function pointer used by higher-level swscale pipeline.

### Risks / edge cases
- Heavy macro metaprogramming: hard to audit control flow and per-format correctness.
- Pointer-table arithmetic with headroom offsets is performance-oriented but fragile if constants/strides change.
- Subtle format-dependent alpha/endian handling (`RGB32_1/BGR32_1`, `AV_PIX_FMT_NE`) can cause channel/order regressions.
- Function dispatch is format-switch based; unsupported combinations return `NULL` (caller must handle).
- Dithered low-bpp paths have specialized packing behavior that is easy to break during refactors.

### Study notes
- Read in this order for comprehension:
1. `ff_yuv2rgb_get_func_ptr` (what gets selected),
2. `ff_yuv2rgb_c_init_tables` (how lookup tables are prepared),
3. macro templates (`YUV2RGBFUNC` + `PUT*`) to map generated kernels.
- Treat macros as a code generator: expand one concrete function mentally (e.g., `yuv2rgb_c_24_rgb`) to verify indexing/stride behavior.
- For debugging color issues, inspect:
- selected `inv_table`/colorspace,
- `fullRange` and contrast/saturation scaling,
- destination endian/channel bases (`rbase/gbase/bbase/abase`).

