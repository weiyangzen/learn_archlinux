# Research: sources/gaming/wine/libs/icui18n/msgfmt_impl.h

Source group: `group-020109-1a91d77991fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/msgfmt.cpp`
- **Purpose:** Core ICU `MessageFormat` implementation: pattern parsing, formatter caching, formatting/parse execution, plural/select/choice handling, and legacy API support.
- **Important symbols/config:** `MessageFormat`, `AppendableWrapper`, `PluralSelectorContext`, `PluralSelectorProvider`, `DummyFormat`, keyword tables (`TYPE_IDS`, `NUMBER_STYLE_IDS`, `DATE_STYLE_IDS`), `UCONFIG_NO_FORMATTING`.
- **Dependencies:** ICU format stack (`NumberFormat`, `DateFormat`, `PluralFormat`, `SelectFormat`, `ChoiceFormat`, `RuleBasedNumberFormat`, `MessagePattern`, `PluralRules`), ICU C hash (`uhash_*`), decimal quantity internals.
- **Integration role:** Central i18n formatting engine used by both C++ API and C bridge behavior (arg type tracking, explicit format creation, apostrophe/JDK compatibility paths).
- **Risks:** complex ownership + raw pointers (`uhash` values, manual malloc/realloc arrays); behavior forks by apostrophe mode; parsing intentionally unsupported for plural/select; linear lookup for named args; mutable caches in logically-const methods can be concurrency-sensitive.
- **Study notes:** follow flow `applyPattern()` → `cacheExplicitFormats()` → `format(...)`; map `ARG_START` part indices to cached formatters; inspect `DummyFormat` semantics for `setFormat(NULL)` edge case; plural selection uses “other” submessage to infer number formatting shape.

### `sources/gaming/wine/libs/icui18n/msgfmt_impl.h`
- **Purpose:** Internal declaration for `FormatNameEnumeration` used by `MessageFormat::getFormatNames`.
- **Important symbols/config:** `FormatNameEnumeration`, `LocalPointer<UVector>`, RTTI hooks (`getStaticClassID`, `getDynamicClassID`), `UCONFIG_NO_FORMATTING`.
- **Dependencies:** ICU `StringEnumeration`, `UVector`, `msgfmt.h`.
- **Integration role:** Encapsulates iteration over argument names extracted from parsed message pattern.
- **Risks:** minimal; lifecycle correctness depends on `LocalPointer<UVector>` ownership transfer.
- **Study notes:** implementation lives in `msgfmt.cpp`; this header is strictly internal glue.

### `sources/gaming/wine/libs/icui18n/name2uni.cpp`
- **Purpose:** Implements transliterator `Name-Any` converting `\N{UNICODE NAME}` syntax into Unicode code points.
- **Important symbols/config:** `NameUnicodeTransliterator::handleTransliterate`, delimiters (`OPEN`, `OPEN_DELIM`, `CLOSE_DELIM`), legal-name charset population via `uprv_getCharNameCharacters`, `UCONFIG_NO_TRANSLITERATION`.
- **Dependencies:** ICU transliteration APIs (`Transliterator`, `Replaceable`, `UTransPosition`), Unicode name lookup (`u_charFromName`), pattern/whitespace utilities.
- **Integration role:** Runtime transliterator in ICU transform pipeline; enables Perl-style named character escapes.
- **Risks:** malloc buffer path (`cbuf`) and max-name-length assumptions; incremental mode state handling around partial open delimiters; invalid names silently left unchanged by design.
- **Study notes:** parser is a two-mode state machine (scan for open token, then accumulate name); whitespace is normalized to single spaces before lookup.

### `sources/gaming/wine/libs/icui18n/name2uni.h`
- **Purpose:** Public class declaration for name-to-Unicode transliterator.
- **Important symbols/config:** `NameUnicodeTransliterator`, `handleTransliterate`, `legal` `UnicodeSet`, RTTI methods, `UCONFIG_NO_TRANSLITERATION`.
- **Dependencies:** ICU `translit.h`, `uniset.h`.
- **Integration role:** Exposes cloneable transliterator type for registry/factory use.
- **Risks:** none significant in header; copy assignment intentionally disabled.
- **Study notes:** behavior details are entirely in `.cpp`; header confirms API surface and non-copyable semantics.

### `sources/gaming/wine/libs/icui18n/nfrlist.h`
- **Purpose:** Small internal dynamic array for `NFRule*` used by RBNF code.
- **Important symbols/config:** `NFRuleList` (`add`, `remove`, `release`, `deleteAll`), compile gate `U_HAVE_RBNF`.
- **Dependencies:** `NFRule`, ICU memory funcs (`uprv_malloc/realloc/free`).
- **Integration role:** Shared container underpinning rule-set assembly and ownership transfer.
- **Risks:** explicitly “unsafe”: assumes valid indexes and successful allocation; `add(NULL)` used for null-termination in `release()` is unusual and easy to misuse.
- **Study notes:** ownership model is central: list usually owns rules until `release()` hands raw pointer array off.

