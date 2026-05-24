# Research: sources/gaming/wine/libs/icui18n/unicode/scientificnumberformatter.h

Source group: `group-020133-75c7df43e64e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/unicode/regex.h`

- **Purpose**
  - Declares ICU C++ regular expression API: `RegexPattern` (compiled pattern) and `RegexMatcher` (stateful execution on input).
  - Provides compile/match/find/replace/split APIs, including UnicodeString and `UText` variants.

- **Important symbols / configuration**
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_REGULAR_EXPRESSIONS`.
  - Core classes: `RegexPattern`, `RegexMatcher`.
  - Error/status model: pervasive `UErrorCode`, `UParseError`.
  - Flags/callback hooks from C API: `URegexpFlag`, `URegexMatchCallback`, `URegexFindProgressCallback`.
  - Safety API choices: deleted overloads taking raw `char16_t*` to avoid dangling temporary references.

- **Dependencies**
  - ICU core/text types: `UnicodeString`, `UText`, `UObject`, `UnicodeSet`, `BreakIterator`.
  - C regex bridge: `unicode/uregex.h`.
  - Internal containers/types: `UVector*`, `UHashtable`, stack frame structures.

- **Integration role**
  - High-level C++ wrapper over ICU regex engine with richer object lifecycle than C API.
  - Used by consumers needing locale/Unicode-aware regex behavior, with optional resource limits and callbacks.
  - Exposes both convenience one-shot APIs (`matches`) and reusable compiled/matcher workflows.

- **Risks / sharp edges**
  - **Lifetime coupling:** matcher keeps references to pattern/input (`UnicodeString` or shallow `UText` clone); invalidation leads to hard failure.
  - **Backtracking complexity:** catastrophic runtime/memory possible; mitigations are `setTimeLimit`, `setStackLimit`, callbacks.
  - **Mutable input caveats:** docs warn behavior may not be guaranteed if underlying text mutates during matching.
  - API has many overloads and 32/64-bit index variants; misuse can cause subtle bounds/state errors.

- **Study notes**
  - Track ownership members: `fPatternOwned`, `fInputText`, `fAltInputText`.
  - Understand region/anchoring/transparency APIs (`region`, `useAnchoringBounds`, `useTransparentBounds`) for boundary-sensitive behavior.
  - Note named-capture support via `groupNumberFromName` and `fNamedCaptureMap`.

---

## `sources/gaming/wine/libs/icui18n/unicode/region.h`

- **Purpose**
  - Declares ICU `Region` class for Unicode region subtags (BCP47/CLDR territory containment model).
  - Supports lookup, containment traversal, type filtering, deprecation/preferred replacements.

- **Important symbols / configuration**
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - Factory entrypoints: `Region::getInstance(const char*)`, `getInstance(int32_t)`.
  - Typing/filtering via `URegionType` and `getAvailable`.
  - Internal lazy bootstrap: `loadRegionData(UErrorCode&)`.

- **Dependencies**
  - ICU locale/sets/enumeration types: `UnicodeString`, `StringEnumeration`, `USet`-related classes via includes.
  - C region API/constants: `unicode/uregion.h`.
  - CLDR-backed resource data (implied by docs and loader).

- **Integration role**
  - Canonical region identity and containment graph service for locale/geography features.
  - Used by formatting/i18n code needing region hierarchy (world/continent/subcontinent/territory/grouping).

- **Risks / sharp edges**
  - Data-load failure surfaces through `UErrorCode`; callers must check status.
  - API returns pointers to shared `Region` instances; caller should treat as non-owning.
  - Grouping/deprecated/unknown types have special behavior (e.g., containment queries may return `NULL`/empty).

- **Study notes**
  - Verify how aliases/canonicalization are resolved in implementation (`loadRegionData` path).
  - Understand enum semantics for `URegionType` to avoid misclassifying macroregions vs territories.
  - `cleanupRegionData()` indicates process-global caches and teardown concerns.

---

## `sources/gaming/wine/libs/icui18n/unicode/reldatefmt.h`

- **Purpose**
  - Declares ICU relative date/time formatting API (`RelativeDateTimeFormatter`) for phrases like “in 5 days”, “yesterday”, “next Tuesday”.
  - Introduces structured formatted output type `FormattedRelativeDateTime` (field-position aware).

- **Important symbols / configuration**
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`, `!UCONFIG_NO_BREAK_ITERATION`.
  - Enums: `UDateRelativeUnit`, `UDateAbsoluteUnit`, `UDateDirection`.
  - Style/context controls: `UDateRelativeDateTimeFormatterStyle`, `UDisplayContext`.
  - Multiple format families: quantity-based, absolute-unit, numeric vs text fallback, `formatToValue` variants.

