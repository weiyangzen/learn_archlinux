# Research: sources/gaming/wine/libs/icui18n/formatted_string_builder.cpp

Source group: `group-020107-4c36cc1c14f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/ethpccal.h`
- **Purpose:** Declares `EthiopicCalendar` (subclass of `CECalendar`) for Ethiopic date computation and era handling.
- **Key symbols/config:** `EEraType` (`AMETE_MIHRET_ERA`, `AMETE_ALEM_ERA`), month enum (`MESKEREM`..`PAGUMEN`), `EEras`, private `eraType`.
- **Dependencies:** `unicode/calendar.h`, `cecal.h`, ICU type system (`UClassID`, virtual calendar hooks).
- **Integration role:** Provides calendar-specific overrides (`handleGetExtendedYear`, `handleComputeFields`, `getJDEpochOffset`, limits/default-century APIs) used by ICU calendar framework.
- **Risks/study notes:** Era-mode switch changes year/era mapping semantics; verify consistency between `EXTENDED_YEAR` and public `ERA/YEAR` in both modes.

### `sources/gaming/wine/libs/icui18n/fmtable.cpp`
- **Purpose:** Core implementation of ICU `Formattable` variant container + C bridge (`ufmt_*` APIs).
- **Key symbols/config:** Type-tagged union (`kLong/kInt64/kDouble/kDate/kString/kArray/kObject`), decimal state (`fDecimalQuantity`, `fDecimalStr`), helpers `dispose()`, `setDecimalNumber()`, `internalGetCharString()`.
- **Dependencies:** ICU strings/measures (`UnicodeString`, `Measure`, `CurrencyAmount` headers), `DecimalQuantity`, `CharString`, C API wrapper type `UFormattable`.
- **Integration role:** Central value carrier between parsers/formatters and C/C++ interfaces; numeric conversion and field extraction path.
- **Risks/study notes:** Manual memory ownership across type transitions; `kObject` code assumes `Measure` semantics (`dynamic_cast`/clone/equality helpers); precision/overflow edge paths for double↔int64; some failures are silent (e.g., copy assignment allocation fallbacks).

### `sources/gaming/wine/libs/icui18n/fmtable_cnv.cpp`
- **Purpose:** Adds legacy `Formattable(const char*)` constructor when conversion is enabled.
- **Key symbols/config:** Guarded by `!UCONFIG_NO_FORMATTING && !UCONFIG_NO_CONVERSION`.
- **Dependencies:** `unicode/fmtable.h`, `UnicodeString(char*)` conversion path.
- **Integration role:** Compatibility shim for old non-Unicode constructor usage.
- **Risks/study notes:** Comment explicitly calls API “useless”; conversion behavior depends on platform/default encoding expectations.

### `sources/gaming/wine/libs/icui18n/fmtableimp.h`
- **Purpose:** Internal numeric constant for safe int64-in-double precision boundary.
- **Key symbols/config:** `MAX_INT64_IN_DOUBLE = 0x001FFFFFFFFFFFFFLL`.
- **Dependencies:** `number_decimalquantity.h`; formatting feature guard.
- **Integration role:** Shared internal precision threshold for formatting code paths.
- **Risks/study notes:** Similar constant also appears elsewhere (`U_DOUBLE_MAX_EXACT_INT` in `fmtable.cpp`), worth checking for divergence.

### `sources/gaming/wine/libs/icui18n/format.cpp`
- **Purpose:** Base `Format` class implementation + minimal export fallback when i18n modules are disabled.
- **Key symbols/config:** Locale IDs (`validLocale`, `actualLocale`), default `format()`/`parseObject()` behavior, `syntaxError()` context extraction.
- **Dependencies:** `unicode/format.h`, `locbased.h`, RTTI (`typeid`), resource/locale plumbing.
- **Integration role:** Common superclass behavior used by concrete ICU formatters.
- **Risks/study notes:** Default `format(..., FieldPositionIterator*)` returns `U_UNSUPPORTED_ERROR`; subclass correctness depends on overriding the right overloads.

