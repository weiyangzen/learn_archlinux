# Research: sources/desktop/gtk/gtk/emoji/bn.data

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/gtk/emoji/bn.data`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/gtk/emoji/bn.data/chunk-b3950a12aa82-00001-of-00002_research.md` |
| 2 | 262144-412209 | `Docs/researches/chunks/sources/desktop/gtk/gtk/emoji/bn.data/chunk-b3950a12aa82-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b3950a12aa82-00001-of-00002`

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

### Chunk 2: `chunk-b3950a12aa82-00002-of-00002`

### `sources/desktop/gtk/gtk/emoji/bn.data` (chunk `b3950a12aa82-00002-of-00002`)

- **Purpose**
  - This chunk is part of GTK’s Bengali (`bn`) emoji annotation dataset, used for emoji naming/search.
  - It contains many emoji records with English labels, Bengali labels, and Bengali/English keyword aliases (NUL-separated), plus binary index data.

- **Important symbols/configuration seen**
  - Record pattern repeatedly includes:
    - English emoji name (e.g., `sparkles`, `soccer ball`, `medical symbol`, `flag: ...`)
    - Bengali localized name
    - Search keywords/synonyms (both English and Bengali)
  - Large topical blocks in this chunk:
    - Celebration, sports, tools, media, UI controls, math/sign symbols, religion/zodiac, geometric shapes
    - Extensive country/region flag entries (`flag: XX`, plus `England/Scotland/Wales`)
  - Tail region appears to be dense binary lookup/offset tables (likely for fast runtime access), not plain text content.

- **Dependencies / data provenance (inferred)**
  - Likely consumed by GTK emoji chooser/search codepaths.
  - Likely generated from upstream emoji annotation sources (commonly CLDR-style locale annotations), then serialized into GTK’s compact binary format.

- **Integration role**
  - Enables Bengali-language emoji discovery:
    - localized display names
    - keyword matching across Bengali and fallback English terms
  - Supports category breadth needed by emoji picker UX, including modern flags and symbol/button emoji.

- **Risks / quality concerns**
  - **Binary-format fragility:** manual edits can break offset/index consistency.
  - **Localization quality drift:** visible transliteration inconsistencies/typos and mixed terminology may hurt search relevance.
  - **Political/standards churn:** flag names and region naming can become outdated over Unicode/CLDR releases.
  - **Chunk starts mid-record:** this segment alone is insufficient to validate record boundaries without chunk 1 or parser logic.

- **Study notes**
  - Treat as generated artifact; prefer updating via generator/upstream annotation source, not direct byte editing.
  - For auditing, parse with NUL-aware tooling and verify:
    - per-record field counts
    - UTF-8 validity for Bengali text
    - keyword deduplication/normalization
    - index-table offsets against decoded record boundaries.
