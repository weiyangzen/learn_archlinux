# Research: sources/gaming/wine/dlls/windowscodecs/tests/Makefile.in

Source group: `group-019714-86cb72d9195a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windowscodecs/tests/Makefile.in`
- **Purpose:** Build manifest for the `windowscodecs` Wine test DLL.
- **Important configuration:**
  - `TESTDLL = windowscodecs.dll`
  - `IMPORTS = windowscodecs propsys oleaut32 ole32 user32 gdi32 shlwapi uuid`
  - `SOURCES` enumerates all test translation units (`bitmap.c`, `bmpformat.c`, `converter.c`, format/metadata/stream tests, etc.).
- **Dependencies:** Links tests against WIC implementation (`windowscodecs`) plus COM/OLE/UI/GDI helpers needed by test code.
- **Integration role:** Acts as the aggregation point for the full WIC test suite; adding/removing a test file here changes what runs in `windowscodecs` validation.
- **Risks:**
  - Missing a source entry silently drops coverage.
  - Import list drift can cause link/runtime failures for tests using specific COM/GDI APIs.
- **Study notes:** Use this file first to map suite breadth and locate neighboring tests beyond the three files in this work item.

## FILE: `sources/gaming/wine/dlls/windowscodecs/tests/bitmap.c`
- **Purpose:** Behavioral conformance tests for WIC bitmap primitives and related objects (bitmap, lock, clipper, scaler, flip/rotator, HBITMAP/HICON import, internal MIL interfaces).
- **Important symbols/configuration:**
  - Local COM-style test stubs: `IMILBitmapSource`, `IMILBitmap`, `IMILBitmapScaler`; custom GUID `IID_CMetaBitmapRenderTarget`.
  - Global factory: `static IWICImagingFactory *factory`.
  - Helper/state: `create_dib()`, `g_rect`, `called_CopyPixels`, test `bitmapsource` vtable for clipper/source-rect behavior.
  - Dynamically probed API: `WICCreateBitmapFromSectionEx` via `GetProcAddress`.
- **Dependencies:** Heavy use of `IWIC*` interfaces, COM init/uninit, GDI objects (`HBITMAP`, palettes, icons), Win32 file mapping/sections.
- **Integration role:** Validates core pixel buffer semantics that upstream decoders/encoders/converters depend on (locking rules, stride/buffer sizing, palette availability, resolution propagation, transform correctness).
- **Risks / compatibility edges:**
  - Many `broken(...)`, `todo_wine`, and XP/Vista conditionals; behavior intentionally version-sensitive.
  - Locking tests can hang on old platforms if unsupported paths are exercised (`can_lock_null` guards).
  - Internal MIL interface assumptions (`IID_IMIL*`) are brittle and implementation-specific.
- **Study notes:**
  - `test_createbitmap*` and `test_CreateBitmapFromMemory` establish baseline buffer/stride semantics.
  - `test_CreateBitmapFromHBITMAP/HICON` cover format mapping and palette translation edge cases.
  - `test_IMILBitmap` is key for Wine internal COM identity/refcount parity expectations.

## FILE: `sources/gaming/wine/dlls/windowscodecs/tests/bmpformat.c`
- **Purpose:** End-to-end BMP codec tests (decode variants, metadata/component info, factory creation paths, encoder behavior and accepted pixel formats).
- **Important symbols/configuration:**
  - Inline BMP fixtures: `testbmp_24bpp`, `testbmp_1bpp`, `testbmp_4bpp`, `testbmp_rle8`, `testbmp_rle4`, `testbmp_bitfields_abgr`.
  - Decoder flow checks: `Initialize`, `QueryCapability`, `GetFrame*`, `CopyPixels`, palette/query reader/thumbnail support contracts.
  - Encoder-side checks: `test_writesource_palette()`, `test_encoder_formats()`, `test_create_decoder()`.
- **Dependencies:** `CLSID_WICBmpDecoder/Encoder`, `IWICImagingFactory`, `IStream` over `HGLOBAL`, palette and frame interfaces.
- **Integration role:** Defines expected BMP interoperability boundaries for Wine WIC: supported compressions, palette handling, DPI conversion, and state machine rules (initialize/query capability ordering).
- **Risks / compatibility edges:**
  - Explicit XP exceptions (`broken(...)`, skips) indicate divergent historical behavior.
  - Hardcoded byte fixtures are easy to regress if parser logic changes (especially RLE and bitfields).
  - Assertions around unsupported ops (`WINCODEC_ERR_UNSUPPORTEDOPERATION`, `...PALETTEUNAVAILABLE`) are strict API-contract checks.
- **Study notes:**
  - Use decode tests to understand BMP header interpretation and pixel orientation handling.
  - `test_componentinfo()` is useful for WIC registration/pattern matching behavior.
  - `test_encoder_formats()` gives a compact matrix of BMP encoder format acceptance.

## FILE: `sources/gaming/wine/dlls/windowscodecs/tests/converter.c`
- **Purpose:** Large conformance matrix for WIC format conversion plus cross-codec encode/decode roundtrip validation and encoder property-bag behavior.
- **Important symbols/configuration:**
  - Core data model: `bitmap_data` (format/bpp/bits/size/resolution/alt expected data).
  - Mock source object: `BitmapTestSrc` implementing `IWICBitmapSource`.
  - Verification helpers: `compare_bitmap_data()`, `compare_bits()`, `is_indexed_format()`, `test_conversion()`.
  - Extensive golden datasets for many pixel formats (indexed, gray, BGR(A), premultiplied, half/float/high-bit-depth).
  - Encoder harness: `test_multi_encoder_impl()` with CLSID-driven paths (PNG/BMP/TIFF/JPEG/GIF), palette checks, metadata sanity checks (`check_*_format`).
  - Property-bag validation: `test_encoder_properties()` and per-encoder expected options tables (`testdata_*_props`).
- **Dependencies:** WIC converters/encoders/decoders, metadata reader (`CLSID_WICIfdMetadataReader`), `IPropertyBag2`, COM streams, and format GUID catalog from `wincodec/wincodecsdk`.
- **Integration role:** This is effectively the regression backbone for color/pixel conversion correctness and container writer compliance; it catches both algorithmic conversion bugs and API contract mismatches.
- **Risks / compatibility edges:**
  - Very high maintenance burden from massive expected-byte tables and platform conditionals.
  - Float comparisons require tolerance (`near_equal`), still susceptible to subtle numeric behavior changes.
  - Indexed conversion intentionally skips some bitwise checks due to palette optimization variability.
  - Many `todo_wine`/`broken` paths encode known gaps vs Windows behavior.
- **Study notes:**
  - Start with `test_conversion()` call list in `START_TEST(converter)` to see priority scenarios.
  - Read `test_can_convert()` for declared source/destination support matrix and known exceptions.
  - `test_multi_encoder_impl()` is the central flow for understanding WIC frame lifecycle, property bags, palette propagation, and roundtrip decode validation.

