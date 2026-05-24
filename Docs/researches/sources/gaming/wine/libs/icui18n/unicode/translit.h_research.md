# Research: sources/gaming/wine/libs/icui18n/unicode/translit.h

Source group: `group-020135-ebc56b10ac06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icui18n/unicode/translit.h`

**Purpose**
- Declares ICU C++ `Transliterator` abstract API for rule-based and ID-based text transliteration (script conversion and generic text transforms), including batch and incremental/keyboard workflows.

**Important symbols/configuration**
- Build gates: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_TRANSLITERATION`.
- Core class: `Transliterator` with mutable state fields `ID`, `UnicodeFilter* filter`, `maximumContextLength`.
- Key API groups:
  - Creation/registry: `createInstance`, `createFromRules`, `registerFactory`, `registerInstance`, `registerAlias`, `unregister`, `getAvailable*`.
  - Execution: `transliterate(...)` overloads, `finishTransliteration`, `filteredTransliterate`.
  - Extensibility: pure virtual `handleTransliterate(...)`, optional `handleGetSourceSet`, `getTargetSet`, `clone`, `createInverse`.
- Internal-facing hooks hidden by `U_HIDE_INTERNAL_API` (`Token`, `_register*`, special inverses).

**Dependencies**
- ICU core/string/types: `utypes.h`, `uobject.h`, `unistr.h`, `utrans.h`, `parseerr.h`, `strenum.h`.
- Forward deps on parser/filter/set classes (`UnicodeFilter`, `UnicodeSet`, parser helpers).

**Integration role**
- Foundational interface used by ICU transliteration engines (rule-based, compound, normalization-related) and by callers that need locale/script conversion in Wine’s ICU bundle.
- Registry APIs imply process-level shared transliterator catalog and factory mechanism.

**Risks**
- Thread-safety: documented as stateless in operation but mutable/not immutable; shared instances require synchronization.
- Ownership hazards: `adoptFilter`/`orphanFilter` and register/adopt patterns can leak/double-free if misused.
- Incremental correctness is subtle: `UTransPosition` invariants and rollback behavior must be respected by subclasses.
- Initialization-order concerns: docs warn to register/unregister only at startup/shutdown due to possible internal caches.

**Study notes**
- Focus on `handleTransliterate` contract and index invariants first; this governs all subclass correctness.
- Rule syntax section is effectively mini-language spec; useful for tracing parser behavior and masking/ordering errors.
- Distinguish public safe path (`transliterate`) vs internal low-level path (`handleTransliterate` without filtering).

---

### FILE: `sources/gaming/wine/libs/icui18n/unicode/tzfmt.h`

**Purpose**
- Declares ICU C++ `TimeZoneFormat` for formatting/parsing timezone names and GMT/ISO offsets per LDML/CLDR conventions.

**Important symbols/configuration**
- Build gates: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
- Public enums:
  - `UTimeZoneFormatStyle` (generic/specific names, localized GMT, ISO variants, zone IDs, exemplar location).
  - `UTimeZoneFormatGMTOffsetPatternType`.
  - `UTimeZoneFormatTimeType` (standard/daylight/unknown).
  - `UTimeZoneFormatParseOption` flags (`ALL_STYLES`, `TZ_DATABASE_ABBREVIATIONS`).
- Core APIs:
  - Factory: `createInstance(locale)`.
  - Name data binding: `get/adopt/setTimeZoneNames`.
  - Pattern/digit customization: GMT pattern/offset pattern/digits/zero-format setters.
  - Formatting/parsing methods for ISO, localized GMT, styled timezone names, and `Format` overrides.

**Dependencies**
- `format.h`, `timezone.h`, `tznames.h`, plus internal helper classes (`TimeZoneGenericNames`, `TZDBTimeZoneNames`, `UVector`).

**Integration role**
- Sits between `SimpleDateFormat`-style pattern needs and timezone name data (`TimeZoneNames`).
- Converts timezone IDs/offsets into user-facing strings and parses those strings back into `TimeZone` objects.

**Risks**
- High parsing complexity: multiple overlapping styles and fallback modes can produce ambiguous matches.
- Pattern validity constraints: bad GMT/offset patterns trigger `U_ILLEGAL_ARGUMENT_ERROR`.
- Ownership/lifecycle sensitivity for adopted `TimeZoneNames*`.
- Locale/region-dependent behavior (e.g., abbreviation resolution) can surprise callers if defaults are assumed.

**Study notes**
- Map each `UTZFMT_STYLE_*` to LDML symbols (`X/x/O/Z`) to understand formatter/parser routing.
- Private helpers show optimization path: parsed pattern items (`UVector*`) and abutting-hour/minute checks.
- Distinguish localized GMT parser from ISO parser; they are separate code paths and failure semantics.

---

### FILE: `sources/gaming/wine/libs/icui18n/unicode/tznames.h`

**Purpose**
- Defines abstract ICU C++ `TimeZoneNames` model/API for localized timezone/metazone display names and name matching.

**Important symbols/configuration**
- Build gates: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
- Name type bit flags: `UTimeZoneNameType` (`LONG/SHORT`, `GENERIC/STANDARD/DAYLIGHT`, `EXEMPLAR_LOCATION`).
- Factory APIs: `createInstance(locale)`, `createTZDBInstance(locale)` (tzdb-style abbreviations).
- Core abstract methods:
  - Metazone discovery/mapping: `getAvailableMetaZoneIDs`, `getMetaZoneID`, `getReferenceZoneID`.
  - Name retrieval: `getMetaZoneDisplayName`, `getTimeZoneDisplayName`, `getDisplayName`.
  - Search: `find(...)` returning `MatchInfoCollection`.

**Dependencies**
- `uloc.h`, `unistr.h`, plus `StringEnumeration`, `UVector` internals.

**Integration role**
- Data/provider layer consumed by `TimeZoneFormat` for both formatting and parsing timezone names.
- Encapsulates CLDR metazone mapping model while allowing alternative implementations.

**Risks**
- Requires canonical timezone IDs; non-canonical IDs may silently degrade results.
- Ambiguous abbreviations and region-sensitive resolution (especially TZDB instance).
- `find()` matching behavior can affect parse determinism/perf in long texts.
- Internal API portions (`MatchInfoCollection` mutators) are not stable for external consumers.

**Study notes**
- Understand fallback chain: direct timezone name -> metazone mapping -> metazone display name.
- Exemplar-location fallback logic from ID parsing is important when localized data is missing.
- Treat `types` as bitmask semantics, not enum singletons.

---

### FILE: `sources/gaming/wine/libs/icui18n/unicode/tzrule.h`

**Purpose**
- Declares timezone rule object model used for transition computations: base `TimeZoneRule` plus concrete `InitialTimeZoneRule`, `AnnualTimeZoneRule`, `TimeArrayTimeZoneRule`.

**Important symbols/configuration**
- Build gates: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
- `TimeZoneRule` attributes: name, raw offset, DST savings; virtual queries for first/final/next/previous effective start.
- `AnnualTimeZoneRule`:
  - `DateTimeRule`-driven recurring rule.
  - Year bounds via `startYear`, `endYear`, `MAX_YEAR` for “forever”.
- `TimeArrayTimeZoneRule`:
  - Explicit transition times array + `DateTimeRule::TimeRuleType` (wall/standard/UTC).
  - Internal stack-buffer optimization (`TIMEARRAY_STACK_BUFFER_SIZE`).

**Dependencies**
- `uobject.h`, `unistr.h`, `dtrule.h` (`DateTimeRule`).

**Integration role**
- Core temporal rule primitives likely consumed by ICU basic timezone implementations and transition APIs.
- Supports both algorithmic recurring rules and fixed historical transition tables.

**Risks**
- Ownership semantics vary (copied vs adopted `DateTimeRule*` constructors).
- Offset conversion correctness depends on `prevRawOffset/prevDSTSavings` parameters for start calculations.
- Potential edge-case bugs around BCE year numbering and inclusive/exclusive boundaries.

**Study notes**
- Compare `isEquivalentTo` vs `operator==`: former ignores name differences; important for rule dedup.
- Track how `TimeRuleType` transforms local transition timestamps to UTC in `TimeArrayTimeZoneRule`.
- `AnnualTimeZoneRule` year-bound behavior is key for finite historical rules.

---

### FILE: `sources/gaming/wine/libs/icui18n/unicode/tztrans.h`

**Purpose**
- Declares `TimeZoneTransition`, a value object representing one timezone transition instant with “from” and “to” rules.

**Important symbols/configuration**
- Build gates: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
- Fields: `UDate fTime`, `TimeZoneRule* fFrom`, `TimeZoneRule* fTo`.
- APIs include copy/clone, equality, getters/setters, and ownership-transfer variants `adoptFrom/adoptTo`.

**Dependencies**
- `uobject.h`; forward-declared `TimeZoneRule` from `tzrule.h` family.

**Integration role**
- Bridge object used when iterating or reporting timezone transitions in higher-level timezone/calendar APIs.
- Encapsulates both timestamp and rule change semantics in one portable structure.

**Risks**
- Mixed ownership API (`set*` vs `adopt*`) can cause lifetime errors if caller contracts are violated.
- Equality semantics depend on underlying rule equality; rule mutability can affect comparisons over time.

**Study notes**
- Prefer explicit ownership strategy per call site; avoid mixing borrowed and adopted rules without clear lifecycle control.
- Useful companion type when studying `BasicTimeZone`/transition query APIs elsewhere in ICU.

---

### FILE: `sources/gaming/wine/libs/icui18n/unicode/ucal.h`

**Purpose**
- Defines the C API for ICU calendar/timezone operations (`UCalendar`), including field math, timezone enumeration, timezone conversions, locale/calendar metadata, and transition handling.

**Important symbols/configuration**
- Build gate: `!UCONFIG_NO_FORMATTING` (plus C++ helper gate for `LocalUCalendarPointer`).
- Opaque handle: `typedef void* UCalendar`.
- Major enums:
  - Calendar type (`UCAL_TRADITIONAL/DEFAULT`, `UCAL_GREGORIAN`).
  - Date fields (`UCalendarDateFields`), day/month constants, AM/PM.
  - Timezone filtering (`USystemTimeZoneType`), display names, attributes, wall-time options, transition types.
- Core API families:
  - Lifecycle: `ucal_open`, `ucal_close`, `ucal_clone`.
  - Timezone: get/set default/host zone, canonicalization, Windows<->IANA mapping, zone enumerations.
  - Field/time operations: get/set millis/date/time, `add`, `roll`, field limit/query/set/clear.
  - Locale/calendar metadata: available locales, keyword values, calendar type, TZ data version.
  - Advanced timezone behavior: DST checks, transition date queries, local-time ambiguity resolution (`ucal_getTimeZoneOffsetFromLocal`).

**Dependencies**
- `utypes.h`, `uenum.h`, `uloc.h`; optional C++ `localpointer.h` helper macro wrapper.

**Integration role**
- Primary C-facing temporal API for ICU consumers in C codepaths (relevant to Wine’s cross-platform compatibility layer).
- Serves as glue between locale-aware calendar logic and timezone database behavior.

**Risks**
- Ambiguous/non-existing local times at DST transitions need explicit options; defaults may not match app expectations.
- Several APIs rely on caller-managed buffers; truncation and status checking are mandatory.
- Thread-safety caveat explicitly called out for `ucal_getHostTimeZone`.
- Unknown timezone IDs may silently map to `Etc/Unknown` behavior unless canonicalized beforehand.

**Study notes**
- Distinguish “ICU default timezone” vs “current host timezone” semantics.
- For correctness-sensitive apps, always use `UErrorCode`, canonicalize IDs, and set wall-time options explicitly.
- `add` vs `roll` semantics differ materially for calendar arithmetic; test edge cases across era/month boundaries.

