## Chunk Notes: `sources/gaming/wine/nls/icudtl.dat` (bytes `16515072-16777216`)

### Purpose
This chunk is binary ICU resource data (not source code). It appears to hold locale/i18n tables used at runtime for formatting, collation, script/number systems, calendar handling, and timezone key/type normalization.

### Important Symbols / Configuration Seen
- Repeated resource-bundle markers like `ResB` indicate embedded ICU resource blocks.
- Explicit ICU data path strings such as:
  - `/ICUDATA/timezoneTypes/bcpTypeAlias/tz`
  - `/ICUDATA/timezoneTypes/typeAlias/timezone`
  - `/ICUDATA/timezoneTypes/typeMap/timezone`
- Unicode locale extension keyword data and value maps are present, including keys like:
  - `calendar`, `collation`, `currency`, `numbers`, `timezone`, `measure`, `hours`
- Calendar/collation/system option values are embedded (examples visible):
  - calendars: `gregorian`, `buddhist`, `islamic-*`, `japanese`, `persian`, `iso8601`
  - collation options: `search`, `searchjl`, `stroke`, `pinyin`, `phonebook`, strength/case options
- Large ISO-like code tables visible:
  - currency codes (`usd`, `eur`, `jpy`, etc.)
  - script/number system codes (`arab`, `deva`, `thai`, `hanidec`, etc.)
- Many UTF-16 locale strings (day/month names, relative-time phrases, date/time patterns, placeholders like `{0}`), across many languages/scripts.

### Dependencies
- Consumed by ICU runtime data loader in the surrounding stack (Wine/embedded Chromium-style components).
- Tightly coupled to the ICU version expected by binaries that read this file.

### Integration Role
- Provides runtime internationalization behavior without recompiling code:
  - locale display names
  - date/time/number/currency formatting patterns
  - collation/sorting behavior
  - timezone alias/type canonicalization

### Risks
- Any byte-level corruption breaks table offsets and can cause load/runtime failures.
- ICU-library/data version mismatch can produce incorrect locale behavior or load errors.
- Hard to review manually; semantic changes are opaque in binary diffs.
- Locale correctness/staleness risk if CLDR/ICU data is old.

### Study Notes
- Treat as generated/vendor data; avoid manual edits.
- For analysis, use ICU tooling (`icupkg`, `icuinfo`, `strings`) and compare against known ICU builds.
- If behavior is wrong, verify:
  1. which ICU version the executable expects,
  2. whether this `icudtl.dat` was produced from matching data sources.
