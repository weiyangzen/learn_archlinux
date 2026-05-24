# Research: sources/gaming/wine/libs/icui18n/numparse_compositions.cpp

Source group: `group-020112-504dc31859af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/number_rounding.cpp`
- **Purpose:** Implements core `Precision` factories and `RoundingImpl` runtime logic used to round `DecimalQuantity` values (fraction, significant digits, increment, currency-derived precision, and mixed frac+sig behavior).
- **Important symbols/config:** `Precision::{integer,min/maxFraction,min/maxSignificant,increment,currency}`, `FractionPrecision::with*`, `RoundingImpl::apply`, `chooseMultiplierAndApply`, `parseIncrementOption`; guarded by `#if !UCONFIG_NO_FORMATTING`.
- **Dependencies:** `number_decimalquantity.h` for arithmetic/rounding ops, `number_types.h` for enums/constants, `number_skeletons.h` for skeleton parsing glue, currency APIs (`ucurr_*`), and `number_roundingutils.h`.
- **Integration role:** Central execution point in formatter pipeline; scientific/compact/unit handlers rely on `RoundingImpl` behavior and multiplier correction when rounding crosses magnitude boundaries (e.g. `999.9 -> 1000`).
- **Risks/study notes:** Many sentinel values (`-1`, `INT32_MIN/MAX`) and type-tagged unions; incorrect `fType`/union pairing would be catastrophic. `RND_CURRENCY` must be resolved via `.withCurrency()` before `apply()`. Mixed frac+sig path mirrors ECMA-402 semantics and is easy to regress.

### `sources/gaming/wine/libs/icui18n/number_roundingutils.h`
- **Purpose:** Declares rounding helpers and `RoundingImpl` interface; provides inline mode-to-direction decision logic.
- **Important symbols/config:** `roundingutils::Section`, `getRoundingDirection`, `roundsAtMidpoint`, `RoundingImpl` methods, `parseIncrementOption`.
- **Dependencies:** `number_types.h`, `string_segment.h`, `DecimalQuantity`/`MultiplierProducer` types from formatting internals.
- **Integration role:** Header contract consumed across formatting components needing deterministic rounding behavior and shared rounder state.
- **Risks/study notes:** `getRoundingDirection` sets `U_FORMAT_INEXACT_ERROR` on invalid/unnecessary cases; callers must propagate `UErrorCode`. Docs emphasize int/switch performance rationale carried from Java benchmarks.

### `sources/gaming/wine/libs/icui18n/number_scientific.cpp`
- **Purpose:** Implements scientific notation modifier application and quantity processing pipeline stage.
- **Important symbols/config:** `ScientificModifier::apply`, `ScientificHandler::processQuantity`, `ScientificHandler::getMultiplier`, exponent sign/min-digit handling.
- **Dependencies:** `number_scientific.h`, `number_utils.h` digit insertion helper, `number_microprops.h`, `DecimalFormatSymbols`.
- **Integration role:** Runs after parent `MicroPropsGenerator`; rounds quantity, computes exponent/multiplier, injects inner modifier, then sets rounder to pass-through to prevent double rounding.
- **Risks/study notes:** Stateful `ScientificModifier::set` is single-use (`U_ASSERT(fHandler==nullptr)`), so lifecycle assumptions matter. Uses TODO/FIXME around localized exponent separator placement; potential localization gaps.

### `sources/gaming/wine/libs/icui18n/number_scientific.h`
- **Purpose:** Declares scientific notation pipeline types.
- **Important symbols/config:** `ScientificModifier` (`Modifier` impl), `ScientificHandler` (`MicroPropsGenerator` + `MultiplierProducer`), `Notation::ScientificSettings` capture.
- **Dependencies:** `number_types.h` core abstractions.
- **Integration role:** Defines interfaces used by formatter graph construction and scientific rendering.
- **Risks/study notes:** `ScientificModifier` holds raw pointer to handler; ownership/lifetime must outlive modifier usage.

