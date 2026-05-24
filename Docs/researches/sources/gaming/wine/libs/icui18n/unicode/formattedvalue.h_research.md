# Research: sources/gaming/wine/libs/icui18n/unicode/formattedvalue.h

Source group: `group-020130-9381e0ebc91f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/unicode/dtitvinf.h`
- **Purpose:** Declares `DateIntervalInfo`, the locale/customizable mapping from `(skeleton, largest-different-calendar-field)` to interval patterns used by `DateIntervalFormat`.
- **Important symbols/config:** `setIntervalPattern`, `getIntervalPattern`, `setFallbackIntervalPattern`, `getDefaultOrder`; private matching helpers like `getBestSkeleton`, `parseSkeleton`, `calendarFieldToIntervalIndex`; gated by `U_SHOW_CPLUSPLUS_API` and `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `udat.h`, `locid.h`, `ucal.h`, `dtptngen.h`, ICU core types (`UnicodeString`, `Hashtable`, `UErrorCode`).
- **Integration role:** Supplies interval-pattern data model and lookup behavior consumed by date interval formatting paths; supports locale-loaded defaults plus user overrides.
- **Risks:** Skeleton matching/field-width semantics are subtle; unsupported calendar fields return errors; ordering (`earliestFirst`/`latestFirst`) can produce locale-specific surprises.
- **Study notes:** Track the friend relationship with `DateIntervalFormat`; inspect implementation of hash layout (`pattern[kIPI_MAX_INDEX]`) and fallback-order parsing for correctness.

### `sources/gaming/wine/libs/icui18n/unicode/dtptngen.h`
- **Purpose:** Declares `DateTimePatternGenerator`, ICU’s skeleton-to-best-pattern engine for locale-flexible date/time pattern generation.
- **Important symbols/config:** `createInstance*`, `addPattern`, `getBestPattern`, `replaceFieldTypes`, skeleton utilities (`staticGetSkeleton`, `staticGetBaseSkeleton`), append-item/dateTimeFormat controls; draft per-style `set/getDateTimeFormat(style, ...)`.
- **Dependencies:** `datefmt.h`, `locid.h`, `udat.h`, `udatpg.h`, `unistr.h`; many internal helper classes (`DateTimeMatcher`, `PatternMap`, `DistanceInfo`, etc.).
- **Integration role:** Core pattern synthesis layer used by higher-level date/time formatters, including interval and locale-tailored formatting flows.
- **Risks:** Behavior depends on CLDR data quality and locale calendar selection; option flags and hour-cycle handling can alter output in non-obvious ways; mixed stable/draft API surface.
- **Study notes:** Focus on matching pipeline (`getBestRaw` → `adjustFieldTypes` → append missing fields), and on hour-format policy (`fDefaultHourFormatChar`, `fAllowedHourFormats`).

### `sources/gaming/wine/libs/icui18n/unicode/dtrule.h`
- **Purpose:** Declares `DateTimeRule`, a compact rule object for recurring yearly date/time triggers (e.g., DST transitions).
- **Important symbols/config:** `DateRuleType` (`DOM`, `DOW`, `DOW_GEQ_DOM`, `DOW_LEQ_DOM`), `TimeRuleType` (`WALL_TIME`, `STANDARD_TIME`, `UTC_TIME`), constructors for each rule style, value getters.
- **Dependencies:** ICU base `uobject.h`; enabled only with formatting API.
- **Integration role:** Building block used by timezone/rule-based calendar logic to represent transition instants in rule form.
- **Risks:** Constructor overload choice must match semantics; invalid field combinations are not obviously prevented at declaration level.
- **Study notes:** Verify how consumers interpret negative `weekInMonth` and `after` semantics; check equality/clone behavior with RTTI IDs.

### `sources/gaming/wine/libs/icui18n/unicode/fieldpos.h`
- **Purpose:** Declares `FieldPosition`, legacy/simple field-span carrier for formatted output.
- **Important symbols/config:** `DONT_CARE`, `fField/fBeginIndex/fEndIndex`, inline ops (`==`, `!=`, assignment), getters/setters.
- **Dependencies:** `uobject.h`; consumed by `Format` subclasses.
- **Integration role:** Primary API for callers wanting one field’s begin/end offsets from format operations.
- **Risks:** Only tracks a single field span; unsuitable for multiple field occurrences without iterator APIs.
- **Study notes:** Compare with newer `ConstrainedFieldPosition`/`FormattedValue` model for richer field metadata.

### `sources/gaming/wine/libs/icui18n/unicode/fmtable.h`
- **Purpose:** Declares `Formattable`, a tagged union wrapper for ICU formatting/parsing values (numbers, date, string, arrays, object).
- **Important symbols/config:** `Type` enum (`kDate/kDouble/kLong/kString/kArray/kInt64/kObject`), many constructors, conversion getters with `UErrorCode`, adoption APIs (`adoptString/adoptArray/adoptObject`), decimal-string and internal `DecimalQuantity` support.
- **Dependencies:** `unistr.h`, `stringpiece.h`, `uformattable.h`; internal `CharString` and `number::impl::DecimalQuantity`.
- **Integration role:** Cross-cutting data interchange type between `Format` APIs and concrete formatters/parsers.
- **Risks:** Ownership/adoption semantics are easy to misuse; conversion getters may truncate/overflow and set `U_INVALID_FORMAT_ERROR`; thread-safety caveat on `getDecimalNumber`.
- **Study notes:** Inspect `dispose/init` lifecycle and deep-copy behavior for arrays/objects; audit call sites for status checking after numeric/string conversions.

### `sources/gaming/wine/libs/icui18n/unicode/format.h`
- **Purpose:** Declares abstract base `Format` for formatting/parsing polymorphism.
- **Important symbols/config:** pure virtual `format(..., FieldPosition&, ...)`, `parseObject(..., ParsePosition&)`, convenience wrappers, locale bookkeeping via `setLocaleIDs/getLocale`.
- **Dependencies:** `fmtable.h`, `fieldpos.h`, `fpositer.h`, parse headers, locale headers.
- **Integration role:** Contract layer for all concrete ICU formatters (number, date, measure, message, etc.).
- **Risks:** Subclasses must correctly handle unsupported `Formattable` types; parse-position semantics require careful index/error handling.
- **Study notes:** Review default `format`/`parseObject` wrappers and how `FieldPositionIterator` support is optionally overridden.

### `sources/gaming/wine/libs/icui18n/unicode/formattedvalue.h`
- **Purpose:** Declares modern formatted-output interfaces: `ConstrainedFieldPosition` and abstract `FormattedValue`.
- **Important symbols/config:** constraints (`constrainCategory`, `constrainField`), iteration context storage, `FormattedValue` methods (`toString`, `toTempString`, `appendTo`, `nextPosition`).
- **Dependencies:** `appendable.h`, `fpositer.h`, `unistr.h`, `uformattedvalue.h`.
- **Integration role:** Unified, richer replacement path for legacy field-position APIs across newer ICU formatters.
- **Risks:** `toTempString` lifetime is tied to object stability; mutating constraints during iteration is documented as undefined-ish behavior.
- **Study notes:** Map field categories (`UFIELD_CATEGORY_*`) used by concrete implementations; compare with `FieldPositionIterator` for migration decisions.

### `sources/gaming/wine/libs/icui18n/unicode/fpositer.h`
- **Purpose:** Declares `FieldPositionIterator`, iterator over multiple field spans produced in formatting.
- **Important symbols/config:** `next(FieldPosition&)`, internal `setData(UVector32*)`, storage as triples in `UVector32`.
- **Dependencies:** `fieldpos.h`, `umisc.h`, `uobject.h`; stub forward declaration when formatting is compiled out.
- **Integration role:** Bridge API for multi-field position extraction from `Format::format(..., FieldPositionIterator*, ...)`.
- **Risks:** Data integrity assumptions (triples, start<limit) enforced internally; invalid producer data yields status errors.
- **Study notes:** Trace `FieldPositionIteratorHandler` friend usage to understand how formatting engines populate run data.

### `sources/gaming/wine/libs/icui18n/unicode/gender.h`
- **Purpose:** Declares `GenderInfo`, locale-driven logic to compute aggregate grammatical gender for lists.
- **Important symbols/config:** `getInstance(locale)`, `getListGender(genders,len)`, private style instances (`neutral`, `mixed-neutral`, `male-taints` implied by factory names).
- **Dependencies:** `locid.h`, `ugender.h`, `uobject.h`; internal cache init hook `GenderInfo_initCache`.
- **Integration role:** Utility used by message/list grammar systems needing locale-specific gender aggregation behavior.
- **Risks:** Immutable singleton/cache behavior means lifecycle and initialization ordering matter; unavailable locale data can surface via `UErrorCode`.
- **Study notes:** Inspect cache and fallback loading path (`loadInstance`) for thread-safety and locale fallback correctness.

### `sources/gaming/wine/libs/icui18n/unicode/gregocal.h`
- **Purpose:** Declares `GregorianCalendar`, ICU concrete `Calendar` implementing Gregorian/Julian cutover behavior.
- **Important symbols/config:** many constructors (timezone/locale/date variants), `set/getGregorianChange`, `isLeapYear`, overrides for `roll`, `getActualMinimum/Maximum`, `handleCompute*` internals, cutover state fields.
- **Dependencies:** `calendar.h` and broader ICU calendar/timezone stack.
- **Integration role:** Default civil calendar engine for many date formatting/parsing operations.
- **Risks:** Cutover logic is historically complex; week/year calculations depend on first-day/minimal-days settings; legacy/deprecated overloads can cause API confusion.
- **Study notes:** Pay attention to `handleGetExtendedYear*`, `fIsGregorian/fInvertGregorian`, and cutover normalization when debugging boundary-date issues.

### `sources/gaming/wine/libs/icui18n/unicode/listformatter.h`
- **Purpose:** Declares list formatting APIs: `ListFormatter` and result object `FormattedList`.
- **Important symbols/config:** `createInstance` overloads (locale/type/width), `format`, `formatStringsToValue`; internal pattern set (`two/start/middle/end`) in `ListFormatData`.
- **Dependencies:** `unistr.h`, `locid.h`, `formattedvalue.h`, `ulistformatter.h`; internal `ListFormatInternal`, hashtable-backed loading.
- **Integration role:** Locale-aware conjunction/disjunction/unit list rendering, with modern field-position access via `FormattedList`.
- **Risks:** Behavior is data-driven from CLDR patterns; style/type mismatches can produce unexpected conjunction wording.
- **Study notes:** Review list pattern loading (`ListPatternsSink`) and field category contract (`UFIELD_CATEGORY_LIST_SPAN` before `UFIELD_CATEGORY_LIST`).

### `sources/gaming/wine/libs/icui18n/unicode/measfmt.h`
- **Purpose:** Declares legacy-compatible `MeasureFormat` (subclass of `Format`) for localized measurement output.
- **Important symbols/config:** `UMeasureFormatWidth` (`WIDE/SHORT/NARROW/NUMERIC`), constructors with optional adopted `NumberFormat`, `formatMeasures`, `formatMeasurePerUnit`, `getUnitDisplayName`, currency formatter factories.
- **Dependencies:** `format.h`, `udat.h`; forward declarations for `Measure`, `MeasureUnit`, `NumberFormat`, `PluralRules`, `ListFormatter`, `DateFormat`.
- **Integration role:** High-level measure and compound measure formatting; interoperates with plural rules, number formats, and list formatting.
- **Risks:** Header explicitly notes this API is compatibility-focused versus newer `numberformatter`; parsing unsupported/draft path; precision behavior differs across measures (last-measure number format rule).
- **Study notes:** Track fast vs slow formatting paths (`formatMeasuresSlowTrack`, `formatNumeric`) and cache/shared formatter interactions for performance-sensitive code paths.

