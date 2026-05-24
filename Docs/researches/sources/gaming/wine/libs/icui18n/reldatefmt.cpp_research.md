# Research: sources/gaming/wine/libs/icui18n/reldatefmt.cpp

Source group: `group-020117-8db6547e7019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/region.cpp`
- **Purpose:** Implements ICU `Region` data loading, lookup, containment traversal, and enumeration APIs from CLDR/ICU resource bundles.
- **Important symbols/config:**
  - Global one-time init/state: `gRegionDataInitOnce`, `regionIDMap`, `numericCodeMap`, `regionAliases`, `allRegions`, `availableRegions[URGN_LIMIT]`.
  - Loader/teardown: `Region::loadRegionData()`, `Region::cleanupRegionData()`, `region_cleanup()` with `ucln_i18n_registerCleanup`.
  - Special IDs/types: `"001"` world, `"ZZ"` unknown, `"QO"` forced subcontinent.
  - `RegionNameEnumeration` copies vectors into owned enumeration storage.
- **Dependencies:**
  - ICU resource APIs (`ures_*`) reading `metadata` and `supplementalData` (`idValidity`, `territoryContainment`, `codeMappings`, aliases).
  - ICU containers/memory (`UHashtable`, `UVector`, `LocalPointer`, `LocalUHashtablePointer`) and mutex init (`umtx_initOnce`).
- **Integration role:** Backend for `Region::getInstance()` (string/numeric), `getAvailable()`, `contains()`, `getContainingRegion()`, `getPreferredValues()`; effectively canonicalizes aliases/deprecations and exposes CLDR containment graph.
- **Risks/edge cases:**
  - Heavy global mutable cache; correctness depends on one-time init/cleanup ordering.
  - Recursive traversal (`contains`, typed `getContainedRegions`) has no explicit cycle guard (assumes clean containment data).
  - Many early returns on `UErrorCode`; partial-load behavior relies on local-pointer cleanup discipline.
  - Deprecated alias handling can create synthetic regions; correctness tied to resource data shape.
- **Study notes:** Key logic is “load everything once from bundles, then serve pointer-stable region objects”; follow alias/deprecation and fallback paths first when debugging lookup surprises.

### `sources/gaming/wine/libs/icui18n/region_impl.h`
- **Purpose:** Internal declaration of `RegionNameEnumeration`, a `StringEnumeration` over region IDs.
- **Important symbols/config:** `pos` cursor, owned `UVector* fRegionNames`; constructor explicitly copies input list.
- **Dependencies:** `uvector.h`, `unicode/strenum.h`, ICU RTTI (`getStaticClassID` / `getDynamicClassID`).
- **Integration role:** Returned by region APIs (`getAvailable`, `getContainedRegions`, `getPreferredValues`) to provide stable enumeration independent of source vectors.
- **Risks:** Copy-on-construction adds memory/time overhead for large sets; ownership is manual (`delete fRegionNames` in dtor).
- **Study notes:** Small but important API boundary: callers get snapshot semantics, not live view.

### `sources/gaming/wine/libs/icui18n/reldatefmt.cpp`
- **Purpose:** Main ICU relative date/time formatter implementation (`RelativeDateTimeFormatter`) plus C API wrappers (`ureldatefmt_*`).
- **Important symbols/config:**
  - Locale cache object: `RelativeDateTimeCacheData` (absolute strings, pluralized relative `SimpleFormatter`s, style fallback map, combined date-time pattern).
  - Data ingestion sink: `RelDateTimeFmtDataSink` parses CLDR `fields` tables (`relative`, `relativeTime`, aliases).
  - Formatting core: `formatImpl`, `formatNumericImpl`, `formatAbsoluteImpl`, `formatRelativeImpl`; formatted-value path via `FormattedRelativeDateTimeData`.
  - Context behavior: `adjustForContext()` titlecases with shared `BreakIterator` guarded by static mutex; `formatToValue` forbids context-adjust mode.
- **Dependencies:**
  - ICU CLDR resource loading, `UnifiedCache`, plural rules, number format, break iteration, `SimpleFormatter`, number modifier pipeline.
  - Compile guards: requires formatting and break-iteration support.
- **Integration role:** Modern relative-time engine used by C++ and C APIs; locale-cached, plural-aware formatting of “in 5 days”, “yesterday”, “now”, and date/time combination.
- **Risks/edge cases:**
  - `formatRelativeImpl` still contains TODO-driven heuristic fallback; near-integer epsilon logic may surprise around boundaries.
  - Alias fallback map rejects conflicting mappings with `U_INVALID_FORMAT_ERROR`; data issues surface at load time.
  - `formatToValue` + capitalization context returns `U_UNSUPPORTED_ERROR`.
  - Large formatter matrix allocations and ownership complexity; failures rely on strict `UErrorCode` propagation.
- **Study notes:** Understand two layers: (1) cache population from CLDR `fields`, (2) runtime selection by style/direction/plural with fallback to `OTHER` and style aliases.

### `sources/gaming/wine/libs/icui18n/reldtfmt.cpp`
- **Purpose:** Legacy `RelativeDateFormat` implementation combining relative day words (“yesterday/today/tomorrow”) with date/time patterns; includes parse support.
- **Important symbols/config:**
  - `URelativeString {offset,len,string}` table loaded from `fields/day/relative`.
  - Pattern state: `fDatePattern`, `fTimePattern`, `fCombinedFormat`, `fCombinedHasDateAtStart`.
  - Capitalization controls via display context + optional sentence `BreakIterator`.
  - Parsing logic can replace relative token with concrete formatted date before parsing combined pattern.
- **Dependencies:**
  - `DateFormat`/`SimpleDateFormat`, `SimpleFormatter`, resource bundles (`calendar/gregorian/DateTimePatterns`, relative-day fields), optional break iteration.
- **Integration role:** Older relative-date formatter path (date-style-relative APIs) distinct from newer `RelativeDateTimeFormatter`; still supports both formatting and parsing.
- **Risks/edge cases:**
  - Relative names only from `fields/day/relative` (limited domain).
  - Parsing replacement strategy may be fragile for ambiguous/duplicate relative substrings.
  - Gregorian path is hardcoded for DateTimePatterns lookup in `loadDates`.
  - Manual memory (`uprv_malloc`/`uprv_free`) and raw pointers increase leak/copy-risk surface.
- **Study notes:** Useful to compare with `reldatefmt.cpp`: this file is pattern-centric and parse-capable; newer API is unit/plural-centric and richer for relative units.

### `sources/gaming/wine/libs/icui18n/reldtfmt.h`
- **Purpose:** Internal class declaration for `RelativeDateFormat` (legacy relative date/time formatter built on `DateFormat`).
- **Important symbols/config:**
  - Public overrides: `format`, `parse`, `toPattern*`, `applyPatterns`, `setContext`, RTTI hooks.
  - Private state mirrors cpp: formatter/patterns, relative-string cache, capitalization flags, optional break iterator.
  - Compile guard under `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `unicode/datefmt.h`, `unicode/smpdtfmt.h`, `unicode/brkiter.h`.
- **Integration role:** Interface consumed when constructing date formatters with relative date styles (e.g., `k...Relative`) in ICU internals.
- **Risks:** Complex mutable state across formatting/parsing/context; header exposes many override points, so ABI/API stability and lifetime rules matter.
- **Study notes:** Treat as contract for the legacy path; implementation details and limitations are in `reldtfmt.cpp`.

