# Research: sources/gaming/wine/libs/icui18n/dtptngen_impl.h

Source group: `group-020106-0f6f5a7add93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/dtitvfmt.cpp`

- Purpose: Implements `DateIntervalFormat`, the runtime formatter that turns two dates/calendars into localized interval strings and `FormattedDateInterval` values.
- Important symbols/configuration: `gFormatterMutex` (thread-safety around mutable formatter/calendars in `const` APIs), `fIntervalPatterns[]` (`PatternInfo` first/second-part split + order), skeleton helpers (`normalizeHourMetacharacters`, `getDateTimeSkeleton`), fallback machinery (`fallbackFormat`, `fallbackFormatRange`), and prefix markers `latestFirst:` / `earliestFirst:`.
- Dependencies: `DateIntervalInfo` (`dtitvinf`), `DateTimePatternGenerator`, `SimpleDateFormat`, ICU resource APIs (`ures_*`), field-position/formatted-value internals.
- Integration role: Consumes interval pattern data from `DateIntervalInfo`, derives/adjusts per-locale patterns, and is the public execution path for interval formatting across ICU consumers.
- Risks: shared mutable internals guarded by one global mutex (contention/race sensitivity if bypassed), many fallback branches for missing skeletons/seconds/day-period edge cases, and manual pattern mutation/restore (`applyPattern`) that is correctness-sensitive on error paths.
- Study notes: Trace `formatImpl()` first (field-diff detection → direct/split/fallback path), then `initializePattern()` (resource + synthesized patterns), then `adjustFieldWidth()` for locale-specific width/day-period normalization behavior.

## `sources/gaming/wine/libs/icui18n/dtitvinf.cpp`

- Purpose: Implements `DateIntervalInfo`, a locale data container/lookup for interval patterns keyed by skeleton and largest-different calendar field.
- Important symbols/configuration: internal hash `fIntervalPatterns` (`UnicodeString[kIPI_MAX_INDEX]` per skeleton), `fFallbackIntervalPattern`, `fFirstDateInPtnIsLaterDate`, `DateIntervalSink` (resource traversal, alias follow, loop detection).
- Dependencies: ICU resource bundles (`calendar/.../intervalFormats`), `Hashtable`, locale keyword/calendar resolution (`uloc`, `ures_getFunctionalEquivalent`).
- Integration role: Supplies `DateIntervalFormat` with best skeleton matches and concrete interval pattern strings; central data layer for interval-format behavior.
- Risks: ownership-heavy manual memory (`new[]` for pattern arrays), alias-chain complexity in resources, and distance heuristic in `getBestSkeleton()` may pick surprising matches in sparse locales.
- Study notes: Key path is `initializeData()` → `DateIntervalSink::put/processSkeletonTable` → `getBestSkeleton()` + `calendarFieldToIntervalIndex()`.

## `sources/gaming/wine/libs/icui18n/dtptngen.cpp`

- Purpose: Implements `DateTimePatternGenerator`, ICU’s skeleton-to-best-pattern engine plus pattern repository, conflict handling, append-items, and hour-cycle localization.
- Important symbols/configuration: `dtTypes[]` (pattern-char taxonomy), `Canonical_Items`, `PatternMap`/`PtnSkeleton`/`DateTimeMatcher`, CLDR loaders (`AvailableFormatsSink`, `AppendItem*Sink`), hour-cycle data (`localeToAllowedHourFormatsMap`, `mapSkeletonMetacharacters` for `j/J/C`).
- Dependencies: CLDR/ICU resources (`availableFormats`, `fields`, `appendItems`, `supplementalData/timeData`), `DateFormat`/`SimpleDateFormat`, region/locale APIs, internal pattern parser.
- Integration role: Upstream engine used by interval formatting and date formatting to derive locale-appropriate concrete patterns from abstract skeleton requests.
- Risks: very complex matching/adjustment semantics (field lengths, numeric/text transitions, day-period insertion/removal), global init/cleanup map lifecycle, and behavior differences depending on availableFormats provenance and override rules.
- Study notes: Read in order: `initData()` → `addCLDRData()` → `getBestPattern()` → `adjustFieldTypes()`; then inspect `PatternMap` conflict/lookup rules for subtle output changes.

## `sources/gaming/wine/libs/icui18n/dtptngen_impl.h`

- Purpose: Internal declarations and constants backing `DateTimePatternGenerator` implementation.
- Important symbols/configuration: token/char macros (`CAP_*`, `LOW_*`), scoring constants (`EXTRA_FIELD`, `MISSING_FIELD`), core structs/classes (`dtTypeElem`, `SkeletonFields`, `PtnSkeleton`, `FormatParser`, `DateTimeMatcher`, `PatternMap`, iterators/enumerations).
- Dependencies: ICU core types (`UnicodeString`, `StringEnumeration`, `UVector`, `udatpg.h`).
- Integration role: Defines the in-memory model and algorithms (skeleton storage, parsing, matching, iteration) used by `dtptngen.cpp`.
- Risks: macro-heavy ASCII-centric constants can hide intent; compact `int8_t` storage in `SkeletonFields` depends on bounded field lengths; ownership relies on `LocalPointer` and manual vector cleanup patterns.
- Study notes: Treat as the schema for `dtptngen.cpp`; map each declared class to its implementation methods while reading.

## `sources/gaming/wine/libs/icui18n/dtrule.cpp`

