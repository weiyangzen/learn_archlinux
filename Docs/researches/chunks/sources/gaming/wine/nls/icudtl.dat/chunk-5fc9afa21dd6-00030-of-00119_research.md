## CHUNK Notes: `sources/gaming/wine/nls/icudtl.dat` (bytes `7602176-7864320`)

### What this chunk appears to be
- A **binary ICU data segment** (not source code), likely part of Chromium/Wine `icudtl.dat` locale resources.
- The chunk is mostly opaque binary, but embedded strings show ICU/CLDR-style payloads.

### Observed symbols / configuration-like markers
- Repeated ICU resource markers: `ResB` (resource-bundle blocks).
- Locale alias keys and tags:
  - `%%ALIAS`
  - `zh_Hans_CN`, `zh_Hant_HK`, `zh_Hant_MO`, `zh_Hans_SG`, `zh_Hant_TW`
- Collation keys:
  - `collations`, `default`, `stroke`
- License text fragment:
  - Unicode copyright/terms reference.
- Large sets of localized currency names and locale text entries (multiple scripts/languages), indicating CLDR-derived formatting/name data.

### Dependencies and runtime coupling
- Depends on **ICU runtime loader semantics** (bundle layout/version must match linked ICU consumer).
- Also coupled to software expecting this exact data package format (Wine/Chromium stack component using ICU APIs).

### Integration role
- Provides runtime i18n data for:
  - locale aliases/fallbacks
  - collation behavior (e.g., stroke ordering)
  - localized display names (notably currencies/languages/regions)
- This is a data backbone for text sorting/search/formatting/UI localization, not executable logic.

### Risks / maintenance concerns
- **Version skew risk**: mismatching `icudtl.dat` with ICU consumer can break locale operations.
- **Corruption risk**: single-byte damage can invalidate bundle parsing.
- **Reviewability risk**: binary diffs are hard to audit in normal code review.
- **Licensing provenance**: includes Unicode data/license material; redistribution should preserve required notices.

### Study notes
- Treat as immutable artifact; avoid manual byte edits.
- For deeper analysis, use ICU tooling (`icupkg`, `icuinfo`, string extraction) and compare against upstream `icudtl.dat` for the same build version.
- Track via checksum/version metadata in research docs to detect accidental drift.
