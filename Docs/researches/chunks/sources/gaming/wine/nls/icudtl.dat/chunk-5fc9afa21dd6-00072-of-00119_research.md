## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `18612224-18874368`)

### Purpose
This chunk is part of ICU’s compiled data bundle (`icudtl.dat`), not source code. It stores locale/resource payloads used at runtime for internationalization: localized names, script labels, calendar variants, collation/sort labels, numeric-system labels, and related CLDR-derived strings.

### Important structures/symbols seen in this chunk
- Repeated `ResB` blocks: strongly indicates ICU resource bundle sections.
- Many locale/script identifiers embedded in text (examples: `sr_Latn_BA`, `sr_Cyrl_BA`, `sr_RS`, `su_Latn_ID`, `shi_Tfng_MA`, `sd_Arab_PK`).
- Large UTF-16LE multilingual string payloads (Cyrillic, Latin, Arabic, etc.).
- Repeated option labels for:
  - calendar variants (`ISO-8601`, Islamic variants, Gregorian, etc.)
  - collation/sort variants (`Big5`, `GB2312`, Unicode/default collation)
  - script/numeric naming (e.g., Arabic/Devanagari/etc. digit/script labels)
  - 12h/24h time-cycle strings.

### Dependencies and integration role
- Consumed by ICU runtime libraries (data-driven lookup, not executable logic).
- In Wine context (`wine/nls` path), this file underpins locale-aware behavior (formatting, sorting, language/script display names) for components relying on ICU data.
- Tight version coupling: the loading ICU library must match this data format/version.

### Risks
- Binary opacity: hard to review via normal diffs; regressions can hide in data updates.
- Version mismatch risk between ICU library and `icudtl.dat` can break locale behavior or load paths.
- Corruption/truncation risk is high-impact because many locale operations depend on this file.
- Size/perf footprint: large data blob affects packaging/startup I/O.

### Study notes
- Treat this as generated/vendor data; don’t hand-edit.
- For deeper analysis, use ICU tooling (`icupkg`, `icuinfo`, resource dump tools) to list bundle names and verify format/version.
- When auditing changes, prefer checksum + ICU version mapping + targeted extraction of changed resource bundles over raw binary diff.
