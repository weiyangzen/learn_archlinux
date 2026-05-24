# Research: sources/gaming/wine/libs/icui18n/numparse_parsednumber.cpp

Source group: `group-020113-6d1a721c1024`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/numparse_decimal.cpp`
- **Purpose:** Core decimal-number matcher for ICU parsing pipeline; consumes digits, grouping, decimal separators, and exponent digits (via overload).
- **Key symbols/config:** `DecimalMatcher::match`, `validateGroup`, `smokeTest`; parse flags like `PARSE_FLAG_STRICT_GROUPING_SIZE`, `PARSE_FLAG_INTEGER_ONLY`, `PARSE_FLAG_GROUPING_DISABLED`, `PARSE_FLAG_MONETARY_SEPARATORS`.
- **Dependencies:** `DecimalFormatSymbols`, `Grouper`, `StringSegment`, `ParsedNumber`, `DecimalQuantity`, `static_unicode_sets`, Unicode digit APIs (`u_isdigit`, `u_digit`).
- **Integration role:** Main numeric token consumer used by `NumberParserImpl`; also reused by `ScientificMatcher` for exponent digits.
- **Risks:** Complex rewind/group-validation logic; lenient mode truncates trailing invalid groups; separator equivalence assumptions are mostly single code point; exponent overflow maps to 0 or infinity flags.
- **Study notes:** Track `currGroup*`/`prevGroup*` state transitions and how `maybeMore` influences recursive parser behavior.

## `sources/gaming/wine/libs/icui18n/numparse_decimal.h`
- **Purpose:** Declaration of `DecimalMatcher`.
- **Key symbols/config:** Grouping strictness booleans, grouping sizes (`grouping1`, `grouping2`), separator strings/sets, optional locally-owned fallback sets/digit strings.
- **Dependencies:** `NumberParseMatcher`, `Grouper`, `UnicodeSet`, `LocalPointer/LocalArray`.
- **Integration role:** Matcher plugged into parser matcher list.
- **Risks:** Default constructor is intentionally unusable until assigned.
- **Study notes:** Comments highlight single-code-point assumption for lead-set optimization.

## `sources/gaming/wine/libs/icui18n/numparse_impl.cpp`
- **Purpose:** Builds and executes number parser orchestration (greedy and longest-match recursive modes).
- **Key symbols/config:** `NumberParserImpl::createSimpleParser`, `createParserFromProperties`, `parseGreedy`, `parseLongestRecursive`; parse flag assembly from properties.
- **Dependencies:** Affix/currency/symbol/decimal/scientific matchers, validators, pattern parser, `DecimalFormatProperties`, `StringSegment`.
- **Integration role:** Central coordinator that composes all matchers and post-process validators.
- **Risks:** Recursive mode can be expensive (guarded by recursion-level limit unless infinite recursion flag set); matcher order affects outcomes; relies on `freeze()` before parse.
- **Study notes:** Compare greedy vs recursive behavior for ambiguous inputs and partial-token handling.

## `sources/gaming/wine/libs/icui18n/numparse_impl.h`
- **Purpose:** `NumberParserImpl` interface and storage layout.
- **Key symbols/config:** `MaybeStackArray<const NumberParseMatcher*, 10>`, internal matcher/validator structs, `fParseFlags`, `fFrozen`.
- **Dependencies:** all parse matcher headers + validator/multiplier headers.
- **Integration role:** Exposed parser object used by higher ICU formatting/parsing APIs.
- **Risks:** Lifetime contract: `addMatcher` does not take ownership; internal members are default-constructed invalid until assigned.
- **Study notes:** Windows explicit template export note explains DLL ABI requirement.

## `sources/gaming/wine/libs/icui18n/numparse_parsednumber.cpp`
- **Purpose:** Parsed result container behavior and conversion to numeric outputs.
- **Key symbols/config:** `ParsedNumber::clear`, `postProcess`, `success`, `getDouble`, `populateFormattable`, `isBetterThan`.
- **Dependencies:** `DecimalQuantity`, `Formattable`, NaN helper `uprv_getNaN`.
- **Integration role:** Shared mutable parse state across matchers and final consumer conversion.
- **Risks:** `charEnd`-based success can ignore trailing weak chars intentionally; `quantity.bogus` must be managed carefully by matchers.
- **Study notes:** Negative-zero handling is explicit for floating output.

## `sources/gaming/wine/libs/icui18n/numparse_scientific.cpp`
- **Purpose:** Parses scientific exponent suffix after mantissa (`E±digits` with locale/custom signs and ignorables).
- **Key symbols/config:** `ScientificMatcher::match`, `fExponentSeparatorString`, internal `fExponentMatcher` configured integer-only + grouping-disabled.
- **Dependencies:** `DecimalMatcher`, `IgnorablesMatcher`, static sign UnicodeSets.
- **Integration role:** Optional matcher appended after decimal matcher in parser construction.
- **Risks:** Partial custom sign/separator matches return `maybeMore` and rewind; toggles `result.quantity.bogus` temporarily to permit `NaN E0` path.
- **Study notes:** Exponent acceptance is gated by `result.seenNumber()` and `FLAG_HAS_EXPONENT`.

## `sources/gaming/wine/libs/icui18n/numparse_scientific.h`
- **Purpose:** Declaration of `ScientificMatcher`.
- **Key symbols/config:** Holds separator string, embedded exponent decimal matcher, embedded strict-ignorables matcher, optional custom sign strings.
- **Dependencies:** decimal/symbol matcher headers, number formatter types.
- **Integration role:** Parse-stage matcher for exponent notation.
- **Risks:** Default ctor unusable until properly assigned.
- **Study notes:** Design composes existing matchers rather than duplicating digit logic.

## `sources/gaming/wine/libs/icui18n/numparse_symbols.cpp`
- **Purpose:** Generic symbol matching plus concrete matchers for ignorables, signs, NaN, infinity, percent, permille, padding.
- **Key symbols/config:** `SymbolMatcher::match/smokeTest`, per-symbol `isDisabled` + `accept`.
- **Dependencies:** `DecimalFormatSymbols`, static Unicode sets, `StringSegment`, `ParsedNumber`.
- **Integration role:** Token-level matchers in parser pipeline; some flexible/no-op (`Ignorables`, `Padding`).
- **Risks:** Choice of string-first then set match affects greedy consumption; disabling logic depends on current parse state.
- **Study notes:** `accept` determines “strong-char” progress via `setCharsConsumed` in most concrete matchers.

## `sources/gaming/wine/libs/icui18n/numparse_symbols.h`
- **Purpose:** Symbol matcher class hierarchy declarations.
- **Key symbols/config:** abstract `SymbolMatcher` with virtual `isDisabled/accept`; specialized derived classes.
- **Dependencies:** `NumberParseMatcher`, `UnicodeSet`, static set keys.
- **Integration role:** Extensible token matcher framework.
- **Risks:** `fUniSet` is non-owned external reference; default constructors leave undefined state.
- **Study notes:** Several classes are exported for tests (`U_I18N_API`).

## `sources/gaming/wine/libs/icui18n/numparse_types.h`
- **Purpose:** Shared parse types, flags, result struct, matcher interfaces.
- **Key symbols/config:** `ResultFlags`, `ParseFlags`, `ParsedNumber`, `NumberParseMatcher`, `MutableMatcherCollection`, `CompactUnicodeString`.
- **Dependencies:** `DecimalQuantity`, `StringSegment`, ICU base classes.
- **Integration role:** Contract layer used by all numparse components.
- **Risks:** Non-greedy algorithm assumes each matcher has deterministic repeated behavior (comment warns about exponential ambiguity).
- **Study notes:** `setCharsConsumed` semantics distinguish strong/weak consumed chars.

## `sources/gaming/wine/libs/icui18n/numparse_utils.h`
- **Purpose:** Small helper utilities for parse components.
- **Key symbols/config:** `putLeadCodePoints`, `putLeadCodePoint`, `copyCurrencyCode`.
- **Dependencies:** `UnicodeSet`, `UnicodeString`, memory utils.
- **Integration role:** Build lead-character sets and copy fixed-size currency codes.
- **Risks:** Lead extraction ignores UnicodeSet string անդամs (explicit TODO), so multi-code-point tokens need extra care.
- **Study notes:** Utility scope is intentionally minimal and inline.

## `sources/gaming/wine/libs/icui18n/numparse_validators.cpp`
- **Purpose:** Post-parse validators/transformers.
- **Key symbols/config:** `RequireAffixValidator`, `RequireCurrencyValidator`, `RequireDecimalSeparatorValidator`, `RequireNumberValidator`, `MultiplierParseHandler`.
- **Dependencies:** `ParsedNumber`, `Scale` multiplier.
- **Integration role:** Appended as matchers but only act in `postProcess`.
- **Risks:** Validators set `FLAG_FAIL` rather than throwing; multiplier applies reciprocal and can alter semantics late.
- **Study notes:** Decimal separator validator compares pattern expectation vs actual flag.

## `sources/gaming/wine/libs/icui18n/numparse_validators.h`
- **Purpose:** Validator class declarations.
- **Key symbols/config:** `ValidationMatcher` no-op `match/smokeTest`; pure virtual `postProcess`.
- **Dependencies:** parse types, static sets include.
- **Integration role:** Uniform matcher interface for end-of-parse checks.
- **Risks:** Some constructors leave objects in undefined configuration until assigned (documented).
- **Study notes:** Clean separation between token consumption and validity enforcement.

## `sources/gaming/wine/libs/icui18n/numrange_capi.cpp`
- **Purpose:** C API bridge for number range formatting (`UNumberRangeFormatter`, `UFormattedNumberRange`).
- **Key symbols/config:** CAPI helper structs with magic numbers, `unumrf_open...`, `unumrf_formatDoubleRange`, `unumrf_formatDecimalRange`, result getters, `unumrf_close`.
- **Dependencies:** `LocalizedNumberRangeFormatter`, formatted-value helper infra, decimal number conversions.
- **Integration role:** Exposes C-callable wrapper over C++ number range formatter internals.
- **Risks:** Validation helpers guard type misuse; callers must manage `UErrorCode` and output buffer capacities.
- **Study notes:** Format methods clear/reset `quantity1/quantity2` before each call.

## `sources/gaming/wine/libs/icui18n/numrange_fluent.cpp`
- **Purpose:** Fluent builder API implementation for number range formatter and lazy formatter caching behavior.
- **Key symbols/config:** templated `NumberRangeFormatterSettings` methods (`numberFormatterBoth/First/Second`, `collapse`, `identityFallback`), `touchRangeLocales`, `LocalizedNumberRangeFormatter::getFormatter`.
- **Dependencies:** `RangeMacroProps`, `NumberRangeFormatterImpl`, atomics, formatter types.
- **Integration role:** Public API ergonomics and immutable-style chaining; feeds `numrange_impl`.
- **Risks:** Thread-safe lazy init uses compare-exchange; move/copy ops must correctly steal/reset atomic formatter pointers.
- **Study notes:** Locale propagation into both constituent formatters is explicit and central.

## `sources/gaming/wine/libs/icui18n/numrange_impl.cpp`
- **Purpose:** Core number-range formatting engine (range/single/approximately + collapse + plural-aware modifier resolution).
- **Key symbols/config:** `NumberRangeFormatterImpl::format`, `formatRange`, `formatSingleValue`, `formatApproximately`, `resolveModifierPlurals`; identity fallback matrix via `identity2d`.
- **Dependencies:** `NumberFormatterImpl`, `SimpleFormatter`, CLDR resource loading (`miscPatterns`), `StandardPluralRanges`, modifier interfaces.
- **Integration role:** Backend used by fluent API and C API wrapper.
- **Risks:** Complex collapse heuristics; manual length/index bookkeeping for formatted string assembly; resource fallback to `latn`/defaults.
- **Study notes:** Spacing heuristic inserts spaces around infix unless all modifiers collapse.

## `sources/gaming/wine/libs/icui18n/numrange_impl.h`
- **Purpose:** Declarations for range-format result data and formatter implementation.
- **Key symbols/config:** `UFormattedNumberRangeData` (two `DecimalQuantity`s + identity result), `NumberRangeFormatterImpl` fields for two formatter impls, collapse/fallback settings.
- **Dependencies:** number formatter internals, formatted string builder, plural ranges.
- **Integration role:** Internal structural contract for range formatting pipeline.
- **Risks:** Mixed ownership/lifetime across internal formatter pieces; private helpers must preserve invariant ordering.
- **Study notes:** Includes helper exported for cross-module validation of C API formatted results.

## `sources/gaming/wine/libs/icui18n/numsys.cpp`
- **Purpose:** Numbering system discovery/creation and enumeration (`latn`, native/traditional/finance/default resolution).
- **Key symbols/config:** `NumberingSystem::createInstance*`, resource keys (`NumberElements`, `numberingSystems`, `desc/radix/algorithmic`), global cached names with `UInitOnce`.
- **Dependencies:** ICU resource bundles, locale keyword APIs, cleanup registration, `UVector`, mutex init-once.
- **Integration role:** Supplies numbering metadata to locale-sensitive formatting/parsing.
- **Risks:** Multi-step fallback can degrade to default `latn`; resource errors map to warnings/errors; global cache lifecycle depends on ICU cleanup hooks.
- **Study notes:** `createInstanceByName` validates radix/algorithmic/desc consistency via `createInstance`.

## `sources/gaming/wine/libs/icui18n/numsys_impl.h`
- **Purpose:** Internal declaration of `NumsysNameEnumeration`.
- **Key symbols/config:** `snext/reset/count`, `pos` cursor.
- **Dependencies:** `StringEnumeration`, `UVector`-backed global list (defined in `.cpp`).
- **Integration role:** Exposes iterable available numbering-system names.
- **Risks:** Relies on external global init having run successfully.
- **Study notes:** Mostly glue for `NumberingSystem::getAvailableNames`.

## `sources/gaming/wine/libs/icui18n/olsontz.cpp`
- **Purpose:** Olson/IANA timezone implementation with historical transitions + optional final recurring rule.
- **Key symbols/config:** resource keys (`trans`, `transPre32`, `transPost32`, `typeOffsets`, `typeMap`, `finalRule/finalRaw/finalYear`), `getHistoricalOffset`, transition rule lazy init (`checkTransitionRules/initTransitionRules`), `getNextTransition/getPreviousTransition`.
- **Dependencies:** zoneinfo resources, `SimpleTimeZone`, `Grego`, `ZoneMeta`, `BasicTimeZone` rule classes, `UInitOnce`.
- **Integration role:** Core timezone offset/transition provider used across calendaring and formatting.
- **Risks:** Heavy reliance on resource integrity (vector lengths/type-map alignment checks); intricate local-time ambiguity handling at transitions; mixed alias-owned vs heap-owned memory.
- **Study notes:** Distinguish “historical table-driven offsets” vs `finalZone` recurrent-rule handoff at `finalStartMillis/year`.

## `sources/gaming/wine/libs/icui18n/olsontz.h`
- **Purpose:** Olson timezone class declaration and data model documentation.
- **Key symbols/config:** transition arrays/counts, type offsets/map, final-zone fields, rule-cache pointers, inline accessors (`transitionCount`, `zoneOffsetAt`, etc.).
- **Dependencies:** `BasicTimeZone`, `SimpleTimeZone`, mutex init-once.
- **Integration role:** Public/internal interface for timezone behaviors and transition rule exposure.
- **Risks:** Ownership is split (resource aliases vs owned objects); mutable lazy caches inside otherwise quasi-immutable timezone object.
- **Study notes:** Header comments describe zoneinfo schema and are important for debugging resource/data issues.

## `sources/gaming/wine/libs/icui18n/persncal.cpp`
- **Purpose:** Persian calendar implementation (field limits, leap-year logic, month/day conversions, default-century logic).
- **Key symbols/config:** `isLeapYear`, `handleComputeMonthStart`, `handleComputeFields`, static month-length tables, `PERSIAN_EPOCH`.
- **Dependencies:** `Calendar` framework, `Grego`, `ClockMath`, init-once default-century setup.
- **Integration role:** Calendar backend for locale `@calendar=persian`.
- **Risks:** Arithmetic formulas assume proleptic behavior and wide year range; default-century globals are lazily initialized and shared.
- **Study notes:** Leap-year rule is arithmetic (`floorDivide(25*y+11,33) < 8`), not astronomical observation.

## `sources/gaming/wine/libs/icui18n/persncal.h`
- **Purpose:** Persian calendar class interface.
- **Key symbols/config:** month enum constants, calendar override hooks (`handleGetMonthLength`, `handleComputeFields`, `defaultCenturyStart*`, `inDaylightTime`).
- **Dependencies:** ICU `Calendar`.
- **Integration role:** API surface and override contract for Persian chronology.
- **Risks:** Internal-only class semantics (`@internal`) and non-implemented default ctor.
- **Study notes:** Useful map from month index to Persian month names.

## `sources/gaming/wine/libs/icui18n/pluralranges.cpp`
- **Purpose:** Loads locale plural-range combination rules and resolves `(firstPlural, secondPlural) -> resultPlural`.
- **Key symbols/config:** `PluralRangesDataSink`, `StandardPluralRanges::forLocale`, `resolve`, `addPluralRange`, `setCapacity`.
- **Dependencies:** resource bundle `pluralRanges`, `StandardPlural::fromString`, `MaybeStackArray`.
- **Integration role:** Used by number range formatter to choose plural form for collapsed modifiers.
- **Risks:** Missing locale mappings fail gracefully (no hard error) and default resolve returns `OTHER`; linear lookup over triples.
- **Study notes:** Locale lookup currently uses `locale.getLanguage()` path, not full locale fallback granularity.

## `sources/gaming/wine/libs/icui18n/pluralranges.h`
- **Purpose:** Declaration of `StandardPluralRanges`.
- **Key symbols/config:** Triple struct (`first`, `second`, `result`), small-stack-backed storage (`MaybeStackArray<...,3>`), `resolve`.
- **Dependencies:** locale/plural rule types and memory helpers.
- **Integration role:** Lightweight plural-range rule table object passed into range formatter impl.
- **Risks:** Linear search tradeoff documented; capacity growth must succeed.
- **Study notes:** `toPointer()` rvalue helper supports ownership transfer into `LocalPointer`.

## `sources/gaming/wine/libs/icui18n/plurfmt.cpp`
- **Purpose:** ICU `PluralFormat` implementation: parse plural-style pattern and format numbers into selected message branch.
- **Key symbols/config:** constructors/init paths, `applyPattern`, `format(...)`, `findSubMessage`, `parseType`, `PluralSelectorAdapter`.
- **Dependencies:** `MessagePattern`, `PluralRules`, `NumberFormat`/`DecimalFormat`, internal number formatter data (`UFormattedNumberData`, `DecimalQuantity`).
- **Integration role:** Message-formatting component for plural-sensitive user-visible strings.
- **Risks:** Pattern complexity (offsets, explicit-number selectors, nested args, apostrophe mode); parse is mostly unsupported except `parseType`.
- **Study notes:** For `DecimalFormat`, code uses internal formatter path to keep plural selection tied to formatted quantity, not raw double only.

