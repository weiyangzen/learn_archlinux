### `sources/desktop/gtk/gtk/emoji/nl.data` (CHUNK `e500de3c6abf-00001-of-00002`, bytes `0-262144`)
**Purpose**
- Binary locale dataset for GTK emoji search/indexing in Dutch (`nl`).
- This chunk contains many emoji entries with English canonical names plus Dutch localized names/keywords (e.g., `grinning face` / `grijnzend gezicht`), covering faces, people, activities, objects, symbols, and country flags.

**Important symbols / configuration visible in this chunk**
- Locale is effectively `nl` (Dutch vocabulary throughout).
- Repeating record pattern is visible:
  - emoji name in English
  - localized Dutch label
  - English search keywords
  - binary control/index bytes
  - Dutch search keywords
- The file is NUL-delimited with dense non-text byte regions (likely offsets/index tables / compact encoding metadata).
- Includes newer emoji concepts (e.g., accessibility variants, gender variants, facing-direction variants), suggesting Unicode-era-aware data.

**Dependencies**
- Consumed by GTK emoji UI/search code (emoji chooser / filter logic).
- Likely generated from upstream emoji/CLDR-style sources plus GTK-specific packing tooling.
- Tightly coupled to the parser/loader for this exact binary layout and to Unicode emoji version used at generation time.

**Integration role**
- Provides localized search behavior: users can find emoji using Dutch terms while preserving canonical emoji mapping.
- Acts as runtime lookup/index data rather than source logic.

**Risks**
- Format fragility: any byte-level corruption or parser mismatch can break lookup.
- Localization quality drift: slang/keyword choices may be inconsistent or culturally dated.
- Unicode/version skew: if app logic and data are from different emoji versions, search/display gaps can appear.
- Hard to review manually due to binary packing; regressions are easy to miss without tooling.

**Study notes**
- Treat this as generated artifact; avoid hand-editing.
- For deeper understanding, compare with sibling locale files (e.g., `en.data`) and locate the generator in the GTK emoji pipeline.
- Use `strings`, `hexdump`, and parser-side struct definitions together; this chunk alone shows content clearly but not full binary schema definition.
