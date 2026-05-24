# Research: sources/gaming/wine/libs/icui18n/unicode/udateintervalformat.h

Source group: `group-020136-3753cf8fb656`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/ucol.h`

- **Purpose:** Core ICU C collation API (`UCollator`) for locale-sensitive string comparison, sort keys, tailoring rules, and collation metadata.
- **Important symbols/config:** `UCollationResult`, `UColAttribute` / `UColAttributeValue`, `UColReorderCode`, `UColBoundMode`; heavy use of `UErrorCode`; gated by `!UCONFIG_NO_COLLATION`; many deprecated paths behind `U_HIDE_DEPRECATED_API`.
- **Dependencies:** `unorm.h`, `parseerr.h`, `uloc.h`, `uset.h`, `uscript.h` plus core `utypes.h`.
- **Integration role:** Base service used by string compare (`ucol_strcoll*`), sort-key generation/merging, locale fallback, reordering, and higher-level text/search/sort behaviors.
- **Risks:** Attribute interactions are easy to misconfigure (normalization, numeric collation, alternate handling); deprecated APIs still present; binary/open-from-rules lifetimes and ownership must be handled carefully.
- **Study notes:** Focus on lifecycle (`ucol_open`/`ucol_close`/`ucol_clone`), attribute APIs, UTF-16 vs UTF-8 compare APIs, and sort-key vs direct compare tradeoffs.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/ucoleitr.h`

- **Purpose:** Collation element iterator API (`UCollationElements`) for stepping through collation elements (CEs) of text.
- **Important symbols/config:** `UCOL_NULLORDER`, `ucol_openElements`, `ucol_next`, `ucol_previous`, `ucol_setText`, CE component extractors (`ucol_primaryOrder`, etc.); gated by `!UCONFIG_NO_COLLATION`.
- **Dependencies:** Directly depends on `ucol.h`.
- **Integration role:** Low-level inspection/debug/advanced matching use-cases where CE stream access is needed rather than full compare/sort-key only.
- **Risks:** Direction switching without `ucol_reset` is explicitly undefined; iterator retains pointer to caller-owned text; backward iteration can hit internal stack overflow status.
- **Study notes:** Treat as stateful, single-direction iterator with strict reset discipline and stable backing text lifetime.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/ucsdet.h`

- **Purpose:** Charset detection API for unknown byte input (`UCharsetDetector`, `UCharsetMatch`).
- **Important symbols/config:** `ucsdet_setText`, `ucsdet_setDeclaredEncoding`, `ucsdet_detect`/`detectAll`, match metadata (`getName`, `getConfidence`, `getLanguage`), input filtering toggles; gated by `!UCONFIG_NO_CONVERSION`.
- **Dependencies:** `uenum.h`, `utypes.h`.
- **Integration role:** Pre-conversion probing stage before ICU conversion/parsing pipelines.
- **Risks:** Detection is probabilistic; confidence is relative within a run; returned match objects are detector-owned and invalidated on detector mutation/close.
- **Study notes:** Emphasize ownership/lifetime and that declared encoding is a hint, not a guarantee.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/udat.h`

- **Purpose:** Main ICU C date/time formatting and parsing API (`UDateFormat`).
- **Important symbols/config:** `UDateFormatStyle`, large `UDateFormatField` enum, many skeleton macros, parse leniency/boolean attributes, hour-cycle enum; gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `ucal.h`, `unum.h`, `udisplaycontext.h`, `ufieldpositer.h`.
- **Integration role:** Central formatter/parser for localized date-time strings; ties together calendar, number format, timezone, symbols, pattern APIs.
- **Risks:** Huge API surface with deprecated/internal hooks; parsing ambiguity for some calendars; mutable associated calendar/number format objects can affect behavior unexpectedly.
- **Study notes:** Learn open/format/parse lifecycle first, then pattern/symbol overrides, then field-position iteration APIs.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/udateintervalformat.h`

- **Purpose:** Locale-aware formatting of date/time ranges (`UDateIntervalFormat`).
- **Important symbols/config:** `udtitvfmt_open`, `udtitvfmt_format`, `udtitvfmt_formatToResult`, result container `UFormattedDateInterval`; gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `ucal.h`, `uformattedvalue.h`, `udisplaycontext.h`, `umisc.h`.
- **Integration role:** Higher-level UX formatting for start/end ranges with skeleton-driven compactness and localized fallback behavior.
- **Risks:** Output shape depends strongly on skeleton granularity and locale data; result object ownership/lifetime rules matter.
- **Study notes:** Understand both legacy string-buffer API and modern formatted-result API with field spans.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/udatpg.h`

- **Purpose:** DateTime pattern generator wrapper (`UDateTimePatternGenerator`) for skeleton-to-pattern best-fit generation.
- **Important symbols/config:** `udatpg_getBestPattern*`, `addPattern`, `replaceFieldTypes*`, append item format/name APIs, style-specific dateTimeFormat APIs; no `UCONFIG_NO_FORMATTING` top-level guard in this header, but references formatting types.
- **Dependencies:** `udat.h`, `uenum.h`, `utypes.h`.
- **Integration role:** Pattern synthesis layer used to adapt user-desired fields to locale-appropriate concrete patterns.
- **Risks:** APIs are stateful and explicitly non-concurrent per generator instance; conflict handling in `addPattern` needs attention.
- **Study notes:** Start with skeleton/base-skeleton concepts and match options, then customization hooks (append items, dateTimeFormat by style).

