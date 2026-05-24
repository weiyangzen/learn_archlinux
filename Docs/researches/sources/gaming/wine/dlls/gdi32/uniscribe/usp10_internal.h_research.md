# Research: sources/gaming/wine/dlls/gdi32/uniscribe/usp10_internal.h

Source group: `group-018849-6cfe3afa70be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/gdi32/uniscribe/shaping.c`

- **Purpose:** Auto-generated Unicode Arabic shaping data blob for Wine Uniscribe; no logic, only lookup tables.
- **Important symbols/config:**
  - `wine_shaping_table[2113]`: compressed multi-level trie-like table (level-1 offsets, level-2 offsets, terminal values).
  - `wine_shaping_forms[256][4]`: per-codepoint form mapping (isolated/final/initial/medial-style slots) for Arabic block and related presentation forms.
  - Header comments show source of truth: Unicode `ArabicShaping.txt` (UCD 17.0.0) and “DO NOT EDIT”.
- **Dependencies:**
  - Includes `windef.h` only.
  - Consumed via internal table helpers (not in this file) like `get_table_entry_16` from `usp10_internal.h`.
- **Integration role:** Data backend for contextual Arabic joining/shaping paths in Uniscribe shaping pipeline (`ScriptShape*` -> SHAPE/OpenType logic).
- **Risks:**
  - Generated file drift if generator/Unicode version changes without synchronized consumers.
  - Manual edits are hazardous and likely to break table addressing assumptions.
  - Hardcoded size/layout means any generator format change can silently corrupt lookups.
- **Study notes:**
  - Treat as immutable artifact; inspect generator scripts and call sites for behavior.
  - Verify how value codes (`0x0000/0x0001/0x0002/0x0003/0x0006`, etc.) are interpreted in shaping logic elsewhere.

## FILE: `sources/gaming/wine/dlls/gdi32/uniscribe/usp10.c`

- **Purpose:** Core Wine implementation of `usp10.dll` (Uniscribe): script itemization, bidi segmentation, shaping, placement, fallback, caret mapping, and drawing.
- **Important symbols/config:**
  - `script_ranges[]`: Unicode range -> `enum usp10_script` classification (+ numeric/punctuation overrides).
  - `scriptInformation[]`: canonical script metadata table (`SCRIPT_ANALYSIS`, `SCRIPT_PROPERTIES`, OpenType script tag, fallback font).
  - `script_props[]`: exported ordered view for `ScriptGetProperties`.
  - Cache subsystem: `ScriptCache`, `cs_script_cache`, `script_cache_list`, `init_script_cache`, `ScriptFreeCache`.
  - String-analysis subsystem: `StringAnalysis`, `StringGlyphs`, `ScriptStringAnalyse`, `ScriptStringOut`, CP/X conversion helpers.
  - Shaping/placement APIs: `ScriptShape(OpenType)`, `ScriptPlace(OpenType)`, `ScriptGetCMap`, `ScriptTextOut`.
- **Dependencies:**
  - Heavy Win32/GDI/NLS/registry APIs (`NtGdi*`, `GetStringTypeW`, `GetLocaleInfoW`, `ExtTextOutW`, etc.).
  - Internal engines declared in `usp10_internal.h`: `BIDI_*`, `SHAPE_*`, `OpenType_*`, `BREAK_line`.
  - External generated tables/maps via helpers (e.g., mirroring map through `get_table_entry_16`).
- **Integration role:**
  - Entry-point layer that maps Win32 Uniscribe APIs onto internal shaping/bidi/OpenType engines.
  - Maintains per-font shared caches across calls and threads.
  - Bridges analysis output (`SSA_*`) to rendering and hit-testing/caret APIs.
- **Risks:**
  - Multiple `FIXME`/partial implementations (`ScriptApplyLogicalWidth`, `ScriptJustify`, alternate glyph APIs, range support).
  - Complex bidi + cluster math has edge-case warnings (`non reversed clusters`, leading diacritics adjustments, joiner handling).
  - Memory/threading complexity in cache lifecycle and fallback-font switching.
  - Potential table/range anomalies need review (e.g., suspicious range entry `0x32d0..0x31ff` appears inverted in provided snippet).
- **Study notes:**
  - Read in this order: `get_char_script` -> `_ItemizeInternal` -> `ScriptShapeOpenType` -> `ScriptPlaceOpenType` -> CP/X mapping (`ScriptCPtoX`, `ScriptXtoCP`).
  - Cross-check `scriptInformation` ordering against `enum usp10_script` (index-coupled design).
  - Validate behaviors against Windows for FIXME paths and bidi edge cases.

## FILE: `sources/gaming/wine/dlls/gdi32/uniscribe/usp10_internal.h`

- **Purpose:** Internal contract header for Wine Uniscribe implementation: enums, cache/data structures, utility macros, and subsystem function prototypes.
- **Important symbols/config:**
  - `enum usp10_script`: authoritative script IDs; indexes must align with `scriptInformation[]`/`script_props[]`.
  - Tag/memory/layout macros: `MS_MAKE_TAG`, `GLYPH_BLOCK_*`, `GLYPH_MAX`, `NUM_PAGES`, bidi helpers (`odd`, `BIDI_*` constants).
  - Core structs: `ScriptCache`, `CacheGlyphPage`, `LoadedScript/LoadedLanguage/LoadedFeature`, `scriptData`, `IndicSyllable`.
  - Trie lookup helpers: `get_table_entry_16`, `get_table_entry_32`.
- **Dependencies:**
  - Includes `wine/list.h`.
  - Relies on Win32 Uniscribe/GDI types (`SCRIPT_*`, `LOGFONTW`, `OUTLINETEXTMETRICW`, etc.).
  - Declares interfaces implemented across bidi/shaping/break/OpenType modules.
- **Integration role:**
  - Shared ABI-like internal layer tying `usp10.c` to specialized modules (bidi, Indic reordering, OpenType feature application).
  - Defines cache memory model and feature/script/language loading state.
- **Risks:**
  - Tight coupling by enum/order conventions; insertion/reordering can break behavior silently.
  - Large mutable cache structs with many pointers increase lifecycle correctness burden.
  - Inline lookup helpers assume exact generated-table structure; incompatible table format causes invalid indexing.
- **Study notes:**
  - Keep this file synchronized with `usp10.c` table order and cache usage.
  - Track where each declared function is implemented to understand full shaping path (especially `SHAPE_*`, `OpenType_*`, `BIDI_*`).

