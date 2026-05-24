# Research: sources/gaming/wine/libs/icui18n/rbt_rule.cpp

Source group: `group-020115-43f18dc1f01d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/rbt_pars.h`
- **Purpose:** Declares `TransliteratorParser`, the build-time parser for ICU rule-based transliteration syntax (rules, variables, segments, pragmas, compound filters), plus C API `utrans_stripRules`.
- **Important symbols/config:**
  - `#if !UCONFIG_NO_TRANSLITERATION` gates all transliteration parser code.
  - Public outputs: `dataVector` (parsed rule groups), `idBlockVector` (ID blocks), `compoundFilter`.
  - Core parse entrypoints: `parse(...)`, `parseRules(...)`, `parseRule(...)`, `parsePragma(...)`, `parseSet(...)`.
  - Variable/stand-in machinery: `variableNext`, `variableLimit`, `variablesVector`, `variableNames`, `undefinedVariableName`, `dotStandIn`, segment stand-ins/objects.
- **Dependencies:** ICU core types (`UnicodeString`, `UParseError`, `UNormalizationMode`, `UVector`, `Hashtable`, `UnicodeSet`) and transliteration internals (`rbt.h`, `StringMatcher`, `RuleHalf`, `TransliterationRuleData`).
- **Integration role:** Produces intermediate transliteration rule data consumed later by rule objects/rule sets; acts as the bridge from text rules to executable matcher/replacer structures.
- **Risks/constraints:**
  - Heavy mutable parser state; error handling depends on `UErrorCode` discipline.
  - Stand-in range management must avoid collisions with real rule characters (`checkVariableRange`).
  - Deferred undefined-variable handling can hide issues until later parse phases.
- **Study notes:** Track parser lifecycle: variable-range init -> rule lex/parse -> functor stand-in allocation -> `dataVector` ownership handoff. Cross-reference implementations where `parseRule` creates `TransliterationRule`.

### `sources/gaming/wine/libs/icui18n/rbt_rule.cpp`
- **Purpose:** Implements `TransliterationRule` matching/replacement behavior, serialization, masking detection, and source/target set contribution.
- **Important symbols/config:**
  - Constructor validates context/cursor bounds and builds `StringMatcher` parts (`anteContext`, `key`, `postContext`) plus `StringReplacer output`.
  - `flags` uses `ANCHOR_START`/`ANCHOR_END`.
  - Runtime core: `matchAndReplace(...)` handling ante/key/post context, incremental partial match behavior, and `UTransPosition` updates.
  - Build-time optimization hooks: `getIndexValue()`, `matchesIndexValue()`, `masks(...)`.
  - Rule rendering: `toRule(...)` emits canonical textual form with anchors/braces.
- **Dependencies:** `rbt_rule.h`, `rbt_data.h`, matcher/replacer internals (`strmatch.h`, `strrepl.h`), ICU utility helpers (`util.h`, `putilimp.h`), UTF-16 macros.
- **Integration role:** Fundamental executable unit inside `TransliterationRuleSet`; parser/build stages instantiate these, runtime applies them to `Replaceable` text.
- **Risks/constraints:**
  - Manual memory ownership (`segments` raw array + owned matcher/replacer pointers) is error-prone.
  - `masks()` includes documented limitation for some set-based masking cases.
  - Incremental transliteration correctness depends on subtle partial-match branches and boundary math.
- **Study notes:** Validate `posBefore/posAfter` behavior for surrogate boundaries and inspect how `cursorOffset` influences `StringReplacer` insertion position.

### `sources/gaming/wine/libs/icui18n/rbt_rule.h`
- **Purpose:** Interface/contract for immutable transliteration rules used by `RuleBasedTransliterator`.
- **Important symbols/config:**
  - Encapsulates pattern decomposition: `anteContext`, `key`, `postContext`, `output`, `pattern`, `anteContextLength`, `keyLength`.
  - Exposes runtime API (`matchAndReplace`, `getContextLength`) and build-time indexing/masking API (`getIndexValue`, `matchesIndexValue`, `masks`).
  - Uses `UErrorCode` constructor status instead of exceptions.
- **Dependencies:** ICU transliteration abstractions (`Replaceable`, `UnicodeMatcher` ecosystem, `UTransPosition`), plus forward declarations for rule data and matcher/functor types.
- **Integration role:** Contract consumed by `rbt_set.cpp`; parser and rule-data layers create/populate these objects before freeze/dispatch.
- **Risks/constraints:**
  - Mixed runtime + build-time concerns in one class (explicit TODO notes this).
  - Copy assignment forbidden; copy constructor custom behavior must stay consistent with ownership model.
