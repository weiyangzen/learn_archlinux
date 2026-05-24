# Research: sources/gaming/wine/libs/icui18n/number_patternmodifier.cpp

Source group: `group-020111-d515bcb2988d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/number_longnames.cpp`
- **Purpose:** Implements localized long unit/currency name formatting for ICU number pipeline, including compound units (`times`, `per`), plural/case/gender handling, and mixed-unit support hooks.
- **Important symbols/config:** `DNAM_INDEX/PER_INDEX/GENDER_INDEX/ARRAY_LENGTH`; `getMeasureData`, `getInflectedMeasureData`, `getCompoundValue`; `DerivedComponents`; `LongNameHandler::forMeasureUnit`, `processPatternTimes`; `MixedUnitLongNameHandler`; `LongNameMultiplexer`.
- **Dependencies:** ICU resource bundles (`ures_*`, `U_ICUDATA_UNIT`, `U_ICUDATA_CURR`, `grammaticalFeatures`), `MeasureUnitImpl`, `SimpleFormatter`, `PluralRules`, `MicroProps`.
- **Integration role:** Produces `SimpleModifier`s per plural form and writes `micros.modOuter` and `micros.gender`; bridges CLDR unit data into runtime modifiers.
- **Risks:** Multiple TODO-marked spec gaps (case/plural fallback order, derive rules breadth, gender fallback completeness), unsupported placeholder-in-middle patterns, unsupported/mixed edge cases can return `U_UNSUPPORTED_ERROR`/internal errors.
- **Study notes:** Follow flow: resource loading sinks (`PluralTableSink`/`InflectedPluralSink`) -> pattern composition (`processPatternTimes`) -> modifier assignment; compare with TR35 compound-unit algorithm comments embedded in code.

### `sources/gaming/wine/libs/icui18n/number_longnames.h`
- **Purpose:** Declares long-name formatting handlers for regular units, mixed units, and unit multiplexing.
- **Important symbols/config:** `LongNameHandler`, `MixedUnitLongNameHandler`, `LongNameMultiplexer`; private helpers `forArbitraryUnit`, `processPatternTimes`; `fModifiers` plural-indexed store.
- **Dependencies:** `MicroPropsGenerator`, `ModifierStore`, `ListFormatter`, `LocalizedNumberFormatter`, `MeasureUnit`.
- **Integration role:** Public internal API surface used by number formatting pipeline assembly to inject unit/currency-long-name behavior.
- **Risks:** Lifetime expectations are strict (many non-owned pointers); mixed-unit `getModifier` intentionally unreachable.
- **Study notes:** Read with `number_longnames.cpp` to map factories to runtime `processQuantity` behavior.

### `sources/gaming/wine/libs/icui18n/number_mapper.cpp`
- **Purpose:** Maps legacy `DecimalFormatProperties` + `DecimalFormatSymbols` into modern `MacroProps` for NumberFormatter.
- **Important symbols/config:** `NumberPropertyMapper::oldToNew`; currency resolution/use detection; precision selection (fraction/significant/increment/currency); notation mapping (scientific/compact); property export backfill.
- **Dependencies:** `PatternStringUtils`, `Grouper`, `Padder`, `IntegerWidth`, `Precision`, `ScientificNotation`, currency APIs (`ucurr_*`), `DecimalFormatWarehouse`.
- **Integration role:** Main compatibility bridge from old DecimalFormat configuration model to fluent pipeline internals.
- **Risks:** Complex precedence/compat branches can regress behavior; several explicit “hack/regression compatibility” paths and TODOs around scientific rounding semantics.
- **Study notes:** Trace in order of sections in function; rounding and scientific blocks are highest complexity and most bug-prone.

### `sources/gaming/wine/libs/icui18n/number_mapper.h`
- **Purpose:** Declares property-to-macro mapping utilities and affix provider implementations for DecimalFormat compatibility.
- **Important symbols/config:** `PropertiesAffixPatternProvider`, `CurrencyPluralInfoAffixProvider`, `AutoAffixPatternProvider`, `DecimalFormatWarehouse`, `DecimalFormatFields`, `NumberPropertyMapper`.
- **Dependencies:** `AffixPatternProvider`, `CurrencyPluralInfo`, `DecimalFormatProperties`, parser types, atomics for lazy parser caches.
- **Integration role:** Shared state and provider abstractions used during formatter creation and DecimalFormat runtime.
- **Risks:** `dynamic_cast`-based provider switching can set internal error on unknown provider; lazy parser pointers require careful lifetime/thread handling.
- **Study notes:** `DecimalFormatFields` is the key state bundle tying formatter, parsers, warehouse, and exported properties together.

