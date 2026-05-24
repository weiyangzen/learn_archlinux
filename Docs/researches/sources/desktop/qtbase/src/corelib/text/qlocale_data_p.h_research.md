# Research: sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h/chunk-f2bbcd2f760e-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h/chunk-f2bbcd2f760e-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h/chunk-f2bbcd2f760e-00003-of-00004_research.md` |
| 4 | 786432-809443 | `Docs/researches/chunks/sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h/chunk-f2bbcd2f760e-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f2bbcd2f760e-00001-of-00004`

## `sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h` (CHUNK `f2bbcd2f760e-00001-of-00004`)

### Purpose
Internal Qt locale data header (not public API) that embeds generated CLDR-backed tables used by `QLocale` and related internals for locale resolution and formatting behavior.

### Important symbols/config in this chunk
- `AlphaCode`
  - Compact 3-letter alpha-code storage via 5-bit fields (`c1/c2/c3`), plus `decode()`.
  - Equality uses `memcmp` guarded by `std::has_unique_object_representations_v<AlphaCode>`.
- `LanguageCodeEntry`
  - Holds ISO code variants (`part1`, `part2B`, `part2T`, `part3`).
- Generated metadata block
  - States generation date/source: CLDR `v48.2`, generated `2026-05-06`.
  - Regeneration pipeline noted: `cldr2qlocalexml.py` + `qlocalexml2cpp.py`.
- `likely_subtags[]` (`QLocaleId` pairs)
  - Massive mapping of partial locales to expanded likely locale/script/territory (e.g., `zh -> zh_Hans_CN`, fallback `und -> en_Latn_US`).
- `locale_index[]` (`quint16`)
  - Maps language enum slots to starting indices in locale data (with many `0` entries for unsupported/unmapped direct records).
- `locale_data[]` (`QLocaleData`)
  - Dense per-locale records (language/script/territory + many compacted offsets/format settings for numbers, dates, currency, etc.).
  - This chunk includes only the beginning of this table and ends mid-record.

### Dependencies
- Includes `QtCore/private/qlocale_p.h` for core types (`QLocaleId`, `QLocaleData`, related enums/layout).
- Uses `<array>` and `<cstring>` (`std::memcmp`).

### Integration role
- Acts as static data backbone for locale parsing/normalization and formatting defaults across Qt Core.
- Likely read by `QLocale` lookup/formatting code paths to:
  - canonicalize/expand locale tags,
  - choose script/territory defaults,
  - resolve symbols and formatting patterns.

### Risks
- Marked `Qt-Security score: critical reason: data-parser`: malformed or inconsistent data can affect locale parsing paths.
- Extremely index-dense generated tables: manual edits are high-risk (offset corruption, silent mismatches).
- Cross-table consistency is critical (`likely_subtags`, `locale_index`, `locale_data`, and external string tables not shown in this chunk).
- `AlphaCode` bitfield representation relies on object representation guarantees; guarded, but still sensitive to toolchain/ABI assumptions.

### Study notes
- Treat this as generated artifact; inspect generator scripts and source CLDR transforms for behavior changes.
- For debugging locale anomalies, trace:
  1. input locale -> `likely_subtags`,
  2. language -> `locale_index`,
  3. resolved row in `locale_data`.
- This is only chunk 1/4; full understanding requires later chunks (remaining `locale_data` plus any additional tables/functions).

### Chunk 2: `chunk-f2bbcd2f760e-00002-of-00004`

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

### Chunk 3: `chunk-f2bbcd2f760e-00003-of-00004`

## CHUNK: `sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h` (bytes `524288-786432`)

### Purpose
This chunk is a large generated locale-data segment used by Qt’s internal locale layer. It stores multilingual strings and code mappings as compile-time tables, not logic.

