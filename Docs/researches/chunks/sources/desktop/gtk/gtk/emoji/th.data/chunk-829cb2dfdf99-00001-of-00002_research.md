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
