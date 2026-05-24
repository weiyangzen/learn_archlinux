# Research: sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_android.cpp

Source group: `group-014257-69d22d493905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/time/qtimezonelocale.cpp`

**Purpose**
- Implements locale-aware timezone naming/parsing glue for `QTimeZonePrivate`.
- Splits behavior by `QT_CONFIG(icu)`:
  - ICU path: asks ICU for localized names.
  - Non-ICU path: uses Qt-generated CLDR tables (`qtimezonelocale_data_p.h`, `qtimezoneprivate_data_p.h`) for formatting, lookup, fallback, and prefix parsing.

**Important symbols/configuration**
- ICU path:
  - `ucalDisplayNameType()`, `ucalTimeZoneDisplayName()`, `ucalKnownTimeZoneId()`.
  - `QTimeZonePrivate::localeName(...)` ICU implementation.
- Non-ICU path:
  - Table search helpers: `findTableEntryFor`, `metaZoneAt`, `metaZoneDataFor`, `zoneEverInMeta`.
  - Offset format/parse engine: `formatOffset`, `matchOffsetText`, `matchOffsetFormat`, `zoneOffsetFormat`.
  - Name fallback engine in `QTimeZonePrivate::localeName(...)` and reverse matching in `findLongNamePrefix(...)`, `findNarrowOffsetPrefix(...)`.
- Build/config gates:
  - `QT_CONFIG(icu)`, `QT_CONFIG(timezone_locale)`, optional `QT_CLDR_ZONE_DEBUG`.

**Dependencies**
- ICU C APIs (`ucal_*`, `UErrorCode`) when ICU enabled.
- Internal Qt locale/timezone data structures and generated CLDR tables.
- `QLocale`, `QDateTime`, `QTimeZonePrivate`, `QUtcTimeZonePrivate`.

**Integration role**
- Central locale-name backend used by `QTimeZonePrivate::displayName()` when timezone locale support is enabled.
- Supplies both rendering (`localeName`, `zoneOffsetFormat`) and parsing helpers (`findLongNamePrefix`, `findNarrowOffsetPrefix`) used in datetime/timezone text interpretation paths.

**Risks**
- High parser complexity in non-ICU offset/name matching (`QStringView` slicing, quote escaping, surrogate-digit handling) increases edge-case risk.
- Correctness depends on sorted/generated CLDR tables and sentinel/epoch clipping logic (`clipEpochMinute`).
- Fallback heuristics from IANA tail strings/abbreviations can be ambiguous across locales/zones.
- ICU path has known behavior caveats (e.g., unknown zone IDs mapping misleadingly to GMT unless pre-checked).

**Study notes**
- Focus first on non-ICU `localeName()` fallback order and macro-based table ranges (`tableLookup`).
- Then map parse symmetry: what `localeName()` can emit vs what `findLongNamePrefix()`/`findNarrowOffsetPrefix()` can consume.
- Trace `metaZoneAt()` + `metaZoneDataFor()` carefully; these determine temporal and territorial correctness.

---

## `sources/desktop/qtbase/src/corelib/time/qtimezonelocale_p.h`

**Purpose**
- Private internal interface for timezone-locale support; declares ICU/non-ICU APIs and CLDR-derived table row structs used by `qtimezonelocale.cpp`.

**Important symbols/configuration**
- ICU declarations: `ucalTimeZoneDisplayName`, `ucalKnownTimeZoneId`.
- Non-ICU declarations: `ianaIdsForTerritory`, `fallbackLocalesFor`, `zoneOffsetFormat`.
- Core table structs:
  - `LocaleZoneData`
  - `LocaleZoneExemplar`
  - `LocaleZoneNames`
  - `LocaleMetaZoneLongNames`
  - `LocaleMetaZoneShortNames`
- Heavy macro metaprogramming to generate `DataRange` getters and `TimeType` selectors.

**Dependencies**
- `qglobal_p.h`, `QString`, `QTimeZone`.
- ICU `ucal.h` or private `qlocale_p.h` (`QLocaleData::DataRange`), depending on config.

**Integration role**
- Contract layer between generated timezone-locale data and runtime lookup/format code.
- Shared private ABI for corelib internals, not public Qt API.

**Risks**
- Macro-generated fields/methods are compact but fragile to schema drift in generated data.
- Private header warns of version volatility; downstream internal users must track changes closely.

**Study notes**
- Read alongside generated `qtimezonelocale_data_p.h` to understand index/size layout.
- Verify `timeTypeRange` mapping semantics when debugging generic/standard/daylight mismatches.

---

## `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate.cpp`

**Purpose**
- Base implementation of timezone backend behavior and shared algorithms:
  - display name selection/fallback,
  - transition-aware local-time resolution,
  - ID validation/mapping (IANA/Windows/aliases),
  - UTC-offset formatting,
  - default/fallback implementations for derived backends.
- Also contains full `QUtcTimeZonePrivate` backend.

