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

