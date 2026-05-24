## `sources/desktop/gtk/gtk/emoji/uk.data` (CHUNK `chunk-9d351bb5ef55-00001-of-00002`, bytes `0-262144`)

### Purpose
Localized emoji metadata for Ukrainian (`uk`) used by GTK’s emoji subsystem: emoji display names plus search keywords/synonyms (English + Ukrainian) for lookup in the picker/search UI.

### Important symbols / data structure observed
- Binary-like blob with many NUL-delimited strings.
- Repeating record pattern is visible:
  - English emoji name (e.g., `grinning face`)
  - Ukrainian localized name
  - English search keywords
  - Ukrainian search keywords
  - Interleaved non-text bytes that look like offsets/index tables/record metadata.
- This chunk covers a large emoji range (faces, people/gestures, families, animals, food, places, transport, weather, celebration, media, tools, etc.).

### Dependencies
- Depends on GTK emoji chooser/search code understanding this exact serialized format.
- Depends on Unicode emoji catalog/version alignment (including gender/skin-tone/facing-right variants and ZWJ-style compositions).
- Depends on correct UTF-8 handling for Cyrillic text and punctuation.

### Integration role
- Acts as a locale search index/input for emoji discovery in GTK UI.
- Provides multilingual discoverability: English aliases + Ukrainian terms improve matching behavior for mixed-language queries.

### Risks / maintenance concerns
- Format is fragile: editing raw bytes can break offsets/indexes and make records unreadable.
- Localization quality issues are visible (typos/inconsistencies/mixed scripts in some entries), which can reduce search recall.
- Synonym drift or duplicate/uneven keyword coverage can produce uneven search relevance.
- If Unicode/CLDR versions change without regenerating this file, picker results can become inconsistent.

### Study notes
- Treat as generated artifact unless project docs explicitly allow manual edits.
- Verify changes via the generator pipeline and runtime emoji search tests (especially Ukrainian keyword matching).
- Cross-check against sibling locale data files and upstream emoji naming/keyword sources for consistency.
- Since this is chunk `1/2`, confirm conclusions after reviewing the second half for footer/index completion patterns.
