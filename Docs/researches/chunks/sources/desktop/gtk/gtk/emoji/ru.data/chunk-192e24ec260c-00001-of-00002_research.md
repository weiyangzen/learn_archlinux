### CHUNK Notes — `ru.data` (bytes 0–262144)
File: [sources/desktop/gtk/gtk/emoji/ru.data](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/gtk/emoji/ru.data)

**Purpose**
- Binary locale dataset for GTK emoji lookup in Russian.
- Maps emoji to searchable text: English names/aliases plus Russian display names and Russian keyword synonyms.

**Important symbols / configuration (inferred from chunk)**
- NUL-delimited string payloads (`\x00`) with interleaved binary control bytes/offset tables.
- Repeating record pattern appears to be:
  - emoji identifier metadata (binary)
  - English canonical name (e.g., `grinning face`)
  - Russian label (e.g., `широко улыбается`)
  - English search tags
  - Russian search tags
  - binary index/offset segments
- Contains many variant forms: gendered/person-role variants, direction variants (`facing right`), skin/role families, transport/food/etc categories.
- Chunk includes very large lexical coverage (faces, people, family, animals, food, travel, weather, symbols, time).

**Dependencies**
- Consumed by GTK emoji chooser/search infrastructure (loader/parser for `*.data` locale files).
- Indirectly tied to Unicode emoji set/version and localization generation pipeline.

**Integration role**
- Enables Russian-language emoji search and discoverability in desktop UI.
- Provides fallback English terms and broad synonym matching, improving hit rate for mixed-language queries.

**Risks**
- Binary format fragility: manual edits can break offsets/indexes.
- Localization quality drift: slang/informal Russian tags may be inconsistent across entries.
- Version skew risk: if Unicode set updates but data generator/parser mismatch, search gaps appear.
- Duplicate/near-duplicate keywords can bias ranking if scorer is naive.

**Study notes**
- Treat as generated artifact, not hand-edited text.
- For reverse-engineering, compare this chunk with another locale `*.data` to confirm field boundaries.
- Validate parser assumptions with round-trip tests: decode record count, sample emoji lookup, and keyword search behavior.
- Because this is chunk 1/2, final schema confirmation needs cross-check with the remainder of the file.
