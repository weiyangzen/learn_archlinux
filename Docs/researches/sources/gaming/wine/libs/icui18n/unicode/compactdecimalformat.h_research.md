# Research: sources/gaming/wine/libs/icui18n/unicode/compactdecimalformat.h

Source group: `group-020128-afe1a121e111`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/unicode/alphaindex.h`
- **Purpose:** Declares ICU `AlphabeticIndex` API for locale-aware bucketed indexing (A/B/C… plus underflow/inflow/overflow) of display names and associated records.
- **Key symbols/config:**
  - `UAlphabeticIndexLabelType` (`NORMAL`, `UNDERFLOW`, `INFLOW`, `OVERFLOW`).
  - `AlphabeticIndex`, nested `Bucket`, nested `ImmutableIndex`.
  - Feature guards: `U_SHOW_CPLUSPLUS_API`, `!UCONFIG_NO_COLLATION`.
  - Lazy bucket construction (`buckets_`), max labels (`maxLabelCount_`), custom labels (`inflow/overflow/underflow`).
- **Dependencies:** `RuleBasedCollator`, `Collator`, `UnicodeSet`, `Locale`, `UnicodeString`, `UVector`.
- **Integration role:** Used by UI/listing layers that need fast alphabet navigation and stable bucket labels; `ImmutableIndex` supports thread-safe read-side bucketing for client/server split.
- **Risks:** Non-thread-safe mutable `AlphabeticIndex`; ownership/adoption of collators; iterator invalidation (`U_ENUM_OUT_OF_SYNC_ERROR`) if modified during enumeration; lazy init can hide runtime cost spikes.
- **Study notes:** Trace `initLabels()`, `createBucketList()`, `initBuckets()` in implementation for actual label pruning and script boundary behavior.

## `sources/gaming/wine/libs/icui18n/unicode/basictz.h`
- **Purpose:** Abstract extension of `TimeZone` exposing transition/rule-level APIs for DST/offset history and equivalence checks.
- **Key symbols/config:**
  - Pure virtuals: `getNextTransition`, `getPreviousTransition`, `countTransitionRules`, `getTimeZoneRules`.
  - Helpers: `hasEquivalentTransitions`, `getSimpleRulesNear`, `getOffsetFromLocal`.
  - Internal bit flags for local-time disambiguation (`kStandard`, `kDaylight`, `kFormer`, `kLatter`).
  - Guard: `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `TimeZone`, `TimeZoneRule` family (`InitialTimeZoneRule`, `AnnualTimeZoneRule`), `TimeZoneTransition`, `UVector`.
- **Integration role:** Base contract for concrete ICU zones used by calendar/date formatting and transition-aware logic.
- **Risks:** Ambiguous/non-existing local times are policy-sensitive; callers must pass correct options and check `UErrorCode`; rule ownership differs by API (borrowed vs caller-owned).
- **Study notes:** Compare concrete zone implementations for transition iteration performance and historical fidelity.

## `sources/gaming/wine/libs/icui18n/unicode/calendar.h`
- **Purpose:** Core abstract calendar framework converting between UTC millis and calendar fields across calendar systems.
- **Key symbols/config:**
  - Factory constructors (`createInstance` overloads), field access (`get/set/clear`), arithmetic (`add`, `roll`, `fieldDifference`).
  - Time-zone wall-time controls: `setRepeatedWallTimeOption`, `setSkippedWallTimeOption`.
  - Locale week data: `firstDayOfWeek`, `minimalDaysInFirstWeek`.
  - Large subclass surface: `handleComputeMonthStart`, `handleGetExtendedYear`, `handleGetLimit`, etc.
  - Extensive deprecated overloads kept for compatibility.
- **Dependencies:** `TimeZone`/`BasicTimeZone`, `Locale`, `ucal.h` enums/types, ICU service registration, internal resolution tables.
- **Integration role:** Base for `GregorianCalendar` and others; central dependency for date formatting/parsing and week/weekend semantics.
- **Risks:** Complex mutable state (`fFields`, `fStamp`, sync flags) is error-prone in subclass overrides; lenient vs strict behavior changes validity/error outcomes; timezone transition handling can surprise consumers.
- **Study notes:** For behavior debugging, follow `complete() -> computeTime() -> computeFields()` and field precedence resolution tables.

## `sources/gaming/wine/libs/icui18n/unicode/choicfmt.h`
- **Purpose:** Legacy numeric-range-to-message formatter (`ChoiceFormat`), primarily for old `MessageFormat` choice arguments.
- **Key symbols/config:**
  - Pattern grammar (`number`, `<`/`#`/`≤`, `|` separators).
  - Constructors from pattern or limits/closures/formats arrays.
  - Uses `MessagePattern` internally (post-ICU 4.8).
  - Entire class deprecated (ICU 49) in favor of plural/select.
- **Dependencies:** `NumberFormat`, `Format`, `MessagePattern`, `UnicodeString`, `Formattable`.
- **Integration role:** Backward compatibility path for older message catalogs/rules.
- **Risks:** Inadequate for real plural logic across languages; parsing is longest-literal-match only (no nested argument parsing); deprecated getters return `NULL/0`.
- **Study notes:** Migration target is `MessageFormat` plural/select or modern number/message APIs; avoid new usage.

## `sources/gaming/wine/libs/icui18n/unicode/coleitr.h`
- **Purpose:** Iterates ICU collation elements (CEs) for a string under a `RuleBasedCollator`.
- **Key symbols/config:**
  - `next()`, `previous()`, `setText()`, `setOffset()`, `getOffset()`.
  - CE decomposition helpers: `primaryOrder`, `secondaryOrder`, `tertiaryOrder`, `isIgnorable`.
  - `NULLORDER` sentinel.
  - Direction state machine (`dir_`) and expansion offset tracking (`offsets_`).