### `sources/gaming/wine/libs/icui18n/number_skeletons.cpp`
- **Purpose:** Full parser/generator for number skeleton strings ↔ `MacroProps`.
- **Important symbols/config:** global trie init (`kSerializedStemTrie`, `initNumberSkeletons`), parse loop (`parseSkeleton`, `parseStem`, `parseOption`), blueprint helpers for options/stems, `GeneratorHelpers::*`.
- **Dependencies:** broad ICU stack (`UCharsTrieBuilder`, `MacroProps`, `NumberFormatter`, `MeasureUnit`, `Scale`, `NumberingSystem`, rounding/sci helpers).
- **Integration role:** Entry for `NumberFormatter::forSkeleton` and `toSkeleton`; canonicalizes config interchange format.
- **Risks/study notes:** Heavy status-driven error paths with `U_NUMBER_SKELETON_SYNTAX_ERROR`; strict duplicate-field detection via `SeenMacroProps`/`CHECK_NULL`. Global serialized trie requires cleanup/init correctness.

### `sources/gaming/wine/libs/icui18n/number_skeletons.h`
- **Purpose:** Declares skeleton parser/generator API, enums, helper namespaces, and parse state machine contracts.
- **Important symbols/config:** `ParseState`, `StemEnum`, wildcard chars (`*`, `+`), `blueprint_helpers`, `GeneratorHelpers`, `SeenMacroProps`, `SKELETON_UCHAR_TO_CHAR`.
- **Dependencies:** `number_types.h`, `numparse_types.h`, `ucharstrie`, `string_segment`.
- **Integration role:** Shared skeleton metadata used across parsing and generation implementation files.
- **Risks/study notes:** Macro-based conversion helper short-circuits on invariant conversion failure; callers must tolerate syntax-error remapping instead of low-level conversion errors.

### `sources/gaming/wine/libs/icui18n/number_symbolswrapper.cpp`
- **Purpose:** Implements owning wrapper for either `DecimalFormatSymbols` or `NumberingSystem`.
- **Important symbols/config:** copy/move constructors/assignments, `setTo(...)`, `doCleanup`, runtime type tag (`SYMPTR_*`).
- **Dependencies:** `number_microprops.h`, `unicode/numberformatter.h`.
- **Integration role:** Storage utility in `MacroProps`/formatter config so symbol sources can be copied/moved safely.
- **Risks/study notes:** Manual union-like ownership requires strict cleanup discipline; allocation failures are surfaced indirectly via later `copyErrorTo` patterns.

### `sources/gaming/wine/libs/icui18n/number_types.h`
- **Purpose:** Core internal type hub for number formatting/parsing abstractions.
- **Important symbols/config:** constants (`kMaxIntFracSig`, `kDefaultMode`), interfaces (`Modifier`, `ModifierStore`, `MicroPropsGenerator`, `MultiplierProducer`, `AffixPatternProvider`), enums (`AffixPatternType`, `Signum`), `NullableValue<T>`.
- **Dependencies:** foundational ICU headers (`decimfmt`, `unum`, `numsys`, `formatted_string_builder`, plurals).
- **Integration role:** Common contract layer used by nearly all number modules.
- **Risks/study notes:** Large surface area means ABI/API sensitivity; virtual interface changes ripple broadly. `NullableValue::get` encodes null as status rather than exception.

### `sources/gaming/wine/libs/icui18n/number_usageprefs.cpp`
- **Purpose:** Implements usage-based and target-unit conversion handlers plus `StringProp` ownership semantics.
- **Important symbols/config:** `StringProp` copy/move/set/destructor, `UsagePrefsHandler::processQuantity`, `UnitConversionHandler::processQuantity`, `mixedMeasuresToMicros`.
- **Dependencies:** unit conversion/router stack (`UnitsRouter`, `ComplexUnitsConverter`, `units_data`), rounding/microprops, `Measure`/`Formattable`.
- **Integration role:** Quantity-dependent pipeline stages that convert values into localized preferred units and populate mixed-measure outputs.
- **Risks/study notes:** Mixed-measure path assumes exactly one floating quantity slot; inconsistent input types trigger internal errors/asserts. Memory/status handling in `StringProp` is manual and error-prone if reused incorrectly.

