# Research: sources/gaming/wine/libs/icui18n/unicode/displayoptions.h

Source group: `group-020129-ea01ff5b133c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/unicode/datefmt.h`

- **Purpose**: Declares ICU `DateFormat` abstract base class for locale-aware date/time formatting and parsing (millis ↔ text), plus factory creation APIs.
- **Important symbols/config**:
  - `DateFormat::EStyle` (`kFull/kLong/kMedium/kShort`, relative variants, offsets).
  - Core virtuals: `format(Calendar&, ...)`, `parse(const UnicodeString&, Calendar&, ParsePosition&)`.
  - Factories: `createDateInstance`, `createTimeInstance`, `createDateTimeInstance`, `createInstanceForSkeleton`.
  - Leniency and behavior controls: `setLenient`, `setCalendarLenient`, `setBooleanAttribute(UDateFormatBooleanAttribute, ...)`, `setContext(UDisplayContext, ...)`.
  - Ownership-bearing mutators: `adoptCalendar`, `adoptNumberFormat`, `adoptTimeZone`.
  - Feature gating: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_FORMATTING`, `U_HIDE_INTERNAL_API`, `U_HIDE_OBSOLETE_API`.
- **Dependencies**: `calendar.h`, `numfmt.h`, `format.h`, `locid.h`, `enumset.h`, `udisplaycontext.h`, C enums from `udat.h`.
- **Integration role**: Contract layer used by concrete implementations (primarily `SimpleDateFormat`), and shared API surface for higher-level formatters needing date/time behavior.
- **Risks**:
  - Mixed old/new leniency knobs (`setLenient` vs boolean attributes) can produce surprising parse behavior.
  - Adopted-object ownership semantics are easy to misuse (double-delete/leaks).
  - Relative date support is explicitly limited by locale CLDR data range.
- **Study notes**: Pair this header with `smpdtfmt.h` and `udat.h` to understand concrete pattern behavior and C/C++ API mapping.

---

## `sources/gaming/wine/libs/icui18n/unicode/dcfmtsym.h`

- **Purpose**: Declares `DecimalFormatSymbols`, the locale symbol table for numeric formatting/parsing (digits, separators, signs, currency symbols, NaN/Infinity, spacing rules).
- **Important symbols/config**:
  - `ENumberFormatSymbol` enum (`kDecimalSeparatorSymbol`, `kGroupingSeparatorSymbol`, `kCurrencySymbol`, `kZeroDigitSymbol`, etc.).
  - `setSymbol(..., propagateDigits)` auto-derives digits 1–9 from zero digit when possible.
  - Locale APIs: `getLocale()`, `getLocale(ULocDataLocaleType, ...)`.
  - Currency spacing APIs: `getPatternForCurrencySpacing` / `setPatternForCurrencySpacing`.
  - Internal-state hints: `fCodePointZero`, custom currency flags.
  - `createWithLastResortData()` for fallback-only symbol sets.
- **Dependencies**: `numsys.h`, `unum.h`, `uchar.h`, `locid.h`, `unistr.h`.
- **Integration role**: Shared symbol backing for `DecimalFormat` and related number formatting logic; defines locale-sensitive token vocabulary used in pattern interpretation and parse.
- **Risks**:
  - Symbol collisions (e.g., grouping vs decimal separator) can make parsing ambiguous.
  - `setSymbol` on currency fields toggles custom flags; callers may unintentionally override locale currency behavior.
  - Internal APIs (`U_HIDE_INTERNAL_API`) are unstable for external callers.
- **Study notes**: Review alongside `decimfmt.h` to see how symbol mutations affect pattern formatting and parser behavior.

---

## `sources/gaming/wine/libs/icui18n/unicode/decimfmt.h`

- **Purpose**: Declares legacy-but-supported `DecimalFormat` concrete number formatter/parsers; rich pattern-based and API-based controls across decimal, percent, scientific, and currency forms.
- **Important symbols/config**:
  - Constructor matrix (default, pattern, symbols, parse-error variant, internal style variant).
  - Massive formatting overload set (`double`, `int32_t`, `int64_t`, decimal string, internal `DecimalQuantity`).
  - Parse APIs including `parse(...)` and `parseCurrency(...)`.
  - Behavior controls: grouping, lenient parse, decimal-match-required, case-sensitive parse, exponent parse suppression, max-digit truncation failure.
  - Numeric controls: multiplier + multiplier scale, rounding increment/mode, scientific notation and exponent settings, significant digits.
  - Pattern lifecycle: `applyPattern`, `applyLocalizedPattern`, `toPattern`, `toLocalizedPattern`.
  - Bridge API: `toNumberFormatter()` to modern `LocalizedNumberFormatter`.
- **Dependencies**: `dcfmtsym.h`, `numfmt.h`, `fpositer.h`, `curramt.h`, `enumset.h`, plus internal `number::impl` / `numparse::impl` types.
- **Integration role**: Backward-compatible ICU formatting workhorse; connects old `NumberFormat` API style to newer NumberFormatter pipeline.
- **Risks**:
  - Very large surface with many interacting knobs; easy to create contradictory settings.
  - Not thread-safe for concurrent access.
  - Pattern misuse can silently alter behavior (especially grouping/scientific/significant digits interactions).
  - Internal APIs and parser internals are not stable extension points.
- **Study notes**: Best read with `numberformatter.h` and pattern parser implementation to understand migration and behavior parity.

---

## `sources/gaming/wine/libs/icui18n/unicode/displayoptions.h`

- **Purpose**: Defines draft `DisplayOptions` immutable value object (with `Builder`) as modern replacement for raw `UDisplayContext[]` parameter passing.
- **Important symbols/config**:
  - `DisplayOptions::Builder` setters for grammatical case, noun class, plural category, capitalization, name style, display length, substitute handling.
  - `builder()` and `copyToBuilder()` for immutable construction/update flow.
  - Guarded as draft API: `#ifndef U_HIDE_DRAFT_API`.
