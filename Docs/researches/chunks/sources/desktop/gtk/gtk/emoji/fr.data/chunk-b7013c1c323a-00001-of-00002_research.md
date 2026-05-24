## CHUNK Notes — `sources/desktop/gtk/gtk/emoji/fr.data` (bytes 0–262144 of 2)

### Purpose
This chunk appears to be a compiled/localized emoji search dataset for French (`fr`), used by GTK’s emoji picker/search. It maps emoji concepts to searchable terms in both English and French.

### Important symbols / configuration
- Records are NUL-separated and look binary-packed rather than plain text source.
- Repeated pattern per entry (inferred): canonical emoji label (English), localized label (French), English keywords, French keywords, plus compact numeric/offset metadata.
- Content covers many emoji groups in sequence: smileys, people/gestures, body parts, animals, food, objects, symbols, flags.
- Examples visible: `grinning face → visage rieur`, `face with tears of joy`, `French keyword variants`, blood types/buttons, and ISO country flag names.

### Dependencies
- Likely consumed by GTK emoji runtime code (parser/lookup logic in emoji subsystem).
- Semantically depends on Unicode emoji definitions and localization term sources (likely CLDR-style annotations), though this file itself is precompiled data.

### Integration role
- Acts as a locale-specific search index for emoji discovery.
- Enables fuzzy/keyword lookup in French while preserving English aliases/synonyms.
- One file in a family of locale data files; UI likely selects by current locale.

### Risks
- Binary-format fragility: manual edits can corrupt offsets/record boundaries.
- Search-quality drift: outdated emoji set or stale translations/synonyms.
- Encoding/diacritic issues (`é`, apostrophes, ligatures) can break matching if normalization is inconsistent.
- Term consistency risk across entries (mixed register, slang, duplicates).
- Chunk is partial (1/2) and ends mid-flag list, so full-file validation is still needed.

### Study notes
- Treat as generated artifact unless build scripts prove otherwise.
- For deeper research: locate producer pipeline and reader code, then verify record schema and normalization behavior (accent-folding, case-folding, tokenization).
