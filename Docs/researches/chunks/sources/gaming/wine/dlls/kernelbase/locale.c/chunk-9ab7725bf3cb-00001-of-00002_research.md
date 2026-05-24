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