- **Dependencies**: `udisplayoptions.h` enum types and ICU versioning headers.
- **Integration role**: Typed aggregation layer for CLDR display choices; intended to normalize call signatures across APIs that currently accept scattered context flags.
- **Risks**:
  - Draft status means binary/source contract may change.
  - Requires consumers to handle many `UNDEFINED` defaults explicitly to avoid implicit behavior.
- **Study notes**: Track where newer format/display APIs accept this type versus legacy `UDisplayContext` to plan migration.

---

## `sources/gaming/wine/libs/icui18n/unicode/dtfmtsym.h`

- **Purpose**: Declares `DateFormatSymbols` (final class) providing locale/calendar symbol data for date-time formatting (eras, months, weekdays, quarters, AM/PM, day periods, zone strings, pattern chars, capitalization metadata).
- **Important symbols/config**:
  - Width/context enums: `DtContextType` (`FORMAT`, `STANDALONE`), `DtWidthType` (`WIDE`, `ABBREVIATED`, `NARROW`, `SHORT`).
  - Rich getters/setters for symbol arrays by width/context.
  - Calendar-type-aware constructors (internal) for non-Gregorian symbol loading.
  - Time separator internals (`DEFAULT_TIME_SEPARATOR`, `ALTERNATE_TIME_SEPARATOR`).
  - Deprecated zone-string getter and caveat that `SimpleDateFormat` no longer uses stored zone strings.
  - Internal helpers for pattern-char classification and numeric-field checks.
- **Dependencies**: `calendar.h`, `udat.h`, `locid.h`, `ures.h`, `strenum.h`, `uobject.h`.
- **Integration role**: Symbol/resource provider consumed by `SimpleDateFormat`/`DateFormat` internals; central point for locale calendar text data.
- **Risks**:
  - Heavy pointer-owned arrays and copy/alias behavior increase memory-management complexity internally.
  - API naming mismatch (`getShortWeekdays` is abbreviated, not CLDR “short”) can cause caller confusion.
  - Zone string customization may not affect modern timezone formatting path.
- **Study notes**: Useful to map CLDR resource keys to these fields; compare with `smpdtfmt.h` usage paths.

---

## `sources/gaming/wine/libs/icui18n/unicode/dtitvfmt.h`

- **Purpose**: Declares `DateIntervalFormat` for locale-aware **formatting** of date ranges, plus `FormattedDateInterval` for structured output with field iteration.
- **Important symbols/config**:
  - Factories: `createInstance(skeleton, locale[, DateIntervalInfo])`.
  - Primary ops: format `DateInterval`, format `Calendar` pair, and `formatToValue(...)`.
  - `FormattedDateInterval` implements `FormattedValue` APIs (`appendTo`, `nextPosition`, etc.).
  - Context/timezone controls: `setContext/getContext`, `setTimeZone/adoptTimeZone`.
  - Internal `PatternInfo` split model (`firstPart`, `secondPart`, `laterDateFirst`) and fallback pattern logic.
  - Skeleton normalization and field-width adjustment helpers indicate pattern-generation complexity.
- **Dependencies**: `smpdtfmt.h`, `dtintrv.h`, `dtitvinf.h`, `dtptngen.h`, `formattedvalue.h`, `udisplaycontext.h`, calendar C enums from `ucal.h`.
- **Integration role**: Interval-specific formatter sitting on top of `SimpleDateFormat` + `DateIntervalInfo` + pattern generator/resource data.
- **Risks**:
  - Parsing explicitly unsupported despite parse-shaped API presence.
  - Mutable internals under const formatting calls imply thread-safety constraints similar to other ICU formatters.
  - Correct output quality depends heavily on skeleton matching and locale interval pattern coverage; fallback behavior may be less compact.
- **Study notes**: Pair with `DateIntervalInfo` and skeleton definitions (`udat.h`) to understand when compact interval patterns vs fallback ranges are selected.

