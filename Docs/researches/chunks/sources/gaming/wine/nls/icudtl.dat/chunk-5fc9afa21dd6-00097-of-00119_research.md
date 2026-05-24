## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `25165824-25427968`)

### Purpose
This chunk is binary ICU data, not source code.  
From visible UTF-16 strings, it primarily contains **localized measurement/unit formatting data** (likely CLDR-derived) used by ICU at runtime.

### Important symbols/configuration observed
- Repeated parameter placeholder patterns like `{0}` indicate ICU message/unit templates.
- Many singular/plural and grammatical-form variants of units (for example: meter/second, square/cubic units, imperial/us gallons, BTU, Celsius/Fahrenheit, kWh/100km, ppm).
- Multiple locales are present in the same chunk (examples visible in French, Polish/Slavic forms, Portuguese-like forms, Gaelic-like forms, Hausa locale tags such as `ha_GH`, `ha_NE`, `ha_NG`).
- Repeated `ResB` markers and dense offset/index-like bytes indicate **ICU resource bundle structures** rather than plain text tables.

### Dependencies
- Consumed by ICU runtime code (unit/date/number/message formatting layers).
- Must match the expected ICU data format/version used by the Wine/Chromium component loading `icudtl.dat`.

### Integration role
- Provides runtime locale text and grammar for user-facing formatting in apps running under Wine (or bundled Chromium-like components), especially for:
  - unit names/abbreviations,
  - plural/case-dependent inflections,
  - regional measurement conventions.

### Risks
- Manual editing is high risk: binary format integrity, offsets, and bundle tables can break easily.
- ICU library/data version mismatch can cause lookup failures or silent fallback to wrong locales.
- Corruption here can surface as broken localization, wrong unit strings, or runtime data load errors.

### Study notes
- Treat as build artifact; analyze with ICU tooling (`icupkg`, `icuinfo`, bundle dump tools), not text editors.
- For semantic audits, trace back to upstream CLDR/ICU source data and regeneration pipeline instead of patching bytes directly.
