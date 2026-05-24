# Research: sources/desktop/gtk/gtk/emoji/nb.data

Source group: `group-010591-d3fbc16eaf6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/emoji/nb.data`

**Purpose**
- Locale data blob for GTK emoji search/selection in Norwegian Bokmål (`nb`).
- Encodes emoji display names plus searchable keywords/synonyms (English + Norwegian), spanning major Unicode emoji groups (faces, people, animals, food, symbols, flags, etc.).

**Important symbols/configuration observed**
- Binary-like structure with many control bytes and `NUL` (`\0`) separators.
- Repeated record pattern appears to include:
  - Emoji canonical name (often English),
  - Norwegian translation,
  - Keyword lists (both English and Norwegian forms),
  - Compact index/offset metadata (the dense numeric/control-byte segments).
- Contains locale-specific spellings and variants (e.g., accented characters, Norwegian terms, flag aliases like `gbeng/gbsct/gbwls`).

**Dependencies**
- Depends on GTK emoji chooser/search code understanding this exact on-disk format.
- Depends on upstream emoji taxonomy/labels (Unicode/CLDR-style naming conventions), since content tracks modern emoji sets and localized annotations.
- Depends on correct text encoding handling (UTF-8-like multilingual strings embedded in binary records).

**Integration role**
- Acts as a precompiled lookup/index dataset loaded at runtime for fast emoji search in `nb` locale.
- Likely one member of a per-locale family of `*.data` files used by the same loader.

**Risks**
- High fragility to manual edits: index/offset bytes can desynchronize from strings and break parsing.
- Encoding/normalization issues (`å`, `ø`, `æ`, punctuation variants) can degrade search matching.
- Localization quality drift (inconsistent synonyms, slang, duplicates, mistranslations) directly impacts UX.
- Unicode version skew: missing/new emoji or outdated names can create mismatch with rendered sets.

**Study notes**
- Treat as generated artifact, not hand-edited source.
- Best reverse-engineering path: compare with another locale file and loader/parser code to confirm record boundaries and index semantics.
- For content QA, validate search recall/precision using Norwegian queries (including diacritics and common colloquial terms) rather than raw byte inspection.