### `sources/gaming/wine/libs/icui18n/formatted_string_builder.cpp`
- **Purpose:** Implements mutable UTF-16 builder with per-code-unit field metadata and efficient prepend/append.
- **Key symbols/config:** Stack/heap storage switch, `fZero` gap-style indexing, `prepareForInsert*`, `splice`, `remove`, `writeTerminator`, debug field rendering.
- **Dependencies:** ICU memory/util APIs (`uprv_malloc/free/memcpy/memmove`), UTF-16 macros, `UNumberFormatFields`.
- **Integration role:** Low-level buffer for modern formatted-value pipelines (number/list/etc with field spans).
- **Risks/study notes:** Manual realloc/copy logic is complex; silent failure in assignment operator on OOM; correctness sensitive to `fZero/fLength/capacity` invariants.

### `sources/gaming/wine/libs/icui18n/formatted_string_builder.h`
- **Purpose:** Public/internal interface for `FormattedStringBuilder`.
- **Key symbols/config:** `Field` bit packing (4-bit category + 4-bit field), constants `kUndefinedField`, `kGeneralNumericField`, POD/static_assert constraints.
- **Dependencies:** `fphdlimp.h`, ICU field categories, asserts.
- **Integration role:** Shared contract for builders used by `FormattedValue` implementations and tests.
- **Risks/study notes:** 4-bit field encoding caps representable field ids (0–15); relies on current numbering assumptions.

### `sources/gaming/wine/libs/icui18n/formattedval_impl.h`
- **Purpose:** Internal scaffolding for `FormattedValue` implementations and C API glue.
- **Key symbols/config:** `UCFPosConstraintType`, `FormattedValueFieldPositionIteratorImpl`, `FormattedValueStringBuilderImpl`, `SpanInfo`, macros for subclass/C API boilerplate.
- **Dependencies:** `formatted_string_builder.h`, `fphdlimp.h`, `uvectr32.h`, `IcuCApiHelper`.
- **Integration role:** Defines extensible internal architecture for field iteration/string access across formatter outputs.
- **Risks/study notes:** Macro-heavy code increases audit difficulty; one class marked potentially unused (`TODO ICU-20897`).

### `sources/gaming/wine/libs/icui18n/formattedval_iterimpl.cpp`
- **Purpose:** `FormattedValue` implementation backed by explicit field-position vector (`UVector32` tetrads).
- **Key symbols/config:** `nextPosition()` scans `[category, field, start, limit]` tuples; `addOverlapSpans()` and `sort()` are O(N²).
- **Dependencies:** `formattedval_impl.h`, `putilimp.h`.
- **Integration role:** Alternative field-iteration backend (noted in header as potentially unused).
- **Risks/study notes:** Quadratic span/sort behavior acceptable for small field counts but risky for unusually large metadata sets.

### `sources/gaming/wine/libs/icui18n/formattedval_sbimpl.cpp`
- **Purpose:** `FormattedValueStringBuilderImpl` over `FormattedStringBuilder`, including constrained field iteration and span metadata handling.
- **Key symbols/config:** `nextPositionImpl()` with special coalescing rules (integer/grouping, numeric super-field), span index array, trimming via default ignorables.
- **Dependencies:** `number_utils`, `static_unicode_sets`, `unicode/listformatter.h`.
- **Integration role:** Main modern formatted-value iterator logic for number/list-related formatting.
- **Risks/study notes:** Iteration state machine is subtle; span handling + special cases can regress easily under field-category changes.

### `sources/gaming/wine/libs/icui18n/formattedvalue.cpp`
- **Purpose:** Implements `ConstrainedFieldPosition`, base `FormattedValue` dtor, and C APIs (`ucfpos_*`, `ufmtval_*`).
- **Key symbols/config:** Constraint matching (`NONE/CATEGORY/FIELD`), C wrapper struct with magic validation via `IcuCApiHelper`.
- **Dependencies:** `formattedval_impl.h`, `capi_helper.h`.
- **Integration role:** Cross-language boundary for formatted value string/field extraction.
- **Risks/study notes:** `ufmtval_getString` returns pointer to aliased temporary object semantics; correctness relies on documented ownership lifetime.

