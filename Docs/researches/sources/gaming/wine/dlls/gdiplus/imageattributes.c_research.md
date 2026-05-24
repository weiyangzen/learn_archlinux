# Research: sources/gaming/wine/dlls/gdiplus/imageattributes.c

Source group: `group-018853-a95c78e24061`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/gdiplus/image.c`

**Purpose**
- Core GDI+ image implementation for Wine: bitmap pixel access/conversion, lock/unlock semantics, image loading/saving, codec dispatch, metadata/property handling, frame selection, palette management, thumbnail/histogram utilities, and effect/image stubs.

**Important symbols / configuration**
- `pixel_formats[]`: central WIC↔GDI+ pixel format mapping plus fallback palette type.
- `convert_pixels(...)`: large conversion matrix across indexed/RGB/ARGB/PARGB/48/64bpp formats.
- Locking path: `GdipBitmapLockBits` / `GdipBitmapUnlockBits` with full-bitmap lock model and optional conversion buffer.
- Decoder/encoder WIC helpers: `initialize_decoder_wic`, `decode_frame_wic`, `initialize_encoder_wic`, `encode_frame_wic`, `terminate_encoder_wic`.
- Codec registry: `codecs[]` (`BMP/JPEG/GIF/TIFF/EMF/WMF/PNG/ICO`) with signatures, format GUIDs, encode/decode/select callbacks.
- Metadata readers:
  - GIF: `gif_metadata_reader`, frame delay/loop/background/palette/transparent index extraction.
  - PNG: `png_metadata_reader`, text/gamma/chromaticity/time/histogram/unit tags.
- Frame activation:
  - Generic WIC replacement: `select_frame_wic`.
  - GIF compositing path: `select_frame_gif` + disposal handling.
- Stubs/not implemented: effect-apply APIs, some property APIs, format conversion API, several image-attribute-like controls.

**Dependencies**
- Heavy COM/WIC usage: `IWICImagingFactory`, `IWICBitmapDecoder`, `IWICBitmapFrameDecode`, metadata interfaces.
- Win32 GDI objects/APIs: `HBITMAP`, `HICON`, `CreateDIBSection`, `GetDIBits`, metafile APIs.
- Internal gdiplus/private helpers: image lock/unlock, status conversion, graphics creation, units conversion, encoder lifecycle.

**Integration role**
- Acts as the backbone for image IO and pixel manipulation used by higher-level draw APIs.
- Bridges file/stream formats and in-memory `GpImage`/`GpBitmap` models.
- Preserves/exports metadata into GDI+ `PropertyItem` model from WIC metadata trees.

**Risks / edge cases**
- Many paths return `NotImplemented` or placeholders (feature parity gaps).
- Conversion is mostly per-pixel loops; expensive for large images and repeated transforms.
- Indexed palette matching uses brute-force nearest search (`get_palette_index`) with quality/perf tradeoff.
- LockBits warns on bit offsets not byte-aligned; some packed-format sub-rect cases are fragile.
- Format coercions (especially premultiplied alpha and 48/64bpp downsampling to 8-bit channels) can lose fidelity.
- GIF frame disposal/compositing logic is complex and easy to regress; background/transparent handling is format-sensitive.

**Study notes**
- Read in this order: codec detection (`get_decoder_info`) → decode path (`decode_image_*`/`decode_frame_wic`) → lock/convert (`GdipBitmapLockBits` + `convert_pixels`) → encode path (`encode_image_wic`).
- For bugs in animated GIF/PNG metadata behavior, focus first on `gif_metadata_reader`, `select_frame_gif`, and `png_metadata_reader`.
- For color mismatches, inspect `getpixel_*`/`setpixel_*` pairs and PARGB conversion routines.

---

## FILE: `sources/gaming/wine/dlls/gdiplus/imageattributes.c`

**Purpose**
- Implements `GpImageAttributes` lifecycle and mutable color-adjust state (color keys, color matrix, gamma, remap table, wrap mode, no-op flags), plus palette adjustment entrypoint.

**Important symbols / configuration**
- `is_valid_ColorAdjustType(...)`: guard for per-category adjustment slots.
- `GdipCloneImageAttributes`: deep-copies remap tables, then struct copy.
- `GdipSetImageAttributesColorMatrix`, `...ColorKeys`, `...Gamma`, `...RemapTable`, `...WrapMode`, `...NoOp`.
- `GdipResetImageAttributes`: resets one `ColorAdjustType` bucket to identity-ish state.
- `GdipGetImageAttributesAdjustedPalette`: calls `apply_image_attributes(...)` over palette entries.
- Several APIs are stubs returning `NotImplemented` (cached background, output channel/profile, threshold, to-identity).

**Dependencies**
- Internal struct layout from `gdiplus_private.h` (`GpImageAttributes`, remap tables, matrix slots).
- Internal pixel adjustment routine `apply_image_attributes(...)`.

**Integration role**
- Captures rendering-time color adjustments that drawing code can apply to source pixels or palettes.

**Risks / edge cases**
- Partial implementation surface: callers may see API success in some setters but no effect where draw pipeline paths don’t consume all flags.
- `GdipSetImageAttributesNoOp` lacks null `imageAttr` check before dereference (potential crash path).
- Clone path relies on structure assignment plus manual table ownership; correct but sensitive to future struct changes.

**Study notes**
- Cross-check where `apply_image_attributes` is consumed in draw pipelines; this file mostly stores policy/state.
- Treat `NotImplemented` methods as compatibility hotspots for app behavior differences.

---

## FILE: `sources/gaming/wine/dlls/gdiplus/matrix.c`

**Purpose**
- Implements 2D affine matrix operations for GDI+: create/clone/delete, invert, multiply, rotate/scale/shear/translate, point/vector transform, and identity/equality checks.

**Important symbols / configuration**
- Internal representation: 6-element affine matrix (`m11 m12 m21 m22 dx dy`).
- `matrix_multiply(...)`: core composition helper used by prepend/append operations.
- `GdipInvertMatrix`: optimized branch for pure scale+translate; general determinant-based inversion otherwise.
- Transform APIs:
  - Position transform: `GdipTransformMatrixPoints`, `...PointsI`.
  - Vector transform (no translation): `GdipVectorTransformMatrixPoints`, `...PointsI`.
- `GdipScaleMatrix` and `GdipTranslateMatrix` explicitly encode prepend vs append semantics.

**Dependencies**
- `math.h` trig functions (`cos`, `sin`) and internal helpers (`deg2rad`, `gdip_round`, debug printers).

**Integration role**
- Fundamental geometry primitive used by drawing, brushes, path transforms, and image operations needing affine transforms.

**Risks / edge cases**
- Equality uses raw `memcmp` (exact float bitwise compare): no tolerance, so numerically equivalent matrices may compare unequal.
- Invertibility threshold (`fabs(det) >= 1e-5`) is heuristic and can reject near-singular but invertible matrices.
- Integer transform wrappers allocate temp arrays and only validate `count`; null pointers are deferred to inner call.

**Study notes**
- Validate prepend/append expectations carefully when debugging layout/transforms.
- For precision-related issues, audit float exact comparisons (`GdipIsMatrixEqual`) and determinant threshold behavior.

