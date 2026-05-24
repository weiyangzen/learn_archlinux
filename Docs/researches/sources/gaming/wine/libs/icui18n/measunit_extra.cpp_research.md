# Research: sources/gaming/wine/libs/icui18n/measunit_extra.cpp

Source group: `group-020108-0ba3abacbb03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/inputext.cpp`
- **Purpose:** Implements `InputText` preprocessing for ICU charset detection: ingest raw bytes, optionally strip markup, and compute byte statistics.
- **Important symbols/configuration:** `BUFFER_SIZE` (8192 hard cap), `fInputBytes`, `fByteStats[256]`, `fC1Bytes` flag, `MungeInput(UBool fStripTags)`.
- **Dependencies:** ICU low-level runtime helpers (`uprv_malloc/free`, `uprv_strlen`, `uprv_memset`, `uprv_strncpy`) and `UErrorCode`.
- **Integration role:** Feeds normalized byte samples and byte-frequency features into charset detector logic (via `inputext.h` API/state).
- **Risks:** Truncates input at 8192 bytes; HTML stripping is intentionally heuristic (“quick and dirty”); fallback heuristic can discard stripping; `fByteStats` stores counts (not percentages despite comments).
- **Study notes:** Tag stripping logic and fallback conditions (`openTags<5`, nested-tag ratio, short-stripped-vs-long-raw) are key to detector behavior.

## `sources/gaming/wine/libs/icui18n/inputext.h`
- **Purpose:** Internal declaration for charset-detection input container/state (`InputText`).
- **Important symbols/configuration:** Public mutable fields (`fInputBytes`, `fInputLen`, `fByteStats`, `fC1Bytes`, `fDeclaredEncoding`, `fRawInput`, `fRawLength`); copy ctor disabled.
- **Dependencies:** `unicode/uobject.h`; compiled only when `!UCONFIG_NO_CONVERSION`.
- **Integration role:** Shared mutable state object used by detector components that need raw bytes, munged bytes, and quick byte-class signals.
- **Risks:** Public fields increase coupling and make invariants caller-dependent.
- **Study notes:** Lifecycle is constructor -> `setText`/`setDeclaredEncoding` -> `MungeInput`; detection code likely assumes this sequence.

## `sources/gaming/wine/libs/icui18n/islamcal.cpp`
- **Purpose:** Full Islamic calendar implementation for multiple calculation modes (civil, astronomical, tabular, Umm al-Qura).
- **Important symbols/configuration:** `ECalculationType` handling, `CIVIL_EPOC`, `ASTRONOMICAL_EPOC`, `UMALQURA_MONTHLENGTH[]`, `UMALQURA_YEAR_START/END`, `LIMITS` table, `trueMonthStart()`, `moonAge()`.
- **Dependencies:** ICU calendar framework (`Calendar` overrides), `CalendarAstronomer`, `CalendarCache`, `umtx` locking, ICU cleanup registry.
- **Integration role:** Provides ICU `Calendar` behavior (`handleComputeFields`, `handleComputeMonthStart`, month/year lengths, type string) for locale/calendar operations.
- **Risks:** Documented known workaround allows day-of-month up to 31; negative-year behavior explicitly “does not work well”; astronomical path is computationally heavier; UMALQURA bounded table with fallback outside range.
- **Study notes:** Global caches (`gMonthCache`, `gIslamicCalendarAstro`) + init/cleanup and locking are central to correctness/perf.