### `sources/gaming/wine/libs/icui18n/fphdlimp.cpp`
- **Purpose:** Implementations of field position handlers used during formatting.
- **Key symbols/config:** `FieldPositionHandler` base, `FieldPositionOnlyHandler`, `FieldPositionIteratorHandler`, shift support (`fShift`).
- **Dependencies:** `uvectr32.h`, field position APIs.
- **Integration role:** Collects/adjusts field boundaries for both single-position and iterator outputs.
- **Risks/study notes:** `FieldPositionIteratorHandler` stores status by value and relies on lifecycle discipline; vector rollback on add failure is partial but intentional.

### `sources/gaming/wine/libs/icui18n/fphdlimp.h`
- **Purpose:** Declares field-position handler hierarchy.
- **Key symbols/config:** Non-heap allocation restriction for `FieldPositionIteratorHandler` (`operator new` deleted), category setter.
- **Dependencies:** `unicode/fieldpos.h`, `unicode/fpositer.h`, `unicode/formattedvalue.h`.
- **Integration role:** Shared internal interface between formatter engines and metadata collectors.
- **Risks/study notes:** Constructor notes about status lifetime are important to avoid dangling references/missed error propagation.

### `sources/gaming/wine/libs/icui18n/fpositer.cpp`
- **Purpose:** `FieldPositionIterator` storage/iteration implementation.
- **Key symbols/config:** Internal `UVector32` quads, `setData()` validation (size multiple of 4, start<limit), `next()`.
- **Dependencies:** `unicode/fpositer.h`, `uvectr32.h`.
- **Integration role:** Legacy/standard iterator returned by formatting APIs for attribute spans.
- **Risks/study notes:** Iterator ignores stored category in `next()` (returns `FieldPosition` field/start/end only), so category data is preserved internally but not surfaced here.

### `sources/gaming/wine/libs/icui18n/funcrepl.cpp`
- **Purpose:** Implements `FunctionReplacer`, a transliteration-aware wrapper replacer.
- **Key symbols/config:** `replace()` delegates to nested replacer then transliterates output segment; `toReplacerPattern()` serializes as `&ID( ... )`.
- **Dependencies:** `unicode/translit.h`, `unicode/uniset.h`, replacer/functor abstractions.
- **Integration role:** Part of transliteration rule execution pipeline.
- **Risks/study notes:** Owns raw pointers (`translit`, `replacer`); assumes non-null ownership and correct clone behavior.

### `sources/gaming/wine/libs/icui18n/funcrepl.h`
- **Purpose:** Declaration for `FunctionReplacer`.
- **Key symbols/config:** Multiple inheritance (`UnicodeFunctor`, `UnicodeReplacer`), ICU RTTI methods (`getDynamicClassID`, `getStaticClassID`).
- **Dependencies:** `unicode/unifunct.h`, `unicode/unirepl.h`.
- **Integration role:** Public/internal contract consumed by transliteration rule parser/execution.
- **Risks/study notes:** Ownership semantics are critical and explicit (“OWNED”); misuse can leak or double-free.

### `sources/gaming/wine/libs/icui18n/gender.cpp`
- **Purpose:** Locale-dependent `GenderInfo` implementation and C API wrappers.
- **Key symbols/config:** Style enum (`NEUTRAL`, `MIXED_NEUTRAL`, `MALE_TAINTS`), global cache `gGenderInfoCache`, singleton-style objects `gObjs`.
- **Dependencies:** Resource bundles (`genderList`), ICU cleanup/init (`ucln_in`, `umtx_initOnce`), hash/mutex utilities.
- **Integration role:** Supplies grammatical-gender resolution strategy for list/person aggregates.
- **Risks/study notes:** Global cache/threading complexity; fallback walks locale parents manually; style-string matching is stringly-typed and sensitive to data consistency.

