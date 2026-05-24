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
