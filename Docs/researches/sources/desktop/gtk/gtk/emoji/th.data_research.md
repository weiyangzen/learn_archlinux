# Research: sources/desktop/gtk/gtk/emoji/th.data

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/gtk/emoji/th.data`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/gtk/emoji/th.data/chunk-829cb2dfdf99-00001-of-00002_research.md` |
| 2 | 262144-352805 | `Docs/researches/chunks/sources/desktop/gtk/gtk/emoji/th.data/chunk-829cb2dfdf99-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-829cb2dfdf99-00001-of-00002`

## `sources/desktop/gtk/gtk/emoji/th.data` (chunk `0-262144`)

### Purpose
Binary locale data for Thai emoji annotations.  
This chunk contains many emoji records with:
- English emoji names (`grinning face`, `rocket`, etc.)
- Thai display names/translations
- English and Thai keyword lists (search aliases/synonyms)

### Important symbols / data patterns
- NUL-separated text fields (`\0`) strongly indicate structured string records.
- Repeating binary control bytes between text blocks suggest record headers/index metadata (offsets/lengths/IDs), not plain text-only content.
- Coverage in this chunk is broad: faces/emotions, gestures, people/professions, families, animals, food, travel, objects, weather, time, symbols.
- Includes newer/variant-style names (for example “facing right” forms), implying Unicode-era variant support in the dataset.
- Chunk ends mid-record (`unlo...`), confirming this is only a partial view.

### Dependencies
- Upstream emoji taxonomy/annotation source (typically Unicode/CLDR-style naming/keywords).
- UTF-8-safe loading/parsing for Thai text.
- GTK emoji search/picker code that understands this binary record format.

### Integration role
Acts as a Thai locale search dictionary for emoji UI:
- Users can find emoji using Thai or English keywords.
- Picker/search relevance depends on these alias lists and translations.
- Likely loaded alongside equivalent locale files for other languages.

### Risks / maintenance concerns
- Binary format fragility: manual edits can corrupt offsets/record boundaries.
- Locale drift: missing updates when new Unicode emoji are added.
- Search quality issues from inconsistent Thai synonyms/transliteration choices.
- Potential encoding/display regressions if UTF-8 handling breaks.

### Study notes
- Treat file as generated artifact unless build scripts explicitly support round-trip editing.
- To audit quality, compare a few emoji entries across locales and against current CLDR annotations.
- For reverse-engineering format, inspect adjacent GTK emoji data loader/generator code before changing anything.

### Chunk 2: `chunk-829cb2dfdf99-00002-of-00002`

## `sources/desktop/gtk/gtk/emoji/th.data` (chunk `chunk-829cb2dfdf99-00002-of-00002`)

### Purpose
This chunk is part of GTK’s Thai (`th`) emoji metadata blob, used for localized emoji naming and keyword search. It appears to power Thai-language lookup in an emoji picker/search UI.

### Important symbols/configuration observed
- Content is **NUL-separated UTF-8 strings** with mixed English + Thai terms.
- This portion covers many emoji groups:
  - tools/weapons/medical (`hammer`, `syringe`, `pill`, etc.)
  - facilities/signage (`restroom`, `no entry`, `passport control`, etc.)
  - arrows/media controls (`play`, `pause`, directional arrows)
  - religion/zodiac/math/symbols
  - geometric colored shapes
  - flags (country flags and GB subdivisions like `gbeng`, `gbsct`, `gbwls`)
- The tail of the chunk contains long sequences of numeric-looking binary data, likely **offset/index tables** for fast lookup rather than plain text content.

### Dependencies
- Depends on GTK emoji-search/chooser code that knows this binary format.
- Semantically depends on Unicode emoji set + locale annotations (likely CLDR-derived).
- Must stay structurally aligned with sibling locale blobs (other `*.data` files).

### Integration role
Acts as a locale data asset loaded at runtime for Thai emoji search/matching (name + aliases/keywords), not as executable logic.

### Risks
- Manual edits are high-risk: offset/index corruption can break parsing/search.
- Thai localization quality issues (typos/inconsistent transliteration) directly hurt search recall.
- Region/political naming in flag labels can become outdated or sensitive.
- Encoding/normalization mistakes (Thai combining marks) may cause non-matches.

### Study notes
- Treat this as generated binary resource unless generator pipeline says otherwise.
- To understand format, diff against another locale file and map record boundaries + index tables.
- Add/verify validation for UTF-8 integrity, offset bounds, and duplicate/conflicting keywords before regeneration.
