# Research: sources/gaming/wine/dlls/windowscodecs/tests/propertybag.c

Source group: `group-019715-d9306f09a032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windowscodecs/tests/ddsformat.c`
- **Purpose:** End-to-end conformance tests for WIC DDS decoder/encoder behavior across many DDS variants (uncompressed, BC1/2/3, mipmaps, cube/volume/array, DX10 header, malformed/truncated inputs).
- **Important symbols/config:** Large `test_data[]` table drives expectations (`init_hr`, frame count, block size, pixel format GUID, `WICDdsParameters`); helpers like `create_stream()`, `create_decoder()`, `create_and_init_encoder()`, `decode_block()`; format constants (`BLOCK_WIDTH/HEIGHT`, BC format list).
- **Dependencies:** COM/WIC interfaces (`IWICBitmapDecoder`, `IWICDdsDecoder`, `IWICDdsFrameDecode`, `IWICBitmapEncoder`, `IWICDdsEncoder`), DXGI format enums, Wine test macros (`ok`, `todo_wine`, `win_skip`).
- **Integration role:** Validates Wine’s DDS codec API/state/error parity with Windows (init state, `CopyBlocks`/`CopyPixels` validation, frame sequencing, encoder parameter handling, pixel format negotiation).
- **Risks/quirks:** Test logic uses raw casts from byte buffers to `WORD`/`DWORD` (endianness/alignment assumptions); multiple `todo_wine` expectations indicate known divergence; manual block-offset math is complex and fragile.
- **Study notes:** Frame-index-to-(array/mip/depth slice) mapping and BC decode reference path (`decode_block`) are the key logic to understand before changing DDS codec internals.

## `sources/gaming/wine/dlls/windowscodecs/tests/gifformat.c`
- **Purpose:** Verifies GIF decoder behavior for global/local/no palette, transparency index handling per frame, frame dimensions, and truncated/missing trailer tolerance.
- **Important symbols/config:** Synthetic GIF byte arrays (`gif_global_palette*`, `gif_local_palette`, `gif_no_palette`, `gif_frame_sizes`, trailer variants); `create_decoder()` + per-scenario test functions.
- **Dependencies:** `IWICImagingFactory`, `IWICBitmapDecoder`, `IWICBitmapFrameDecode`, `IWICPalette`; memory stream via `CreateStreamOnHGlobal`; optional `WICCreateImagingFactory_Proxy` path without COM init.
- **Integration role:** Locks down palette/transparency semantics and compatibility behavior used by GIF playback/rendering code paths.
- **Risks/quirks:** Uses `broken(...)` for XP differences; decoder accepts some malformed/truncated data by design (important for compatibility, but easy to regress).
- **Study notes:** Transparent index is frame-dependent (GCE-driven), so palette alpha expectations change after switching active frame.

## `sources/gaming/wine/dlls/windowscodecs/tests/icoformat.c`
- **Purpose:** Tests ICO decoder initialization/validation on crafted icon data, including malformed directory/header fields and short streams.
- **Important symbols/config:** Packed structs (`ICONHEADER`, `ICONDIRENTRY`, `test_ico`) and baseline fixture `ico_1`; core harness `test_ico_data_()` plus `test_decoder()` mutations.
- **Dependencies:** `CLSID_WICIcoDecoder`, WIC stream/decoder/frame interfaces, COM apartment initialization.
- **Integration role:** Guards parser robustness for ICO container metadata and frame access (count, bounds, thumbnail availability).
- **Risks/quirks:** Several checks are marked `todo_wine` (header-field validation differences); test data is tightly layout-dependent (`#pragma pack(1)`).
- **Study notes:** Distinguish structural container validity from bitmap payload validity; some mismatched size metadata is tolerated while offset/size out-of-range is hard-fail.

## `sources/gaming/wine/dlls/windowscodecs/tests/info.c`
- **Purpose:** Verifies WIC component metadata/introspection APIs (decoder/encoder info, pixel format info, metadata reader info, interface graph, component enumeration, cache behavior).
- **Important symbols/config:** `metadata_handlers[]`; helpers `get_component_info()`, `is_pixelformat()`, `run_child_test()`; test groups for decoder/encoder info, reader patterns, `IWICPixelFormatInfo2`, enumerator, cold-cache child path.
- **Dependencies:** Broad WIC COM surface (`IWICComponentInfo`, `IWICBitmapDecoderInfo`, `IWICBitmapEncoderInfo`, `IWICMetadataReaderInfo`, `IWICImagingFactory2`, `IWICComponentFactory`, `IEnumUnknown`), process/thread APIs.
- **Integration role:** Ensures registry-backed component metadata and COM identity/caching semantics match Windows expectations across threads/processes.
- **Risks/quirks:** Contains platform-specific `broken(...)` and `todo_wine`; some tests assume pointer identity reuse from cache.
- **Study notes:** This file is central for diagnosing “component registration/info” regressions rather than pixel decode issues.

