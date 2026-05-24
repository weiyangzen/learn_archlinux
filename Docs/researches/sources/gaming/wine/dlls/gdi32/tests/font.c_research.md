# Research: sources/gaming/wine/dlls/gdi32/tests/font.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/gdi32/tests/font.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/gdi32/tests/font.c/chunk-5cd1472d3741-00001-of-00002_research.md` |
| 2 | 262144-318274 | `Docs/researches/chunks/sources/gaming/wine/dlls/gdi32/tests/font.c/chunk-5cd1472d3741-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5cd1472d3741-00001-of-00002`

## CHUNK: `sources/gaming/wine/dlls/gdi32/tests/font.c` (bytes 0–262144, partial)

### Purpose
This chunk is a large Wine conformance test suite for GDI font behavior. It validates Windows-compatible semantics for:
- font creation/selection/substitution,
- text metrics/scaling/orientation/transforms,
- charset/codepage mapping,
- glyph lookup and outlines,
- kerning and justification,
- font resource loading (`AddFontResourceEx`, `AddFontMemResourceEx`, `.fot`),
- low-level font file/realization APIs (`GetFontRealizationInfo`, `GetFontFileInfo`, `GetFontFileData`),
- TrueType table-driven behavior (`OS/2`, `cmap`, `name`, `VDMX`).

### Important symbols and configuration
- Dynamic API pointers initialized in `init()`:
  - `pGdiGetCharDimensions`, `pGdiGetCodePage`, `pGdiRealizationInfo`,
  - `pGetFontRealizationInfo`, `pGetFontFileInfo`, `pGetFontFileData`.
- Tolerance helpers:
  - `match_off_by_n`, `match_off_by_1`, `near_match` for rounding/platform variance.
- Endianness/macros for TTF parsing:
  - `GET_BE_WORD`, `GET_BE_DWORD`, `MS_MAKE_TAG`, `MS_OS2_TAG`, `MS_CMAP_TAG`, `MS_NAME_TAG`.
- Core utility paths:
  - resource extraction and temp font writing (`get_res_data`, `write_tmp_file`, `write_ttf_file`),
  - font availability probes (`is_font_installed*`, `is_truetype_font_installed`).
- Heavy expected-data tables:
  - bitmap metrics matrix (`test_bitmap_font_metrics` `fd[]`),
  - kerning expectations (`test_GetKerningPairs`),
  - VDMX height-selection matrices (`test_height_selection_vdmx`).
- TTF structure parsers/types:
  - `TT_OS2_V4`, `cmap_*`, `sfnt_name`, language mapping (`mac_langid_table`).

### Dependencies
- Win32 GDI/User APIs: `CreateFont*`, `EnumFontFamilies*`, `GetTextMetrics*`, `GetGlyphOutline*`, `GetFontData`, mapping/transform APIs, font resource APIs.
- Wine test framework: `ok`, `skip`, `todo_wine`, `broken`, `trace`, context push/pop.
- Environment-dependent assets:
  - installed fonts (`Arial`, `Tahoma`, `Times New Roman`, East Asian and symbol fonts),
  - embedded test fonts (`wine_test.ttf`, `wine_vdmx.ttf`, `vertical.ttf`, etc.),
  - locale/codepage (`GetACP`, system/user language IDs),
  - DPI (96/120 assumptions in many tables).

### Integration role
This file is a behavioral contract for Wine’s `gdi32`/font stack. It ties high-level GDI calls to low-level font data interpretation and catches regressions in:
- rendering metrics,
- charset/codepage selection,
- substitution/enumeration logic,
- private/memory font lifecycle,
- vertical and CJK font handling,
- compatibility-mode vs advanced-transform semantics.

### Risks and fragility points
- Highly environment-sensitive: locale, DPI, installed fonts, and platform version branches can flip results.
- Large static expectation tables are brittle and costly to maintain when upstream behavior shifts.
- Parsing raw font tables in tests increases maintenance risk (endianness/format edge cases).
- Many `todo_wine` markers show known divergences; improvements can require coordinated updates to expected behavior.
- Some tests intentionally encode legacy/version differences (Win9x/XP/Vista/Win10), making failures hard to triage without platform context.

### Study notes
- Read by subsystem, not linearly:
  1. font creation/enumeration/substitution (`test_logfont`, `test_EnumFontFamilies*`, `test_nonexistent_font`, `test_EnumFonts*`);
  2. metrics/scaling/transforms (`test_bitmap_font`, `test_outline_font`, `test_height*`, `test_GetTextMetrics*`);
  3. glyph APIs (`test_GetGlyphIndices`, `test_GetGlyphOutline*`, `test_GetCharABCWidths`);
  4. charset/codepage (`test_TranslateCharsetInfo`, `test_font_charset`, `test_GdiGetCodePage`);
  5. resource/file APIs (`test_AddFontMemResource`, `test_CreateScalableFontResource`, `test_RealizationInfo`).
