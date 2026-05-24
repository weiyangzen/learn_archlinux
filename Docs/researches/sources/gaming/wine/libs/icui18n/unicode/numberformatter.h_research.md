# Research: sources/gaming/wine/libs/icui18n/unicode/numberformatter.h

Source group: `group-020131-236519d3a285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/unicode/measunit.h`
- **Purpose:** Defines ICU’s C++ `MeasureUnit` type system and unit-construction/manipulation APIs (single, compound, mixed units), plus C helpers for SI/binary prefix math.
- **Important symbols/configuration:** `UMeasureUnitComplexity`; `UMeasurePrefix` (opaque enum with SI + binary prefixes); `umeas_getPrefixBase()` / `umeas_getPrefixPower()`; `MeasureUnit::forIdentifier()`, `withPrefix()`, `withDimensionality()`, `reciprocal()`, `product()`, `splitToSingleUnits()`, `getIdentifier()`, `getComplexity()`.
- **Dependencies:** `utypes.h`, `unistr.h`, `localpointer.h`; forward deps on `StringEnumeration`, `MeasureUnitImpl`, and number formatting internals (`LongNameHandler`).
- **Integration role:** Core unit primitive used by formatting stacks (notably number/unit formatting) and by CLDR unit identifiers; provides both dynamic composition APIs and a very large auto-generated catalog of `createX()` / `getX()` factory methods.
- **Risks:** Many operations are complexity-restricted (SINGLE-only or non-MIXED) and signal failure via `UErrorCode`; pointer-returning `createX()` transfers ownership while `getX()` is by-value; draft/internal APIs are macro-gated; generated block must not be hand-edited.
- **Study notes:** Internal representation is dual-mode (`fImpl` vs compact `fTypeId`/`fSubTypeId` indexes), useful for understanding performance and compatibility layers.

## `sources/gaming/wine/libs/icui18n/unicode/measure.h`
- **Purpose:** Defines immutable `Measure` as `(Formattable number + MeasureUnit)`.
- **Important symbols/configuration:** `Measure(const Formattable&, MeasureUnit* adoptedUnit, UErrorCode&)`, `getNumber()`, `getUnit()`, clone/equality/RTTI methods.
- **Dependencies:** `fmtable.h`; forward declaration of `MeasureUnit`.
- **Integration role:** Value object consumed by higher-level formatters (e.g., measure-aware formatting APIs) as the typed quantity container.
- **Risks:** Constructor adopts `MeasureUnit*` ownership; invalid numeric/unit input fails through `UErrorCode`; copy/assignment semantics must preserve immutability guarantees.
- **Study notes:** This header is intentionally minimal; most behavior is in formatter classes, not in `Measure` itself.

## `sources/gaming/wine/libs/icui18n/unicode/msgfmt.h`
- **Purpose:** Full-featured ICU `MessageFormat` API for locale-aware templated messages with numbered or named arguments, including plural/select logic.
- **Important symbols/configuration:** Pattern grammar (`none/simple/choice/plural/select/selectordinal`); `applyPattern(...)` overloads (incl. apostrophe mode); formatting/parsing overloads for numbered/named arguments; `usesNamedArguments()`; subformat management (`setFormat`, `adoptFormat`, `getFormats`).
- **Dependencies:** `Format`, `Locale`, `MessagePattern`, `PluralFormat`, `PluralRules`, `ParseError`, `UHashtable`; forward deps on `DateFormat`, `NumberFormat`, internal appendable wrapper.
- **Integration role:** Central message templating layer; bridges argument values to formatter instances (number/date/custom), caches explicit formatters, and supports recursive complex sub-message formatting.
- **Risks:** Not thread-safe (explicitly documented); apostrophe quoting rules are subtle and easy to misuse; several APIs reject named-argument patterns with `U_ILLEGAL_ARGUMENT_ERROR`; custom formatter pointer lifetimes/adoption rules are easy to get wrong; `choice` is deprecated.
- **Study notes:** Internal architecture revolves around parsed `MessagePattern` parts, lazy/default formatter caches, and plural selector providers to avoid unnecessary `PluralRules` work.

## `sources/gaming/wine/libs/icui18n/unicode/nounit.h`
- **Purpose:** Lightweight namespace API for dimensionless units (`base`, `percent`, `permille`) used with modern number formatting.
- **Important symbols/configuration:** `NoUnit::base()`, `NoUnit::percent()`, `NoUnit::permille()`; ICU 68 behavior notes (now returns `MeasureUnit` equivalents).
- **Dependencies:** `measunit.h`.
- **Integration role:** Convenience entry points for `NumberFormatter::unit(...)` without requiring callers to remember specific `MeasureUnit` factories.
- **Risks:** Mostly semantic/version migration risk (pre-ICU68 class-vs-namespace behavior differences).
- **Study notes:** `base()` is equivalent to default `MeasureUnit()`; percent/permille delegate directly to `MeasureUnit` static getters.

## `sources/gaming/wine/libs/icui18n/unicode/numberformatter.h`
- **Purpose:** ICU’s modern fluent number formatting framework (numbers, currency, units, compact/scientific notation, rounding, grouping, scaling, usage-based unit preferences).
- **Important symbols/configuration:** `Notation`, `ScientificNotation`, `Precision` (+ `FractionPrecision` / `CurrencyPrecision` / `IncrementPrecision`), `IntegerWidth`, `Scale`; fluent `NumberFormatterSettings<Derived>`; `UnlocalizedNumberFormatter` vs `LocalizedNumberFormatter`; `FormattedNumber`; static entry points `NumberFormatter::with()`, `withLocale()`, `forSkeleton()`.
- **Dependencies:** Broad ICU formatting stack: units/currency (`measunit.h`, `currunit.h`, `nounit.h`, `ucurr.h`), symbols/numbering (`dcfmtsym.h`, `unum.h`), locale/display/plural/parse/formatted-value infrastructure.
- **Integration role:** Primary high-level formatting API; can export to legacy `Format*` via `LocalizedNumberFormatter::toFormat()` for interoperability (e.g., with `MessageFormat`).
- **Risks:** Fluent API is immutable (ignoring returned object means setting is lost); ownership-transfer APIs (`adoptUnit`, `adoptSymbols`, etc.) can leak/mis-own if misused; some behaviors are undefined/illegal (`perUnit` without base `unit`, invalid `usage` pairing); draft/internal APIs are guard-dependent; certain precision modes on `double` can be expensive.
- **Study notes:** Internals are macro/micro-props based with lazy compilation and thresholded “self-regulation”; understanding this helps explain performance differences between first calls and hot paths.

