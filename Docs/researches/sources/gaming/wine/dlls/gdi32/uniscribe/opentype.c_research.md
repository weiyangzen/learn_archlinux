# Research: sources/gaming/wine/dlls/gdi32/uniscribe/opentype.c

Source group: `group-018848-17e5f087291f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/gdi32/uniscribe/opentype.c`

### Purpose
Implements low-level OpenType table handling used by Wine’s Uniscribe path: CMAP glyph lookup, GDEF glyph class properties, GSUB substitution execution, GPOS positioning execution, and script/language/feature discovery caches.

### Important symbols and configuration
- Endianness helpers: `GET_BE_WORD`, `GET_BE_DWORD` (OpenType tables are big-endian).
- Table tags and formats: `CMAP_TAG`, many struct layouts for `cmap`, `GDEF`, `GSUB`, `GPOS`.
- Lookup dispatch enums:
  - `enum gsub_lookup_type`
  - `enum gpos_lookup_type`
- Public entry points:
  - `OpenType_CMAP_GetGlyphIndex()`
  - `OpenType_GDEF_UpdateGlyphProps()`
  - `OpenType_apply_GSUB_lookup()`
  - `OpenType_apply_GPOS_lookup()`
  - `OpenType_GetFontScriptTags()`
  - `OpenType_GetFontLanguageTags()`
  - `OpenType_GetFontFeatureTags()`
- Internal caches:
  - Script cache init: `_initialize_script_cache()`
  - Language cache init: `_initialize_language_cache()`
  - Feature cache init: `_initialize_feature_cache()`

### Dependencies
- GDI/NT font APIs: `NtGdiGetFontData`, `NtGdiGetGlyphIndicesW`.
- Uniscribe internals/types from `usp10_internal.h` (`ScriptCache`, `LoadedScript`, `LoadedLanguage`, `LoadedFeature`, helper allocators).
- Shared glyph-cluster helper: `USP10_FindGlyphInLogClust`.
- Wine debug/logging macros (`TRACE/WARN/ERR/FIXME`).

### Integration role
Acts as the OpenType execution backend for shaping in `shape.c`: `shape.c` selects script/features; this file executes actual GSUB/GPOS lookups and exposes font metadata (scripts/languages/features).

### Risks and limitations
- Heavy pointer arithmetic over font blobs; safety relies on table validity and partial checks.
- Many unimplemented paths marked `FIXME` (several context/extension subformats).
- Recursive lookup re-application patterns can be hard to reason about for pathological fonts.
- Partial behavior differences noted in comments (e.g., some Windows offset behavior emulation).
- Potential out-of-bounds risk if malformed offsets/counts slip past checks.

### Study notes
- Read in this order: CMAP → GDEF → GSUB apply functions → GPOS apply functions → cache initialization/tag query APIs.
- Focus on `write_dir` and RTL/logical-order interactions; they drive most index math.
- Coverage/classdef helpers (`GSUB_is_glyph_covered`, `OT_get_glyph_class`) are core primitives reused everywhere.

---

## FILE: `sources/gaming/wine/dlls/gdi32/uniscribe/shape.c`

### Purpose
Implements script-aware shaping orchestration for Uniscribe: contextual shaping, feature application sequencing, Indic preprocessing/reordering, cluster maintenance, and glyph/character property assignment.

### Important symbols and configuration
- Script dispatch table: `ShapingData[]` (`ScriptShapeData`) maps each script to:
  - default GSUB features (`defaultTextRange`)
  - default GPOS features (`defaultGPOSTextRange`)
  - required features list
  - optional new OpenType script tag (`newOtTag`)
  - script-specific contextual and char/glyph-prop handlers
- Feature pipelines:
  - `SHAPE_ApplyDefaultOpentypeFeatures()`
  - `SHAPE_ApplyOpenTypePositions()`
  - `SHAPE_CheckFontForRequiredFeatures()`
- Contextual shapers per script:
  - Arabic/Syriac/Mongolian join-form shaping
  - Hebrew/Thaana/Thai/Lao invalid-combination marking
  - Indic and Khmer syllable reorder + GSUB staged application
- Cluster maintenance:
  - `UpdateClusters()`, `UpdateClustersFromGlyphProp()`
- OpenType table loading:
  - `load_ot_tables()` lazily loads GSUB/GPOS/GDEF into `ScriptCache`.

### Dependencies
- Depends directly on `opentype.c` APIs (`OpenType_apply_*`, `OpenType_GetFont*Tags`).
- External shaping tables/data:
  - `indic_syllabic_table`
  - `wine_shaping_table`
  - `wine_shaping_forms`
  - `scriptInformation[]`
- Internal Indic helpers from `usp10_internal.h`:
  - `Indic_ReorderCharacters`, `Indic_ParseSyllables`, lexical/shared structs.

### Integration role
This is the high-level shaping policy layer. It decides *which* features and order to apply for a script; `opentype.c` performs the actual OpenType lookup execution.

### Risks and limitations
- Many script branches are dense and stateful (`dirL/dirR`, logical vs visual order): regression-prone.
- Some feature support is intentionally incomplete (`FIXME`, missing filtering behavior, partial script handlers).
- Multiple fixed-size temporary arrays (`char_index[20]`) assume bounded per-glyph cluster fan-in.
- Manual index/cluster edits after insert/delete are complex; subtle off-by-one bugs are plausible.
- Suspicious expressions in Indic helpers suggest possible logic bugs:
  - `find_consonant_halant()` and `find_halant_consonant()` contain conditions that appear malformed (parentheses/index usage), worth targeted review/tests.
- Memory allocation success is not always checked before use.

### Study notes
- Best reading path:
  1. `ShapingData[]` to understand script policy.
  2. `SHAPE_ContextualShaping`, `SHAPE_ApplyDefaultOpentypeFeatures`, `SHAPE_ApplyOpenTypePositions`.
  3. Arabic/Syriac handlers (join logic).
  4. Indic pipeline: decomposition/composition → reorder → GSUB stage application.
- Build tests around:
  - RTL logical/visual permutations
  - cluster index stability after ligature expansion/contraction
  - scripts with required feature fallback behavior.

