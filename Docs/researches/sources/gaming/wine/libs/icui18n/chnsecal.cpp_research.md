# Research: sources/gaming/wine/libs/icui18n/chnsecal.cpp

Source group: `group-020099-1d6018e521ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icui18n/calendar.cpp`
- **Purpose:** Core ICU `Calendar` implementation and factory plumbing for multiple calendar systems (Gregorian, Japanese, Islamic variants, Hebrew, Chinese, etc.), including locale-based selection, field/time conversion, and date arithmetic.
- **Important symbols/configuration:** `gCalTypes`/`ECalType`; `getCalendarTypeForLocale()`; `createStandardCalendar()`; `Calendar::makeInstance()`; `kCalendarLimits`; resolution tables (`kDatePrecedence`, `kDOWPrecedence`, `kYearPrecedence`); stamp system (`fStamp`, `fNextStamp`, `recalculateStamp()`); compile guards `!UCONFIG_NO_FORMATTING` and `!UCONFIG_NO_SERVICE`.
- **Dependencies:** ICU locale/resource APIs (`uloc_*`, `ures_*`), timezone classes (`TimeZone`, `BasicTimeZone`, `OlsonTimeZone`, etc.), unified cache (`UnifiedCache`, `SharedCalendar`), Gregorian math (`Grego`, `ClockMath`), service framework (`ICULocaleService`).
- **Integration role:** Acts as the base class and runtime dispatcher for all concrete calendars; provides shared algorithms for `computeTime/computeFields`, `add/roll`, week rules, DST/skipped/repeated wall-time policies, and locale week/weekend metadata.
- **Risks:** Very stateful and mutation-heavy (`fIsTimeSet`, `fAreFieldsSet`, stamps) so subtle ordering bugs are possible; DST transition logic is complex and branchy; multiple fallback paths can mask data issues (fall back to Gregorian/`001` region); some conversions are explicitly approximate (`gregoYearFromIslamicStart` comments).
- **Study notes:** Trace the lifecycle `set(...) -> computeTime() -> computeFields() -> complete()` first, then study field resolution precedence and `add/roll` special cases. Service path vs direct factory path is key for behavior differences.

### FILE: `sources/gaming/wine/libs/icui18n/casetrn.cpp`
- **Purpose:** Implements case-mapping transliteration runtime for lower/upper/title transformations over `Replaceable` text.
- **Important symbols/configuration:** `utrans_rep_caseContextIterator()` callback; `CaseMapTransliterator::handleTransliterate()`; `UCaseContext` fields (`cpStart/cpLimit/start/limit/index/dir/b1`); uses `UCASE_LOC_ROOT`.
- **Dependencies:** ICU transliteration framework (`Transliterator`, `Replaceable`), ICU case mapping API (`UCaseMapFull`, `ucase.h`), UTF-16 helpers (`U16_LENGTH`).
- **Integration role:** Shared implementation class behind concrete case transliterators (e.g., lower/upper/title classes), handling context-sensitive mappings and incremental transliteration safely.
- **Risks:** In incremental mode, context-boundary detection (`csc.b1`) can defer output and affect streaming behavior; in-place replacement with variable-length mappings requires careful offset/delta updates.
- **Study notes:** Focus on how one source code point becomes either a mapped code point or mapped string and how `offsets.start/limit/contextLimit` are adjusted after replacements.

### FILE: `sources/gaming/wine/libs/icui18n/casetrn.h`
- **Purpose:** Declares abstract `CaseMapTransliterator` base class for locale-sensitive case mapping transliterators.
- **Important symbols/configuration:** `CaseMapTransliterator` (inherits `Transliterator`), pure virtual `clone()`, protected `handleTransliterate(...)`, member `UCaseMapFull *fMap`, external callback declaration `utrans_rep_caseContextIterator`.
- **Dependencies:** `unicode/translit.h`, `ucase.h`.
- **Integration role:** Defines the reusable contract used by specific case transliterator subclasses and binds them to ICU’s full case-map callback model.
- **Risks:** Raw function-pointer member (`fMap`) assumes stable function ABI and lifetime semantics from `ucase`; assignment operator intentionally private to avoid unsafe copying.
- **Study notes:** Read with `casetrn.cpp` as a pair; header explains architecture, cpp shows mutation and context traversal details.

### FILE: `sources/gaming/wine/libs/icui18n/cecal.cpp`
- **Purpose:** Implements `CECalendar` shared logic for Coptic/Ethiopic-like calendars with 13-month/30-day arithmetic and Julian-day conversions.
- **Important symbols/configuration:** `LIMITS` table; `handleComputeMonthStart()`; `ceToJD()`/`jdToCE()`; `handleGetLimit()`; `inDaylightTime()`; `haveDefaultCentury()`.
- **Dependencies:** Base `Calendar`, Gregorian math utilities (`ClockMath` via `gregoimp.h`), locale/timezone defaults.
- **Integration role:** Provides common calendar math and limits so concrete subclasses only supply epoch offset (`getJDEpochOffset()` in header).
- **Risks:** Month normalization logic in `ceToJD()` is custom and easy to misread; large static limit ranges (`±5,000,000` years) rely on downstream correctness.
- **Study notes:** Verify conversion symmetry `ceToJD <-> jdToCE` and inspect subclass epoch constants to understand concrete calendar differences.

