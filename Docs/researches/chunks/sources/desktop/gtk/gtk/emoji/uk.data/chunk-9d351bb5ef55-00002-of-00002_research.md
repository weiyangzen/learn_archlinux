## `sources/desktop/gtk/gtk/emoji/uk.data` (chunk `262144-367857`)

- **Purpose**
  - Binary locale dataset for GTK emoji metadata in Ukrainian (`uk`), used for emoji naming/search rather than UI logic.
  - This chunk is the later portion: office/tools/medical/signage/media controls/geometric shapes/flags plus trailing index/offset tables.

- **Important symbols / configuration visible in chunk**
  - Repeating record pattern appears to be NUL-separated fields: English emoji name, Ukrainian display name, English keywords, Ukrainian keywords.
  - Dense coverage of categories: objects (`wrench`, `syringe`), signs (`no entry`, `warning`), controls (`play button`, `repeat button`), symbols (`plus`, `infinity`), and flags (`flag: XX`, plus `gbeng/gbsct/gbwls`).
  - Includes locale-specific synonym sets (multiple Ukrainian forms per emoji), which likely drive search recall/ranking.
  - End of chunk contains long binary numeric blocks (likely lookup/index/offset tables for fast runtime access).

- **Dependencies**
  - Depends on GTK emoji data-loading/search code (consumer side) and upstream emoji/CLDR annotation sources (producer side).
  - Implicit dependency on stable binary layout/offset contract; parser and data generator must match exactly.

- **Integration role**
  - Provides the Ukrainian search lexicon for emoji picker/autocomplete in GTK.
  - Acts as a precompiled asset: runtime reads this file directly for localized lookup performance.

- **Risks**
  - Manual edits are high risk: any byte-length change can invalidate trailing offsets/indexes.
  - Localization quality risk: typo/inconsistency examples are visible in keywords; impacts discoverability.
  - Drift risk: emoji naming/political labels (country/region names, symbol wording) can age and require regeneration from newer upstream data.
  - Binary format obscures review diffs, making regressions hard to detect without tooling.

- **Study notes**
  - Treat this as generated artifact; prefer tracing and editing the source generator/annotation inputs, not this `.data` file directly.
  - For further research, inspect:
    - loader/parser code that reads `*.data` emoji locale files,
    - generation scripts for GTK emoji locale assets,
    - sibling locale files (same format) to confirm field/index structure and validate assumptions.