### Important Symbols / Configuration Seen
- `byte_unit_data` (`char16_t[]`): localized byte/unit labels (`kB`, `MB`, `KiB`, etc.) and language-specific variants.
- `am_data`, `pm_data` (`char16_t[]`): localized AM/PM markers across many scripts/languages.
- `currency_symbol_data` (`char16_t[]`): currency symbols/abbreviations.
- `currency_display_name_data` (`char16_t[]`): long-form localized currency names.
- `currency_format_data` (`char16_t[]`): formatting templates (ordering, spacing, bidi markers, negative forms).
- `endonyms_data` (`char16_t[]`): localized language/country self-names.
- `language_name_list` (`char[]`): NUL-separated English language names.
- `language_name_index` (`quint16[]`): offsets into `language_name_list`.
- `languageCodeList` (`std::array<LanguageCodeEntry, 349>`): per-language 2-letter/3-letter code mappings.
- Start of `script_name_list` is visible at chunk end (truncated).

### Dependencies
- Qt integer/types (`quint16`) and likely Qt locale enums/types defined elsewhere in the same file or nearby.
- `std::array`.
- UTF-16 data (`char16_t`) plus plain `char` pools.
- Implicit dependency on strict index/table alignment across arrays.

### Integration Role
This data is the lookup backbone for locale APIs (formatting units/currencies, AM/PM text, language names/codes, endonyms). Runtime locale code likely indexes these tables by enum/ID and parses delimiter-separated sequences (`;`-separated UTF-16 payloads).

### Risks
- High coupling between offsets, enum ordering, and table size; any mismatch can cause wrong-localization lookups.
- Generated-data edits are brittle if done manually.
- UTF-16 + bidi/control characters make debugging and diff review error-prone.
- Large static tables increase binary/data footprint and cache pressure.
- Truncation-sensitive: this chunk starts/ends mid-structure, so correctness depends on neighboring segments.

### Study Notes
- Treat this as generated artifact; trace generation pipeline before changing content.
- Verify consumers of `language_name_index` and `LanguageCodeEntry` for bounds/consistency checks.
- If auditing regressions, focus on delimiter parsing, index math, and enum-to-row mapping first.

### Chunk 4: `chunk-f2bbcd2f760e-00004-of-00004`

## `sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h` (CHUNK `f2bbcd2f760e-00004-of-00004`)

### Purpose
This chunk is the tail of a generated locale data header, defining compact lookup tables for script and territory metadata used by Qt locale/text internals.

### Important symbols and configuration
- `script_name_list`: NUL-separated script display names (e.g., `Cyrillic`, `Traditional Han`, `Hanifi Rohingya`).
- `script_name_index[]`: `quint16` offsets into `script_name_list`, keyed by script enum order (`// AnyScript`, `// Arabic`, etc.).
- `script_code_list`: concatenated 4-letter ISO 15924 script codes (`Arab`, `Cyrl`, `Hant`, `Rohg`, ...), aligned to the same script ordering.
- `territory_name_list`: NUL-separated territory names (countries, macro-regions, special regions like `European Union`, `world`).
- `territory_name_index[]`: `quint16` offsets into `territory_name_list`, keyed by territory enum order.
- `territory_code_list`: concatenated territory codes, mostly ISO 3166-1 alpha-2 plus numeric/macro codes (`150` Europe, `419` Latin America, `001` world).
- Boundary marker: `// GENERATED PART ENDS HERE`, then `QT_END_NAMESPACE`.

### Dependencies
- Relies on Qt core types/macros visible in this header context (`quint16`, `QT_END_NAMESPACE`).
- Implicitly coupled to enum ordering for scripts/territories used elsewhere in `QLocale` internals; comments show exact expected key names.
- Generated-data pipeline dependency: this file section is not intended for manual maintenance.

### Integration role
- Provides constant-time index-based mapping from internal script/territory IDs to:
  - user-facing names,
  - standardized short codes.
- Used by locale formatting/parsing and likely by APIs exposing script/territory names/codes.

### Risks
- High fragility if enum order and table order diverge (wrong names/codes returned silently).
- Offset corruption risk: each index must match exact byte position in NUL-separated blobs.
- Mixed legacy/alias naming (`Sourashtra` string with `// Saurashtra`, `Hanifi` comment vs `Rohg` Hanifi Rohingya) can cause confusion in audits.
- Manual edits are risky because this is generated data; regeneration should be authoritative.

### Study notes
- Treat this as a data-encoding layer, not business logic.
- When debugging locale mismatches, verify three-way alignment: enum value -> index table -> string/code blob.
- For changes, locate and modify the generator/input source rather than editing this generated block directly.
