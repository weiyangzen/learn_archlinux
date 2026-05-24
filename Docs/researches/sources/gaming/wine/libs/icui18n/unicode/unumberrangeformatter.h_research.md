# Research: sources/gaming/wine/libs/icui18n/unicode/unumberrangeformatter.h

Source group: `group-020137-ffb9edf2516b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/unicode/umsg.h`
- Purpose: C API wrapper for ICU `MessageFormat` (format/parse locale-aware message patterns with numbered placeholders).
- Important symbols/configuration: `UMessageFormat` opaque handle; one-shot APIs (`u_formatMessage*`, `u_parseMessage*`) and object APIs (`umsg_open`, `umsg_format`, `umsg_parse`, `umsg_applyPattern`); `umsg_autoQuoteApostrophe`; gated by `!UCONFIG_NO_FORMATTING`; C++ RAII helper under `U_SHOW_CPLUSPLUS_API`.
- Dependencies: `utypes.h`, `uloc.h`, `parseerr.h`, `stdarg.h` (+ `localpointer.h` for C++).
- Integration role: Bridge layer for C consumers (like Wine) to ICU message formatting without direct C++ linkage.
- Risks: Varargs type mismatches are easy (especially numeric args expected as `double` unless explicitly integer); parsing is not inverse-complete of formatting; buffer preflight/overflow handling required.
- Study notes: Distinguish “format with parse diagnostics” variants (`*WithError`) from simpler variants; understand apostrophe semantics and locale-driven argument reordering.

## `sources/gaming/wine/libs/icui18n/unicode/unirepl.h`
- Purpose: C++ mixin interface for transliteration replacement behavior (`UnicodeReplacer`).
- Important symbols/configuration: Pure virtual methods `replace`, `toReplacerPattern`, `addReplacementSetTo`; only available with `U_SHOW_CPLUSPLUS_API`.
- Dependencies: Forward-declared `Replaceable`, `UnicodeString`, `UnicodeSet`; `utypes.h`.
- Integration role: Extension point inside ICU transliteration pipeline; not a C-facing runtime API.
- Risks: Implementers must preserve cursor semantics and replaceable-text invariants; incorrect implementations can break rule round-tripping.
- Study notes: Treat as protocol contract, not utility class; caller/implementer lifecycle and ownership are external.

## `sources/gaming/wine/libs/icui18n/unicode/unum.h`
- Purpose: Legacy/compatibility C number formatting/parsing API (`UNumberFormat`), broad style/attribute surface.
- Important symbols/configuration: `UNumberFormat` opaque handle; many enums (`UNumberFormatStyle`, rounding, attributes, symbols, fields); create/close via `unum_open`/`unum_close`; explicit note recommends newer `unumberformatter.h`.
- Dependencies: `uloc.h`, `ucurr.h`, `umisc.h`, `parseerr.h`, `uformattable.h`, `udisplaycontext.h`, `ufieldpositer.h`.
- Integration role: Backward-compatible formatter used in older ICU call sites and C codebases that need mutable formatter objects.
- Risks: Very large mutable API surface increases misuse risk (unsupported attributes by style, parse/style mismatches, deprecated/internal flags); compact styles don’t support parsing.
- Study notes: Separate attribute classes (int/double/text/symbol/context); know which styles are DecimalFormat vs rule-based; understand preflight buffer pattern and error propagation.

## `sources/gaming/wine/libs/icui18n/unicode/unumberformatter.h`
- Purpose: Modern C API for immutable localized number formatting via skeletons, with structured result objects.
- Important symbols/configuration: `UNumberFormatter`, `UFormattedNumber`; open via `unumf_openForSkeletonAndLocale*`; format APIs for int/double/decimal; extract via `unumf_resultToString`, field APIs, decimal extraction; multiple modern enums (grouping/sign/unit-width/rounding-priority/trailing-zero).
- Dependencies: `parseerr.h`, `ufieldpositer.h`, `umisc.h`, `uformattedvalue.h`.
- Integration role: Preferred replacement for legacy `unum.h` paths; cleaner thread model (shared formatter, per-thread result object).
- Risks: Skeleton syntax errors at runtime; object-lifecycle discipline needed (`unumf_close`, `unumf_closeResult`); behavior differences versus legacy mutable formatters.
- Study notes: Learn skeleton grammar first; treat formatter as immutable cacheable config and result as mutable output carrier.

## `sources/gaming/wine/libs/icui18n/unicode/unumberrangeformatter.h`
- Purpose: C API for locale-aware number range formatting (e.g., “$3–$5”), including collapse and identity policies.
- Important symbols/configuration: `UNumberRangeFormatter`, `UFormattedNumberRange`; enums `UNumberRangeCollapse`, `UNumberRangeIdentityFallback`, `UNumberRangeIdentityResult`; open via `unumrf_openForSkeletonWithCollapseAndIdentityFallback`.
- Dependencies: `parseerr.h`, `ufieldpositer.h`, `umisc.h`, `uformattedvalue.h`, `uformattable.h`.
- Integration role: Higher-level formatting layer for ranges, sharing skeleton-driven model with number formatter APIs.
- Risks: Collapse/identity options can change UX meaning (approximation vs explicit range); requires explicit choice for identical endpoints after rounding.
- Study notes: Track both rendered string and identity result; decimal-number extraction APIs expose post-rounding numeric payload for logic/tests.

