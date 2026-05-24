## CHUNK Notes: `sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h` (chunk `f2bbcd2f760e-00002-of-00004`)

### Purpose
This chunk is a large generated locale data block used by Qt’s `QLocale` internals.  
It contains per-locale records plus shared UTF-16 string pools for formatting data (list patterns, punctuation/symbols, date/time formats, weekday names).

### Important symbols / configuration seen
- Huge locale record table entries like:
  - `{ ... {84,82,89}, ... } // Turkish/Latin/Turkey`
  - `{ ... } // <Language>/<Script>/<Territory>`
- A trailing all-zero record acts as a sentinel terminator for the locale table.
- Shared constexpr UTF-16 pools:
  - `list_pattern_part_data[]`
  - `single_character_data[]`
  - `date_format_data[]`
  - `time_format_data[]`
  - `days_data[]`
- Encoding detail: values are hex `char16_t` code units, including surrogate pairs for non-BMP characters and bidi/control marks.

### Dependencies
- Tightly coupled to private Qt locale structs/parsers (in `QLocale` private implementation).
- Data format depends on exact field ordering and index interpretation in consuming code.
- Clearly machine-generated; likely tied to Qt locale generation tooling and CLDR-derived inputs.

### Integration role
- Drives runtime localization behavior for:
  - Locale identification (`language/script/territory` combinations).
  - List joining patterns (e.g., “A, B, and C” variants).
  - Locale punctuation/symbol characters.
  - Date/time formatting templates.
  - Localized weekday names (wide/abbrev/narrow-style strings in many scripts).
- Supports regional variants and script variants under the same language (e.g., Serbian Cyrillic/Latin, Kurdish Arabic/Latin, etc.).

### Risks
- **High fragility**: numeric offsets/indexes are opaque and cross-reference multiple pools; manual edits can silently corrupt lookups.
- **Unicode correctness risk**: surrogate pairs, directionality marks, and script-specific punctuation are easy to break.
- **Schema lock-in**: consumer code assumes fixed column order/semantics in each locale row.
- **Maintenance risk**: very hard to review manually; correctness relies on generation pipeline + tests.

### Study notes
- Read row comments first (`// Language/Script/Territory`) to orient yourself.
- Treat row numeric fields as indexed references into pooled tables, not standalone literals.
- Verify changes via generator + locale formatting tests rather than hand editing this header.
- If tracing behavior, map a locale row to the relevant pool offsets (`date_format_data`, `time_format_data`, `days_data`) and decode UTF-16 sequences.