### `sources/gaming/wine/libs/icui18n/number_usageprefs.h`
- **Purpose:** Declares usage preference and explicit unit conversion microprops handlers.
- **Important symbols/config:** `UsagePrefsHandler`, `UnitConversionHandler`, exported Windows template instantiations for `LocalPointer<ComplexUnitsConverter>`.
- **Dependencies:** `number_types.h`, locale/measure APIs, units converter/router headers.
- **Integration role:** Public internal interfaces used when `.usage()` or unit conversion is present in formatter setup.
- **Risks/study notes:** Handler correctness depends on parent chain ordering and valid converter construction status.

### `sources/gaming/wine/libs/icui18n/number_utils.cpp`
- **Purpose:** Misc number utilities: CLDR pattern lookup and `DecNum` arbitrary-precision decimal adapter over decNumber.
- **Important symbols/config:** `utils::getPatternForStyle`, `DecNum::{setTo,normalize,multiplyBy,divideBy,toString}`, private `doGetPattern`.
- **Dependencies:** resource bundle APIs (`ures_*`), `double-conversion`, decNumber/decContext C libs, locale resources.
- **Integration role:** Supplies pattern retrieval for `NumberFormat` factory and decimal numeric backend used by skeleton scale/increment and other precise operations.
- **Risks/study notes:** Numerous bounds and context status checks; large exponent/digit handling can return `U_UNSUPPORTED_ERROR`. `setTo(double)` rejects NaN/Inf by design.

### `sources/gaming/wine/libs/icui18n/number_utils.h`
- **Purpose:** Utility declarations/inlines shared by formatter and parser code.
- **Important symbols/config:** `CldrPatternStyle`, `utils::insertDigitFromSymbols`, unit classification helpers, `getPatternForStyle`, plural helpers (`getStandardPlural`, `getPluralSafe`).
- **Dependencies:** pulls many core headers including scientific/rounding/pattern/modifier modules.
- **Integration role:** Lightweight common helper surface, especially for symbol digit emission and plural-after-rounding logic.
- **Risks/study notes:** `getPluralSafe` copies `DecimalQuantity`; potential perf hotspot in tight loops.

### `sources/gaming/wine/libs/icui18n/number_utypes.h`
- **Purpose:** Internal backing type declarations for C API formatted number wrapper.
- **Important symbols/config:** `validateUFormattedNumberToDecimalQuantity`, `UFormattedNumberData` (contains quantity, output unit, gender).
- **Dependencies:** `number_decimalquantity`, formatted value internals, number formatter public header.
- **Integration role:** Bridges C and C++ formatted-number representations.
- **Risks/study notes:** `outputUnit` TODO notes partial population coverage (explicitly mentions usage-case focus).

### `sources/gaming/wine/libs/icui18n/numfmt.cpp`
- **Purpose:** Large legacy `NumberFormat` implementation: factory creation, service registration, locale/style pattern selection, formatting/parsing defaults, caching.
- **Important symbols/config:** last-resort patterns, `gFormatCldrStyles`, service/cache init (`gServiceInitOnce`, `gNSCacheInitOnce`), `createInstance/makeInstance`, currency handling, digit limits.
- **Dependencies:** wide ICU runtime (locale service, resource bundles, numbering systems, `DecimalFormat`, `RuleBasedNumberFormat`, `number_utils::getPatternForStyle`).
- **Integration role:** Core API entrypoint for classic number formatting styles and locale-specific formatter construction.
- **Risks/study notes:** Very stateful and compatibility-heavy; mixed legacy/new paths, platform-specific branches, and global caches complicate thread-safety/auditing. Some APIs intentionally no-op/limited (`setRoundingMode`, default unsupported format overloads).

