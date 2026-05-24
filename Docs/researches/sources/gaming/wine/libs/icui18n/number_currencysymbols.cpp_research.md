# Research: sources/gaming/wine/libs/icui18n/number_currencysymbols.cpp

Source group: `group-020110-8db77eae7f89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icui18n/nortrans.cpp`
- **Purpose:** Implements `NormalizationTransliterator`, a transliterator that normalizes text (NFC/NFD/NFKC/NFKD/FCD/FCC).
- **Important symbols/config:** `registerIDs()` registers transliterator IDs and inverse mappings; `_create()` decodes mode from token payload; `handleTransliterate()` normalizes chunk-by-chunk with boundary checks.
- **Dependencies:** ICU transliteration core (`Transliterator`), `Normalizer2`, UTF-16 helpers (`U16_LENGTH`), `Replaceable`.
- **Integration role:** Plugged into ICU transliterator registry; used when IDs like `Any-NFC` are requested.
- **Risks:** Token encoding relies on byte tricks (`"nfc\0\1"` style); boundary logic in incremental mode is subtle and easy to regress.
- **Study notes:** Compare chunked normalization path vs commented bulk path to understand styled-text preservation.

## FILE: `sources/gaming/wine/libs/icui18n/nortrans.h`
- **Purpose:** Declares `NormalizationTransliterator`.
- **Important symbols/config:** Holds `const Normalizer2& fNorm2`; private constructor and `_create()` enforce factory construction; ICU RTTI hooks (`getDynamicClassID`, `getStaticClassID`).
- **Dependencies:** `unicode/translit.h`, `unicode/normalizer2.h`; gated by `!UCONFIG_NO_TRANSLITERATION`.
- **Integration role:** Interface contract for runtime-created normalization transliterators.
- **Risks:** Reference member lifetime (`fNorm2`) must outlive instances; copy/clone semantics depend on referenced object stability.
- **Study notes:** Pair with `registerIDs()`/factory flow in `.cpp`.

## FILE: `sources/gaming/wine/libs/icui18n/nultrans.cpp`
- **Purpose:** Implements no-op transliterator (`Any-Null`).
- **Important symbols/config:** `handleTransliterate()` only advances `offsets.start = offsets.limit`.
- **Dependencies:** `Transliterator`, ICU RTTI macro.
- **Integration role:** Useful sentinel/default transliterator in pipelines.
- **Risks:** Minimal; correctness depends on offset handling only.
- **Study notes:** Good baseline for `Transliterator` subclass behavior.

## FILE: `sources/gaming/wine/libs/icui18n/nultrans.h`
- **Purpose:** Declares `NullTransliterator`.
- **Important symbols/config:** Explicitly marked internal/deprecated style comments; overrides clone, transliterate, RTTI methods.
- **Dependencies:** `unicode/translit.h`; transliteration feature gate.
- **Integration role:** API surface for creating a do-nothing transliterator.
- **Risks:** Deprecation/internal notes imply future removal risk.
- **Study notes:** Compare with other transliterator subclasses for required override set.

## FILE: `sources/gaming/wine/libs/icui18n/number_affixutils.cpp`
- **Purpose:** Implements affix pattern parsing/escaping/unescaping for number formatting prefixes/suffixes.
- **Important symbols/config:** Stateful tokenizer (`AffixPatternState`, `AffixTag`, `nextToken()/hasNext()`); symbol types (minus/plus/percent/permille/currency variants); quote and currency-run handling.
- **Dependencies:** `FormattedStringBuilder`, `UnicodeSet`, `SymbolProvider`, ICU number field enums.
- **Integration role:** Core utility used by pattern modifiers and affix rendering logic.
- **Risks:** Finite-state parser edge cases (unterminated quotes, overflow `¤` runs); semantic coupling to field tagging.
- **Study notes:** Focus on `nextToken()` state transitions first; many helpers are thin wrappers on tokenizer output.

## FILE: `sources/gaming/wine/libs/icui18n/number_affixutils.h`
- **Purpose:** Declares affix token model and utility API.
- **Important symbols/config:** `AffixPatternState`, `AffixTag`, abstract `TokenConsumer` and `SymbolProvider`, static `AffixUtils` methods.
- **Dependencies:** `number_types.h` (for `AffixPatternType`), `formatted_string_builder.h`, ICU strings/sets.
- **Integration role:** Shared contract for affix manipulation across formatting components.
- **Risks:** API is low-level and stateful; callers must propagate `UErrorCode` correctly.
- **Study notes:** Header comments include practical token iteration pattern; useful for consumer implementations.

