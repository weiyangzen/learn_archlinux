# Research: sources/gaming/wine/libs/icui18n/quantityformatter.cpp

Source group: `group-020114-ad95c0be0b2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/plurrule.cpp`
- **Purpose**: Core ICU plural-rules runtime: parses CLDR-style plural rule strings, loads locale rules from resources, evaluates plural category (`one`, `few`, `other`, etc.) for numbers and formatted ranges.
- **Important symbols/config**:
  - `PluralRules`, `PluralRuleParser`, `RuleChain`, `OrConstraint`, `AndConstraint`, `FixedDecimal`.
  - Locale/resource path logic in `getRuleFromResource()` (`plurals` bundle, `locales` / `locales_ordinals`, `rules` table).
  - Caching path for cardinal rules via `UnifiedCache` + `SharedPluralRules`.
  - `#if !UCONFIG_NO_FORMATTING` gates whole unit.
- **Dependencies**:
  - ICU resource APIs (`ures_*`), locale APIs, number formatting internals (`DecimalQuantity`, `FormattedNumber`, range data), `StandardPluralRanges`.
  - Header contract from `plurrule_impl.h`.
- **Integration role**:
  - Supplies plural selection used by higher-level formatters (`QuantityFormatter`, plural-aware formatting, possibly RBNF plural format usage).
  - Bridges raw numeric input, formatted-number internals, and plural keywords.
- **Risks**:
  - Sample expansion (`getSamplesFromString`) converts through `double`, explicitly lossy for decimal fractions.
  - Parser syntax checks are acknowledged as incomplete in comments (some malformed forms may pass too far).
  - `tokenTypeToPluralOperand(tVariableC)` maps to `PLURAL_OPERAND_E` (alias behavior; future semantic divergence risk).
  - Resource fallback uses manual parent walking; malformed resource entries can silently degrade to default `other: n`.
- **Study notes**:
  - Track ownership carefully: many manual `new/delete` + internal status propagation (`fInternalStatus`, `mInternalStatus`).
  - `select(range)` requires `mStandardPluralRanges`; objects built from `createRules()` can’t resolve ranges (`U_UNSUPPORTED_ERROR`).
  - `isKeyword()` always accepts `"other"` even if absent from rules.

## `sources/gaming/wine/libs/icui18n/plurrule_impl.h`
- **Purpose**: Internal declarations for plural-rule engine used by `plurrule.cpp`.
- **Important symbols/config**:
  - Lexer/parser token model (`tokenType`), `PluralRuleParser` API, plural operands enum (`N/I/F/T/V/W/E/C/J`).
  - Data model classes: `IFixedDecimal`, `FixedDecimal`, `AndConstraint`, `OrConstraint`, `RuleChain`, keyword/locales enumerations.
  - Syntax constants in `pluralimpl` namespace (ASCII/UChar codepoint constants).
  - `UPLRULES_NO_UNIQUE_VALUE_DECIMAL` test-support macro.
- **Dependencies**:
  - ICU core (`UnicodeString`, `StringEnumeration`, `UVector32`, resources, locale).
- **Integration role**:
  - Defines ABI/internal structure shared by plural parser/evaluator and callers including formatting modules.
- **Risks**:
  - Public fields in constraint classes make invariants easy to violate if touched outside parser flow.
  - Header comments indicate deprecations/aliases (`PLURAL_OPERAND_C`, removed `J`) that can cause mismatch vs newer CLDR expectations.
- **Study notes**:
  - `PLURAL_OPERAND_W` exists in enum but evaluation path in cpp focuses on mapped token types (no token for `w`).
  - Copy semantics rely on recursive heap clones; failures reported via per-object status fields.

## `sources/gaming/wine/libs/icui18n/quant.cpp`
- **Purpose**: Implements transliteration quantifier matcher (`?`, `*`, `+`, `{m,n}` behavior) wrapping another `UnicodeMatcher`.
- **Important symbols/config**:
  - `Quantifier::matches()` loops until `maxCount`, handles incremental parse and zero-width match break.
  - `toPattern()` emits shorthand or `{min,max}` form.
  - `MAX = 0x7FFFFFFF` sentinel for unbounded.
- **Dependencies**:
  - ICU transliteration abstractions: `UnicodeFunctor`, `UnicodeMatcher`, `Replaceable`, `UnicodeSet`, `TransliterationRuleData`.
- **Integration role**:
  - Constructed by transliterator parser (`rbt_pars.cpp`) when parsing quantifier operators in rule syntax.
- **Risks**:
  - If wrapped matcher reports success without offset movement, infinite loop avoided by explicit break, but semantics depend on child matcher correctness.
  - `toPattern()` truncates result first (`result.truncate(0)`), callers expecting append behavior may be surprised.
- **Study notes**:
  - `matchesIndexValue()` and `addMatchSetTo()` intentionally weaken behavior when `minCount==0` / `maxCount==0`.