### `sources/gaming/wine/libs/icui18n/nfrs.cpp`
- **Purpose:** `NFRuleSet` implementation for Rule-Based Number Formatting (format/parse rule selection, non-numerical rules, fraction-rule behavior).
- **Important symbols/config:** `NFRuleSet::parseRules`, `findNormalRule`, `findDoubleRule`, `findFractionRuleSetRule`, recursion guard `RECURSION_LIMIT`, non-numerical rule slots (`NEGATIVE`, `INFINITY`, `NAN`, etc.).
- **Dependencies:** `NFRule`, `NFRuleList`, `RuleBasedNumberFormat`, `DecimalFormatSymbols`, numeric helpers (`util64_*`), ICU math helpers.
- **Integration role:** Core rule dispatch layer between high-level `RuleBasedNumberFormat` and per-rule formatting/parsing logic.
- **Risks:** heavy manual memory ownership between `rules`, `fractionRules`, and `nonNumericalRules`; parse ambiguity resolved by “longest match” heuristics; recursion overflow converted to `U_INVALID_STATE_ERROR`.
- **Study notes:** parse executes special rules first (with bitmask to avoid re-entry), then regular rules in reverse significance order; fraction rule selection uses LCM-based approximation.

### `sources/gaming/wine/libs/icui18n/nfrs.h`
- **Purpose:** `NFRuleSet` interface + shared 64-bit numeric utility declarations.
- **Important symbols/config:** `format(...)`, `parse(...)`, `setNonNumericalRule`, `makeIntoFractionRuleSet`, `util64_fromDouble`, `util64_pow`, `util64_tou`; `U_HAVE_RBNF`.
- **Dependencies:** `nfrlist.h`, ICU RBNF/public types.
- **Integration role:** Defines the internal contract used by `NFRule`, `NFSubstitution`, and owning `RuleBasedNumberFormat`.
- **Risks:** non-copyable raw-pointer class; caller must manage error propagation and recursion count.
- **Study notes:** header clarifies public/private split of rule selection and utility math helpers.

### `sources/gaming/wine/libs/icui18n/nfrule.cpp`
- **Purpose:** Implements individual RBNF rule parsing, substitution extraction, formatting, and parse matching.
- **Important symbols/config:** `NFRule::makeRules`, `parseRuleDescriptor`, `extractSubstitution(s)`, `doFormat` overloads, `doParse`, `matchToDelimiter`, token tables (`<<`, `>>`, `=#`, `>>>`, plural `$(cardinal|ordinal,...)$`).
- **Dependencies:** `NFRuleSet`, `NFSubstitution`, ICU plural/collation (`PluralFormat`, `CollationElementIterator`, `RuleBasedCollator`), math utilities.
- **Integration role:** Unit of behavior in rule sets; converts textual rule definitions into executable parse/format actions.
- **Risks:** descriptor parsing is strict and error-prone; substitution token scanning has edge-case hacks (`<%foo<<`); lenient parse path is complex and collation-dependent; many failure paths report generic parse errors.
- **Study notes:** bracketed rule syntax may expand one input rule into two runtime rules; rollback logic prevents “two hundred zero”-style artifacts.

### `sources/gaming/wine/libs/icui18n/nfrule.h`
- **Purpose:** Declares `NFRule` API, rule types, formatting/parsing methods, and helper hooks.
- **Important symbols/config:** `ERuleType` negative sentinels, `makeRules`, `doFormat`, `doParse`, `shouldRollBack`, private parse/match helpers.
- **Dependencies:** RBNF types, `PluralFormat` forward decl, `NFSubstitution`/`NFRuleSet` collaboration.
- **Integration role:** Defines per-rule contract consumed by rule-set and substitution machinery.
- **Risks:** non-copyable mutable object with raw pointers (`sub1`, `sub2`, `rulePatternFormat`).
- **Study notes:** header makes clear separation between descriptor parsing, substitution mechanics, and runtime format/parse behavior.

### `sources/gaming/wine/libs/icui18n/nfsubs.cpp`
- **Purpose:** Implements substitution polymorphism used inside RBNF rules (`<<`, `>>`, `=`, `>>>`, fraction/integral/numerator behaviors).
- **Important symbols/config:** subclasses `SameValueSubstitution`, `MultiplierSubstitution`, `ModulusSubstitution`, `IntegralPartSubstitution`, `FractionalPartSubstitution`, `AbsoluteValueSubstitution`, `NumeratorSubstitution`; factory `NFSubstitution::makeSubstitution`.
- **Dependencies:** `NFRule`, `NFRuleSet`, `DecimalFormat`, ICU number internals (`DecimalQuantity`), parse utilities.
- **Integration role:** Executes numeric transforms both directions (format and parse compose/invert), enabling compact rule-language semantics.
- **Risks:** many semantic branches based on token text; precision tradeoffs (int64 vs double paths); lenient parse fallback can widen accepted inputs; `>>>` bypass path depends on predecessor rule validity.
- **Study notes:** key mental model is `transformNumber()` + `composeRuleValue()` as inverses; fraction-by-digits mode is special-case and uses digit-wise formatting/parsing.

### `sources/gaming/wine/libs/icui18n/nfsubs.h`
- **Purpose:** Base-class interface for RBNF substitutions and factory entrypoint.
- **Important symbols/config:** `NFSubstitution` virtual contract (`transformNumber`, `doParse`, `composeRuleValue`, `calcUpperBound`, `tokenChar`), owned members `ruleSet`/`numberFormat`, RTTI.
- **Dependencies:** `nfrule.h`, `nfrs.h`, `DecimalFormat`.
- **Integration role:** Abstraction boundary allowing rule parser to instantiate token-specific substitution behavior without exposing subclass details externally.
- **Risks:** raw `DecimalFormat*` ownership; correctness depends on subclass inverse math consistency.
- **Study notes:** read this header first to understand substitution lifecycle, then map each virtual in `nfsubs.cpp` to concrete token behavior.

