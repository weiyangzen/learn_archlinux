## Chunk Notes — `sources/gaming/wine/nls/locale.nls` (bytes `262144-524288`)

**Purpose (from this chunk)**
- This is a dense binary locale dataset, not source code: mostly UTF-16LE strings plus index/offset tables.
- The visible content is centered on locale identity and formatting metadata (language tags, region/script variants, calendars, date/time formats, month/day names, currencies, localized display names).

**Important symbols / configuration visible**
- Large locale-tag inventory: base tags (`en`, `ar`, `zh`, etc.), region tags (`en-US`, `fr-FR`, `ar-SA`, ...), script variants (`Latn`, `Cyrl`, `Arab`, `Hans`, `Hant`), and extended variants/collations (`*_stroke`, `*_phoneb`, `u-co-*` style forms).
- “Invariant” locale artifacts appear explicitly (`IVL`, “Invariant Language”, invariant date/time templates).
- Windows-style locale formatting patterns are embedded (examples visible: `HH:mm:ss`, `MM/dd/yyyy`, `yyyy-MM-dd`, calendar/day/month strings).
- Many localized language/country/currency names are present (Afar, Afrikaans, Arabic, etc.), indicating this chunk contains multilingual display resources, not only IDs.

**Dependencies / integration role**
- Inference from path/name: this file is a runtime NLS data blob consumed by Wine locale/NLS APIs (e.g., LCID/name resolution and formatting APIs).
- Integration role is lookup-backed behavior: mapping locale identifiers to formatting/culture data used by date/time/number/currency and locale-name APIs.

**Risks**
- Binary, offset-driven structure: manual edits are high-risk (offset corruption, broken string references).
- Alias/variant breadth is large; subtle fallback errors are likely if generator rules drift.
- Mixed legacy + modern locale identifiers in one table increases compatibility complexity.
- Hard to diff/review semantically in raw binary form; regressions may hide until runtime.

**Study notes**
- Treat this as generated/compiled data; prefer tracing the generator/source schema over editing bytes.
- For reverse-mapping this chunk, extract UTF-16 strings and correlate nearby offset tables to recover record structure.
- Compare adjacent chunks to separate: (1) index/record blocks vs (2) localized string pools vs (3) alias/variant tables.
- Validate behavior through locale API tests (especially alias resolution and date/currency formatting for non-Latin locales).
