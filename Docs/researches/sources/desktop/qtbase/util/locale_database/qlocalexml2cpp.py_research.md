# Research: sources/desktop/qtbase/util/locale_database/qlocalexml2cpp.py

Source group: `group-017486-644f6ef2f742`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/util/locale_database/qlocalexml2cpp.py`

- **Purpose**
  - Generates Qt C++ locale/timezone data tables from CLDR data already converted to `QLocaleXML`, plus ISO 639-3 metadata.
  - Writes multiple target files under `src/corelib/text` and `src/corelib/time` (and one test utility source).

- **Important symbols/configuration**
  - `main(argv, out, err)`: orchestration entrypoint; validates qtbase root and dispatches writers.
  - `LocaleKeySorter`: locale ordering key; prioritizes default territory per `(language, script)`.
  - `ByteArrayData`, `StringData`, `StringDataToken`: shared string/table compaction and index/length encoding with bit-width guards.
  - Writer classes:
    - `LocaleDataWriter` -> `qlocale_data_p.h`
    - `CalendarDataWriter` -> `q*calendar_data_p.h`
    - `LocaleHeaderWriter` -> `qlocale.h` enums
    - `TimeZoneDataWriter` -> `qtimezoneprivate_data_p.h`
    - `LocaleZoneDataWriter` -> `qtimezonelocale_data_p.h`
    - `TestLocaleWriter` -> `testlocales/localemodel.cpp`
  - Config knobs: positional args (`input_file`, `iso_path`, optional `qtbase_path`), `--calendars`, verbosity flags.
  - Module-level sanity check: verifies `zonedata.windowsIdList` offsets are representable in `zonedata.utcIdList`.

- **Dependencies**
  - Internal modules: `qlocalexml`, `localetools`, `iso639_3`, `zonedata`, `enumdata`.
  - Assumes stable schema/behavior from `QLocaleXmlReader` and helper writers/editors (`SourceFileEditor`, `Transcriber`, `Error`, etc.).

- **Integration role**
  - Build-time/maintenance-time data generation script, not runtime API logic.
  - Produces deterministic lookup tables and enum/name/code data that Qt runtime locale/timezone code consumes.

- **Risks**
  - Heavy reliance on ordering invariants (sorted locale keys, sorted timezone records, terminal sentinel rows).
  - Bit-width/index overflow checks can fail as CLDR grows (`uint16`/`uint32` table limits).
  - `StringData.__store()` dedup logic is substring-search based and expensive on very large tables (noted in comments for long metazone names).
  - Import-time assert on timezone offset coverage can hard-fail generation when `zonedata` is stale.
  - Non-ICU conditional emission (`#if QT_CONFIG(timezone_locale) && !QT_CONFIG(icu)`) means table coverage differs by build config.

- **Study notes**
  - Sentinel-row pattern is central: several consumers depend on terminal entries for bounds/assertions.
  - Locale/timezone name data is split to reduce table size (e.g., long/short metazone names).
  - TODOs indicate unresolved design choices: locale sort strategy vs likely-subtags, script/territory sort precedence.

---

## `sources/desktop/qtbase/util/locale_database/zonedata.py`

- **Purpose**
  - Canonical static timezone mapping data used by CLDR digestion scripts: UTC-offset IDs and Windows timezone ID + offset pairs.
  - Encodes maintenance policy in docstring (ordering, retention, backward-compatibility rules).

- **Important symbols/configuration**
  - `utcIdList`: tuple of accepted UTC-style zone IDs (includes legacy/compatibility forms such as `UTC-00:00`).
  - `windowsIdList`: tuple of `(Windows ID, offset_seconds)`, case-insensitive lexical ordering expected.
  - Offsets are in **seconds**, including half/quarter-hour zones.

- **Dependencies**
  - No imports; pure data module.
  - Consumed by `qlocalexml2cpp.py` sanity checks and timezone table generation.

- **Integration role**
  - Acts as a source-of-truth compatibility layer between Windows IDs, UTC-offset IDs, and generated Qt timezone lookup tables.
  - Supports stable behavior guarantees by retaining historical IDs.

- **Risks**
  - Manual edits can break required ordering or offset consistency.
  - Documentation says entries are not public API, but comments also require non-removal for behavior guarantees; this can create maintenance tension.
  - Stale data (new Windows IDs/offsets) will block generation or cause incomplete mapping until updated.

- **Study notes**
  - Update workflow is explicit: add new Windows IDs in sorted order, verify/add corresponding UTC offset entries.
  - Compatibility intent is strong: obsolete IDs remain to preserve availability semantics in UTC backend.


