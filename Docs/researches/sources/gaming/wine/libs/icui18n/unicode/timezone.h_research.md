# Research: sources/gaming/wine/libs/icui18n/unicode/timezone.h

Source group: `group-020134-fba7cf5160ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/unicode/smpdtfmt.h`

- **Purpose**: Declares ICU C++ `SimpleDateFormat`, the main pattern-based date/time formatter-parser implementation on top of `DateFormat`.
- **Important symbols/configuration**:
  - Compile guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - Public API for pattern apply/export (`applyPattern`, `toPattern`, localized variants), parsing/formatting, locale/symbol/calendar/time-zone customization.
  - Two-digit year window controls: `set2DigitYearStart`, `get2DigitYearStart`, `fDefaultCenturyStart`.
  - Numbering-system overrides and per-field number format hooks (`adoptNumberFormat(fields, ...)`).
  - Internal parsing/formatting engine pieces: `subFormat`, `subParse`, pattern/field maps, fast number formatter caches.
- **Dependencies**: `datefmt.h`, `udisplaycontext.h`, `tzfmt.h`, `brkiter.h`, plus ICU types like `Calendar`, `DateFormatSymbols`, `TimeZoneFormat`, `NumberFormat`.
- **Integration role**: Core i18n date/time engine used by higher-level formatting APIs; sits between locale data (CLDR/ICU resources), calendar/time zone logic, and caller-visible string I/O.
- **Risks**:
  - Pattern complexity and invalid-pattern failure paths.
  - Ambiguous-year behavior can surprise consumers.
  - Ownership-sensitive APIs (`adopt*`) can cause lifetime bugs.
  - Large deprecated/internal surface increases maintenance and ABI constraints.
- **Study notes**: For behavior questions, follow `subParse` + `match*` helpers and pattern-index arrays; for perf, inspect fast formatter init/free and per-field formatter dispatch.

---

## `sources/gaming/wine/libs/icui18n/unicode/sortkey.h`

- **Purpose**: Declares `CollationKey`, a byte-key wrapper for repeated collation comparisons.
- **Important symbols/configuration**:
  - Compile guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_COLLATION`.
  - Key operations: `compareTo`, `hashCode`, `getByteArray`, `isBogus`.
  - Storage model: small-buffer optimization via `union` (`fStackBuffer[32]` vs heap buffer), with `fFlagAndLength` encoding heap flag + key length.
- **Dependencies**: `uobject.h`, `unistr.h`, `coll.h`; friend access from `RuleBasedCollator`.
- **Integration role**: Output carrier from `Collator::getCollationKey()`, optimized for sorting/indexing pipelines where same strings are compared many times.
- **Risks**:
  - Bogus-state handling (`fHashCode == 2`) must be respected after allocation failures.
  - Raw byte pointer lifetime tied to object lifetime.
  - Deprecated API branches (`toByteArray`, old `compareTo`) still present under feature macros.
- **Study notes**: Focus on assignment/copy/destructor and `reallocate()` behavior to verify no leaks or stale pointers under SBO/heap transitions.

---

## `sources/gaming/wine/libs/icui18n/unicode/stsearch.h`

- **Purpose**: Declares `StringSearch`, a collation-aware `SearchIterator` for locale-sensitive substring search.
- **Important symbols/configuration**:
  - Compile guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_COLLATION && !UCONFIG_NO_BREAK_ITERATION`.
  - Constructors support `Locale` or caller-provided `RuleBasedCollator`, and `UnicodeString` or `CharacterIterator` text.
  - Core iteration hooks: `handleNext`, `handlePrev`, `setOffset`, `setText`, `setPattern`, `reset`.
  - Backing C-struct handle: `UStringSearch* m_strsrch_`.
- **Dependencies**: `tblcoll.h`, `coleitr.h`, `search.h`, `BreakIterator`, `RuleBasedCollator`.
- **Integration role**: Bridges ICU collation semantics into practical text-search traversal, optionally constrained by break boundaries.
- **Risks**:
  - Starting offset at unsafe grapheme/contraction positions can yield missed/incorrect matches (documented caveats).
  - Collator ownership differs by constructor path; misuse can cause lifetime issues.
  - Direction switches without reset have performance penalty.
- **Study notes**: Runtime behavior mostly in implementation/C bridge behind `UStringSearch`; header documents match semantics and edge constraints clearly.

---

## `sources/gaming/wine/libs/icui18n/unicode/tblcoll.h`