## `sources/gaming/wine/libs/icui18n/islamcal.h`
- **Purpose:** API and framework contract for `IslamicCalendar` subclass of `Calendar`.
- **Important symbols/configuration:** `ECalculationType` (`ASTRONOMICAL`, `CIVIL`, `UMALQURA`, `TBLA`), month enum constants, overridden virtuals for limits, month/year length, field computation, century behavior.
- **Dependencies:** `unicode/calendar.h`; gated by `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Exposes selectable calendar semantics to callers and ICU internals.
- **Risks:** Behavior depends strongly on selected calculation type and can vary by approximation path.
- **Study notes:** Header docs explain civil vs religious semantics; implementation details (table/astronomy/cache) live in `.cpp`.

## `sources/gaming/wine/libs/icui18n/japancal.cpp`
- **Purpose:** Japanese imperial-era calendar built on Gregorian calendar with CLDR era rules.
- **Important symbols/configuration:** Global `gJapaneseEraRules`, `gCurrentEra`, init-once/cleanup, env var `ICU_ENABLE_TENTATIVE_ERA`, `handleGetExtendedYear()`, `handleComputeFields()`, era/year limits.
- **Dependencies:** `EraRules`, `GregorianCalendar`, ICU mutex/init, CLDR-sourced era data, platform-specific env access (`getenv` vs `GetEnvironmentVariableW`).
- **Integration role:** Maps Gregorian dates to era/year and back, including era-boundary defaults and maxima.
- **Risks:** Global singleton state; tentative-era behavior controlled externally by environment; `defaultCenturyStart()` returns placeholder `0` but pivoting is disabled (`haveDefaultCentury=false`).
- **Study notes:** `getActualMaximum(UCAL_YEAR)` depends on next era start date, so era table quality directly affects range behavior.

## `sources/gaming/wine/libs/icui18n/japancal.h`
- **Purpose:** Public/internal class contract for `JapaneseCalendar`.
- **Important symbols/configuration:** Constructors/copy/clone, `enableTentativeEra()`, `getCurrentEra()`, overrides for era/year computation and limits, no default-century pivoting.
- **Dependencies:** `calendar.h`, `gregocal.h`; formatting-enabled build only.
- **Integration role:** Declares Japanese calendar specialization points used by ICU calendar engine.
- **Risks:** Era numbering is not stable absolute IDs; callers should rely on era data, not hardcoded integers.
- **Study notes:** Header comments document CLDR-era sourcing and tentative-era test toggle semantics.

## `sources/gaming/wine/libs/icui18n/listformatter.cpp`
- **Purpose:** Locale-aware list formatting engine (`A, B, and C`) with resource-loaded patterns and formatted-value spans.
- **Important symbols/configuration:** `ListFormatInternal`, global pattern cache hash, `typeWidthToStyleString()`, `PatternHandler`/`ContextualHandler`, Spanish (`y/e`, `o/u`) and Hebrew (`ו` vs `ו-`) contextual rules.
- **Dependencies:** ICU resources (`listPattern`), `SimpleFormatter`, `FormattedValue` infra, script detection (`uscript_getScript`), mutex+cleanup.
- **Integration role:** Used directly by list formatting APIs and indirectly by other formatters (notably measure formatting).
- **Risks:** Language-context heuristics are string-prefix based and approximate; cache is global mutable state requiring proper init/cleanup.
- **Study notes:** Alias-chasing in resource loading (`listPattern/...`) and fallback behavior are key for locale completeness.

## `sources/gaming/wine/libs/icui18n/measfmt.cpp`
- **Purpose:** Core `MeasureFormat` implementation for localized measure/currency/unit rendering, including numeric duration styles.
- **Important symbols/configuration:** `MeasureFormatCacheData`, width mapping (`getUnitWidth`), `NumericDateFormatters` (`hm`, `ms`, `hms` patterns), `toHMS()`, `formatMeasure()`, `formatMeasures()`, `formatNumeric()`.
- **Dependencies:** Number formatting stack (`NumberFormat`, `DecimalFormat`, NumberFormatter), plural rules, list formatter, unit long-name handler, unified locale cache/resources.
- **Integration role:** Main formatter bridging `Measure`/`MeasureUnit` to localized output with per-unit and list composition.
- **Risks:** Numeric duration formatting accepts only ordered non-negative hour/minute/second units; non-`DecimalFormat` paths have reduced capabilities in some APIs (`formatMeasurePerUnit` can return `U_UNSUPPORTED_ERROR`).
- **Study notes:** Last measure in multi-measure list uses full number format while earlier ones use integer format (max fraction digits 0, round down).

## `sources/gaming/wine/libs/icui18n/measunit.cpp`
- **Purpose:** Base `MeasureUnit` implementation plus large generated catalog of sanctioned unit types/subtypes and factory accessors.
- **Important symbols/configuration:** Generated arrays `gTypes`, `gSubTypes`, `gOffsets`, `kCurrencyOffset`; `getAvailable*`, `findBySubType`, `initCurrency`, `getIdentifier`.
- **Dependencies:** ICU core utilities (`StringEnumeration`, `UErrorCode`, assertions) and internal `measunit_impl.h`.
- **Integration role:** Canonical unit identity layer used by `Measure`, `MeasureFormat`, and advanced unit operations.
- **Risks:** Generated code must stay synchronized with CLDR/ICU data pipeline; binary-search assumptions require sorted tables; currency handling has special path for non-sanctioned codes.
- **Study notes:** `MeasureUnit` may be table-backed (`fTypeId/fSubTypeId`) or dynamic (`fImpl`) for parsed/extended identifiers.

## `sources/gaming/wine/libs/icui18n/measunit_extra.cpp`
- **Purpose:** Extended/optional `MeasureUnit` functionality: parsing unit identifiers, compound/mixed unit math, normalization, category lookup.
- **Important symbols/configuration:** Trie-based parser (`Parser`, `Token`), prefix/compound/power token offsets, init-once globals (`gSimpleUnits`, `gSimpleUnitCategories`, `gCategories`), `MeasureUnitImpl::serialize()/copyAndSimplify()`.
- **Dependencies:** ICU resource data (`units`, `convertUnits`, `unitQuantities`), `BytesTrie`, `BytesTrieBuilder`, mutex/init/cleanup infra.
- **Integration role:** Powers APIs like `forIdentifier`, `product`, `reciprocal`, `withPrefix`, `withDimensionality`, and unit category extraction.
- **Risks:** Strict syntax and several invalid combinations return `U_ILLEGAL_ARGUMENT_ERROR`; mixed compound limitations (`-and-` with `per`) are explicitly unsupported; global caches require successful one-time init.
- **Study notes:** Normalization sorts units per UTS #35-inspired rules and emits canonical identifiers (`per-`, `-per-`, `square-`, `powN-`).

## `sources/gaming/wine/libs/icui18n/measunit_impl.h`
- **Purpose:** Internal data model declarations for single/compound/mixed units and helper APIs used across measure-unit implementation.
- **Important symbols/configuration:** `SingleUnitImpl` (`index`, `unitPrefix`, `dimensionality`, `compareTo`, `appendNeutralIdentifier`), `MeasureUnitImpl` (`complexity`, `singleUnits`, `identifier`, parse/build/copy/simplify/serialize).
- **Dependencies:** `unicode/measunit.h`, `charstr.h`, ICU memory containers and template utilities.
- **Integration role:** Shared contract between generated base (`measunit.cpp`), parser/normalizer (`measunit_extra.cpp`), and number formatting internals.
- **Risks:** Internal ordering/comparison semantics are subtle; prefix comparison includes documented limitation note for extreme binary-prefix powers.
- **Study notes:** This header is the best map of invariants: dimensionless unit handling, coalescing rules, and complexity transitions.

## `sources/gaming/wine/libs/icui18n/measure.cpp`
- **Purpose:** Simple value object `Measure` pairing numeric `Formattable` with an owned `MeasureUnit`.
- **Important symbols/configuration:** Constructor validation (`number.isNumeric()` and non-null adopted unit), deep-copy assignment/clone, equality operator.
- **Dependencies:** `unicode/measure.h`, `unicode/measunit.h`, RTTI utilities.
- **Integration role:** Fundamental payload object consumed by `MeasureFormat` and related APIs.
- **Risks:** Raw owning pointer (`MeasureUnit*`) requires correct ownership/adoption by callers; invalid ctor arguments return `U_ILLEGAL_ARGUMENT_ERROR`.
- **Study notes:** Object semantics are straightforward; most complexity is delegated to unit and formatter layers.

