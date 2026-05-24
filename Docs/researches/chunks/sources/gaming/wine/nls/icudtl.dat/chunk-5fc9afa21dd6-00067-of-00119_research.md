## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (`chunk-5fc9afa21dd6-00067-of-00119`)

### Purpose (in this chunk)
This slice is **ICU locale/resource data**, not executable code.  
It appears to contain:
- Resource-bundle records (`ResB` markers),
- Large locale-string tables (many language/script names across locales),
- Collation/transliteration labels (e.g., pinyin/zhuyin/stroke-like terms, `GB2312`, `Big5`, `UNGEGN`, `US BGN`).

### Important symbols / configuration-like identifiers seen
- `ResB` blocks (ICU resource bundle sections).
- Locale/script keys like `ff_Latn_*` variants (`CM`, `GN`, `MR`, `SN` visible nearby).
- Collation and sorting terminology (stroke/radical/pinyin/zhuyin-like labels in multiple languages).
- Calendar/numbering system labels (ISO-8601, traditional/simplified Chinese numerals, script-specific digits).

### Dependencies
- Consumed by the **ICU runtime** linked into Wine-associated components.
- Must match the **exact ICU data/schema version** expected by the linked ICU library.
- Indirectly tied to CLDR/Unicode data generation used when this `icudtl.dat` was built.

### Integration role
This chunk supports runtime i18n behavior:
- Language/script display names,
- Locale-aware collation/sorting rules,
- Transliteration naming/standards labels,
- Calendar/numbering metadata used by formatting APIs.

### Risks
- **Binary corruption** at these offsets can cause ICU lookup failures, crashes, or silent localization errors.
- **Version mismatch** (data file vs ICU library) can break parsing/resource resolution.
- Manual editing is unsafe; offsets/index tables are binary-structured.

### Study notes
- Treat this file as generated artifact; do not patch manually.
- For deeper inspection, use ICU-aware tooling (`icupkg`/ICU dump tools) rather than raw hex/strings.
- If investigating behavior regressions, map affected locale/collation keys from app logs to resource names in this data bundle.
