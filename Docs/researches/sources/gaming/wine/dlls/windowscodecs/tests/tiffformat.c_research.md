# Research: sources/gaming/wine/dlls/windowscodecs/tests/tiffformat.c

Source group: `group-019716-e8d45dc66de9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windowscodecs/tests/stream.c`

- **Purpose:** Validates `IWICStream` behavior across three backing modes: raw memory (`InitializeFromMemory`), bounded subrange (`InitializeFromIStreamRegion`), and wrapped stream (`InitializeFromIStream`). It checks API contracts, cursor semantics, bounds handling, and unsupported methods.
- **Important symbols/configuration:** `CHECK_CUR_POS` / `CHECK_CUR_POS_TODO` helpers assert stream cursor movement through `IStream_Seek(STREAM_SEEK_CUR)`; test entrypoints are `test_StreamOnMemory`, `test_StreamOnStreamRange`, `test_StreamOnIStream`, called by `START_TEST(stream)`.
- **Dependencies:** COM/WIC interfaces (`IWICImagingFactory`, `IWICStream`, `IStream`) from `wincodec.h`; Wine test harness (`ok`, `skip`, `broken`, `todo_wine_if`); OLE stream helper `CreateStreamOnHGlobal`.
- **Integration role:** Acts as conformance guard for Wine’s windowscodecs stream layer, especially return codes (`E_INVALIDARG`, `STG_E_MEDIUMFULL`, `E_NOTIMPL`, overflow HRESULTs) and whether parent/child stream positions are shared or isolated.
- **Risks/edge cases highlighted:** Many platform-variant expectations (`broken(...)`, `todo`) indicate behavioral drift across Windows versions; overlapping read/write buffers are intentionally stressed; several methods are expected as `E_NOTIMPL`, so later implementation work must update tests.
- **Study notes:** Use this as the reference for expected cursor side effects and partial-write/read semantics in each initialization mode; the difference between region stream isolation and full wrapped-stream shared position is a key behavioral distinction.

## FILE: `sources/gaming/wine/dlls/windowscodecs/tests/tiffformat.c`

- **Purpose:** Comprehensive TIFF decoder validation for WIC: frame enumeration, pixel format mapping, palette handling, resolution math, endianness, planar/interleaved layouts, alpha interpretation, and decoder capability/state behavior.
- **Important symbols/configuration:** Packed TIFF model structs (`IFD_entry`, `IFD_rational`, multiple `tiff_*_data` fixtures), endian helpers (`put_u16be`, `put_u32be`, `get_tiff_be`), mutable tag helper (`tiff_set_field`), format matrix in `test_color_formats` (`photometric`, `samples`, `bps`, `extra_samples`), and `tiff_resolution_test_data` for DPI fallback behavior.
- **Dependencies:** WIC decoder/frame/palette/component-info APIs; `winternl.h` byte-swap helpers (`RtlUshortByteSwap`, `RtlUlongByteSwap`); `math.h` (`fabs`) for tolerance comparisons; Wine test macros for cross-version allowances.
- **Integration role:** This is effectively a decoder compatibility spec for Wine’s TIFF path, including Windows-version quirks (`broken(...)`, XP-specific alternates) and expected GUID pixel formats (`GUID_WICPixelFormat*`).
- **Risks/edge cases highlighted:** Heavy reliance on packed binary layout and manual offsets (`FIELD_OFFSET`) can be fragile; cross-version behavior diverges for capability flags, fallback DPI, unsupported formats, and some pixel outputs; broad matrix increases maintenance burden when decoder internals change.
- **Study notes:** Start from `create_decoder()` and `test_color_formats()` to understand coverage breadth; then map each fixture to one decoder behavior class (palette, alpha, planar, resolution, endian). This file is the most authoritative source for expected TIFF-to-WIC format conversion outcomes in this test suite.

## FILE: `sources/gaming/wine/dlls/windowscodecs/tests/wmpformat.c`

- **Purpose:** Smoke/regression test for WIC WMP (JPEG XR) decoding from an embedded sample stream.
- **Important symbols/configuration:** Embedded `wmp_imagedata` byte blob; single test `test_decode()` verifies decoder initialization state, container GUID, frame count/size/format, repeatable `CopyPixels` output, and palette-unavailable behavior.
- **Dependencies:** `CLSID_WICWmpDecoder` and `CLSID_WICImagingFactory`; COM stream creation via `CreateStreamOnHGlobal`; Wine test framework and `broken(...)` allowance for known legacy output variance.
- **Integration role:** Ensures Wine can load and decode a representative WMP image and matches expected `32bppBGRA` output semantics, while gracefully skipping on systems without the decoder.
- **Risks/edge cases highlighted:** Test is sample-specific (single tiny image), so coverage breadth is limited; output has accepted variant (`broken_imagedata`) on some legacy platforms; decoder availability is optional.
- **Study notes:** Treat this as baseline decoder sanity rather than exhaustive format coverage; for deeper WMP validation, additional samples (different profiles/bit depths/alpha modes) would be needed.

