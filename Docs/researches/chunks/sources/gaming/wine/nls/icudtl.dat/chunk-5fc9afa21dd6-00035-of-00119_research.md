## `sources/gaming/wine/nls/icudtl.dat` (chunk `8912896-9175040`)

### Purpose
This chunk is binary ICU locale/resource data, not executable code.  
The visible UTF-16LE text is dominated by localized **currency display names** (including singular/plural forms and historical variants) across many locales/languages.

### Important Symbols / Configuration Seen
- Repeated `ResB` markers and dense offset/index tables indicate ICU resource-bundle structures.
- Many ISO currency-related strings and special units appear, including:
  - Normal currencies (`USD`, `CNY`, etc. via localized names)
  - Historical forms with year ranges (e.g., entries like `(... 1993–2006)`).
  - Non-circulating/financial units and test-like entries (`XBC`, `XBD`, `UVC`, `UDI`, `WIR`, “unknown currency” variants).
- Locale-specific bundle identifiers are visible in places (e.g., `id`, `id_ID`, `he_IL`, `iu_CA`, `jv_ID` style patterns), suggesting per-locale currency name tables.

### Dependencies
- Requires ICU runtime compatibility with this exact binary format/version.
- Consumed through ICU APIs (currency/number/date localization), not directly by handwritten parser code in this repo chunk.
- Upstream data lineage is likely CLDR-derived currency naming metadata packaged into ICU data blobs.

### Integration Role
- Acts as a shared localization data asset for Wine-related runtime behavior under `sources/gaming/wine/nls/`.
- Enables locale-correct currency labels/symbol handling in UI/output formatting without shipping per-locale text files separately.

### Risks
- **Version mismatch** between ICU library and `icudtl.dat` can break lookups or cause runtime failures.
- **Data corruption/truncation** would impact many locales at once.
- **Staleness** can yield outdated currency names or incorrect historical mappings.
- Apparent “garbled” text in raw view is mostly expected UTF-16LE/binary layout, not necessarily corruption.

### Study Notes
- Treat this as generated/vendor data; avoid manual edits.
- For deeper analysis, inspect with ICU tooling (package/resource listing) and UTF-16LE-aware extraction rather than plain-text viewers.
- If behavior bugs appear, verify ICU data/library version pair first, then locale-specific currency lookup outputs.