## `sources/gaming/wine/libs/icui18n/quant.h`
- **Purpose**: Declaration for `Quantifier`.
- **Important symbols/config**:
  - Dual inheritance (`UnicodeFunctor`, `UnicodeMatcher`), owned `matcher`, min/max count.
  - RTTI hooks (`getStaticClassID`, `getDynamicClassID`) and override contracts.
- **Dependencies**:
  - Transliteration headers (`unifunct.h`, `unimatch.h`).
- **Integration role**:
  - Parser/runtime contract boundary for quantified transliteration subexpressions.
- **Risks**:
  - Ownership is raw-pointer based; construction requires clear adopt semantics.
- **Study notes**:
  - API comments emphasize surrogate-safe offsets; implementations using `matches()` must preserve those invariants.

## `sources/gaming/wine/libs/icui18n/quantityformatter.cpp`
- **Purpose**: Plural-aware pattern dispatcher for formatted quantities (e.g., choose variant pattern then inject number).
- **Important symbols/config**:
  - `QuantityFormatter::formatters[StandardPlural::COUNT]` stores `SimpleFormatter*` per plural form.
  - `addIfAbsent()`, `isValid()` (`OTHER` required), `getByVariant()`.
  - `selectPlural()` chooses plural via `PluralRules`; uses `DecimalFormat::formatToDecimalQuantity` when available.
  - `formatAndSelect()` supports `FormattedStringBuilder` path for richer field retention.
- **Dependencies**:
  - `SimpleFormatter`, `StandardPlural`, `PluralRules`, `NumberFormat`/`DecimalFormat`, number formatting internals.
- **Integration role**:
  - Middle layer between numeric formatting and unit/message patterns; used by measure/plural formatting flows.
- **Risks**:
  - Requires `other` variant; missing it yields invalid state at format time.
  - Dynamic cast branching means plural choice fidelity differs by formatter type (DecimalFormat path is more precise).
- **Study notes**:
  - `format(pattern, value, appendTo, pos, status)` rewrites field positions using returned insertion offset.

## `sources/gaming/wine/libs/icui18n/quantityformatter.h`
- **Purpose**: Public-ish interface for `QuantityFormatter`.
- **Important symbols/config**:
  - Thread-safety note: concurrent const-only access is safe; mixed const/non-const requires synchronization.
  - Static helpers: `selectPlural`, `formatAndSelect`, `format(pattern,...)`.
- **Dependencies**:
  - `StandardPlural` and forward decls for format/plural types.
- **Integration role**:
  - Shared utility type for plural-unit rendering components.
- **Risks**:
  - Manual lifecycle (`reset`, raw pointers) can leak/misuse if copied/assigned incorrectly outside provided ops.
- **Study notes**:
  - Constructor/copy/assignment/destructor symmetry is key to safe use.

## `sources/gaming/wine/libs/icui18n/rbnf.cpp`
- **Purpose**: Main implementation of Rule-Based Number Formatting (spellout/ordinal/duration/custom rules), including parsing rule descriptions, formatting, parsing input text, localization display names, and lenient/capitalization behavior.
- **Important symbols/config**:
  - `RuleBasedNumberFormat` constructors for explicit rules and resource-backed tags (`URBNF_*`).
  - Internal `LocalizationInfo` hierarchy (`StringLocalizationInfo`, `LocDataParser`) for localized ruleset display metadata.
  - `init()` pipeline: strip whitespace, extract `%%lenient-parse`, split rule sets, instantiate `NFRuleSet`, parse/freeze rules, choose defaults.
  - Fallback numeric formatting paths for out-of-range values and `U_INT64_MIN`.
  - `#if U_HAVE_RBNF` and optional subsystems (`UCONFIG_NO_COLLATION`, `UCONFIG_NO_BREAK_ITERATION`).
- **Dependencies**:
  - `NFRuleSet`/`NFRule` (`nfrs.h`), ICU resources, collation, break iteration, plural format creation, decimal quantity internals.
- **Integration role**:
  - High-level number spellout engine consumed via ICU `NumberFormat` API family.
  - Interacts with plural formatting (`createPluralFormat`) and locale/resource infrastructure.
- **Risks**:
  - Heavy manual memory management across many owned pointers; `dispose()` correctness is critical.
  - Complex parser/state initialization may fail partially; robust status checking required.
  - Lazy collator creation with optional appended rules can be expensive and error-prone.
- **Study notes**:
  - Default ruleset selection occurs twice: provisional (for initialization dependencies) then adjusted from localization metadata.
  - Parsing chooses best match across public parseable rule sets; converts integral doubles to `kLong` when safe.

## `sources/gaming/wine/libs/icui18n/rbt.cpp`
- **Purpose**: Rule-based transliterator runtime: constructs from rules/data, applies transliteration rule sets to text.
- **Important symbols/config**:
  - `_construct()` uses `TransliteratorParser`; disallows ID blocks/compound filters in pure `RuleBasedTransliterator`.
  - `handleTransliterate()` main loop with loop-limit guard (`16 * span`) against infinite-rule cycles.
  - Global lock pattern using `gLockedText` + `transliteratorDataMutex` to serialize unsafe concurrent access and avoid recursive double-lock on same text.
