# Research: sources/gaming/wine/dlls/kernelbase/locale.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/kernelbase/locale.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernelbase/locale.c/chunk-9ab7725bf3cb-00001-of-00002_research.md` |
| 2 | 262144-282657 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernelbase/locale.c/chunk-9ab7725bf3cb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9ab7725bf3cb-00001-of-00002`

### CHUNK: `sources/gaming/wine/dlls/kernelbase/locale.c` (bytes `0-262144`, partial)

**Purpose**
- Core Wine `kernelbase` implementation of Windows NLS/locale behavior: locale lookup, calendar/geo/time-zone data, collation/sort keys, string mapping, codepage conversion, and many public Win32 APIs (`GetLocaleInfo*`, `CompareString*`, `LCMapString*`, `MultiByteToWideChar`, `WideCharToMultiByte`, etc.).
- Bridges static NLS binary data (`locale.nls`, `sortdefault.nls`, normalization tables) with dynamic per-user overrides stored in registry.

**Important symbols / configuration**
- Global data/caches:
  - `locale_table`, `locale_strings`, `lcids_index`, `lcnames_index` from NLS mappings.
  - `sort` aggregate (sort keys, casemap, ctype tables, compression/expansion/jamo tables).
  - `norm_info` normalization/decomposition/composition table.
  - `ansi_cpinfo`, `oem_cpinfo`, `codepages[]`, `unix_cp`.
  - Registry handles: `intl_key`, `nls_key`, `tz_key`.
- User override model:
  - `struct registry_entry` + many `entry_*` statics for intl values (`sDecimal`, `sShortDate`, `iTime`, etc.).
  - Cached states `NOT_CACHED/CACHED/MISSING` guarded by `locale_section`.
- Key constants/flags:
  - Sort/case bits (`CASE_*`, `SCRIPT_*`, `FLAG_*`).
  - Mapping and compare flags (`NORM_*`, `LCMAP_*`, `SORT_*`, `MAP_*`).
  - `CALINFO_MAX_YEAR 2029`.
- Initialization flow:
  - `init_locale()` loads NLS sections, resolves system/user locales, initializes codepages, opens/creates expected registry keys, updates registry on locale change.
- Heavy internal helpers:
  - Locale/calendar/geo getters (`get_locale_info`, `get_calendar_info`, `get_geo_info`).
  - Collation pipeline (`append_weights`, `get_sortkey`, `compare_string`, `find_substring`).
  - Conversion backends (`mbstowcs_*`, `wcstombs_*`, UTF-7/UTF-8/SBCS/DBCS).
  - Normalization/folding (`fold_string`, ligature expansion, digit folding, decomposition/composition).
  - Time-zone computations (`get_timezone_id`, conversion helpers).

**Dependencies**
- Strong dependence on NT/RTL internals: `NtGetNlsSectionPtr`, `RtlGetLocaleFileMappingAddress`, `RtlNormalizeString`, `RtlUTF8ToUnicodeN`, `RtlUnicodeToUTF8N`, `RtlFormatMessage`, `RtlFindMessage`, etc.
- Win32 registry/time APIs: `Reg*`, `GetDynamicTimeZoneInformation`, `SetUserGeoID`, etc.
- Wine runtime/debug infrastructure: `WINE_DEFAULT_DEBUG_CHANNEL(nls)`, `TRACE/WARN/FIXME/ERR`.

**Integration role**
- This file is the locale/NLS backbone for `kernelbase`: higher-level Win32 callers hit these APIs for formatting, collation, charset conversion, geo/time-zone, and message localization.
- It synchronizes Wine’s emulated registry state with runtime locale defaults to mimic Windows control panel effects.

**Risks / edge cases seen in chunk**
- Large shared mutable global state with lazy caches; correctness depends on critical-section coverage.
- Multiple fixed-size local buffers (`80`, `256`, etc.) and manual length math; buffer/termination mistakes are a persistent risk area.
- Several behaviors intentionally approximate/known-incomplete (`FIXME` paths, hardcoded sort-name mapping, unimplemented APIs like `GetFileMUIPath`, `SetCalendarInfoW`).
- Conversion/collation behavior includes Windows-compat quirks; regressions likely if refactoring without compatibility tests.
- Mixed return/error conventions (NTSTATUS-to-Win32, `-1` sentinel paths) can be easy to mishandle.

**Study notes**
- Start from `init_locale()` to understand data loading and registry bootstrap.
- For locale queries, trace `GetLocaleInfo* -> get_locale_info -> locale_return_*`.
- For collation/search, trace `CompareStringEx` / `FindNLSStringEx` into sortkey assembly.
- For encoding behavior, compare fast vs slow SBCS/DBCS paths and UTF-7/UTF-8 special handlers.
- Chunk ends mid-function (`get_number_format`), so number/currency formatting logic is incomplete in this view.

### Chunk 2: `chunk-9ab7725bf3cb-00002-of-00002`

### `sources/gaming/wine/dlls/kernelbase/locale.c` (chunk `9ab7725bf3cb-00002-of-00002`)

**Purpose (in this chunk)**  
Implements locale-aware formatting paths for number/currency/date/time APIs in Wine’s `kernelbase`, including:
- Internal format engines: `get_currency_format`, `get_date_format`, `get_time_format`, `get_pattern_len`.
- Public Win32 entry points: `GetNumberFormatW/Ex`, `GetCurrencyFormatW/Ex`, `GetDateFormatA/W/Ex`, `GetTimeFormatA/W/Ex`.

**Important symbols / flags / behavior**
- `get_currency_format(...)`
  - Pulls defaults from locale (`LOCALE_SCURRENCY`, `LOCALE_SMONGROUPING`, `LOCALE_SMONDECIMALSEP`, etc.) unless `CURRENCYFMTW* format` is provided.
  - Validates flag usage: custom `format` disallows locale flags; returns `ERROR_INVALID_FLAGS` otherwise.
  - Handles negative and positive layout via `neg_order` / `pos_order` switch tables (many Win32-compatible patterns).
  - Uses `format_number(...)` result and string assembly (`prepend_str`, `wcscat`).
- `get_pattern_len(...)`
  - Token scanner for date/time format patterns.
  - Handles quoted literals (`'...'`, doubled quote escaping) and repeated token runs.
- `get_date_format(...)`
  - Chooses default format from flags: short/long/year-month/month-day.
  - Rejects incompatible flag combinations.
  - Normalizes `SYSTEMTIME` date via `SystemTimeToFileTime` + `FileTimeToSystemTime`.
  - Supports `y`, `M`, `d`, `g` tokens; includes genitive month-name logic (`LOCALE_RETURN_GENITIVE_NAMES`).
  - Notes unsupported feature: `DATE_USE_ALT_CALENDAR` only logs `FIXME`.
- `get_time_format(...)`
  - Default pattern from `LOCALE_STIMEFORMAT` when custom format absent.
  - Token handling: `H`, `h`, `m`, `s`, `t`, quoted literals.
  - Applies `TIME_FORCE24HOURFORMAT`, `TIME_NOMINUTESORSECONDS`, `TIME_NOSECONDS`, `TIME_NOTIMEMARKER`.
  - Uses `skip`/`last` logic to remove separators when minutes/seconds/marker are suppressed.
- Public API wrappers
  - Validate parameters (`len`, `buffer`, locale).
  - Resolve locale from LCID/name (`NlsValidateLocale`, `get_locale_by_name`).
  - A-variants convert through codepage (`get_lcid_codepage`, `MultiByteToWideChar`, `WideCharToMultiByte`).
  - Ex variants mostly forward to same internal engines.

**Dependencies (visible in chunk)**
- Locale/NLS internals: `NLS_LOCALE_DATA`, `get_locale_info`, `locale_return_string`, `grouping_to_string`, `format_number`.
- Win32/system APIs: `SystemTimeToFileTime`, `FileTimeToSystemTime`, `GetLocalTime`, charset conversion APIs.
- Error/reporting and CRT/wide-string functions: `SetLastError`, `swprintf`, `wcslen`, `lstrcpynW`, `wcscat`.

**Integration role**
This section is the compatibility layer mapping Win32 formatting contracts onto Wine locale data. Public exports are thin wrappers; core behavior resides in shared internal helpers, centralizing formatting semantics and error behavior.

**Risks / edge cases**
- Fixed internal buffers (`output[256]`, small separator/symbol arrays) plus repeated `wcscat`/prepend logic: likely safe by convention but sensitive to unexpectedly long locale strings/patterns.
- `DATE_USE_ALT_CALENDAR` not implemented (behavior gap vs Windows).
- Pattern parser is minimal and token-specific; unsupported/complex patterns may diverge subtly.
- A/W conversion depends on locale codepage and can introduce round-trip loss for unsupported characters.

**Study notes**
- Verify Win32 parity with tests for:
  - All `neg_order` / `pos_order` currency patterns.
  - Date genitive month behavior (`MMMM` with/without day token).
  - Time suppression flags and separator trimming.
  - `len==0` size-query behavior and `ERROR_INSUFFICIENT_BUFFER`.
  - Ex API constraints (`calendar` rejection in `GetDateFormatEx`).