## `sources/gaming/wine/dlls/windowscodecs/tests/jpegformat.c`
- **Purpose:** Regression-style test for Adobe CMYK JPEG decode correctness (size, frame count, pixel format, pixel bytes, repeated `CopyPixels` stability).
- **Important symbols/config:** Embedded `jpeg_adobe_cmyk_1x5`; expected output buffers for 32bpp CMYK path and legacy 24bpp fallback.
- **Dependencies:** `CLSID_WICJpegDecoder`, `IWICBitmapDecoder`/`FrameDecode`, `IWICImagingFactory`, `IWICPalette`, HGLOBAL stream creation.
- **Integration role:** Protects CMYK handling and statefulness behavior in JPEG decoder (especially non-RGB source data).
- **Risks/quirks:** Allows old Windows behavior via `broken(...)`; single tiny fixture limits coverage breadth.
- **Study notes:** Repeated `CopyPixels` checks are important: they catch decoder state corruption between calls.

## `sources/gaming/wine/dlls/windowscodecs/tests/palette.c`
- **Purpose:** Comprehensive tests for `IWICPalette` (custom/init/copy, predefined palettes, alpha/gray/BW classification, bitmap-derived palettes).
- **Important symbols/config:** `test_custom_palette()`, `test_predefined_palette()`, `test_palette_from_bitmap()`; generator helpers for exact halftone/gray palette expectations.
- **Dependencies:** `IWICImagingFactory`, `IWICPalette`, `IWICBitmap`; heap memory and in-memory bitmap creation.
- **Integration role:** Defines expected palette math/data used by indexed pixel format workflows and encoder/decoder palette exchange.
- **Risks/quirks:** Strict byte-for-byte expected palette tables can be sensitive to implementation strategy; XP compatibility exceptions appear in a few assertions.
- **Study notes:** Predefined halftone generation functions document the expected canonical palette ordering.

## `sources/gaming/wine/dlls/windowscodecs/tests/pngformat.c`
- **Purpose:** Tests PNG decoder behavior for ICC color contexts, palette+tRNS handling, grayscale+tRNS conversions, color-type/bit-depth mapping matrix, and large ancillary chunk tolerance.
- **Important symbols/config:** Fixtures (`png_no_color_profile`, `png_color_profile`, `png_PLTE_tRNS`, `png_gray_tRNS`, `png_1x1_data`, 8MiB `tEXt` pieces); helpers `create_decoder()`, `is_valid_png_type_depth()`, `test_color_formats()`.
- **Dependencies:** WIC decoder/frame/palette/color-context interfaces, `SHCreateMemStream` (`shlwapi`), filesystem temp file APIs for profile round-trip.
- **Integration role:** Validates both parsing and metadata surfaces (profiles/palettes) plus format negotiation behavior under chunk combinations.
- **Risks/quirks:** Uses chunk-ID mutation (`tEXt`) as a test trick; libpng/Wine behavioral differences captured with `todo_wine`; strict expectations around tRNS-driven indexed formats.
- **Study notes:** `test_color_formats()` is the key compatibility matrix for PNG type/depth to WIC pixel format mapping.

## `sources/gaming/wine/dlls/windowscodecs/tests/propertybag.c`
- **Purpose:** Verifies WIC encoder property bag (`IPropertyBag2`) behavior: count, metadata info, read/write semantics, type enforcement, and partial-failure behavior.
- **Important symbols/config:** Named properties (`Property1`, `Property2`, invalid key), helper tests for `CountProperties`, `GetPropertyInfo`, `Read`, `Write`; creation via `IWICComponentFactory_CreateEncoderPropertyBag`.
- **Dependencies:** `IWICComponentFactory`, `IPropertyBag2`, `PROPBAG2`, `VARIANT`, WIC SDK headers.
- **Integration role:** Guards encoder configuration plumbing used by higher-level codec setup paths.
- **Risks/quirks:** Read semantics intentionally stop/partially update on unknown keys (`E_FAIL` with mixed item status), which can surprise callers if not handled.
- **Study notes:** Type mismatch handling (`WINCODEC_ERR_PROPERTYUNEXPECTEDTYPE`) is a core contract and should remain stable across codecs.