- **Dependencies**:
  - Parser/data/rule classes (`rbt_pars.h`, `rbt_data.h`, rule set internals), ICU mutex primitives.
- **Integration role**:
  - Execution engine for parsed transliteration rules within ICU transliterator framework.
- **Risks**:
  - Thread-safety workaround is global and coarse; contention and reentrancy complexity noted in comments.
  - Data mutability note in header conflicts with older immutability assumptions.
- **Study notes**:
  - Copy constructor deep-copies owned data only; shared system data remains aliased when non-owned.

## `sources/gaming/wine/libs/icui18n/rbt.h`
- **Purpose**: Declaration for `RuleBasedTransliterator`.
- **Important symbols/config**:
  - `fData` pointer + `isDataOwned` ownership flag.
  - Public constructor from rules; internal constructors for registry/framework use.
  - Overrides: `clone`, `handleTransliterate`, `toRules`, source/target set access.
- **Dependencies**:
  - ICU transliterator framework headers and parse error/data constants.
- **Integration role**:
  - Exposes compiled rule-based transliterator type used by transliterator factories/registry.
- **Risks**:
  - Class marked internal/deprecated-by-guidance (“use factory methods”); direct use risks future incompatibility.
- **Study notes**:
  - Friend access (`TransliteratorRegistry`, `Transliterator`) indicates controlled construction pathways in ICU internals.

## `sources/gaming/wine/libs/icui18n/rbt_data.cpp`
- **Purpose**: Implements `TransliterationRuleData`, the parsed transliteration rule payload (rule set + variable/stand-in tables).
- **Important symbols/config**:
  - Copy constructor clones `ruleSet`, variable-name mappings, and `variables` functor array; calls `ruleSet.setData(this)` after cloning.
  - Lookup helpers: `lookup`, `lookupMatcher`, `lookupReplacer` by stand-in char offset from `variablesBase`.
- **Dependencies**:
  - Hash table, transliteration functor interfaces, `TransliterationRuleSet`.
- **Integration role**:
  - Shared state object consumed by transliterator execution and parser-generated rule objects.
- **Risks**:
  - Partial-copy failure paths can leave object partially initialized; status-based handling required.
  - `variablesAreOwned` controls deletion; incorrect sharing flags can double-free or leak.
- **Study notes**:
  - `variableNames` stores heap `UnicodeString` values with deleter configured; ownership model is mixed (hash-managed + manual arrays).

## `sources/gaming/wine/libs/icui18n/rbt_data.h`
- **Purpose**: Declaration of `TransliterationRuleData`.
- **Important symbols/config**:
  - Public data members for rule set, variable-name map, stand-in functor array, ownership flag, base/length.
  - No assignment operator (explicitly disabled).
- **Dependencies**:
  - `rbt_set.h`, ICU hash/object infrastructure.
- **Integration role**:
  - Core bridge between parse-time symbol resolution and runtime transliteration matching/replacement.
- **Risks**:
  - Many mutable public fields; correctness depends on disciplined parser/setup sequence.
- **Study notes**:
  - Header documents two-level indirection model: variable name -> stand-in text -> `variables[]` functor.

## `sources/gaming/wine/libs/icui18n/rbt_pars.cpp`
- **Purpose**: Full transliteration rule parser: tokenizes/validates rule syntax, handles variables, sets, segments, functions, quantifiers, pragmas, and builds `TransliterationRuleData`.
- **Important symbols/config**:
  - `ParseData` (`SymbolTable` impl) for variable/set lookup during UnicodeSet parsing.
  - `RuleHalf` parser for one side of a rule (context markers, cursor, anchors, segments, quantifiers, function calls).
  - `TransliteratorParser::parseRules()` orchestrates ID blocks vs rule blocks, compound filter handling, variable range pragmas, and final rule freezing.
  - Pragmas: `use variable range ...`, `use maximum backup ...`, `use nfd/nfc rules ...` (some TODO/no-op behavior).
  - `utrans_stripRules()` C API helper for preprocessing rule text.
- **Dependencies**:
  - ICU UnicodeSet/parser utilities, transliterator ID parser, matcher/replacer/functor types, `Quantifier`, `StringMatcher`, `FunctionReplacer`.
- **Integration role**:
  - Producer for `TransliterationRuleData` consumed by `RuleBasedTransliterator`.
  - Determines syntax/semantics compatibility for transliteration rule language.
- **Risks**:
  - Parser complexity is high; many status/ownership branches and recursive segment parsing.
  - Some pragma handlers are stubs (`pragmaMaximumBackup`, `pragmaNormalizeRules`), so syntax may be accepted without full behavior.
  - Variable-range exhaustion and stand-in collisions are runtime parse errors that can be hard to diagnose without precise context.
- **Study notes**:
  - Rule direction handling (`forward`, `reverse`, `<>`) rewrites halves and strips inapplicable context.
  - Segment stand-ins are allocated lazily; unresolved segment references detected post-parse.


