# Research: sources/gaming/wine/dlls/wineps.drv/glyphs.c

Source group: `group-019754-dd9587a7992d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wineps.drv/glyphs.c`

- **Purpose**: Generated Adobe Glyph List data table for Wine’s PostScript driver (`wineps.drv`), providing glyph-name ↔ Unicode mapping data.
- **Key symbols**:
  - `const INT PSDRV_AGLbyNameSize = 4281;`
  - `const UNICODEGLYPH PSDRV_AGLbyName[4281];` (name-oriented list)
  - `const INT PSDRV_AGLbyUVSize = 3680;`
  - `const UNICODEGLYPH PSDRV_AGLbyUV[3680];` (Unicode-value-oriented list)
- **Data characteristics**:
  - File is explicitly generated from Adobe AGL (`glyphlist.txt`) and marked `DO NOT EDIT`.
  - `PSDRV_AGLbyName` includes aliases/synonyms (multiple names can map to same codepoint).
  - `PSDRV_AGLbyUV` appears normalized for Unicode-keyed lookup (inference from naming/content).
  - Includes broad script coverage (Latin, Greek, Cyrillic, Hebrew, Arabic, Indic, CJK/Kana, symbols, private-use entries).
- **Dependencies**:
  - `#include "psdrv.h"` for `INT` and `UNICODEGLYPH` definitions.
  - Downstream lookup code in `wineps.drv` depends on these exact symbol names/sizes.
- **Integration role**:
  - Core lookup source for glyph naming/encoding when emitting or interpreting PostScript font/glyph data.
  - Likely supports both forward (name→Unicode) and reverse (Unicode→name) resolution paths.
- **Risks / maintenance concerns**:
  - Manual edits are high-risk and likely overwritten by regeneration.
  - Size constants and array contents must stay in sync.
  - Alias-heavy entries can create ambiguity in reverse mapping if caller expects one canonical name.
  - If caller assumes sorting/order for binary search, generator/order changes can silently break lookups.
- **Study notes**:
  - Treat this file as immutable generated artifact; investigate behavior in the lookup functions, not here.
  - For bugs, verify which table is used per path and how aliases/duplicates are resolved.