- **Dependencies**
  - Locale and formatting infra: `Locale`, `NumberFormat`, plural rules, break iterator, `FormattedValue`.
  - C API constants/types from `unicode/ureldatefmt.h`.

- **Integration role**
  - Mid-level i18n building block for UX strings; caller decides cutoff logic and unit selection.
  - Provides both simple string append and richer formatted-value pipeline for downstream field-aware rendering.

- **Risks / sharp edges**
  - Ownership caveat: constructors adopting `NumberFormat*` transfer ownership.
  - Thread-safety is “mostly” immutable but assignment operator is explicitly non-immutable.
  - Locale data gaps: some directions/units may not have lexical forms, causing empty/fallback behavior.
  - Direction validation for quantity APIs (`NEXT`/`LAST` expected) can yield `U_ILLEGAL_ARGUMENT_ERROR`.

- **Study notes**
  - Distinguish `format(...)` overload families carefully to avoid accidental API mismatch.
  - Inspect `formatRelativeImpl` vs `formatNumericImpl` behavior for text fallback thresholds.
  - `combineDateAndTime` relies on locale default date-time separator patterns.

---

## `sources/gaming/wine/libs/icui18n/unicode/scientificnumberformatter.h`

- **Purpose**
  - Declares `ScientificNumberFormatter` for “user-friendly” scientific notation rendering.
  - Supports exponent presentation via superscript characters or caller-supplied markup wrappers.

- **Important symbols / configuration**
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - Factory methods:
    - `createSuperscriptInstance(...)`
    - `createMarkupInstance(...)`
  - Internal style strategy classes: `Style`, `SuperscriptStyle`, `MarkupStyle`.

- **Dependencies**
  - Decimal formatting infrastructure: `DecimalFormat`, `DecimalFormatSymbols`, `Formattable`, `FieldPositionIterator`.
  - ICU `UnicodeString`.

- **Integration role**
  - Wrapper around `DecimalFormat` scientific output that post-processes exponent field rendering.
  - Useful for UI/HTML contexts requiring readable exponent styling without custom parsing logic per callsite.

- **Risks / sharp edges**
  - API assumes adopted `DecimalFormat` is already configured for scientific notation.
  - Markup mode directly injects provided markup strings; caller must ensure escaping/safety for rendering context.
  - Ownership model is adoptive for `DecimalFormat*` and style internals.

- **Study notes**
  - `getPreExponent(...)` suggests locale-aware extraction of scientific separator/significant literal around exponent.
  - `FieldPositionIterator` is central to identifying exponent span for transformation.

---

## `sources/gaming/wine/libs/icui18n/unicode/search.h`

- **Purpose**
  - Declares abstract `SearchIterator` C++ API for pattern search over text with forward/backward iteration.
  - Defines a common search protocol used by concrete implementations (e.g., `StringSearch`).