### FILE: `sources/gaming/wine/libs/icui18n/cecal.h`
- **Purpose:** Declares abstract `CECalendar` base class used by Ethiopic/Coptic calendars.
- **Important symbols/configuration:** pure virtual `getJDEpochOffset()`, protected conversion helpers `ceToJD()`/`jdToCE()`, overrides for month-start/limits/DST/default-century.
- **Dependencies:** `unicode/calendar.h`.
- **Integration role:** Encapsulates shared framework overrides and enforces subclass responsibility for epoch selection.
- **Risks:** Designed for internal use; misuse outside intended subclasses could produce incorrect chronology.
- **Study notes:** Understand this as an internal mixin-like base; concrete behavior is mostly epoch-driven.

### FILE: `sources/gaming/wine/libs/icui18n/chnsecal.cpp`
- **Purpose:** Full Chinese lunisolar calendar implementation using astronomical computations (new moons, solar terms, winter solstice) plus ICU `Calendar` integration.
- **Important symbols/configuration:** globals/caches (`gChineseCalendarAstro`, winter-solstice/new-year `CalendarCache`s, `astroLock`); constants `CHINESE_EPOCH_YEAR`, `CHINA_OFFSET`, `SYNODIC_GAP`; core methods `winterSolstice()`, `newMoonNear()`, `majorSolarTerm()`, `hasNoMajorSolarTerm()`, `isLeapMonthBetween()`, `computeChineseFields()`, `newYear()`, `offsetMonth()`; custom precedence table with `UCAL_IS_LEAP_MONTH`.
- **Dependencies:** `CalendarAstronomer`, `SimpleTimeZone`, `CalendarCache`, ICU mutex/init-once/cleanup infra, Gregorian helpers.
- **Integration role:** Concrete `Calendar` subclass for `@calendar=chinese`, including specialized `add/roll` for leap-month semantics and default-century handling.
- **Risks:** Heavy reliance on global mutable singletons + locking; recursive leap-month detection can be subtle; astronomical approximation/timezone assumptions are explicitly non-historical for pre-1929; comments note precision tradeoffs around timezone offsets.
- **Study notes:** Start with `computeChineseFields()` and `newYear()` to understand year/month derivation, then inspect `add/roll(UCAL_MONTH)` for leap-month-aware navigation.

### FILE: `sources/gaming/wine/libs/icui18n/chnsecal.h`
- **Purpose:** Declares `ChineseCalendar` API/overrides and documents calendar model and field semantics.
- **Important symbols/configuration:** extra field usage via `UCAL_IS_LEAP_MONTH`; overrides for limits, month length/start, extended year, field computation, custom precedence, `add/roll`; astronomical helper method declarations; RTTI/class ID methods.
- **Dependencies:** `unicode/calendar.h`, `unicode/timezone.h`.
- **Integration role:** Public internal-facing contract for Chinese calendar behavior used by formatting/parsing and calendar factory selection.
- **Risks:** Complexity concentrated in private astronomical pipeline; misusing protected constructor with alternate epoch/timezone changes calendar semantics.
- **Study notes:** Header comments are unusually rich and explain chronology, cycle/year model, and timezone conventions; useful as primary design reference before cpp internals.

### FILE: `sources/gaming/wine/libs/icui18n/choicfmt.cpp`
- **Purpose:** Implements `ChoiceFormat` numeric interval-to-message formatting/parsing based on ICU `MessagePattern` choice style.
- **Important symbols/configuration:** pattern delimiters (`<`, `#`, `|`, quotes, `∞`); `applyPattern()` via `msgPattern.parseChoiceStyle`; `setChoices()` reconstructs pattern text; `format(double)` uses `findSubMessage()`; `parseArgument()` longest-match strategy; `dtos()` custom double-to-string.
- **Dependencies:** `MessagePattern`/`MessageImpl`, `NumberFormat`, `Formattable`, parsing/status utilities, C stdio for `snprintf`.
- **Integration role:** Bridges legacy `ChoiceFormat` API to modern message-pattern internals while preserving JDK apostrophe compatibility mode.
- **Risks:** API methods `getLimits()/getClosures()/getFormats()` are stubs returning null (behavioral surprise for callers expecting round-trip arrays); numeric boundary logic with NaN/infinity requires care; manual pattern reconstruction may differ from original quoting layout.
- **Study notes:** Follow flow `setChoices -> reconstructed pattern -> applyPattern -> format/findSubMessage`; inspect JDK apostrophe mode branch for compatibility behavior.

### FILE: `sources/gaming/wine/libs/icui18n/coleitr.cpp`
- **Purpose:** Implements `CollationElementIterator` over collation elements, including forward/backward traversal, offsets, and conversion from 64-bit ICU CEs to legacy 32-bit halves.
- **Important symbols/configuration:** CE split helpers `getFirstHalf()/getSecondHalf()`, `otherHalf_` continuation handling, direction state `dir_`, offset tracking `offsets_`, `setOffset()` unsafe-character backtracking, `computeMaxExpansions()` and `MaxExpSink`.
- **Dependencies:** Collation internals (`CollationIterator`, `UTF16CollationIterator`, `FCDUTF16CollationIterator`, `RuleBasedCollator`, tailoring/data), Unicode string/iterator utilities, `UHashtable`, `UVector32`.
- **Integration role:** Compatibility iterator API on top of modern collation engine, used by consumers needing CE-level iteration and expansion metadata.
- **Risks:** Direction changes are intentionally restricted and return `U_INVALID_STATE_ERROR`; tricky artificial-expansion offset logic for split CEs; correctness depends on unsafe-boundary handling in `setOffset()` and iterator subtype cloning.
- **Study notes:** Understand the CE splitting model first (one 64-bit CE may emit two 32-bit values), then study backward iteration because it combines buffered CEs plus synthetic offsets.

