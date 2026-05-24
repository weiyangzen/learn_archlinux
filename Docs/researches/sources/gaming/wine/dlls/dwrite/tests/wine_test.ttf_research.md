# Research: sources/gaming/wine/dlls/dwrite/tests/wine_test.ttf

Source group: `group-018809-4cd8627a1f29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dwrite/tests/Makefile.in`
- **Purpose:** Declares the `dwrite` test DLL build inputs for Wine’s test harness.
- **Important symbols/configuration:** `TESTDLL = dwrite.dll`, `IMPORTS = dwrite gdi32 user32`, `SOURCES = analyzer.c font.c layout.c resource.rc wine_test.sfd`.
- **Dependencies:** Links against DirectWrite and Win32 graphics/windowing libs; includes a resource script and FontForge source font.
- **Integration role:** Build glue that ensures analyzer/layout/font tests and embedded test font assets are compiled into the test module.
- **Risks:** If `wine_test.sfd`/resource generation rules drift, font-dependent tests can fail non-obviously.
- **Study notes:** This file is the authoritative manifest for which tests/assets are part of this test binary.

## `sources/gaming/wine/dlls/dwrite/tests/analyzer.c`
- **Purpose:** Large conformance/regression suite for `IDWriteTextAnalyzer` (+ v1/v2) behavior: script runs, bidi, line breaks, shaping, placements, spacing, orientation transforms, baselines, and justification classes.
- **Important symbols/configuration:**  
  - Test harness helpers: `create_text_analyzer()`, call-sequence capture/compare (`struct call_sequence`, `ok_sequence_`).  
  - Custom COM stubs: `IDWriteTextAnalysisSink` / `IDWriteTextAnalysisSource` implementations.  
  - Data-driven fixtures: `sa_tests[]`, `linebreaks_tests[]`, `textcomplexity_tests[]`, `spacing_tests[]`, `bidi_tests[]`.  
  - Font-table parsing helpers for GDEF (`get_glyph_class()`, endian macros, table readers).  
  - Entrypoint `START_TEST(analyzer)` runs all subtests in fixed order.
- **Dependencies:** `dwrite_3.h`, `usp10.h`, COM DirectWrite interfaces, Wine test macros, Win32 file/resource APIs, system fonts (e.g., Tahoma), and embedded `wine_test.ttf`.
- **Integration role:** Verifies Wine’s DirectWrite implementation matches Windows semantics, including many edge cases and known divergences (`todo_wine` markers).
- **Risks:**  
  - Environment sensitivity (installed fonts/system collection contents).  
  - Unicode/spec evolution can change expected segmentation/break/bidi behavior.  
  - Fixed buffer caps (`BREAKPOINT_COUNT`, `BIDI_LEVELS_COUNT`) require maintenance when vectors grow.  
  - Some checks rely on exact numeric expectations; portability relies on tolerance helpers only in selected places.
- **Study notes:**  
  - Start with `START_TEST` and map each `test_*` function to an API surface.  
  - Prioritize `sa_tests`, `spacing_tests`, and `bidi_tests` for behavioral intent.  
  - GDEF path (`test_glyph_props`) is key for understanding diacritic/zero-width property expectations.

## `sources/gaming/wine/dlls/dwrite/tests/resource.rc`
- **Purpose:** Embeds `wine_test.ttf` into the test binary as resource ID `1`.
- **Important symbols/configuration:** `1 RCDATA wine_test.ttf`; `@makedep: wine_test.ttf` comment drives build dependency tracking.
- **Dependencies:** `windef.h`; generated/checked-in `wine_test.ttf`.
- **Integration role:** Enables runtime extraction of a deterministic test font (`create_testfontfile()` in `analyzer.c`) for placement/scaling tests.
- **Risks:** Resource ID/type changes would break font extraction logic expecting RT_RCDATA resource `1`.
- **Study notes:** Small but critical bridge between font asset and runtime tests.

## `sources/gaming/wine/dlls/dwrite/tests/wine_test.sfd`
- **Purpose:** Source FontForge SFD for a minimal deterministic test font used by DirectWrite tests.
- **Important symbols/configuration:**  
  - Core metrics/OS2 tables and `MarkAttachClasses`.  
  - Minimal glyph inventory (`.notdef`, `.null`, `nonmarkingreturn`, `exclam`, `dieresis`, `A`, `D`, `B`).  
  - Deliberate widths (notably `A`/`D` at 1000, `B` at 2048) supporting scaling/advance assertions.
- **Dependencies:** FontForge-style SFD tooling in build pipeline to produce `wine_test.ttf`.
- **Integration role:** Canonical editable source for the binary font embedded via `resource.rc`.
- **Risks:** Regeneration with different FontForge/version/settings may alter tables/metrics and invalidate strict expected values.
- **Study notes:** Use this file (not the binary) to reason about intended glyph metrics and table design.

## `sources/gaming/wine/dlls/dwrite/tests/wine_test.ttf`
- **Purpose:** Compiled binary test font consumed at runtime by analyzer tests.
- **Important symbols/configuration:** Contains expected OpenType tables (`GDEF`, `OS/2`, `cmap`, `glyf`, etc.) and name metadata matching `wine_test`.
- **Dependencies:** Embedded by `resource.rc`; read by DirectWrite APIs and temporary-file creation in tests.
- **Integration role:** Ground-truth artifact for deterministic glyph shaping/placement and table-driven property checks.
- **Risks:** Binary/source mismatch versus `wine_test.sfd` can cause confusing failures; binary diffs are hard to review.
- **Study notes:** Treat as generated artifact; inspect with font tooling only when table-level regressions are suspected.