- **Important symbols / configuration**
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_COLLATION && !UCONFIG_NO_BREAK_ITERATION`.
  - Iteration API: `first/following/next/last/preceding/previous/reset`.
  - Config APIs: `setAttribute/getAttribute`, `setBreakIterator`, `setText`.
  - Subclass contract: pure virtual `handleNext`, `handlePrev`, plus `safeClone`.

- **Dependencies**
  - C search engine handle `USearch` (`unicode/usearch.h`).
  - ICU text iterators/types: `UnicodeString`, `CharacterIterator`, `BreakIterator`.
  - Collation/break iteration availability required by compile guards.

- **Integration role**
  - Base orchestration layer managing state, bounds, match metadata, and optional break-boundary filtering.
  - Bridges C++ OO interface to underlying C search data struct (`m_search_`).

- **Risks / sharp edges**
  - Ownership is caller-sensitive: docs state user manages `BreakIterator` and text iterator lifetimes.
  - Offset/bounds misuse returns `U_INDEX_OUTOFBOUNDS_ERROR`.
  - `safeClone` note implies cloned iterator may replicate state except potentially text backing details; verify before concurrent reuse.
  - Match APIs valid only after successful iteration calls.

- **Study notes**
  - For concrete algorithm behavior, inspect subclasses implementing `handleNext/handlePrev` (not in this header).
  - Understand interaction between overlap attributes and `preceding` semantics.

---

## `sources/gaming/wine/libs/icui18n/unicode/selfmt.h`

- **Purpose**
  - Declares `SelectFormat`, ICU formatter selecting message fragments by keyword (commonly for gender/grammatical class logic).
  - Intended mostly as a component within `MessageFormat` select arguments.

- **Important symbols / configuration**
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - Core APIs: constructor/apply pattern, `format(keyword, ...)`, `toPattern`, `clone`.
  - Internal parsing representation: `MessagePattern msgPattern`.
  - Helper: static `findSubMessage(...)` for keyword→submessage resolution (with `other` fallback).

- **Dependencies**
  - Formatting base classes: `Format`, `Formattable`, `FieldPosition`, `ParsePosition`.
  - Message parsing infra: `MessagePattern`.
  - Works with/for `MessageFormat` (friend declaration).

- **Integration role**
  - Keyword-driven branch formatter in i18n message pipelines.
  - Supplies deterministic mapping from symbolic input (e.g., `"female"`, `"other"`) to localized phrase templates.

- **Risks / sharp edges**
  - Pattern must include `other`; otherwise `U_DEFAULT_KEYWORD_MISSING`.
  - `format(const Formattable&)` only supports string-like input; non-string causes failure.
  - `parseObject` explicitly unsupported for meaningful reverse parsing.
  - Pattern syntax errors only surfaced through `UErrorCode`; must be checked after construction/apply.

- **Study notes**
  - Keep full-sentence translations inside each branch to reduce translator burden and reordering issues.
  - If combining plural+select, nesting within `MessageFormat` is the practical usage path.

---

## `sources/gaming/wine/libs/icui18n/unicode/simpletz.h`

- **Purpose**
  - Declares `SimpleTimeZone`, a `BasicTimeZone` subclass modeling rule-based DST for Gregorian calendar without full historical zone database behavior.
  - Provides rich DST rule specification and offset computation APIs.

- **Important symbols / configuration**
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - `TimeMode` enum: `WALL_TIME`, `STANDARD_TIME`, `UTC_TIME`.
  - Rule mutators: many `setStartRule`/`setEndRule` overloads (DOM, DOW-in-month, on/after/on/before patterns).
  - Offset APIs: multiple `getOffset(...)` forms, `getOffsetFromLocal(...)`.
  - Transition API (from `BasicTimeZone`): `getNextTransition`, `getPreviousTransition`, rule enumeration.

- **Dependencies**
  - Inherits from `BasicTimeZone`; interoperates with `TimeZoneRule`, `InitialTimeZoneRule`, `AnnualTimeZoneRule`, `TimeZoneTransition`.
  - Uses ICU calendar constants (month/day-of-week conventions).

- **Integration role**
  - Lightweight/custom zone definition path when full tzdb histories are unnecessary.
  - Supports compatibility-style DST logic and transition introspection for scheduling/conversion layers.

- **Risks / sharp edges**
  - Explicitly does **not** model historical rule changes beyond configured start year/rules.
  - Rule encoding is complex (sign-driven semantics for day/dayOfWeek); misconfiguration likely.
  - Local-time ambiguity/nonexistent times around transitions require careful option handling (`getOffsetFromLocal`).
  - DST savings must be non-zero when set; atypical negative values are allowed and can surprise callers.
  - Deprecated `inDaylightTime` path is inefficient and compatibility-only.

- **Study notes**
  - Internal `decodeRules` and `compareToRule` are key to understanding correctness around edge dates.
  - Transition-rule lazy init/cleanup members (`transitionRulesInitialized`, `initTransitionRules`) indicate cached derived structures.