## FILE: `sources/gaming/wine/libs/icui18n/number_asformat.cpp`
- **Purpose:** Bridges `LocalizedNumberFormatter` into legacy `Format` interface.
- **Important symbols/config:** `LocalizedNumberFormatterAsFormat::format(...)` overloads for `FieldPosition` and iterator; `parseObject` unsupported; equality by skeleton.
- **Dependencies:** `LocalizedNumberFormatter`, `Formattable`, `UFormattedNumberData`.
- **Integration role:** Compatibility layer for APIs expecting `Format*`.
- **Risks:** Equality via `toSkeleton()` is potentially expensive; parse is intentionally nonfunctional.
- **Study notes:** `LocalizedNumberFormatter::toFormat()` lives here to avoid dependency cycles.

## FILE: `sources/gaming/wine/libs/icui18n/number_asformat.h`
- **Purpose:** Declares wrapper class `LocalizedNumberFormatterAsFormat`.
- **Important symbols/config:** Stores `LocalizedNumberFormatter` plus duplicate `Locale` (because formatter lacks getter); RTTI hooks.
- **Dependencies:** Broad number formatting internals plus public `numberformatter.h`.
- **Integration role:** Public-facing type enabling old/new formatter interop.
- **Risks:** Extra locale copy can drift conceptually if future formatter internals change.
- **Study notes:** Read with `.cpp` for actual behavior; header mainly API contract.

## FILE: `sources/gaming/wine/libs/icui18n/number_capi.cpp`
- **Purpose:** Implements C API wrappers (`unumf_*`) around C++ number formatter engine.
- **Important symbols/config:** Opaque impl structs with magic-number validators (`IcuCApiHelper`); constructors from skeleton+locale; format int/double/decimal; extract string/field positions/decimal result.
- **Dependencies:** `numberformatter.h`, `unumberformatter.h`, formatted value infrastructure.
- **Integration role:** ABI-stable C surface for number formatting in non-C++ consumers.
- **Risks:** Pointer validation/magic checks are critical; ownership and reset (`resetString`, quantity clear) must stay consistent.
- **Study notes:** Track lifecycle: `unumf_open*` → format calls → result extraction → `unumf_close`.

## FILE: `sources/gaming/wine/libs/icui18n/number_compact.cpp`
- **Purpose:** Implements compact notation data loading and runtime modifier application.
- **Important symbols/config:** `CompactData` resource loading with fallback strategy (numbering system, short/long, latn); `USE_FALLBACK` sentinel for `"0"` entries; `CompactHandler` safe vs unsafe modifier paths.
- **Dependencies:** ICU resource bundles (`ures_*`), plural rules, pattern parser/modifiers, microprops chain.
- **Integration role:** Supplies compact patterns/multipliers to number formatting pipeline.
- **Risks:** Resource fallback complexity; safe path linear search in precomputed mods; multiplier derivation assumes contiguous zeros.
- **Study notes:** Start with `CompactDataSink::put()` for data model, then `processQuantity()` for runtime behavior.

## FILE: `sources/gaming/wine/libs/icui18n/number_compact.h`
- **Purpose:** Declares compact data and handler classes.
- **Important symbols/config:** `COMPACT_MAX_DIGITS=20`; `patterns` table indexed by magnitude×plural; `CompactHandler` stores precomputed or mutable modifiers.
- **Dependencies:** plural enums, pattern modifier classes, resource sink infra.
- **Integration role:** Interface between resource-derived compact data and `MicroPropsGenerator`.
- **Risks:** Fixed-size arrays rely on input magnitude bounds.
- **Study notes:** Understand `MultiplierProducer` contract (`getMultiplier`) for rounding interplay.

## FILE: `sources/gaming/wine/libs/icui18n/number_currencysymbols.cpp`
- **Purpose:** Currency symbol/name resolver with locale and optional DFS overrides.
- **Important symbols/config:** `getCurrencySymbol`, `getIntlCurrencySymbol`, narrow/formal/variant symbol loaders, plural currency names; `resolveCurrency(...)` fallback to locale currency or `XXX`.
- **Dependencies:** `CurrencyUnit`, `DecimalFormatSymbols`, C APIs `ucurr_getName`, `ucurr_getPluralName`, `ucurr_forLocale`.
- **Integration role:** Provides symbols consumed by affix/pattern modifiers.
- **Risks:** Alias safety (unknown currency returns input ISO pointer); override-vs-data precedence needs consistency.
- **Study notes:** Note “bogus” `UnicodeString` use to track whether override was provided.

