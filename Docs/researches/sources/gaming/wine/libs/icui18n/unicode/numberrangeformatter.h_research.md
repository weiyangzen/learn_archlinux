# Research: sources/gaming/wine/libs/icui18n/unicode/numberrangeformatter.h

Source group: `group-020132-1f4cbf6e7902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/unicode/numberrangeformatter.h`
- **Purpose:** Modern ICU C++ fluent API for localized number-range formatting (including currency/unit ranges), with immutable/thread-safe formatter objects.
- **Important symbols/config:** `RangeMacroProps` (stores two `UnlocalizedNumberFormatter`s, `collapse`, `identityFallback`, `locale`), `NumberRangeFormatterSettings<T>` fluent setters, `UnlocalizedNumberRangeFormatter` -> `LocalizedNumberRangeFormatter`, `FormattedNumberRange` result type, `NumberRangeFormatter::with()/withLocale()`.
- **Dependencies:** `numberformatter.h`, `unumberrangeformatter.h` enums, `formattedvalue.h`, `appendable.h`, `fieldpos`/`fpositer`, `std::atomic`.
- **Integration role:** Bridges high-level fluent config to internal `NumberRangeFormatterImpl`; `FormattedNumberRange` interoperates with plural logic (`PluralRules` friend) and C API internals.
- **Risks:** Valid-but-undefined moved-from/default-constructed states; `UErrorCode` chain failure propagation is easy to ignore; lazy internal formatter pointer (`atomic`) requires careful lifetime/thread correctness.
- **Study notes:** Follow `formatImpl()`, `getFormatter()`, and identity fallback behavior when values collapse after rounding.

## `sources/gaming/wine/libs/icui18n/unicode/numfmt.h`
- **Purpose:** Legacy compatibility `NumberFormat` base API (format/parse/factories). Explicitly recommends newer `numberformatter.h` for new code.
- **Important symbols/config:** `NumberFormat` virtual interface, `ERoundingMode`, alignment field enums mapping to `UNUM_*`, many format/parse overloads, factory methods (`createInstance`, currency/percent/scientific), service registration hooks.
- **Dependencies:** `format.h`, `unum.h`, `locid.h`, `curramt.h`, `udisplaycontext.h`, optional service layer (`NumberFormatFactory`).
- **Integration role:** Core polymorphic base used by classic ICU formatters (e.g., `DecimalFormat`, `RuleBasedNumberFormat`, `PluralFormat` number formatting path).
- **Risks:** API surface is large and old; subclasses that do not override `int64_t` paths may delegate through narrower behavior; raw-pointer ownership from factories/registration can leak/misuse; service registration timing constraints (startup/shutdown) are strict.
- **Study notes:** Track which methods are pure virtual vs default delegations before implementing subclasses or wrappers.

## `sources/gaming/wine/libs/icui18n/unicode/numsys.h`
- **Purpose:** Represents numbering systems (numeric or algorithmic) and creates them by locale/name/custom descriptor.
- **Important symbols/config:** `NumberingSystem`, `kInternalNumSysNameCapacity=8`, `createInstance` overloads, `createInstanceByName`, `getAvailableNames`, getters for `radix`, `name`, `description`, `isAlgorithmic`.
- **Dependencies:** `format.h`, `uobject.h`.
- **Integration role:** Supplies numbering-system metadata used by higher-level number formatting and CLDR-backed locale behavior.
- **Risks:** `createInstanceByName` failure path (`U_UNSUPPORTED_ERROR`) must be handled; predefined-name vs custom-instance behavior differs (`getName()` may be null).
- **Study notes:** Validate algorithmic descriptions as RBNF ruleset identifiers vs literal digit strings for numeric systems.

