## `sources/gaming/wine/nls/icudtl.dat` (chunk `0-262144`)

**Purpose**
- Binary ICU data bundle used for i18n/l10n runtime behavior, not executable code.
- Stores locale resources, collation rules, calendars, time zones, unit formatting, transliteration, normalization, and charset conversion tables.

**Important symbols/configuration observed in this chunk**
- Bundle/version markers: `ResB`, `icudt72l/...` paths, and Unicode copyright/licensing text.
- Core index/resources: `root.res`, `res_index.res`, `icuver.res`, `supplementalData.res`, `zoneinfo64.res`, `windowsZones.res`, `likelySubtags.res`.
- Large resource families visible:
  - Locale data: `<lang>.res`, `<lang>_<REGION>.res`
  - Collation: `coll/*.res`
  - Currency: `curr/*.res`, `currencyNumericCodes.res`
  - Language/region display names: `lang/*.res`, `region/*.res`
  - Units/timezones: `unit/*.res`, `zone/*.res`
  - Break iterators/dictionaries: `brkitr/*.brk`, `*.dict`
  - Charset converters: many `*.cnv` (IBM, Windows, ISO, EUC, GB, etc.)
  - Normalization/security: `nfkc.nrm`, `nfkc_cf.nrm`, `uts46.nrm`, `confusables.cfu`

**Dependencies**
- Consumed by ICU runtime libraries (Unicode/CLDR data consumers), likely via Wine’s globalization stack.
- Data filename/version must match the ICU code expecting `icudt72l` schema.

**Integration role**
- Central data payload enabling culturally correct sorting, formatting, casing, segmentation, and encoding behavior for applications running through Wine.
- Affects many user-visible behaviors (dates, numbers, language names, collation order, timezone names, currency formatting).

**Risks**
- Version skew risk if runtime ICU code and bundled data revision differ.
- Stale bundled data can cause outdated timezone/currency/locale behavior.
- Binary opacity: hard to diff/review; corruption or tampering is hard to detect without checksum/signature checks.
- Large data surface increases footprint and loading cost.

**Study notes**
- Treat as generated/vendor artifact; avoid manual edits.
- For deeper analysis, inspect with ICU tooling (`icupkg -l`, ICU data dump utilities) rather than raw hex/text.
- If auditing regressions, compare resource list and ICU version (`icuver.res`) across builds first.