- **Study notes:** Compare header comments with implementation to verify immutability assumptions versus mutable `setData(...)` rebinding.

### `sources/gaming/wine/libs/icui18n/rbt_set.cpp`
- **Purpose:** Implements `TransliterationRuleSet`: rule collection, freeze/index build, masking validation, and runtime dispatch loop.
- **Important symbols/config:**
  - Ownership model: `ruleVector` owns `TransliterationRule`; `rules` is alias array built by `freeze()`.
  - `index[257]` maps low-byte key buckets to contiguous `rules` ranges.
  - `freeze(...)` performs:
    - index precompute (`getIndexValue` fast path + `matchesIndexValue` fallback),
    - alias-array materialization,
    - pairwise masking checks per bucket (`U_RULE_MASK_ERROR` + `UParseError` context).
  - Runtime: `transliterate(...)` tries bucketed rules and advances one code point on miss.
- **Dependencies:** `rbt_rule.h`, `rbt_set.h`, ICU containers (`UVector`, `LocalPointer`), parse error/status codes, UTF-16 helpers.
- **Integration role:** Execution engine for a compiled rule group; called repeatedly by transliterator runtime with `UTransPosition`.
- **Risks/constraints:**
  - Requires correct lifecycle (`addRule` then `freeze` before use); stale/unfrozen state can break lookups.
  - Alias-pointer table means invalidation risks if ownership semantics change.
  - Masking check is optimized but still quadratic within buckets.
- **Study notes:** Good place to profile transliteration performance: bucket quality, fallback frequency (`indexValue < 0`), and rule ordering impact.

### `sources/gaming/wine/libs/icui18n/rbt_set.h`
- **Purpose:** Declares `TransliterationRuleSet` API and lifecycle guarantees for adding, freezing, and applying transliteration rules.
- **Important symbols/config:**
  - Internal structures documented clearly (`ruleVector`, `rules`, `index[257]`, `maxContextLength`).
  - Public methods: `addRule`, `freeze`, `transliterate`, `toRules`, `getSourceTargetSet`, `setData`.
  - `#if !UCONFIG_NO_TRANSLITERATION` compile gate.
- **Dependencies:** ICU base (`UObject`, `UTransPosition`), `UVector`, forward declarations for transliteration data types.
- **Integration role:** Coordination point between parser-generated rules and runtime transliteration operations.
- **Risks/constraints:**
  - API docs say `addRule` must not be called after `freeze`, while implementation allows re-freeze by invalidation; consumers must follow actual lifecycle semantics carefully.
  - Copy/assignment restrictions imply non-trivial clone semantics are handled explicitly elsewhere.
- **Study notes:** Treat this as the lifecycle contract; compare with `rbt_set.cpp` behavior when documenting invariant expectations in higher layers.

### `sources/gaming/wine/libs/icui18n/rbtz.cpp`
- **Purpose:** Implements ICU `RuleBasedTimeZone` transition-rule model, including historical/final rule handling, transition computation, offset queries, and transition navigation.
- **Important symbols/config:**
  - Compile gate is `#if !UCONFIG_NO_FORMATTING` (not transliteration).
  - Core state: `fInitialRule`, `fHistoricRules`, `fFinalRules` (max two permanent annual rules), `fHistoricTransitions`, `fUpToDate`.
  - Build pipeline: `addTransitionRule(...)` marks dirty; `complete()/completeConst()` materialize transition timeline.
  - Query APIs: `getOffset...`, `getNextTransition`, `getPreviousTransition`, `hasSameRules`, `getTimeZoneRules`.
  - Local-time ambiguity policy handled via `getLocalDelta(...)` using `NonExistingTimeOpt` / `DuplicatedTimeOpt`.
- **Dependencies:** ICU timezone/calendar classes (`BasicTimeZone`, `TimeZoneRule`, `AnnualTimeZoneRule`, `InitialTimeZoneRule`, `GregorianCalendar`, `Grego`), `UVector`, mutex (`umutex.h`), RTTI (`typeid`).
- **Integration role:** Rule-driven timezone implementation used where Olson/zoneinfo-like transitions are represented as explicit rule objects.
- **Risks/constraints:**
  - Thread safety relies on static mutex in `completeConst`; shared lock scope may serialize unrelated instances.
  - Recursive skip logic in `findNext/findPrev` for name-only transitions must avoid pathological recursion if data is malformed.
  - `complete()` has complex control flow with manual cleanup paths; correctness sensitive to status propagation and ownership.
  - Final-rule support assumes exactly two recurring annual rules; other models are rejected.
- **Study notes:** Trace with concrete timelines: initial rule only, historic-only, historic+final. Verify local/UTC transition-time conversion paths when debugging offset discrepancies.

