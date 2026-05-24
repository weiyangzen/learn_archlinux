# Research: sources/gaming/wine/dlls/dwrite/dwrite_private.h

Source group: `group-018801-1d72f9bb7a8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/dwrite/Makefile.in`
- **Purpose**: Build recipe for Wine’s `dwrite.dll` + Unix sidecar `dwrite.so` and import lib `dwrite`.
- **Key config/symbols**:
  - `IMPORTS = user32 gdi32 advapi32`
  - `UNIX_CFLAGS = $(FREETYPE_CFLAGS)` (ties shaping/render path to FreeType-enabled builds)
  - `SOURCES` spans analysis, bidi, shaping, layout, font interop, and Arabic shaper sources.
- **Dependencies**: Win32 libs (`user32/gdi32/advapi32`), FreeType headers/flags, Wine build system.
- **Integration role**: Declares full composition of DirectWrite implementation; this list is the module boundary.
- **Risks**: Source list drift (missing/extra file) can silently remove core behavior (e.g., shaper coverage) or break linking.
- **Study notes**: Treat as module map; use it to locate feature ownership quickly (`analyzer.c`, `bidi.c`, `shape.c`, `opentype.c`).

---

### FILE: `sources/gaming/wine/dlls/dwrite/analyzer.c`
- **Purpose**: Core text analysis/shaping engine implementing `IDWriteTextAnalyzer2`, number substitution, and font fallback (`IDWriteFontFallback1` + builder).
- **Key symbols/config**:
  - `dwritescripts_properties[]`: large script metadata table (must stay synced with `scripts.h` IDs).
  - `system_fallback_config[]`: default Unicode-range → family mapping (mostly Noto/Tahoma, locale-sensitive CJK branches).
  - `text_source_context`: UTF-16 streaming reader with surrogate-pair handling across source chunks.
  - `analyze_script()`, `analyze_linebreaks()`, `dwritetextanalyzer_AnalyzeBidi()`: script segmentation, UAX#14-like line breaks, bidi level emission.
  - `dwritetextanalyzer_GetGlyphs/GetGlyphPlacements/...`: GSUB/GPOS shaping pipeline via `scriptshaping_context`.
  - `create_numbersubstitution()`, `get_number_substitutes()`: locale + method-based digit substitution.
  - Font fallback stack: `fallback_map_characters()`, `fontfallbackbuilder_AddMapping()`, `create_system_fontfallback()`.
- **Dependencies**:
  - Tables from generated sources: `wine_linebreak_table`, `wine_scripts_table`, `bidi_direction_table`.
  - Bidi resolver from `bidi.c` (`bidi_computelevels`).
  - OpenType/shaping internals via `dwrite_private.h` (`shape_get_*`, `opentype_*`, font cache helpers).
  - Win32 locale APIs (`GetLocaleInfoEx`, `IsValidLocaleName`), COM interfaces from DirectWrite.
- **Integration role**:
  - Entry point for analysis requested by layout engine and rendering path.
  - Bridges raw text + locale + font face into glyph IDs, advances, offsets, and fallback font picks.
  - Initializes and serves process-wide system fallback mapping via `InitOnceExecuteOnce`.
- **Risks**:
  - **Table coupling risk**: script ID/table mismatch causes wrong shaping script tags.
  - **Coverage gaps**: multiple stubs (`AnalyzeNumberSubstitution`, vertical orientation analysis, justification APIs, v1 `MapCharacters`) return `S_OK`/`E_NOTIMPL`; behavior diverges from native DWrite.
  - **Complex rule maintenance**: line-break logic is hand-coded UAX rules; easy to regress.
  - **Potential boundary bug to inspect**: some loops access `break_class[j+1]` with weak guards (e.g., `while (j < count && break_class[j+1] == b_SP)`), which warrants targeted bounds audit.
- **Study notes**:
  - Read in layers: text iteration helpers → script/bidi/linebreak analyzers → shaping entrypoints → fallback subsystem.
  - Compare rule comments (`LBxx`) against UAX#14 to validate intended conformance.
  - For fallback behavior, test locale-specific CJK and variation-selector cases (`fallback_is_uvs`).

---

### FILE: `sources/gaming/wine/dlls/dwrite/bidi.c`
- **Purpose**: Unicode Bidirectional Algorithm implementation used by analyzer (`bidi_computelevels`).
- **Key symbols/config**:
  - `enum directions`: bidi classes (including isolates `LRI/RLI/FSI/PDI`).
  - `bidi_resolve_explicit()` for X1–X9.
  - `bidi_compute_isolating_runs_set()` for X10/BD13 run decomposition.
  - `bidi_resolve_weak()`, `bidi_resolve_neutrals()`, `bidi_resolve_implicit()`, `bidi_resolve_resolved()` for W/N/I/L rule groups.
  - Bracket pair handling via `bidi_compute_bracket_pairs()` and `bidi_bracket_table`.