### `sources/gaming/wine/libs/icui18n/gregocal.cpp`
- **Purpose:** Full Gregorian calendar engine with Julian/Gregorian cutover handling.
- **Key symbols/config:** Cutover constants (`kCutoverJulianDay`, `kPapalCutover`), field limits table, cutover state (`fIsGregorian`, `fInvertGregorian`), week/year/day roll logic.
- **Dependencies:** Base `Calendar`, `gregoimp.h` math helpers, timezone/locale APIs, one-time default-century init.
- **Integration role:** Primary civil calendar implementation used widely by ICU formatting/parsing.
- **Risks/study notes:** Cutover-year special cases are intricate (`handleComputeJulianDay`, `roll` for DOM/WOM/WOY); high regression risk around historical dates and week-based fields.

### `sources/gaming/wine/libs/icui18n/gregoimp.cpp`
- **Purpose:** Implements shared calendar math utilities (`ClockMath`) and proleptic Gregorian helpers (`Grego`).
- **Key symbols/config:** Robust `floorDivide` overloads, conversions between epoch days/millis and Y-M-D, day-of-week helpers.
- **Dependencies:** `ucal` constants, internal util/assert/resource headers.
- **Integration role:** Low-level utility layer used by multiple calendar implementations.
- **Risks/study notes:** Floating-point edge handling is explicit and nuanced; changes here can cascade into all calendars/time computations.

### `sources/gaming/wine/libs/icui18n/gregoimp.h`
- **Purpose:** Declarations/macros/constants for `ClockMath` and `Grego`.
- **Key symbols/config:** Time constants (`kOneDay`, etc.), epoch bounds (`MIN_JULIAN/MAX_JULIAN`), inline leap/month helpers.
- **Dependencies:** ICU core/time headers.
- **Integration role:** Common include for calendar/timezone arithmetic across i18n code.
- **Risks/study notes:** Macro constants are pervasive; any semantic shift affects many modules.

### `sources/gaming/wine/libs/icui18n/hebrwcal.cpp`
- **Purpose:** Hebrew calendar algorithm implementation (lunisolar rules, leap month, postponement rules).
- **Key symbols/config:** Month length/start tables (normal/leap + year type), `startOfYear()` with cached results, custom `add`/`roll` for `MONTH`.
- **Dependencies:** `CalendarCache`, `ClockMath`, cleanup hooks, Gregorian helpers.
- **Integration role:** Specialized calendar backend for ICU `@calendar=hebrew`.
- **Risks/study notes:** Algorithm complexity (year types, Adar I/II discontinuity) makes month arithmetic fragile; cache/global cleanup correctness matters.

### `sources/gaming/wine/libs/icui18n/hebrwcal.h`
- **Purpose:** Declares `HebrewCalendar` API and behavior contract.
- **Key symbols/config:** Month enum (`TISHRI`..`ELUL`), overrides for `add/roll`, validation, month/year length, default-century hooks.
- **Dependencies:** `unicode/calendar.h`, base calendar RTTI.
- **Integration role:** Public/internal interface for Hebrew calendar support in ICU.
- **Risks/study notes:** Header docs warn against direct field arithmetic; non-leap-year `ADAR_1` validation is a key semantic guard.

### `sources/gaming/wine/libs/icui18n/indiancal.cpp`
- **Purpose:** Indian National Calendar (Saka) implementation and Gregorian/JD conversion logic.
- **Key symbols/config:** Era offsets (`INDIAN_ERA_START=78`, `INDIAN_YEAR_START=80`), month-length rules (Chaitra leap behavior), `IndianToJD` and reverse compute.
- **Dependencies:** `Grego` utilities, calendar base APIs, one-time default-century init.
- **Integration role:** Backend for ICU `@calendar=indian`.
- **Risks/study notes:** Mixed Julian-day arithmetic with `-0.5` conventions requires careful auditing; month index conversions (0/1-based) are easy bug sources.

### `sources/gaming/wine/libs/icui18n/indiancal.h`
- **Purpose:** Declares `IndianCalendar` interface.
- **Key symbols/config:** Month enum (`CHAITRA`..`PHALGUNA`), calendar override hooks, default-century/daylight methods.
- **Dependencies:** `unicode/calendar.h`.
- **Integration role:** API surface for Saka calendar in ICU formatting/parsing.
- **Risks/study notes:** Historical docs and implementation assumptions should stay aligned (e.g., leap synchronization with Gregorian calendar).

