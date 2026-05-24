# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afblue.dat

Source group: `group-013913-a7a82f094666`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afadjust.c`
- **Purpose**: Implements auto-hinter “adjustment database” lookup and construction of a reverse character map (`glyph index -> codepoint`) used to apply diacritic/top-bottom adjustment rules.
- **Important symbols/config**:
  - `adjustment_database[]`: large sorted table of `codepoint -> flags` (`AF_ADJUST_*`, `AF_IGNORE_*`).
  - `AF_ADJUSTMENT_DATABASE_LENGTH`: compile-time table length.
  - `af_adjustment_database_lookup()`: binary search over the table.
  - `af_reverse_character_map_new()/done()`: lifecycle for reverse cmap hash.
  - `#ifdef FT_CONFIG_OPTION_USE_HARFBUZZ`: optional GSUB-enriched mapping path.
  - `add_substitute()`: recursive propagation of substitution chains into reverse map.
- **Dependencies**:
  - FreeType core/types/memory/debug (`ftobjs.h`, `ftmemory.h`, hash helpers).
  - `afglobal.h`/style metrics via `AF_StyleMetrics`.
  - Optional HarfBuzz + `afgsub.h` for script GSUB lookup extraction.
- **Integration role**:
  - Bridges Unicode-aware adjustment intent (database) with actual glyph IDs encountered in style analysis.
  - Extends plain cmap inversion with GSUB substitutions so small caps/alternates still inherit correct adjustment behavior.
- **Risks**:
  - Table must remain sorted; binary search correctness depends on this.
  - GSUB recursion assumes lookup consistency; malformed substitution maps could be fragile.
  - Behavior can vary by script lookup ordering/features; comments document known edge cases.
- **Study notes**:
  - Read comments around Arial `c2sc` example; it explains why database iteration does not restrict Unicode ranges.
  - Trace logging (`FT_TRACE4/7`) is very useful for validating inferred flags per glyph.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afadjust.h`
- **Purpose**: Public/internal interface and flag definitions for adjustment logic used by `afadjust.c`.
- **Important symbols/config**:
  - Adjustment flags: `AF_ADJUST_UP/DOWN/UP2/DOWN2`, tilde variants, ignore-diacritic flags, `AF_ADJUST_NO_HEIGHT_CHECK`.
  - `AF_ADJUST_NONE`.
  - APIs: `af_adjustment_database_lookup`, `af_reverse_character_map_new`, `af_reverse_character_map_done`.
- **Dependencies**: `afglobal.h`, `aftypes.h`, FreeType base types.
- **Integration role**:
  - Shared contract between glyph analysis/hinting code and adjustment database implementation.
  - Encodes topology assumptions (enclosing contours, contour order) that downstream logic relies on.
- **Risks**:
  - Flags imply strict contour topology; misuse on incompatible glyphs can mis-adjust outlines.
  - Mutual exclusivity rules (`UP` vs `UP2`, etc.) are semantic, not type-enforced.
- **Study notes**:
  - Header comments are essential: they define intended geometric meaning of each bit, not just names.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afblue.c`
- **Purpose**: Generated runtime data blob for blue-zone detection: UTF-8 blue strings plus style-specific blue stringset/property mappings.
- **Important symbols/config**:
  - `af_blue_strings[]`: NUL-separated serialized UTF-8 strings/clusters.
  - `af_blue_stringsets[]`: array of `{AF_Blue_String, property flags}` records grouped per style and terminated by `AF_BLUE_STRING_MAX`.
  - Conditional blocks: `AF_CONFIG_OPTION_CJK`, `AF_CONFIG_OPTION_CJK_BLUE_HANI_VERT`.
- **Dependencies**: `aftypes.h`; enum/flags definitions in generated `afblue.h`.
- **Integration role**:
  - Primary data consumed by auto-hinter blue-zone analysis across many scripts.
  - Provides both Latin-style and CJK-style zone definition material.
- **Risks**:
  - File is generated; manual edits will be overwritten and can desync from templates/source data.
  - Large static arrays are sensitive to generation correctness and conditional compilation layout.