### `sources/gaming/wine/libs/icui18n/numparse_affixes.cpp`
- **Purpose:** Builds and executes affix parsing matchers (prefix/suffix signs/currency/percent/permille/literals).
- **Important symbols/config:** `AffixPatternMatcherBuilder`, `AffixTokenMatcherWarehouse`, `AffixPatternMatcher::fromAffixPattern`, `AffixMatcherWarehouse::createAffixMatchers`, `AffixMatcher::match/postProcess`.
- **Dependencies:** parsing framework (`numparse_types`, `numparse_utils`), affix utils/pattern utilities, number parser symbols/currency helpers.
- **Integration role:** Converts format affix patterns into matcher graphs used by number parser.
- **Risks/study notes:** Complex strict-vs-lenient behavior (`PARSE_FLAG_*`) and duplicate-elision logic; easy source of subtle parse acceptance/rejection regressions.

### `sources/gaming/wine/libs/icui18n/numparse_affixes.h`
- **Purpose:** Declares affix parsing matcher classes and ownership warehouse types.
- **Important symbols/config:** `CodePointMatcher`, `AffixTokenMatcherSetupData`, `AffixTokenMatcherWarehouse`, `AffixPatternMatcher`, `AffixMatcher`, `AffixMatcherWarehouse`.
- **Dependencies:** numparse symbol/currency modules, affix utilities, `CurrencySymbols`.
- **Integration role:** Structural backbone for affix parsing subsystem; enables matcher reuse and memory pooling.
- **Risks/study notes:** Several default constructors leave objects intentionally unusable until initialized; misuse risk is high if invariants are bypassed.

### `sources/gaming/wine/libs/icui18n/numparse_compositions.cpp`
- **Purpose:** Implements composition matchers, especially ordered `SeriesMatcher`.
- **Important symbols/config:** `SeriesMatcher::match/smokeTest/postProcess`, `ArraySeriesMatcher` container-backed implementation.
- **Dependencies:** `numparse_types`, `string_segment`.
- **Integration role:** Generic combinator used by affix/currency/other parser matchers to enforce sequential matching semantics with flexible matcher behavior.
- **Risks/study notes:** Backtracking/rollback logic relies on copying `ParsedNumber`; correctness-sensitive around flexible matchers and weak trailing chars.

### `sources/gaming/wine/libs/icui18n/numparse_compositions.h`
- **Purpose:** Declares matcher composition abstraction hierarchy.
- **Important symbols/config:** `CompositionMatcher`, `SeriesMatcher`, `ArraySeriesMatcher`, Windows template export for matcher arrays.
- **Dependencies:** `numparse_types`.
- **Integration role:** Shared API used by concrete parsing matcher implementations.
- **Risks/study notes:** Virtual `begin/end` iteration contract is central; bad subclass iterator implementations would corrupt parse flow.

### `sources/gaming/wine/libs/icui18n/numparse_currency.cpp`
- **Purpose:** Implements currency token matching, including symbols, ISO code, long names, and currency spacing.
- **Important symbols/config:** `CombinedCurrencyMatcher::{match,matchCurrency}`, `fUseFullCurrencyData` flag behavior, `uprv_parseCurrency` fallback.
- **Dependencies:** `numparse_currency.h`, ICU currency internals (`ucurrimp.h`), parse utilities.
- **Integration role:** Currency matcher plugged into affix/token parser path.
- **Risks/study notes:** Smoke test currently always true (lead-codepoint fast path disabled), which can hurt performance. Behavior differs between full-currency-data and locale-long-name modes.

### `sources/gaming/wine/libs/icui18n/numparse_currency.h`
- **Purpose:** Declares `CombinedCurrencyMatcher`.
- **Important symbols/config:** stores current currency code/symbols, locale name, spacing inserts, optional local long names.
- **Dependencies:** parse composition/types, `number_currencysymbols.h`, `UnicodeSet`.
- **Integration role:** Header contract for currency parsing component used by affix matcher warehouse.
- **Risks/study notes:** Contains TODO-noted optimization hooks (lead code points) not active; any future re-enable needs careful startup/perf tradeoff validation.

