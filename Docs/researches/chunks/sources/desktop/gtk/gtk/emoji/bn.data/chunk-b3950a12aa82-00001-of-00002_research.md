### `sources/desktop/gtk/gtk/emoji/bn.data` (chunk `b3950a12aa82-00001-of-00002`)

**Purpose**
- Binary emoji localization/search dataset for Bengali (`bn`) in GTK.
- Contains emoji display names plus search keywords/synonyms, mixing English tokens and Bengali translations.

**Important symbols / configuration observed**
- Data is NUL-delimited with dense control/length bytes between string groups, so this is serialized/indexed data rather than plain text.
- Repeating record shape appears to be: emoji key/name -> Bengali label -> English search tags -> Bengali search tags -> binary metadata.
- Includes many variant forms (gendered roles, right-facing variants, accessibility/person variants, family compositions), which implies explicit per-sequence indexing rather than runtime composition.
- Vocabulary spans standard emoji groups: faces, people/gestures, animals, food, travel, weather, clocks, etc.

**Dependencies**
- Must be consumed by GTK emoji lookup/search code that expects this exact binary layout.
- Semantics depend on Unicode emoji sequences and Bengali locale strings (likely CLDR-derived or generator-produced source upstream).

**Integration role**
- Powers Bengali emoji discovery in UI (name matching and keyword search), while retaining English aliases for broader match behavior.
- Acts as locale-specific data input to a shared emoji picker/index pipeline.

**Risks**
- Manual editing is high-risk: binary offsets/lengths can break parsing.
- Translation/keyword quality issues are visible (inconsistencies, transliteration noise, occasional odd wording), which can reduce search quality.
- Potential encoding/corruption sensitivity: mixed control bytes + multilingual UTF-8 text requires strict tooling.
- High maintenance surface due to many explicit variant entries; drift is likely when Unicode adds/changes emoji.

**Study notes**
- Treat as generated artifact unless generator/source mapping is confirmed.
- For deeper analysis, inspect with binary-safe tools (`hexdump`, `xxd`, `strings -el/-n`) and compare against other locale `.data` files to infer exact record schema.
- Because this is chunk 1/2, later sections of the file may contain additional categories and could refine the inferred record format.