- **Dependencies:** `RuleBasedCollator`, `CollationIterator`, `UnicodeString`, `CharacterIterator`, internal CE tables.
- **Integration role:** Low-level inspection/debugging, custom collation-aware tokenization or cursoring.
- **Risks:** Direction switching without reset/offset/text reset is documented undefined; offset mapping around expansions/unsafe backward iteration is subtle.
- **Study notes:** Verify forward/backward equivalence assumptions only after filtering ignorable CEs.

## `sources/gaming/wine/libs/icui18n/unicode/coll.h`
- **Purpose:** Main abstract collation service API: locale-sensitive string compare, sort keys, attributes, factory/registration.
- **Key symbols/config:**
  - `ECollationStrength`, compare overloads (`UnicodeString`, UTF-16 buffers, UTF-8, iterators).
  - Attribute APIs: `setAttribute/getAttribute`, reorder codes, variable top/max variable.
  - Factories and service registration (`registerInstance`, `registerFactory`, `unregister`).
  - Sort key and bound generation APIs.
- **Dependencies:** `ucol.h` attribute/result enums, `Locale`, `UnicodeSet`, `UCharIterator`, `StringPiece`, optional service framework.
- **Integration role:** Entry point for collation across formatting, sorting, searching, and locale-aware indexing components.
- **Risks:** Many deprecated methods coexist with newer attribute-based controls; registration timing constraints (startup/shutdown) matter; sort-key use can be less efficient than direct compare.
- **Study notes:** Prefer modern compare/attribute APIs and locale keywords for collation variants.

## `sources/gaming/wine/libs/icui18n/unicode/compactdecimalformat.h`
- **Purpose:** Compatibility API for compact number display (e.g., `1.2B`), locale-aware short/long styles.
- **Key symbols/config:**
  - `CompactDecimalFormat::createInstance(locale, UNumberCompactStyle, status)`.
  - Inherits `DecimalFormat`.
  - Parsing intentionally unsupported (`U_UNSUPPORTED_ERROR`).
  - Header explicitly recommends `numberformatter.h` for new code.
- **Dependencies:** `DecimalFormat`, locale data, plural rules infrastructure.
- **Integration role:** Legacy path for compact notation where codebase still depends on `NumberFormat` subclass APIs.
- **Risks:** Non-deprecated but effectively legacy; parse no-op/error can break generic parse pipelines; formatting width assumptions can fail with altered significant-digit settings.
- **Study notes:** For new work, evaluate `number::NumberFormatter` compact notation for fuller feature set.

## `sources/gaming/wine/libs/icui18n/unicode/curramt.h`
- **Purpose:** `CurrencyAmount` value type: numeric amount + `CurrencyUnit` (e.g., `200 USD`).
- **Key symbols/config:**
  - Constructors from `Formattable` or `double` + ISO code.
  - Accessors `getCurrency()`, `getISOCurrency()`.
  - Inherits `Measure`.
- **Dependencies:** `Measure`, `CurrencyUnit`, `Formattable`.
- **Integration role:** Shared currency payload object for formatting/parsing APIs returning typed measure data.
- **Risks:** ISO code validation strictness (must be 3-letter); constructor sets error code on invalid inputs.
- **Study notes:** Check ownership/lifetime semantics inherited from `Measure` when passing across APIs.

## `sources/gaming/wine/libs/icui18n/unicode/currpinf.h`
- **Purpose:** Stores locale-specific currency plural formatting metadata for `DecimalFormat` (plural rules + plural-count pattern map).
- **Key symbols/config:**
  - `getPluralRules()`, `getCurrencyPluralPattern()`.
  - Mutators: `setPluralRules`, `setCurrencyPluralPattern`, `setLocale`.
  - Internals: `Hashtable* fPluralCountToCurrencyUnitPattern`, `PluralRules* fPluralRules`, `Locale* fLocale`.
- **Dependencies:** `PluralRules`, `Locale`, `UnicodeString`, hashtable utility.
- **Integration role:** Backend configuration object used by decimal/currency formatters for strings like “1 dollar” vs “3 dollars”.
- **Risks:** Deep-copy correctness and hash lifecycle management are critical (manual `copyHash/deleteHash`); malformed override patterns can cause inconsistent output.
- **Study notes:** Inspect how `DecimalFormat` consumes this object, especially replacement of `{0}` number and `{1}` currency placeholders.

## `sources/gaming/wine/libs/icui18n/unicode/currunit.h`
- **Purpose:** `CurrencyUnit` type representing ISO 4217 currency code, as a `MeasureUnit` specialization.
- **Key symbols/config:**
  - Constructors from UTF-16 pointer or `StringPiece`; default to `"XXX"` unknown currency.
  - Copy-from-`MeasureUnit` constructor validates unit kind.
  - `getISOCurrency()` accessor, internal `char16_t isoCode[4]`.
- **Dependencies:** `MeasureUnit`, `StringPiece`.
- **Integration role:** Canonical currency unit object used by `CurrencyAmount`, measurement/formatting APIs.
- **Risks:** Invalid codes propagate via error status; slicing/restoration via `MeasureUnit` needs explicit checked constructor.
- **Study notes:** Prefer explicit `CurrencyUnit` over raw code strings when interoperating with ICU measure/format APIs.