- **Purpose**: Declares `RuleBasedCollator`, ICU’s concrete `Collator` for locale/rule-based collation.
- **Important symbols/configuration**:
  - Compile guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_COLLATION`.
  - Rich compare API (`UnicodeString`, UTF-16 buffers, `UCharIterator`, UTF-8 `StringPiece`).
  - Sort key/key APIs: `getCollationKey`, `getSortKey`, `cloneBinary`.
  - Attribute controls: `setAttribute/getAttribute`, reordering codes, max-variable group.
  - Internal state pointers: `CollationData`, `CollationSettings`, `CollationTailoring`, cache entry refs.
- **Dependencies**: `coll.h`, `locid.h`, `uiter.h`, `ucol.h`, plus related ICU collation internals and `CollationElementIterator`.
- **Integration role**: Central collation engine used by searching (`StringSearch`), key generation (`CollationKey`), and locale-sensitive compare/sort features.
- **Risks**:
  - Complex ownership/reference-count interactions for tailoring/settings/cache.
  - Broad deprecated/internal API surface must remain ABI-stable.
  - Attribute combinations and tailoring sources can alter behavior significantly across locales.
- **Study notes**: For correctness/perf, trace `doCompare`, sort-key writers, and settings mutation (`explicitlySetAttributes` + `setFastLatinOptions`).

---

## `sources/gaming/wine/libs/icui18n/unicode/timezone.h`

- **Purpose**: Declares abstract `TimeZone` base class plus factory/static utilities for timezone IDs, default zone handling, mapping/canonicalization.
- **Important symbols/configuration**:
  - Compile guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - Factories: `createTimeZone`, `createDefault`, `detectHostTimeZone`, `getGMT`, `getUnknown`.
  - ID utilities: enumerations, canonical ID, equivalent IDs, Windows↔IANA mapping, region lookup.
  - Offset API surface: legacy `getOffset(...)` pure virtuals plus modern `getOffset(UDate, local, raw, dst, ...)`.
  - Default zone mutation: `adoptDefault`, `setDefault`.
- **Dependencies**: `uobject.h`, `unistr.h`, `ures.h`, `ucal.h`; subclasses (`SimpleTimeZone`, `RuleBasedTimeZone`, `VTimeZone`) implement abstract behavior.
- **Integration role**: Foundation for calendar/date formatting timezone computations and display naming across ICU.
- **Risks**:
  - Thread-safety caveat on host-zone detection/default management.
  - ID vs rule mismatch possible after `setID` (ID changes without changing offset rules).
  - Deprecated APIs remain and can hide better modern methods.
- **Study notes**: Distinguish system zones vs custom `GMT±hh[:mm[:ss]]`; validate unknown-zone fallback behavior and canonicalization paths.

---

## `sources/gaming/wine/libs/icui18n/unicode/tmunit.h`

- **Purpose**: Declares `TimeUnit` (a `MeasureUnit` specialization) for coarse time-unit categories.
- **Important symbols/configuration**:
  - Compile guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - Enum `UTimeUnitFields`: year/month/day/week/hour/minute/second.
  - Factory + RTTI/clone APIs: `createInstance`, `clone`, class ID methods.
- **Dependencies**: `measunit.h`.
- **Integration role**: Unit token used by time-duration measure types and formatters.
- **Risks**:
  - Deprecated `UTIMEUNIT_FIELD_COUNT` numeric stability warning.
  - Invalid enum handling relies on status propagation.
- **Study notes**: Lightweight wrapper; most behavior inherited from `MeasureUnit`.

---

## `sources/gaming/wine/libs/icui18n/unicode/tmutamt.h`

- **Purpose**: Declares `TimeUnitAmount`, a `Measure` pairing numeric amount with a `TimeUnit`.
- **Important symbols/configuration**:
  - Compile guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`.
  - Constructors from `Formattable` or `double` + `TimeUnit::UTimeUnitFields`.
  - Accessors: `getTimeUnit`, `getTimeUnitField`; equality/clone/RTTI.
- **Dependencies**: `measure.h`, `tmunit.h`.
- **Integration role**: Data object consumed by duration/time-unit formatting/parsing layers.
- **Risks**:
  - Constructor requires numeric `Formattable`; non-numeric input becomes `U_ILLEGAL_ARGUMENT_ERROR`.
  - Semantic equality depends on `Measure` + unit equivalence rules in implementation.
- **Study notes**: Straightforward type glue; useful to trace with deprecated `TimeUnitFormat` and modern `MeasureFormat` flows.

---

## `sources/gaming/wine/libs/icui18n/unicode/tmutfmt.h`

- **Purpose**: Declares deprecated `TimeUnitFormat` for formatting/parsing single-unit durations with plural rules.
- **Important symbols/configuration**:
  - Entire API behind `#ifndef U_HIDE_DEPRECATED_API`; deprecated in ICU 53 in favor of `MeasureFormat`.
  - Styles enum: `UTMUTFMT_FULL_STYLE`, `UTMUTFMT_ABBREVIATED_STYLE`.
  - Internals: per-unit/per-plural pattern hashtables (`fTimeUnitToCountToPatterns`), locale-chain fallback loaders, consistency checks.
- **Dependencies**: `tmunit.h`, `tmutamt.h`, `measfmt.h`, `numfmt.h`, `plurrule.h`, plus internal `Hashtable`/`UVector`.
- **Integration role**: Legacy compatibility layer for older time-unit formatting/parsing callsites.
- **Risks**:
  - Deprecated path may receive less maintenance/testing.
  - Pattern table completeness and locale fallback logic can produce subtle behavior differences.
  - Parsing ambiguity depends on number format + plural-pattern data quality.
- **Study notes**: For migration work, map callsites to `MeasureFormat`/`UMeasureFormatWidth`; keep `TimeUnitFormat` only where ABI compatibility is required.