## FILE: `sources/gaming/wine/libs/icui18n/unicode/udisplayoptions.h`

- **Purpose:** Newer display-options enums/helpers (draft) for grammatical case, plural category, noun class, capitalization, name style, display length, substitute handling.
- **Important symbols/config:** Enum families prefixed `UDISPOPT_*`; identifier conversion helpers (`*_get...Identifier`, `*_from...Identifier`); entire API under `#ifndef U_HIDE_DRAFT_API` and `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `uversion.h`, `utypes.h`.
- **Integration role:** Data model for richer display-context control intended as modern alternative to older `UDisplayContext` mechanisms.
- **Risks:** Draft-status API surface can change; availability depends on build flags hiding draft APIs.
- **Study notes:** Treat as forward-looking/experimental compatibility surface, not guaranteed stable ABI contract.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/ufieldpositer.h`

- **Purpose:** Iterator object (`UFieldPositionIterator`) for retrieving multiple field spans from formatted output.
- **Important symbols/config:** `ufieldpositer_open/close/next`; gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** Core `utypes.h`; used by date/number/etc formatters.
- **Integration role:** Shared bridge for old-style field span extraction when formatter APIs provide `...ForFields` variants.
- **Risks:** Iterator only meaningful after formatter populates it; field IDs are formatter-specific.
- **Study notes:** Pair with concrete formatter docs (`udat_formatForFields`, etc.) to interpret returned field numbers correctly.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/uformattable.h`

- **Purpose:** C wrapper (`UFormattable`) around ICU `Formattable` variant container for parse/format numeric/date/string/object values.
- **Important symbols/config:** `UFormattableType`, getters (`ufmt_get*`), array accessors, decimal-string access; gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `utypes.h`.
- **Integration role:** Interop container used by parse APIs that need richer typed results than primitive returns.
- **Risks:** Mutable and not thread-safe (explicitly documented); some getters can coerce/lose precision; returned internal pointers invalidated by later calls.
- **Study notes:** Track type before getter calls; respect object ownership and transient pointer lifetimes.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/uformattedvalue.h`

- **Purpose:** Abstract formatted-value API (`UFormattedValue`) plus constrained field-position iteration (`UConstrainedFieldPosition`).
- **Important symbols/config:** `UFieldCategory`, `ucfpos_*` constraint/state APIs, `ufmtval_getString`, `ufmtval_nextPosition`; gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `ufieldpositer.h`, `utypes.h`.
- **Integration role:** Common modern output model reused by list/date-interval/number-range style APIs for text + semantic spans.
- **Risks:** Correct iteration requires proper constraint/reset handling; category/field spaces vary by producer API.
- **Study notes:** Understand this as the shared substrate beneath newer `...ToResult` APIs.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/ugender.h`

- **Purpose:** Locale-sensitive grammatical gender aggregation API for lists (`UGenderInfo`).
- **Important symbols/config:** `UGender` enum (`MALE`, `FEMALE`, `OTHER`), `ugender_getInstance`, `ugender_getListGender`; gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `utypes.h`.
- **Integration role:** Helper for message/list generation where list-level grammatical agreement depends on member genders.
- **Risks:** Output is rule-based per locale and simplified to 3 values; caller must pass valid list and error handling.
- **Study notes:** Small API, but semantically important in NLG/localization pipelines.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/ulistformatter.h`

- **Purpose:** Locale-aware list formatting API (`UListFormatter`) with modern formatted-result support.
- **Important symbols/config:** `UListFormatterType` (AND/OR/UNITS), `UListFormatterWidth` (WIDE/SHORT/NARROW), `ulistfmt_format`, `ulistfmt_formatStringsToResult`, `UFormattedList`; gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `uformattedvalue.h`, `utypes.h`.
- **Integration role:** Produces natural-language conjunction/disjunction/unit lists and exposes span metadata through `UFormattedValue`.
- **Risks:** String array length/null-termination contract is strict; result object lifetimes and field-category interpretation required for rich-text use.
- **Study notes:** Prefer `openForType` + `...ToResult` for modern usage needing semantic spans.

## FILE: `sources/gaming/wine/libs/icui18n/unicode/ulocdata.h`

- **Purpose:** Locale data access API (`ULocaleData`) for exemplar sets, delimiters, measurement system, paper size, CLDR version, locale display pattern/separator.
- **Important symbols/config:** `ULocaleDataExemplarSetType`, `ULocaleDataDelimiterType`, `UMeasurementSystem`, `ulocdata_setNoSubstitute`; no top-level `UCONFIG_NO_*` guard in this header.
- **Dependencies:** `ures.h`, `uloc.h`, `uset.h`.
- **Integration role:** Infrastructure layer for retrieving CLDR-backed locale metadata used by formatting/UI subsystems.
- **Risks:** Fallback/no-substitute behavior changes null/error behavior; some APIs are legacy/static-style and documented as evolving.
- **Study notes:** Pay attention to resource availability errors and ownership semantics for returned/fill-in `USet` objects.

