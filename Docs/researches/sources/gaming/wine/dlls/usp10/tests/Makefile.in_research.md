# Research: sources/gaming/wine/dlls/usp10/tests/Makefile.in

Source group: `group-019565-144beb111741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/usp10/tests/Makefile.in`

- **Purpose**: Builds the `usp10` test module for Wine’s test harness.
- **Important configuration/symbols**:
  - `TESTDLL = usp10.dll`: binds tests to the `usp10` DLL test target.
  - `IMPORTS = usp10 user32 gdi32`: links against Uniscribe + GUI/font dependencies used by tests.
  - `SOURCES = usp10.c`: single compilation unit containing all test logic.
- **Dependencies**: Wine test build system + `usp10`, `user32`, `gdi32`.
- **Integration role**: Entry point for compiling/running the Uniscribe conformance/regression suite.
- **Risks**:
  - Tight coupling to platform font/GDI behavior means pass/fail can vary by environment.
- **Study notes**:
  - Minimal file; all semantic complexity is in `usp10.c`.

## `sources/gaming/wine/dlls/usp10/tests/usp10.c`

- **Purpose**: Large conformance/regression suite for Uniscribe (`usp10`) APIs, especially script itemization, shaping, placement, bidi behavior, font/script metadata, and string layout APIs.

- **Important symbols/configuration**:
  - Data structs:
    - `itemTest`, `shapeTest_char`, `shapeTest_glyph`, `font_fingerprint`, `fontEnumParam`, `logical_width_test`.
  - Core helpers/macros:
    - `_test_items_ok` / `test_items_ok` (validates `ScriptItemizeOpenType` results).
    - `_test_shape_ok` + wrappers (validates `ScriptShapeOpenType` log clusters/glyph props).
    - `MS_MAKE_TAG` + many script tags (`latn_tag`, `arab_tag`, etc.).
    - Font probing: `enumFontProc`, `_find_font_for_range`.
  - Extensive static test vectors for many scripts (Arabic, Hebrew, Syriac, Indic scripts, CJK, surrogate pairs, control chars, etc.).
  - Uses Wine test controls heavily: `ok`, `todo_wine_if`, `broken`, `win_skip`, `winetest_trace`.

- **Dependencies**:
  - Headers: `windows.h`, `usp10.h`, `wine/test.h`, C runtime.
  - Runtime: GDI/font APIs (`GetGlyphIndicesW`, `CreateFontIndirectA`, `EnumFontFamiliesExA`, `GetTextMetrics*`, etc.), window/DC creation.
  - Uniscribe APIs covered include:
    - Itemization/layout: `ScriptItemize`, `ScriptItemizeOpenType`, `ScriptLayout`, `ScriptIsComplex`, `ScriptBreak`.
    - Shaping/placement: `ScriptShape`, `ScriptShapeOpenType`, `ScriptPlace`, `ScriptGetLogicalWidths`.
    - Mapping/caches: `ScriptGetCMap`, `ScriptCacheGetHeight`, `ScriptGetGlyphABCWidth`, `ScriptFreeCache`.
    - Text output/string APIs: `ScriptTextOut`, `ScriptStringAnalyse`, `ScriptStringOut`, `ScriptStringXtoCP`, `ScriptStringCPtoX`, `ScriptStringGetOrder`, `ScriptString_pSize`.
    - OpenType metadata: `ScriptGetFontScriptTags`, `ScriptGetFontLanguageTags`, `ScriptGetFontFeatureTags`.
    - Digit substitution: `ScriptRecordDigitSubstitution`, `ScriptApplyDigitSubstitution`.

- **Integration role**:
  - Acts as a behavioral contract for Wine’s `usp10` implementation vs Windows behavior.
  - Encodes known platform/version differences via `broken()`/`todo_wine_if` rather than forcing strict uniformity.
  - `START_TEST(usp10)` orchestrates full end-to-end suite using a real window + HDC + selected font.

- **Risks / fragility points**:
  - **Font-dependent assertions**: results vary with installed fonts, fallback, and OS font versions.
  - **OS-version divergence**: many cases intentionally tolerate Windows-version-specific behavior; may hide regressions if overused.
  - **Complex bidi/cluster logic**: easy to break when refactoring because many invariants are indirect (log clusters, trailing caret rules, RTL/LTR transforms).
  - **Large static vectors**: difficult maintenance; mistakes in expected arrays are hard to diagnose.
  - **Resource sensitivity**: many temporary fonts/DCs/caches; leaks or ordering bugs can cause flaky failures.

- **Study notes**:
  - Read in layers:
    1. `test_ScriptItemize` + tag macros (script segmentation model).
    2. `_test_shape_ok` + `test_ScriptShapeOpenType` (cluster/glyph property expectations).
    3. `test_ScriptShape`/`test_ScriptPlace`/`test_ScriptTextOut*` (classic pipeline).
    4. `test_ScriptXtoX` and `test_ScriptStringXtoCP_CPtoX` (caret mapping rules).
  - Pay attention to tests marked with `broken()` and alternate expected props (`*_win10_props`): these document compatibility boundaries.
  - This file is both a regression suite and executable documentation of Windows Uniscribe edge cases.

