# Research: sources/desktop/qtbase/src/corelib/time/qromancalendar_data_p.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/corelib/time/qromancalendar_data_p.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/corelib/time/qromancalendar_data_p.h/chunk-bc3ef3c78a32-00001-of-00002_research.md` |
| 2 | 262144-428571 | `Docs/researches/chunks/sources/desktop/qtbase/src/corelib/time/qromancalendar_data_p.h/chunk-bc3ef3c78a32-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bc3ef3c78a32-00001-of-00002`

### `sources/desktop/qtbase/src/corelib/time/qromancalendar_data_p.h` (chunk `00001/00002`)

- **Purpose**
  - Internal, generated locale data for `QRomanCalendar` in Qt Core.
  - Encodes localized Roman-calendar month names (many languages/scripts/territories) in compact tables, not hand-written logic.
  - Header explicitly warns it is private/internal and version-volatile.

- **Important symbols/configuration**
  - `namespace QtPrivate::Roman`
  - `static inline constexpr QCalendarLocale locale_data[]`
    - Per-locale records keyed by numeric `lang/script/territory` IDs.
    - Each row stores offsets/sizes into shared string storage for month name forms (comments indicate long/short/narrow and stand-alone vs formatting variants).
    - Ends with a sentinel “trailing zeros” row.
  - `static inline constexpr char16_t months_data[]`
    - UTF-16 packed string blob with semicolon-delimited month labels across locales.
    - Includes many scripts (Latin, Cyrillic, Arabic, Han, Devanagari, etc.), including surrogate-pair code points.
  - Generation metadata:
    - Generated on **2025-11-13** from **CLDR v48**.
    - Regeneration path: `cldr2qlocalexml.py` + `qlocalexml2cpp.py` under `qtbase/util/locale_database/`.

- **Dependencies**
  - Depends on `QCalendarLocale` type definition (external to this chunk).
  - Consumes CLDR-derived locale IDs that must match Qt’s internal language/script/territory enum tables.
  - Used by `QRomanCalendar` runtime lookup code (not shown in this chunk).

- **Integration role**
  - Data backend for locale-sensitive Roman-calendar month naming in Qt (likely backing month-name APIs through locale/calendar layers).
  - Enables fallback/reuse by pointing many locales to shared offsets rather than duplicating strings.

- **Risks**
  - Manual edits are unsafe: generator-managed and likely overwritten.
  - High coupling risk: if locale ID tables or row field semantics change elsewhere, offsets/indices can become invalid.
  - Data integrity risk: any offset/length mismatch can produce wrong strings or out-of-bounds reads.
  - Size/perf tradeoff: very large constexpr tables increase binary/read-only data footprint.
  - This chunk is partial; validating complete table consistency requires chunk 2.

- **Study notes**
  - Next step: inspect `qromancalendar.cpp` (or equivalent) to map each `QCalendarLocale` field to exact lookup behavior.
  - Verify how fallback works (`language+script+territory` resolution and sentinel handling).
  - Confirm semicolon parsing and UTF-16 handling for surrogate pairs and combining marks.

### Chunk 2: `chunk-bc3ef3c78a32-00002-of-00002`

## CHUNK Notes — `sources/desktop/qtbase/src/corelib/time/qromancalendar_data_p.h` (bytes 262144–428571)

### Purpose
This chunk is the **tail of a generated localization data table** for the Roman/Gregorian calendar in Qt Core.  
It is almost entirely encoded string/codepoint payload (hex literals), then file/namespace closure.

### Important symbols / configuration seen
- `namespace QtPrivate::Roman` closing brace appears at end.
- `// GENERATED PART ENDS HERE` marker confirms tool-generated content.
- `QT_END_NAMESPACE`
- Include guard terminator: `#endif // QROMANCALENDAR_DATA_P_H`
- Data pattern: long `0x....` sequences with `0x3b` (`;`) separators, indicating packed token lists.

### What this chunk contains (observable)
- Large multilingual month-name datasets across many scripts (Latin, Cyrillic, Arabic-derived, Indic, etc.).
- Multiple forms per locale are likely packed together (full, abbreviated, narrow/alt forms), based on repeated 12-item blocks and semicolon-delimited variants.
- Some entries use combining marks/surrogate pairs, so payload is not plain ASCII and includes complex Unicode sequences.

### Dependencies / integration role
- This header is data-only and is expected to be consumed by Roman calendar/locale formatting code in Qt Core.
- It relies on Qt namespace macros and compile-time inclusion conventions.
- Upstream dependency is likely a locale-data generation pipeline (inferred from generated marker and structure).

### Risks
- **Manual edits are high-risk**: easy to break offsets/order/separators in packed tables.
- Unicode normalization/encoding mistakes could corrupt specific locale outputs.
- Any mismatch between generator assumptions and consumer parser logic can cause wrong month rendering.
- Large static table contributes to binary/data footprint.

### Study notes
- Treat this file as an artifact, not handwritten source.
- For behavior changes, inspect/modify the generator and locale source data, then regenerate.
- Validate changes with locale-format tests across scripts, especially RTL and combining-character-heavy locales.
