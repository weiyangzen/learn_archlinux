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