### `sources/gaming/wine/libs/icui18n/number_microprops.h`
- **Purpose:** Defines `MicroProps`, the per-format operation state object passed through `MicroPropsGenerator` chain.
- **Important symbols/config:** rounding/grouping/padding/sign/decimal fields; modifier slots `modInner/modMiddle/modOuter`; unit/gender fields; mixed-unit helpers (`IntMeasures`, `mixedMeasuresCount`, `indexOfQuantity`).
- **Dependencies:** formatter internals (`RoundingImpl`, `Grouper`, `Padder`, `SimpleModifier`, `ScientificModifier`, `MultiplierFormatHandler`).
- **Integration role:** Central mutable context for pipeline stages; final rendering depends on modifiers installed here.
- **Risks:** Non-owned pointers (`symbols`, `gender`, modifiers) require external lifetime guarantees; unsafe `processQuantity` path uses one-shot exhaustion contract.
- **Study notes:** Understand safe vs unsafe copy path in `MicroProps::processQuantity`; many downstream handlers assume fields preinitialized by `NumberFormatterImpl`.

### `sources/gaming/wine/libs/icui18n/number_modifiers.cpp`
- **Purpose:** Implements modifier primitives that attach affixes/pattern text to formatted number output.
- **Important symbols/config:** `SimpleModifier`, `ConstantAffixModifier`, `ConstantMultiFieldModifier`, `CurrencySpacingEnabledModifier`, `AdoptingModifierStore`; static default currency-spacing UnicodeSets (`UNISET_DIGIT`, `UNISET_NOTSZ`) with `umtx_initOnce`.
- **Dependencies:** `FormattedStringBuilder`, `SimpleFormatter`, `DecimalFormatSymbols`, ICU cleanup/init infrastructure.
- **Integration role:** Low-level affix application engine used by pattern, unit, currency, compact/scientific handlers.
- **Risks:** Many “unreachable” methods indicate intentionally narrow usage; spacing insertion does extra in-buffer inserts (performance cost); global init/cleanup correctness is critical.
- **Study notes:** `SimpleModifier` compiled-pattern decoding (`ARG_NUM_LIMIT`) is key for understanding prefix/suffix offsets and overwrite behavior.

### `sources/gaming/wine/libs/icui18n/number_modifiers.h`
- **Purpose:** Declares modifier interface implementations and store container.
- **Important symbols/config:** class hierarchy for `Modifier`; `CurrencySpacingEnabledModifier`; `EmptyModifier`; `AdoptingModifierStore` index mapping by `(plural, signum)`.
- **Dependencies:** `FormattedStringBuilder`, `SimpleFormatter`, UnicodeSet, plural/sign enums.
- **Integration role:** Defines reusable contracts for all formatting stages that need contextual affixes.
- **Risks:** `AdoptingModifierStore` owns raw pointers; correct adoption/deletion discipline required.
- **Study notes:** `getModIndex` packing scheme explains retrieval semantics and default plural fallback.

### `sources/gaming/wine/libs/icui18n/number_multiplier.cpp`
- **Purpose:** Implements numeric scaling (`Scale`) and pipeline handler that applies multipliers to quantities.
- **Important symbols/config:** `Scale` factories (`none`, `powerOfTen`, `byDouble`, etc.), `applyTo/applyReciprocalTo`; `MultiplierFormatHandler::setAndChain/processQuantity`.
- **Dependencies:** `DecNum`, `DecimalQuantity`, parse validators/types.
- **Integration role:** Executes `%`, permille, explicit multipliers, and magnitude shifts before later formatting stages.
- **Risks:** Manual ownership of `DecNum*` in `Scale` copy/assign/move paths is delicate; local-status ignored in apply methods can hide arithmetic errors.
- **Study notes:** Constructor normalization collapses pure powers-of-ten from arbitrary decnum into `fMagnitude` optimization.

### `sources/gaming/wine/libs/icui18n/number_multiplier.h`
- **Purpose:** Declares multiplier handler and property-to-scale conversion helper.
- **Important symbols/config:** `MultiplierFormatHandler`; inline `scaleFromProperties` combining `magnitudeMultiplier`, `multiplierScale`, `multiplier`.
- **Dependencies:** `Scale`, `DecimalFormatProperties`, `MicroPropsGenerator`.
- **Integration role:** Lightweight entry point used by mapper/pipeline assembly.
- **Risks:** Default constructor leaves handler unusable until `setAndChain`.
- **Study notes:** `scaleFromProperties` precedence clarifies how legacy multiplier knobs compose.

### `sources/gaming/wine/libs/icui18n/number_notation.cpp`
- **Purpose:** Implements constructors/builders for notation types (simple, scientific, engineering, compact short/long).
- **Important symbols/config:** `Notation::scientific/engineering/compactShort/compactLong/simple`; `ScientificNotation::withMinExponentDigits`, `withExponentSignDisplay`.
- **Dependencies:** notation union/settings types in `number_types.h`.
- **Integration role:** Supplies notation objects consumed by macro mapping and formatter configuration.
- **Risks:** Bounds check for min exponent digits returns error object; misuse can silently propagate bogus state if caller ignores status.
- **Study notes:** Mostly value-construction logic; low algorithmic complexity.

