## `sources/gaming/wine/nls/icudtl.dat` (chunk `16777216-17039360`)

### Purpose
This chunk is binary ICU data (not source code), likely part of CLDR locale resources used for:
- language/script/region display names
- collation/sorting labels
- numbering systems
- calendar labels (including `ISO-8601`)

### Important symbols/configuration seen in chunk
- Repeated ICU resource-bundle markers: `ResB`
- Many locale/script tags and names in UTF-16-like encoding (Arabic, Cyrillic, Spanish/Catalan-like strings, etc.)
- Repeated config-like terms in multiple languages:
  - `ISO-8601`
  - `Big5`, `GB2312`
  - `Unicode`
  - placeholders like `{0}`
- Large table-like blocks and offset/index-looking binary runs, indicating structured resource maps rather than free text.

### Dependencies
- Consumed by ICU runtime data loaders (resource bundle APIs, collation/locale services).
- Depends on exact ICU data format/version compatibility (the consumer binary must match this data schema/version).

### Integration role
- In Wine’s `nls` area, this file provides localization primitives for apps/components relying on ICU (sorting, locale display text, numbering/calendar metadata).
- This chunk appears to be in the locale-display/resource-heavy region (many translated labels and locale metadata).

### Risks
- Manual byte edits are high risk: can break bundle indexes/offset tables and make ICU data unreadable.
- Version mismatch risk: replacing with data from different ICU build can cause runtime failures or incorrect locale behavior.
- Drift risk: outdated CLDR/ICU data can give stale language names/sorting behavior.

### Study notes
- Treat as generated binary artifact.
- For inspection, use ICU tooling (`icupkg -l`, `icupkg -x`) or Unicode-aware string extraction (`strings -el`) rather than hex-only viewing.
- If research needs provenance, map this chunk back to extracted `.res` entries and compare against upstream ICU data package of the same version.