## `sources/gaming/wine/libs/icui18n/unicode/unumsys.h`
- Purpose: C API exposing numbering-system metadata (name, radix, algorithmic flag, description).
- Important symbols/configuration: `UNumberingSystem` opaque type; `unumsys_open`, `unumsys_openByName`, `unumsys_openAvailableNames`, getters, close.
- Dependencies: `uenum.h` (+ `localpointer.h` for C++ helper).
- Integration role: Metadata lookup/support utility for selecting or validating numbering systems used by formatters/locales.
- Risks: Locale keywords may request unsupported systems (`U_UNSUPPORTED_ERROR`); description semantics differ for positional vs algorithmic systems.
- Study notes: Distinguish canonical numbering system names from locale keyword aliases like `native`/`traditional`.

## `sources/gaming/wine/libs/icui18n/unicode/upluralrules.h`
- Purpose: C API for plural category selection from numeric values, formatted numbers, or formatted ranges.
- Important symbols/configuration: `UPluralRules` opaque handle; `UPluralType` (cardinal/ordinal); selectors `uplrules_select`, `uplrules_selectFormatted`, `uplrules_selectForRange`; keyword enumeration.
- Dependencies: `uenum.h`; internal linkage to `unum.h` under `U_HIDE_INTERNAL_API` guard; forward decls for formatted-number types.
- Integration role: Grammar-selection layer used with message/number formatting to pick locale-correct plural forms.
- Risks: Category depends on formatted representation (trailing zeros/exponents) when using formatted-number APIs; callers must not assume only `one/other`.
- Study notes: Prefer formatted-number/range-aware APIs when display rounding/significant digits matter.

## `sources/gaming/wine/libs/icui18n/unicode/uregex.h`
- Purpose: Full C wrapper for ICU regex engine (`RegexPattern`/`RegexMatcher`) including compile, match, find, replace, split, region control, and limits/callbacks.
- Important symbols/configuration: `URegularExpression`; compile APIs (`uregex_open*`), stateful text binding (`setText/setUText`), match/find families (32/64-bit), capture-group APIs, replacement/split APIs, region/anchoring/transparency flags, time/stack limits, progress callbacks.
- Dependencies: `utext.h`, `utypes.h`, `parseerr.h`; gated by `!UCONFIG_NO_REGULAR_EXPRESSIONS`.
- Integration role: Core text-processing primitive for C consumers needing Unicode-aware regex without C++ ABI dependency.
- Risks: Stateful object misuse (stale match state, region/reset interactions); catastrophic backtracking unless limits/callbacks are set; input text lifetime must outlive operations.
- Study notes: Understand distinction between `matches`, `lookingAt`, `find/findNext`; adopt 64-bit index APIs for large texts; enforce limits in untrusted-pattern contexts.

## `sources/gaming/wine/libs/icui18n/unicode/uregion.h`
- Purpose: C API for Unicode region/territory objects, containment traversal, and code mappings.
- Important symbols/configuration: `URegionType` taxonomy (`WORLD`, `CONTINENT`, `SUBCONTINENT`, `TERRITORY`, `GROUPING`, `DEPRECATED`, `UNKNOWN`); lookup by code/numeric; containment and preferred-value enumeration APIs.
- Dependencies: `utypes.h`, `uenum.h`; most APIs gated by `!UCONFIG_NO_FORMATTING`.
- Integration role: Locale/geography support layer for mapping and hierarchy logic around region subtags.
- Risks: Groupings are not containment parents in the normal tree; deprecated codes require preferred-value handling; invalid codes return argument errors.
- Study notes: `URegion` objects are ICU-owned immutable singletons (no open/close); use type-aware containment queries for correct semantics.

## `sources/gaming/wine/libs/icui18n/unicode/ureldatefmt.h`
- Purpose: C API for localized relative date/time phrases (“in 5 days”, “next Tuesday”), with optional structured formatted output.
- Important symbols/configuration: `URelativeDateTimeFormatter`, `UFormattedRelativeDateTime`; enums for style (`LONG/SHORT/NARROW`), unit (`YEAR`…weekday), and fields (literal/numeric); open with optional adopted `UNumberFormat`; format numeric/textual forms and combine date+time.
- Dependencies: `unum.h`, `udisplaycontext.h`, `uformattedvalue.h`; gated by `!UCONFIG_NO_FORMATTING && !UCONFIG_NO_BREAK_ITERATION`.
- Integration role: Human-facing temporal phrasing layer between raw offsets and localized UI strings.
- Risks: Ownership transfer of `nfToAdopt` is explicit (easy leak/double-free hazard if misunderstood); fallback from textual to numeric form may vary by locale/data.
- Study notes: Use `*ToResult` APIs when field metadata is needed; separate “always numeric” (`formatNumeric`) from “text-when-available” (`format`).