- **Study notes**:
  - Treat this as build artifact; inspect `afblue.dat` for intent and `afblue.pl` pipeline for changes.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afblue.cin`
- **Purpose**: Template input for generating `afblue.c`.
- **Important symbols/config**:
  - Placeholders: `@AF_BLUE_STRINGS_ARRAY@`, `@AF_BLUE_STRINGSETS_ARRAY@`.
- **Dependencies**: Consumed by generation script (`afblue.pl`) with data from `afblue.dat`.
- **Integration role**:
  - Defines stable code skeleton while delegating data expansion to generator.
- **Risks**:
  - Placeholder/schema changes can break generation tooling.
- **Study notes**:
  - Keep minimal; edits should usually target `afblue.dat`, not this template, unless structure changes are needed.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afblue.dat`
- **Purpose**: Canonical source dataset + format spec for blue strings and blue stringsets.
- **Important symbols/config**:
  - Two major sections:
    - `AF_BLUE_STRING_ENUM AF_BLUE_STRINGS_ARRAY AF_BLUE_STRING_MAX_LEN`
    - `AF_BLUE_STRINGSET_ENUM AF_BLUE_STRINGSETS_ARRAY AF_BLUE_STRINGSET_MAX_LEN`
  - Supports UTF-8 strings/clusters and brace-enclosed blocks.
  - Property semantics documented (`LATIN_TOP`, `LATIN_SUB_TOP`, `LATIN_NEUTRAL`, `LATIN_X_HEIGHT`, `LATIN_LONG`, CJK flags).
  - Conditional script blocks via preprocessor directives (`#ifdef AF_CONFIG_OPTION_CJK...`).
- **Dependencies**: Parsed by `afblue.pl`; materializes into `afblue.c` and `afblue.h`.
- **Integration role**:
  - Single source of truth for script-specific blue-zone exemplar glyphs and ordering.
- **Risks**:
  - Ordering and flag assignment directly influence zone detection quality and style scaling behavior.
  - Preprocessor-conditioned data can inflate computed max constants (acknowledged in comments).
- **Study notes**:
  - This file has the best conceptual documentation of blue-zone mechanics; read it before changing any generated outputs.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afblue.h`
- **Purpose**: Generated specification header for blue-string data structures, enums, max lengths, and property flags.
- **Important symbols/config**:
  - `GET_UTF8_CHAR` macro for fast trusted UTF-8 decode.
  - `AF_Blue_String` enum: offsets into `af_blue_strings[]`.
  - `AF_Blue_Stringset` enum: offsets into `af_blue_stringsets[]`.
  - Flags: `AF_BLUE_PROPERTY_LATIN_*`, `AF_BLUE_PROPERTY_CJK_*`.
  - `AF_Blue_StringRec` structure.
- **Dependencies**: Paired with generated `afblue.c`; consumed by autofit analysis code.
- **Integration role**:
  - Compile-time contract binding serialized data layout to readers.
- **Risks**:
  - Offset enums are generation-dependent; any mismatch with `af_blue_strings[]`/`af_blue_stringsets[]` causes silent misindexing.
  - `GET_UTF8_CHAR` omits validation by design; safe only for trusted generated data.
- **Study notes**:
  - Pay attention to comments like “must be value 1/2”; some code depends on exact bit positions.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afblue.hin`
- **Purpose**: Template input for generating `afblue.h`.
- **Important symbols/config**:
  - Placeholders: `@AF_BLUE_STRING_MAX_LEN@`, `@AF_BLUE_STRING_ENUM@`, `@AF_BLUE_STRINGSET_MAX_LEN@`, `@AF_BLUE_STRINGSET_ENUM@`.
  - Contains stable definitions/macros shared by generated header.
- **Dependencies**: Filled by `afblue.pl` using `afblue.dat`.
- **Integration role**:
  - Maintains deterministic header layout while allowing data-driven enum/max generation.
- **Risks**:
  - Changing placeholder structure or surrounding enum scaffolding can break parser/generator expectations.
- **Study notes**:
  - Edit this only for structural/header-level changes; data changes belong in `afblue.dat`.