## FILE: `sources/gaming/wine/libs/icui18n/number_currencysymbols.h`
- **Purpose:** Declares `CurrencySymbols` and `resolveCurrency`.
- **Important symbols/config:** Required fields `fCurrency`, `fLocaleName`; optional override fields `fCurrencySymbol`, `fIntlCurrencySymbol`.
- **Dependencies:** decimal format property bag (`number_decimfmtprops.h`), parsing/type headers.
- **Integration role:** Shared helper for currency-aware formatting.
- **Risks:** Default constructor leaves object “valid but undefined”; callers must initialize before use.
- **Study notes:** Namespace closing comment says `numparse` but actual namespace is `number::impl` (minor maintainability footgun).

## FILE: `sources/gaming/wine/libs/icui18n/number_decimalquantity.cpp`
- **Purpose:** Core mutable numeric representation using BCD with rounding/conversion/plural-operand logic.
- **Important symbols/config:** Dual storage (64-bit packed BCD vs byte array), flags for sign/inf/NaN, scale/precision/exponent, fast double path with fallback to exact conversion, rich rounding (`roundToMagnitude`, nickel/increment).
- **Dependencies:** `DecNum`, ICU math/utility helpers, `double-conversion`, plural/rounding utilities.
- **Integration role:** Fundamental numeric substrate passed through the entire number formatting pipeline.
- **Risks:** High complexity; correctness depends on invariants (`compact()` after mutations, handling `isApproximate` before certain reads, overflow-safe arithmetic).
- **Study notes:** Study order: representation invariants → set/convert methods → rounding → formatting-output methods.

## FILE: `sources/gaming/wine/libs/icui18n/number_decimalquantity.h`
- **Purpose:** Declares `DecimalQuantity` API and invariants.
- **Important symbols/config:** Explicit docs on non-thread-safe mutable design; warning that double inputs must be rounded/normalized before some operations; extensive numeric/rounding/query interface.
- **Dependencies:** plural internals, number types, `DecNum` forward declaration.
- **Integration role:** Public internal contract used by formatters, parsers, and modifiers.
- **Risks:** Misuse of stateful APIs (e.g., reading digits before required rounding) can trigger assertions/incorrect behavior.
- **Study notes:** Header comments encode key behavioral contracts; treat as spec for `.cpp`.

## FILE: `sources/gaming/wine/libs/icui18n/number_decimfmtprops.cpp`
- **Purpose:** Implements `DecimalFormatProperties` defaults/reset/equality logic.
- **Important symbols/config:** `clear()` initializes all knobs; `_equals(..., ignoreForFastFormat)` split supports fast-path comparison; singleton default instance via `umtx_initOnce` + placement new.
- **Dependencies:** thread init primitives (`umutex.h`).
- **Integration role:** Property bag baseline and comparison utility for decimal format compatibility and optimization.
- **Risks:** Equality maintenance burden when adding properties; default singleton relies on static storage lifetime.
- **Study notes:** Review which fields are intentionally ignored in fast-format comparisons.

## FILE: `sources/gaming/wine/libs/icui18n/number_decimfmtprops.h`
- **Purpose:** Declares decimal format property bag and parse mode enum.
- **Important symbols/config:** Large set of format/parse properties (grouping, prefixes/suffixes, rounding, parse strictness, compact/currency settings); `CurrencyPluralInfoWrapper` handles DLL-export template concerns.
- **Dependencies:** ICU public formatting/plural/currency headers, Windows-specific template export logic.
- **Integration role:** Configuration substrate mapped into `MacroProps` / formatter behavior.
- **Risks:** Many nullable/optional fields increase combinatorial behavior; copy semantics for wrapped pointer type must remain correct.
- **Study notes:** Useful as “all tunables” index when tracing legacy `DecimalFormat` behavior.

## FILE: `sources/gaming/wine/libs/icui18n/number_decnum.h`
- **Purpose:** Declares thin C++ wrapper around C `decNumber`.
- **Important symbols/config:** `DecNum` operations (`setTo`, normalize, multiply/divide, special checks, string conversion); stack/heap hybrid storage template export.
- **Dependencies:** `decNumber.h`, ICU char/bytesink helpers.
- **Integration role:** Arbitrary-precision decimal backend used by `DecimalQuantity` for exact operations and parsing.
- **Risks:** Error propagation via `UErrorCode` is mandatory; memory/layout assumptions matter on Windows export paths.
- **Study notes:** Implementation not shown here; track usages in `DecimalQuantity` to infer required behavior.