**Important symbols/configuration**
- Core methods:
  - `QTimeZonePrivate::displayName`, `stateAtZoneTime`, `data(TimeType)`,
  - mapping utilities (`aliasToIana`, `windowsIdToIanaIds`, etc.),
  - `isValidId`, `isoOffsetFormat`.
- Prefix parsing (when ICU or no timezone_locale): `findUtcOffsetPrefix`, `findLongNamePrefix`.
- UTC backend:
  - `QUtcTimeZonePrivate` constructors, `offsetFromUtcString`, `availableTimeZoneIds`, locale-aware display fallback logic.
- Config gates:
  - `QT_CONFIG(timezone_locale)`, `QT_CONFIG(icu)`, `QT_NO_DATASTREAM`, platform `Q_OS_WASM`.

**Dependencies**
- Generated CLDR timezone mapping tables (`qtimezoneprivate_data_p.h`).
- `QDateTimePrivate` transition option flags and timezone state machinery.
- Qt containers/algorithms and locale utilities.

**Integration role**
- Acts as common base across platform/ICU/chrono backends, defining behavioral contracts and default fallbacks.
- Bridges zone ID ecosystems (IANA/Windows/aliases) for public `QTimeZone` APIs.
- `stateAtZoneTime` is critical for local-time-to-UTC disambiguation around DST folds/gaps.

**Risks**
- `stateAtZoneTime` is subtle and high-impact; resolution flags and transition assumptions can mis-handle rare backend quirks.
- `isValidId` intentionally permissive for legacy names; may admit odd strings by design.
- Alias/padding and list-sorting assumptions require backend lists to remain sorted/consistent.
- Complexity across compile-time branches can cause behavior differences by platform/config.

**Study notes**
- Start with `stateAtZoneTime` control flow and transition fallback paths.
- Then trace `displayName -> localeName/findLongNamePrefix` cross-file interactions.
- Keep CLDR table sort/order invariants in view (`lower_bound`-driven lookups).

---

## `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_android.cpp`

**Purpose**
- Android-specific `QTimeZonePrivate` backend using JNI to `java.util.TimeZone` and `java.util.Locale`.

**Important symbols/configuration**
- JNI class declarations: `TimeZone`, `Locale`, `Date`.
- Initialization/validation:
  - constructors fetch default zone or call `getTimeZone`.
  - `init()` verifies ID by comparing requested ID to Java ID/display names to avoid silent fallback-to-default behavior.
- Operational methods:
  - `displayName`, `offsetFromUtc`, `standardTimeOffset`, `isDaylightTime`, `availableTimeZoneIds`.

**Dependencies**
- `QJniObject`, `QJniArray`, Qt JNI type wrappers.
- Java runtime timezone APIs and locale tag conversion via `QLocale::bcp47Name()`.

**Integration role**
- Platform backend for Android builds, supplying runtime zone data when not using other backends.
- Reuses base behavior for transitions (Java `TimeZone` lacks direct transition enumeration).

**Risks**
- Java `TimeZone::getTimeZone` fallback behavior is error-prone; code mitigates via extra matching, but heuristic matching against display names may still be imperfect.
- `useDaylightTime()` only indicates future DST usage (documented limitation).
- Startup validity race handled, but invalid state returns `0` offsets in some methods, which can mask errors.

**Study notes**
- Validate `init()` matching strategy against locale-dependent display name variability.
- Compare Android display-name semantics with ICU/non-ICU Qt locale paths for cross-platform consistency.

---

## `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_chrono.cpp`

**Purpose**
- `QChronoTimeZonePrivate` backend built on C++20 `std::chrono` timezone database (`tzdb`).

**Important symbols/configuration**
- Exception-safe wrappers:
  - `EXCEPTION_CHECKED`, `idToZone`, `infoAtEpochMillis`, `allZoneIds`.
- Data conversion:
  - `fromSysInfo` maps `std::chrono::sys_info` to Qt `Data`.
- Backend methods:
  - zone availability/listing,
  - offset/abbreviation/daylight queries,
  - transition queries via `sys_info::begin/end`.

**Dependencies**
- `<chrono>` tzdb APIs (`get_tzdb`, `locate_zone`, `current_zone`, `time_zone_link`).
- Qt timezone private base class and list utilities.

**Integration role**
- Modern backend option for platforms/toolchains with chrono tzdb support.
- Provides transition-capable behavior with minimal Qt-specific parsing logic.

**Risks**
- Relies on runtime tzdb availability and exception behavior (`std::runtime_error`).
- Offset-filtered listing checks current offset (`now`) for each zone/link, so results are time-dependent by design.
- Differences between chrono tzdb naming/links and CLDR aliases can still require alias padding (`padSortedWithAliases`).

**Study notes**
- Inspect exception/fallback paths first; failures return empty/invalid quietly.
- Compare transition semantics (`nextTransition`/`previousTransition`) with base expectations near end-of-time boundaries.

