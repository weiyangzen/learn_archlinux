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
