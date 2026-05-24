## CHUNK Notes — `sources/gaming/wine/dlls/dwrite/tests/font.c` (bytes 0–262144)

### Purpose
This chunk is the first half of a large Wine DirectWrite conformance test file. It validates font-related behavior against native Windows semantics, covering object lifetime, API contracts, font table parsing, GDI interop, glyph metrics, Unicode coverage, rendering analysis, and custom loader/collection plumbing.

### Important Symbols / Configuration
- OpenType table tags/constants: `MS_CMAP_TAG`, `MS_OS2_TAG`, `MS_HEAD_TAG`, `MS_HHEA_TAG`, `MS_POST_TAG`, `MS_VDMX_TAG`, `MS_GASP_TAG`, etc.
- Endian helpers: `GET_BE_WORD/DWORD`, `GET_LE_WORD/DWORD`.
- Test infra macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `EXPECT_REF`, `EXPECT_REF_BROKEN`.
- Core helpers:
  - Factory/font setup: `create_factory()`, `create_fontface()`, `get_font()`, `get_tahoma_instance()`.
  - Temp/resource font plumbing: `create_testfontfile()`, `DELETE_FONTFILE`.
  - Metrics derivation from raw tables: `get_expected_font_metrics()`, `check_font_metrics()`.
  - CMAP parsing: `opentype_cmap_get_unicode_ranges()`, `fontface_get_expected_unicode_ranges()`.
- Custom COM test doubles:
  - `IDWriteFontFileEnumerator`, `IDWriteFontCollectionLoader`, `IDWriteFontFileLoader`, `IDWriteFontFileStream` implementations for controlled behavior.
  - `ID2D1SimplifiedGeometrySink` test sinks to validate `GetGlyphRunOutline()` call patterns.

### Dependencies
- Windows/Win32: GDI (`HDC`, `LOGFONT`, `GetOutlineTextMetricsW`, etc.), resources (`FindResource`, `LoadResource`), file APIs.
- DirectWrite multi-version interfaces (`IDWriteFactory` through `IDWriteFactory6`, `IDWriteFontFace1/3/5`, `IDWriteFontCollection1/2/3`, etc.).
- D2D geometry sink interfaces for outline callbacks.
- Wine test framework (`ok`, `win_skip`, `todo_wine`, `broken`, `winetest_push_context`).

### Integration Role
- Acts as high-coverage behavioral spec for Wine’s `dwrite` implementation.
- Exercises both system fonts and a deterministic embedded test font (`wine_test_font.ttf` from resource ID `1`).
- Encodes Windows-version compatibility deltas via `broken(...)`, `todo_wine`, conditional interface probing, and skip paths.

### Risks / Fragility Areas
- Environment sensitivity:
  - Depends on installed fonts (`Tahoma`, optionally `Arial`) and locale behavior.
  - Many branches vary by OS/version (Vista/Win7/Win8/Win10+) and interface availability.
- Resource/lifetime complexity:
  - Heavy COM refcount assertions; leaks or caching differences can break tests.
- Binary parsing assumptions:
  - Manual OpenType parsing (`cmap`, `VDMX`, `gasp`, `OS/2`, etc.) must stay endian-safe and bounds-safe.
- Potentially brittle geometric/metric tolerances:
  - Uses exact and near-exact expectations for glyph bounds/advances with some allowed drift.

### Study Notes
- This file is a good reference for expected DirectWrite semantics around:
  - Font face reuse/caching behavior.
  - System vs custom font collections/loaders.
  - GDI interop conversions (`ConvertFontToLOGFONT`, `CreateFontFaceFromHdc`).
  - Unicode range extraction logic from CMAP format 4/12.
  - GDI-compatible metrics/advances and VDMX/gasp influence.
- The chunk ends mid-function (`get_expected_gridfit_mode` context), so rendering-mode/grid-fit heuristics continue in chunk 2.