### `sources/gaming/wine/libs/icui18n/number_output.cpp`
- **Purpose:** Implements formatted output wrapper methods for `FormattedNumber` and `FormattedNumberRange`.
- **Important symbols/config:** `toDecimalNumber`, field position extraction, `getOutputUnit`, noun class via `udispopt_fromNounClassIdentifier`, quantity getters, range identity/result access.
- **Dependencies:** formatted-value macros, `DecNum`, `number_utypes`, range internals.
- **Integration role:** Public-facing readout layer over internal formatted data structs.
- **Risks:** Relies on guard macros and internal data validity; noun-class mapping depends on upstream gender string correctness.
- **Study notes:** Good entry point to see what pipeline artifacts are surfaced to API consumers.

### `sources/gaming/wine/libs/icui18n/number_padding.cpp`
- **Purpose:** Implements width padding behavior around formatted numbers and modifiers.
- **Important symbols/config:** `Padder::none/codePoints/forProperties/padAndApply`; helper `addPaddingHelper`.
- **Dependencies:** `FormattedStringBuilder`, `Modifier`, `DecimalFormatProperties`.
- **Integration role:** Applied after number core and before/with modifiers to satisfy format width/pad position.
- **Risks:** Repeated inserts can be expensive; assertion assumes full-span indices; comment notes potential inefficiency.
- **Study notes:** Position order matters (`after-prefix`, `before-suffix`, etc.) and modifies insertion indexes cumulatively.

### `sources/gaming/wine/libs/icui18n/number_patternmodifier.cpp`
- **Purpose:** Implements mutable/immutable pattern-based affix modifiers, including currency symbol substitution and sign/plural-sensitive affix rendering.
- **Important symbols/config:** `MutablePatternModifier` setters, `needsPlurals`, `createImmutable`, `apply`; `ImmutablePatternModifier::processQuantity/applyToMicros`; currency spacing integration.
- **Dependencies:** `AffixUtils`, `PatternStringUtils`, `CurrencySymbols`, `PluralRules`, `MicroProps`.
- **Integration role:** Core middle-modifier stage in number pipeline for pattern affixes (sign, percent, currency signs, approx).
- **Risks:** Mutable variant self-mutates in const methods (unsafe path), non-thread-safe by design; many code paths assume callers honored setup contract.
- **Study notes:** Distinguish safe immutable path (precomputed per sign/plural) from unsafe mutable path (runtime mutation).

### `sources/gaming/wine/libs/icui18n/number_patternmodifier.h`
- **Purpose:** Declares affix pattern provider interface and mutable/immutable pattern modifier classes.
- **Important symbols/config:** `ImmutablePatternModifier`, `MutablePatternModifier`, Windows explicit `LocalPointer` template export for `AdoptingModifierStore`.
- **Dependencies:** pattern parsing/types, modifier framework, currency symbols, plural/sign helpers.
- **Integration role:** Defines API contracts used when wiring affix logic into formatter chain.
- **Risks:** Setup sequencing is required (`setPatternInfo`/`setPatternAttributes`/`setSymbols`/`setNumberProperties`); wrong order can yield invalid behavior.
- **Study notes:** Header comments document intended lifecycle and thread-safety expectations clearly.

### `sources/gaming/wine/libs/icui18n/number_patternstring.cpp`
- **Purpose:** Implements LDML pattern parsing, pattern-to-properties mapping, properties-to-pattern serialization, localization conversion, and affix rendering utilities.
- **Important symbols/config:** recursive-descent parser in `ParsedPatternInfo` (`consume*` methods); `PatternParser::patternInfoToProperties`; `PatternStringUtils::propertiesToPatternString`, `convertLocalized`, `patternInfoToStringBuilder`, `resolveSignDisplay`, `ignoreRoundingIncrement`.
- **Dependencies:** `DecimalFormatProperties`, `DecimalQuantity`, `AffixUtils`, `AutoAffixPatternProvider`, locale symbols.
- **Integration role:** Canonical translation layer between string patterns and structured formatting config; also used at render time for affix interpretation.
- **Risks:** Many syntax-error branches and compatibility quirks; greedy localized conversion can be ambiguous; quote handling is state-machine sensitive.
- **Study notes:** Parser and serializer intentionally preserve legacy DecimalFormat semantics, not just strict modern spec behavior.

### `sources/gaming/wine/libs/icui18n/number_patternstring.h`
- **Purpose:** Declares pattern parser/AST-ish structs and pattern utility APIs.
- **Important symbols/config:** `PatternSignType`, `Endpoints`, `ParsedSubpatternInfo`, `ParsedPatternInfo`, `PatternParser`, `PatternStringUtils`, `IgnoreRounding`.
- **Dependencies:** number types, affix utils, decimal quantity/properties.
- **Integration role:** Shared internal contract for parsing/rendering pattern strings across mapper and pattern modifier code.
- **Risks:** `ParsedPatternInfo` mutable parser state and move semantics are specialized; misuse outside intended parse lifecycle may be unsafe.
- **Study notes:** Struct fields are useful for debugging exact parsed interpretation (grouping sizes, exponent zeros, affix endpoints, currency/percent flags).