- Purpose: Small value-object implementation for `DateTimeRule` used in time-zone/DST rule modeling.
- Important symbols/configuration: constructors for rule modes (`DOM`, `DOW`, `DOW_GEQ_DOM`, `DOW_LEQ_DOM`) and time rule type; trivial getters; equality via full field comparison.
- Dependencies: `unicode/dtrule.h`, ICU RTTI macros.
- Integration role: Common building block used by higher-level zone/calendar rule components.
- Risks: no validation in constructors (invalid month/day values can be represented); correctness relies on callers enforcing domain constraints.
- Study notes: Minimal file; focus on how each constructor maps parameter sets to `fDateRuleType`.

## `sources/gaming/wine/libs/icui18n/erarules.cpp`

- Purpose: Implements `EraRules`, loading era start metadata from `supplementalData` and resolving date→era index efficiently.
- Important symbols/configuration: encoded date packing (`encodeDate`/`decodeDate`, `YEAR/MONTH/DAY` masks), sentinel `MIN_ENCODED_START`, tentative-era cutoff via `named=false`, binary search in `getEraIndex()`, `initCurrentEra()` caching current era using default timezone.
- Dependencies: ICU resources (`calendarData/<calType>/eras`), `TimeZone`, `Grego::timeToFields`, low-level C APIs.
- Integration role: Shared era-logic backend for non-Gregorian calendar systems needing CLDR-driven era boundaries.
- Risks: strict assumptions on resource shape (start/end handling, era 0 end-only special case), encoded-year bounds (`int16` range), and “current era” fixed at instantiation time (timezone/default changes afterward not reflected).
- Study notes: Verify data model first (start/named/end), then follow `createInstance()` validation, then date compare/search path.

## `sources/gaming/wine/libs/icui18n/erarules.h`

- Purpose: Public/internal interface for `EraRules`.
- Important symbols/configuration: factory `createInstance(calType, includeTentativeEra)`, query APIs (`getStartDate`, `getStartYear`, `getEraIndex`, `getCurrentEraIndex`), Windows DLL explicit template export for `LocalMemory<int32_t>`.
- Dependencies: ICU core (`LocalMemory`, `UErrorCode`, `UMemory`).
- Integration role: Stable API surface around `erarules.cpp` logic.
- Risks: constructor is private and initialization-heavy; callers must check `UErrorCode` rigorously because APIs return fallback values on failure paths.
- Study notes: Cross-read with `.cpp` for semantics of tentative-era filtering and current-era caching.

## `sources/gaming/wine/libs/icui18n/esctrn.cpp`

- Purpose: Implements `EscapeTransliterator`, converting text into escaped numeric forms (`U+`, `\u`, `\U`, XML, Perl, decimal XML10).
- Important symbols/configuration: factory registration in `registerIDs()`, per-format constructors (`_createEsc*`), supplemental handling strategy (`grokSupplementals` + optional `supplementalHandler`), main transform loop in `handleTransliterate`.
- Dependencies: transliteration framework (`Transliterator`, `Replaceable`), UTF-16 helpers, numeric append utility (`ICU_Utility::appendNumber`).
- Integration role: Plugs standard “Any-Hex/*” transliterators into ICU’s ID-based transliteration registry.
- Risks: in-place replacement loop must maintain indices exactly; behavior differs intentionally between UTF-16-unit and code-point escaping (easy to misuse if caller expects one model).
- Study notes: Compare `_createEscJava` vs `_createEscC` to understand surrogate vs full-codepoint escaping behavior.

## `sources/gaming/wine/libs/icui18n/esctrn.h`

- Purpose: Declaration of `EscapeTransliterator`.
- Important symbols/configuration: core parameters (`prefix`, `suffix`, `radix`, `minDigits`, `grokSupplementals`, `supplementalHandler`), lifecycle (`clone`, RTTI IDs), and protected `handleTransliterate`.
- Dependencies: `unicode/translit.h`.
- Integration role: Contract consumed by transliterator registry/runtime; implementation in `esctrn.cpp`.
- Risks: owned raw pointer `supplementalHandler` requires correct copy/destruct handling (implemented, but fragile if extended).
- Study notes: Read comments here first; they explain the two-pattern supplemental design more clearly than call sites.

## `sources/gaming/wine/libs/icui18n/ethpccal.cpp`

- Purpose: Implements `EthiopicCalendar` behavior (Amete Mihret vs Amete Alem era modes) on top of `CECalendar`.
- Important symbols/configuration: epoch offset `JD_EPOCH_OFFSET_AMETE_MIHRET`, era delta `AMETE_MIHRET_DELTA`, mode switch (`setAmeteAlemEra`), field conversion (`handleGetExtendedYear`, `handleComputeFields`), default-century lazy init via `umtx_initOnce`.
- Dependencies: `CECalendar` conversion helpers (`jdToCE`), ICU calendar/time infrastructure, thread-safe one-time init.
- Integration role: Calendar-system specialization used by ICU date formatting/parsing when Ethiopic calendar is selected.
- Risks: dual-era interpretation increases ambiguity around negative/extended years; default-century cache is process-global and computed once from “now”, so tests/time-sensitive behavior can vary by runtime context.
- Study notes: Start with `handleGetExtendedYear()` and `handleComputeFields()` to understand era mapping; then review default-century logic for two-digit-year parsing implications.