## FILE: `sources/gaming/wine/libs/icui18n/number_fluent.cpp`
- **Purpose:** Implements fluent `NumberFormatter` API, template setters, formatter object lifecycle, and compiled fast-path thresholding.
- **Important symbols/config:** `NumberFormatterSettings<Derived>` chainable mutators; `LocalizedNumberFormatter` copy/move helpers; atomic call-count based `computeCompiled()` switching slow/static vs compiled path.
- **Dependencies:** number pipeline classes (`NumberFormatterImpl`, `DecimalQuantity`, mappers, mutex atomics).
- **Integration role:** Primary user-facing builder API that feeds `MacroProps` into runtime formatting.
- **Risks:** Ownership/slicing comments around `MeasureUnit` and adoption APIs; concurrency correctness in compile-on-threshold logic.
- **Study notes:** Follow path `NumberFormatter::with()` → setter chain → `locale()` → `format*()` → `formatImpl()`.

## FILE: `sources/gaming/wine/libs/icui18n/number_formatimpl.cpp`
- **Purpose:** Core formatter engine turning `MacroProps + DecimalQuantity` into output text and field annotations.
- **Important symbols/config:** `macrosToMicroGenerator()` builds modifier/handler chain (usage prefs, scaling, rounding, grouping, notation, units, compact, pattern); `writeNumber` and `writeAffixes` synthesize final string.
- **Dependencies:** broad ICU number internals: patterns, symbols, compact/scientific/long-name handlers, plural rules, resource-derived patterns.
- **Integration role:** Central orchestration layer used by both one-shot static formatting and compiled reusable formatters.
- **Risks:** Very high branching based on macro combinations; safe vs unsafe chain differences; many ownership/new/error paths.
- **Study notes:** Break study into stages: macro normalization → chain construction → runtime preprocess → rendering.

## FILE: `sources/gaming/wine/libs/icui18n/number_formatimpl.h`
- **Purpose:** Declares `NumberFormatterImpl` API and core helpers.
- **Important symbols/config:** Safe constructor, static one-shot API, preprocess/getPrefixSuffix methods, internal pointers to all pipeline components.
- **Dependencies:** microprops, pattern modifiers, long-name, compact, usage prefs, formatted string builder.
- **Integration role:** Contract between fluent/capi frontends and low-level rendering.
- **Risks:** Many raw/local pointer members; lifecycle/order assumptions are important.
- **Study notes:** Header comments clearly describe “safe” vs “unsafe” generator semantics.

## FILE: `sources/gaming/wine/libs/icui18n/number_grouping.cpp`
- **Purpose:** Implements grouping strategy resolution and separator placement logic.
- **Important symbols/config:** `Grouper::forStrategy`, `forProperties`, locale min-grouping lookup from `NumberElements/minimumGroupingDigits`, pattern-derived primary/secondary grouping.
- **Dependencies:** resource bundle access, parsed pattern info, `DecimalQuantity`.
- **Integration role:** Used during integer digit emission in `NumberFormatterImpl::writeIntegerDigits`.
- **Risks:** Assumes min-grouping resource length 1; grouping sentinel values (`-1/-2/-3/-4`) are compact but opaque.
- **Study notes:** Validate behavior with locales using unusual grouping (e.g., Indic patterns).

## FILE: `sources/gaming/wine/libs/icui18n/number_integerwidth.cpp`
- **Purpose:** Implements integer width constraints (minimum zero-fill and optional max truncation/fail).
- **Important symbols/config:** `zeroFillTo`, `truncateAt`, `apply`; supports `formatFailIfMoreThanMaxDigits` compatibility mode.
- **Dependencies:** `DecimalQuantity`, `numberformatter` width constants/types.
- **Integration role:** Applied in preprocess stage (`NumberFormatterImpl::preProcess*`) after quantity transformations.
- **Risks:** Error signaling via `fHasError`/`U_ILLEGAL_ARGUMENT_ERROR`; max-digit failure behavior can surprise callers expecting truncation.
- **Study notes:** Cross-check with legacy `DecimalFormat` semantics for max integer handling.

