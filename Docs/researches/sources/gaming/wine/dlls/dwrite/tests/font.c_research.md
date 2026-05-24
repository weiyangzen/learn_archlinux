# Research: sources/gaming/wine/dlls/dwrite/tests/font.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/dwrite/tests/font.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/dwrite/tests/font.c/chunk-07bcfbed91c3-00001-of-00002_research.md` |
| 2 | 262144-411053 | `Docs/researches/chunks/sources/gaming/wine/dlls/dwrite/tests/font.c/chunk-07bcfbed91c3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-07bcfbed91c3-00001-of-00002`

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

### Chunk 2: `chunk-07bcfbed91c3-00002-of-00002`

## `sources/gaming/wine/dlls/dwrite/tests/font.c` (chunk `...00002-of-00002`)

### Purpose
This chunk is the second half of Wine’s DirectWrite font test suite. It stress-tests newer `IDWrite*` interfaces (v1–v6) and validates behavior across rendering, color/emoji fonts, font tables, font references/resources, font sets, in-memory loaders, and object lifetime/refcount semantics.

### Important symbols and configuration
- Rendering mode/gridfit expectations:
  - `recmode_tests`, `recmode_tests1`
  - `test_GetRecommendedRenderingMode()`
  - Uses `get_expected_rendering_mode()`, `get_expected_gridfit_mode()`, `get_gasp_flags()` and checks API variants on `IDWriteFontFace`, `FontFace1/2/3`.
- Float tolerance helper:
  - `float_eq()` compares float bit patterns with ULP-style tolerance (`<= 8`).
- Glyph analysis/texture:
  - `test_GetAlphaBlendParams()`
  - `test_CreateAlphaTexture()`
  - Validates error codes (`E_INVALIDARG`, `E_NOT_SUFFICIENT_BUFFER`, `DWRITE_E_UNSUPPORTEDOPERATION`) and buffer non-mutation expectations.
- Symbol/color font detection:
  - `get_expected_is_symbol()`, `test_IsSymbolFont()`
  - `get_expected_is_color()`, `test_IsColorFont()`
  - Reads raw OpenType tables (`OS/2`, `cmap`, `CPAL`, `COLR`) to compute expected flags.
- Color glyph layering:
  - `test_GetPaletteEntries()`
  - `test_TranslateColorGlyphRun()` including `IDWriteFactory2`/`Factory4` paths and `IDWriteColorGlyphRunEnumerator1`.
- Font reference/resource/set ecosystem:
  - `test_CreateFontFaceReference()`, `test_font_resource()`, `test_fontsetbuilder()`, `test_system_font_set()`, `test_CreateFontCollectionFromFontSet()`, `test_family_font_set()`.
  - Exercises axis values (`DWRITE_FONT_AXIS_TAG_*`) and equality semantics where axis order/value matter.
- OpenType feature/table probing:
  - `has_vertical_glyph_variants()`, `test_HasVerticalGlyphVariants()`, `test_HasKerningPairs()`, `test_GetGlyphImageFormats()`.
- Loader/container and infra tests:
  - `test_inmemory_file_loader()`, `test_localfontfileloader()`, `test_AnalyzeContainerType()`, `test_font_download_queue()`, `test_expiration_event()`.
- Entrypoint:
  - `START_TEST(font)` runs a broad matrix of legacy + modern tests; this chunk contains the tail of that list.

### Dependencies
- COM DirectWrite interfaces across generations:
  - `IDWriteFactory`, `Factory2/3/4/5/6`, `FontFace1..5`, `FontCollection1/3`, `FontSet/Builder`, `FontResource`, `GdiInterop1`, `InMemoryFontFileLoader`, etc.
- Win32 APIs/types:
  - `SystemParametersInfoW`, `RECT`, `SetRectEmpty`, `OffsetRect`, `FILETIME`, `LOGFONTW`, event handles.
- Internal Wine test helpers/macros:
  - `ok`, `todo_wine`, `broken`, `win_skip`, `skip`, `EXPECT_REF`, `EXPECT_REF_BROKEN`, plus helper constructors (`create_factory*`, `create_fontface`, `get_font`, `create_testfontfile`).
- OpenType parsing structs/macros:
  - table tags (`MS_*_TAG`), big-endian readers (`GET_BE_*`, `table_read_be_*`), GSUB/CBLC/SBIX/COLR/CPAL structs.

### Integration role
This file is a compatibility contract for Wine’s `dwrite` implementation. The tests encode expected native-Windows semantics (including version quirks), preventing regressions in:
- API result codes and output contracts
- reference-count/object caching behavior
- font table interpretation
- advanced font pipeline features (color layers, variable axes, font sets/resources)

### Risks and fragility points
- Environment sensitivity:
  - Depends on installed fonts (e.g., `Segoe UI Emoji`, full system collections).
- OS/version divergence:
  - Explicit Vista/Win7/Win8 handling and `broken()/todo_wine` markers indicate known behavioral mismatches.
- High coupling to native quirks:
  - Some tests assert exact pointer identity, refcounts, or subtle ordering semantics.
- Table parsing assumptions:
  - Manual OpenType parsing can be brittle with malformed or unusual fonts.

### Study notes
- Best reading order in this chunk:
  1. Rendering mode tests (`test_GetRecommendedRenderingMode`)
  2. Color/font table tests (`IsSymbol`, `Palette`, `TranslateColorGlyphRun`, `IsColor`)
  3. Font reference/resource/set tests
  4. Loader/container tests
  5. Final orchestrator `START_TEST(font)`
- Pay attention to `todo_wine` blocks: they mark intended target behavior where Wine is still incomplete.