- Pay attention to helper reuse (`test_font_metrics`, table parsers), since many tests derive expected values from the same primitives.
- Chunk ends mid-function (`test_stock_fonts`), so final assertions/cleanup and possibly additional tests are in the next chunk.

### Chunk 2: `chunk-5cd1472d3741-00002-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/gdi32/tests/font.c` (bytes 262144–318274)

### Purpose
This chunk is the back half of Wine’s `gdi32` font regression suite. It validates Windows-compatible behavior for font selection, metrics, glyph width APIs, name-table lookup rules, kerning, substitution, and font resource path resolution.

### Important symbols and configuration
- Test entry points in this chunk:
  - `test_max_height`, `test_vertical_order`, `test_GetCharWidth32`, `test_fake_bold_font`
  - `test_bitmap_font_glyph_index`, `test_GetCharWidthI`
  - `test_long_names`, `test_ttf_names`, `test_lang_names`
  - `test_GetCharWidthInfo`, `test_char_width`, `test_GetCharacterPlacement_kerning`
  - `test_select_object`, `test_GetOutlineTextMetrics_subst`
  - `test_font_weight`, `test_add_font_path`
- Key callbacks/helpers:
  - `long_enum_proc`, `get_char_width_proc`, `test_font_weight_enum`, `get_font_path`
- Local structs:
  - `TT_Hori_Header` (parses `hhea` table fields)
  - `char_width_info` (for `GetCharWidthInfo` expectations)
- Config-sensitive behavior:
  - Charset/font availability checks (`Arial`, `Tahoma`, `Symbol`, `MS Gothic`, etc.)
  - Language-sensitive assertions (`LANG_ENGLISH` / `LANG_JAPANESE`)
  - Mapping/graphics mode permutations (`MM_ANISOTROPIC`, `MM_ISOTROPIC`, `GM_COMPATIBLE`, `GM_ADVANCED`)
  - Private font install lifecycle (`AddFontResourceExA` / `RemoveFontResourceExA`)
  - Known divergence markers: `todo_wine`, `broken()`, `win_skip`

### Dependencies
- Heavy Win32 GDI/User32 usage: `CreateFontIndirect*`, `EnumFontFamiliesEx*`, `GetTextMetrics*`, `GetGlyphIndices*`, `ExtTextOut*`, `GetCharacterPlacementW`, `GetFontData`, `GetOutlineTextMetrics*`, `SelectObject`, `SetMapMode`, etc.
- Relies on test harness/macros and helpers defined elsewhere in file:
  - `ok`, `skip`, `todo_wine`, `win_skip`, `winetest_push_context/pop_context`
  - `write_ttf_file`, `is_font_installed`, `is_truetype_font_installed`, `create_font`, `wait_child_process`
  - dynamic pointers like `pGetCharWidthInfo`, `pGetFontRealizationInfo`, `pGetFontFileInfo`

### Integration role
- Acts as compatibility lock for subtle Windows font semantics:
  - name matching rules (family/full/postscript vs preferred/WWS/lang variants)
  - synthetic style effects (bold/italic), glyph-index drawing equivalence, kerning math
  - path precedence in `AddFontResourceEx` resolution
- `START_TEST(font)` orchestrates execution order; some tests are explicitly last due to global font-resource side effects.

### Risks and fragility
- Environment-dependent failures:
  - missing fonts/locales, permissions for `C:\windows\fonts`, wow64 quirks, platform-specific GCP kerning behavior.
- Order-dependent state:
  - tests add/remove fonts and create temp files; cleanup correctness is critical.
- Known implementation gaps:
  - multiple `todo_wine` assertions indicate Wine/Windows mismatches still expected.
- Partial-chunk caveat:
  - chunk starts mid-function and references helpers/types likely defined earlier.

### Study notes
- For deeper understanding, inspect earlier file chunk for:
  - helper struct definitions (`enum_*_data`), resource writers, and dynamic API loading.
- Highest-value behavior areas for future debugging:
  - `test_lang_names` (complex Windows name-table lookup policy)
  - `test_GetCharWidthInfo` (direct `hhea` validation + mapping transforms)
  - `test_add_font_path` (search-order + wow64 edge cases).