## `sources/gaming/wine/libs/icui18n/unicode/plurfmt.h`
- **Purpose:** `PluralFormat` for plural-message selection using plural rules + pattern syntax (`one{...} other{...}` etc.), usually via `MessageFormat`.
- **Important symbols/config:** Many constructors (locale/rules/type/pattern combinations), `applyPattern`, `format` overloads, `setNumberFormat`, internal `PluralSelector` + `PluralSelectorAdapter`, `findSubMessage`.
- **Dependencies:** `messagepattern.h`, `numfmt.h`, `plurrule.h`.
- **Integration role:** Message-level plural inflection layer over `PluralRules` and `NumberFormat`; friend-linked with `MessageFormat` and RBNF rule parsing components.
- **Risks:** Pattern parse errors and offset semantics (`number - offset`) are subtle; `#` replacement behavior can surprise; deprecated `setLocale()` resets pattern/state; `parseObject()` is documented as unsupported.
- **Study notes:** Focus on explicit-value clauses vs keyword clauses precedence and fallback to `other`.

## `sources/gaming/wine/libs/icui18n/unicode/plurrule.h`
- **Purpose:** `PluralRules` engine mapping numbers to plural keywords (`zero/one/two/few/many/other`) from CLDR-style rule grammar.
- **Important symbols/config:** `createRules`, `createDefaultRules`, `forLocale(locale, type)`, `select(...)` overloads (int/double/formatted number/range), `getKeywords`, `getSamples`, `UPLRULES_NO_UNIQUE_VALUE`.
- **Dependencies:** `upluralrules.h`, `format.h`, internal links to `numfmt.h`, and forward declarations of number-format result types.
- **Integration role:** Core plural-category logic used by `PluralFormat` and by number-range plural category selection.
- **Risks:** Deprecated keyword-value APIs are stubs/non-useful; `select(FormattedNumberRange)` requires locale-backed rules and can return `U_UNSUPPORTED_ERROR` otherwise; floating-point/visible-fraction semantics (`i/f/v/j`) are easy to misread.
- **Study notes:** Keep the rule grammar and `in` vs `within` distinction handy during debugging.

## `sources/gaming/wine/libs/icui18n/unicode/rbnf.h`
- **Purpose:** Rule-Based Number Formatting (`RuleBasedNumberFormat`) for spellout/ordinal/duration/custom numbering systems via textual rules.
- **Important symbols/config:** `U_HAVE_RBNF`, `URBNFRuleSetTag`, large constructor set (custom rules or predefined), rule-set selection APIs, lenient parsing controls, rounding/context overrides, symbol adoption APIs.
- **Dependencies:** `numfmt.h`, `dcfmtsym.h`, `brkiter.h`, `strenum.h`, `upluralrules.h`, optional collation for lenient parsing.
- **Integration role:** Specialized `NumberFormat` subclass used for algorithmic number rendering and some numbering-system behavior.
- **Risks:** Very complex grammar and recursive substitutions; lenient parse can accept broad variants; public/private ruleset handling affects API visibility and parse/format outcomes; ownership adoption (`adoptDecimalFormatSymbols`) must be respected.
- **Study notes:** Read alongside `NFRule`/`NFRuleSet` implementation to understand rule selection and substitution execution.

## `sources/gaming/wine/libs/icui18n/unicode/rbtz.h`
- **Purpose:** `RuleBasedTimeZone`, a `BasicTimeZone` subclass built from explicit initial + transition rules.
- **Important symbols/config:** Constructor adopts `InitialTimeZoneRule*`; `addTransitionRule`, `complete`, transition queries (`getNextTransition`/`getPreviousTransition`), offset APIs including `getOffsetFromLocal` with ambiguity options.
- **Dependencies:** `basictz.h`, `unistr.h`, internal `UVector`/`Transition`.
- **Integration role:** Lets callers construct custom zone behavior from rules while still conforming to ICU `TimeZone`/`BasicTimeZone` interfaces.
- **Risks:** Must call `complete()` after adding rules before normal use; rule ownership transfer/adoption semantics are strict; local-wall-time ambiguity/non-existing time handling can produce subtle bugs if option flags are wrong.
- **Study notes:** Trace internal transition building (`fHistoricRules`, `fFinalRules`, `fHistoricTransitions`, `fUpToDate`) when auditing offset errors.