- **Dependencies**:
  - `bidi_direction_table` and `bidi_bracket_table` generated data.
  - Wine list/debug utilities and `struct bidi_char` from `dwrite_private.h`.
- **Integration role**: Produces resolved/explicit embedding levels consumed by `AnalyzeBidi` sink callbacks in `analyzer.c`.
- **Risks**:
  - Algorithm correctness depends on subtle state transitions; isolate/overflow handling is high-risk for regressions.
  - Uses fixed `MAX_DEPTH 125` per spec-era assumptions; future spec edge behavior may differ.
  - Bracket handling has special-case canonical equivalents; Unicode data/version drift can change expected outcomes.
- **Study notes**:
  - Validate with bidi conformance tests (especially isolates, nested embeddings, BN handling).
  - Trace logs (`TRACE_ON(bidi)`) are useful for step-by-step rule debugging.

---

### FILE: `sources/gaming/wine/dlls/dwrite/bracket.c`
- **Purpose**: Auto-generated compressed lookup table for bidi paired-bracket metadata.
- **Key symbols/config**:
  - `const unsigned short bidi_bracket_table[572]`
  - Generated from Unicode `BidiBrackets.txt` (header says Unicode 17.0.0).
- **Dependencies**: Consumed through `get_table_entry_16()` in `dwrite_private.h`, used by `bidi.c`.
- **Integration role**: Enables N0 bracket-pair resolution in bidi neutral processing.
- **Risks**:
  - Regeneration/version mismatch can subtly alter bidi outcomes.
  - Manual edits are forbidden; tooling must regenerate.
- **Study notes**: Treat as data artifact, not hand-maintained logic.

---

### FILE: `sources/gaming/wine/dlls/dwrite/direction.c`
- **Purpose**: Auto-generated compressed lookup table mapping Unicode code points to bidi direction classes.
- **Key symbols/config**:
  - `const unsigned short bidi_direction_table[5862]`
  - Multi-level trie-like table for fast `get_table_entry_32()` access.
- **Dependencies**: Queried by `analyzer.c` and `bidi.c` for bidi class assignment.
- **Integration role**: Foundational data source for all bidi rule execution.
- **Risks**:
  - Unicode version drift impacts classification and therefore line/order behavior.
  - Compression/index integrity is critical; corruption yields broad misclassification.
- **Study notes**: Verify generator provenance when updating Unicode data; runtime logic assumes table correctness.

---

### FILE: `sources/gaming/wine/dlls/dwrite/dwrite.spec`
- **Purpose**: Wine export specification for the dwrite module.
- **Key symbols/config**:
  - Exports `DWriteCreateFactory(long ptr ptr)` as stdcall.
- **Dependencies**: Must match implementation signature and calling convention in module entry code.
- **Integration role**: Public ABI boundary for applications loading `dwrite.dll`.
- **Risks**:
  - Signature/calling-convention mismatch can cause hard runtime failures despite successful build.
- **Study notes**: Keep spec, headers, and implementation synchronized when factory interface evolves.

---

### FILE: `sources/gaming/wine/dlls/dwrite/dwrite_private.h`
- **Purpose**: Internal backbone header for dwrite: shared structs, helper inlines, and cross-file API surface.
- **Key symbols/config**:
  - Core structs: `dwrite_fontface`, `scriptshaping_context`, `scriptshaping_cache`, `dwrite_textformat_data`, `bidi_char`, etc.
  - Table access inlines: `get_table_entry_16/32` (used by generated Unicode tables).
  - Memory/util helpers: `dwrite_array_reserve`, debug formatters.
  - Extensive extern declarations linking analyzer/font/layout/opentype/shaping subsystems.
- **Dependencies**:
  - DirectWrite/D2D headers, Wine runtime headers (`list`, `rbtree`, debug), Win32 types/APIs.
  - All `dlls/dwrite/*.c` units depend on this contract.
- **Integration role**:
  - Defines internal ABI across the whole module.
  - Encodes shared ownership/lifetime patterns (COM objects, caches, table contexts).
- **Risks**:
  - Header drift causes widespread compile or ABI breakage.
  - Inline math helpers deserve scrutiny: `dwrite_matrix_multiply()` appears to use suspicious terms for `dy` (likely typo-level bug risk).
  - Very large surface increases accidental coupling and makes refactors risky.
- **Study notes**:
  - Use this file as the subsystem index.
  - Before touching any shaping/analyzer path, map required fields in `scriptshaping_context` and font cache contracts.

