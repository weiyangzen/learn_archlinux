## CHUNK: `sources/desktop/gtk/gtk/emoji/ru.data` (bytes `262144-356037`)

### Purpose
This chunk appears to be the Russian emoji localization/search dataset used by GTK emoji features. It maps emoji entries to:
- English canonical names (`"chart increasing"`, `"wheelchair symbol"`, `"flag: United States"`)
- Russian display names (`"диаграмма роста"`, `"значок «для инвалидов»`, `"флаг: Соединенные Штаты"`)
- Russian/English keyword aliases for lookup.

### Important Symbols / Configuration Observed
- **NUL-separated string records** with mixed text and binary control bytes.
- Repeating per-entry pattern: canonical label -> localized label -> keyword list(s).
- Large trailing **binary index/offset tables** (dense numeric/byte blocks) likely for fast lookup.
- This chunk covers many categories: tools, medical/safety signs, arrows/media controls, religious/zodiac symbols, geometric shapes, and a long run of country/region flags.

### Dependencies
- Depends on GTK emoji search/index loader expecting this exact binary/string layout.
- Depends on Unicode emoji identifiers and locale-specific annotation content (likely generated from upstream emoji annotation sources).

### Integration Role
- Runtime data source for Russian emoji picker/search/autocomplete.
- Enables matching by Russian synonyms, transliterated terms, and English fallback names.

### Risks
- **Binary format fragility**: manual edits can corrupt offsets/indexes and break lookup.
- **Localization quality issues**: visible typos/inconsistencies in some Russian aliases can hurt search relevance.
- **Terminology sensitivity**: some keywords may age poorly or be culturally/politically sensitive.
- **Upstream drift**: emoji set/version changes can desync names/keywords if regeneration is not consistent.

### Study Notes
- Treat this as **generated artifact**, not hand-maintained text.
- If changes are needed, locate and modify the **generator/source annotations**, then rebuild `ru.data`.
- For debugging, inspect neighboring locale files and loader code to confirm record boundaries and index-table semantics before touching data.
