# Research: sources/gaming/wine/libs/icui18n/dayperiodrules.cpp

Source group: `group-020103-98d339f81423`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icui18n/csrsbcs.cpp`
- **Purpose**: Implements single-byte charset detection via trigram (`NGram`) matching for many legacy encodings (ISO-8859 variants, Windows-125x, KOI8-R, IBM420/424).
- **Important symbols/config**:
  - `NGramParser` (`parse`, `parseCharacters`, `search`) with `N_GRAM_SIZE=3`.
  - `search()` assumes **sorted table of exactly 64 entries**.
  - Confidence heuristic: `rawPercent > 0.33 => 98`, else `rawPercent * 300`.
  - `#if !UCONFIG_NO_CONVERSION` and `#if !UCONFIG_ONLY_HTML_CONVERSION` gate functionality.
  - `NGramParser_IBM420` handles Arabic shaping/lam-alef manually (`unshapeMap_IBM420`, `isLamAlef`).
- **Dependencies**: `csrsbcs.h`, `csmatch.h`, `InputText`, `CharsetMatch`, ICU memory/types.
- **Integration role**: Core recognizer implementation used by `CharsetDetector` pipeline to score SBCS encodings and language-specific variants.
- **Risks**:
  - Hard-coded assumptions (`space == 0x20`, forced trailing space append).
  - Heuristic cap/hack may skew confidence.
  - Data-driven correctness depends entirely on static `charMap`/`ngrams` quality.
  - IBM420 shaping logic is bespoke and brittle for edge cases.
- **Study notes**: If debugging wrong detection, first inspect `charMap_*` normalization and ngram table sort/order invariants.

## FILE: `sources/gaming/wine/libs/icui18n/csrsbcs.h`
- **Purpose**: Declares SBCS recognizer class hierarchy and parser abstractions used by `csrsbcs.cpp`.
- **Important symbols/config**:
  - `NGramParser` base class with virtual `nextByte`/`parseCharacters`.
  - `NGramParser_IBM420` override for Arabic IBM420 specifics.
  - `CharsetRecog_sbcs` base and concrete recognizers (`CharsetRecog_8859_*`, `windows_1251/1256`, `KOI8_R`, `IBM420/424`).
- **Dependencies**: `unicode/uobject.h`, `csrecog.h`, ICU compile flags.
- **Integration role**: Type contract for recognizer registration and polymorphic matching.
- **Risks**: Large inheritance tree; behavior split between base `match_sbcs` and special overrides can hide subtle differences.
- **Study notes**: Read with `csrsbcs.cpp` together; most real behavior is in implementation plus static data tables.

## FILE: `sources/gaming/wine/libs/icui18n/csrucode.cpp`
- **Purpose**: Implements Unicode-family recognizers for UTF-16/UTF-32 endianness variants.
- **Important symbols/config**:
  - `adjustConfidence()` heuristic for UTF-16.
  - BOM checks (`0xFEFF`) and UTF-32 invalid-range filtering.
  - UTF-32 confidence based on valid/invalid code point ratios.
- **Dependencies**: `csrucode.h`, `csmatch.h`, `InputText`.
- **Integration role**: Fast coarse detection path for Unicode encodings before/alongside legacy encodings.
- **Risks**:
  - Heuristic detection (not full decode validation) can misclassify binary/noisy data.
  - Short input (`<4 bytes`) forced to 0 confidence unless BOM present.
- **Study notes**: Confidence thresholds are policy decisions; tune carefully if detector ranking changes are needed.

## FILE: `sources/gaming/wine/libs/icui18n/csrucode.h`
- **Purpose**: Declares UTF-16/UTF-32 recognizer interfaces.
- **Important symbols/config**:
  - `CharsetRecog_Unicode` abstract base.
  - `CharsetRecog_UTF_32::getChar()` abstract endian hook implemented by BE/LE subclasses.
- **Dependencies**: `csrecog.h`, ICU types.
- **Integration role**: Defines recognizer polymorphism consumed by charset detection framework.
- **Risks**: None major; thin declaration layer.
- **Study notes**: BE/LE differences are intentionally isolated to `getChar`.

## FILE: `sources/gaming/wine/libs/icui18n/csrutf8.cpp`
- **Purpose**: Implements UTF-8 recognizer by scanning multibyte sequences and scoring validity.
- **Important symbols/config**:
  - BOM detection (`EF BB BF`).
  - Counts `numValid` vs `numInvalid` sequences.
  - ASCII-only case yields confidence 15 (above UTF-16’s baseline 10).
- **Dependencies**: `csrutf8.h`, `csmatch.h`.
- **Integration role**: Primary UTF-8 scoring component in detector candidate list.
- **Risks**:
  - Sequence-shape validation only; does not reject all overlong/semantic-invalid forms.
  - Corrupt text can still get non-zero confidence via ratio heuristic.
- **Study notes**: Ranking interplay with UTF-16/legacy recognizers is intentional via confidence constants.

## FILE: `sources/gaming/wine/libs/icui18n/csrutf8.h`
- **Purpose**: Declares UTF-8 recognizer class.
- **Important symbols/config**: `CharsetRecog_UTF8::getName()` and `match()`.
- **Dependencies**: `csrecog.h`.
- **Integration role**: Interface contract for UTF-8 detection implementation.
- **Risks**: None; declaration-only.
- **Study notes**: Behavior fully in `csrutf8.cpp`.

## FILE: `sources/gaming/wine/libs/icui18n/curramt.cpp`
- **Purpose**: `CurrencyAmount` value type implementation combining numeric amount + `CurrencyUnit`.
- **Important symbols/config**:
  - Constructors from `Formattable` or `double` + ISO code.
  - Inherits `Measure`; owns `new CurrencyUnit(...)`.
  - RTTI via `UOBJECT_DEFINE_RTTI_IMPLEMENTATION`.
- **Dependencies**: `unicode/curramt.h`, `unicode/currunit.h`.
- **Integration role**: Data model for currency parsing/formatting APIs.
- **Risks**: Error propagation depends on `UErrorCode`; callers must check status.
- **Study notes**: Simple wrapper; ownership and copy semantics delegated to `Measure`.

## FILE: `sources/gaming/wine/libs/icui18n/currfmt.cpp`
- **Purpose**: Implements `CurrencyFormat` concrete formatter/parser built on `MeasureFormat`.
- **Important symbols/config**:
  - Uses `UMEASFMT_WIDTH_WIDE`.
  - `format()` delegates to `getCurrencyFormatInternal()`.
  - `parseObject()` calls `parseCurrency()` and adopts resulting `CurrencyAmount`.
- **Dependencies**: `currfmt.h`, `unicode/numfmt.h`, `unicode/curramt.h`.
- **Integration role**: Legacy/internal bridge for currency-specific format/parse flows.
- **Risks**: Parsing returns heap object; adoption path must remain correct.
- **Study notes**: Mostly delegation; core parse/format logic is in lower-level number/currency formatter internals.

## FILE: `sources/gaming/wine/libs/icui18n/currfmt.h`
- **Purpose**: Declares `CurrencyFormat` class, a temporary internal `MeasureFormat` subclass.
- **Important symbols/config**:
  - Explicitly documented as likely redesign target.
  - Overrides `clone`, `format`, `parseObject`, class ID methods.
- **Dependencies**: `unicode/measfmt.h`.
- **Integration role**: Public/internal API surface for currency amount formatting object.
- **Risks**: “Temporary internal” status indicates architectural churn risk.
- **Study notes**: Treat as adapter layer rather than long-term extensibility point.

## FILE: `sources/gaming/wine/libs/icui18n/currpinf.cpp`
- **Purpose**: Implements `CurrencyPluralInfo`: plural-rules-aware currency unit pattern management by locale.
- **Important symbols/config**:
  - Stores map `pluralCount -> currencyUnitPattern` in ICU `Hashtable`.
  - Loads number pattern (`decimalFormat`) + `CurrencyUnitPatterns` from resources.
  - Handles positive/negative subpatterns split by `;`.
  - Replaces `{0}` with number pattern and `{1}` with triple currency sign.
  - Deep copy/clone logic with internal status (`fInternalStatus`).
- **Dependencies**: plural rules, locale/resource APIs, numbering system, hashtable utilities.
- **Integration role**: Supplies pluralized currency format patterns to number/currency formatting stack.
- **Risks**:
  - Complex ownership/manual deletion in hash lifecycle.
  - Resource fallback/absence behavior can silently degrade to defaults.
  - Internal-status model means object can exist but be invalid.
- **Study notes**: Critical areas are `setupCurrencyPluralPattern()` and hash copy/delete consistency.

## FILE: `sources/gaming/wine/libs/icui18n/currunit.cpp`
- **Purpose**: Implements `CurrencyUnit` construction/validation and integration with `MeasureUnit`.
- **Important symbols/config**:
  - Accepts `ConstChar16Ptr` and `StringPiece` constructors.
  - Validates 3-char invariant currency code; uppercases; defaults on invalid input.
  - Sets `U_ILLEGAL_ARGUMENT_ERROR`/`U_INVARIANT_CONVERSION_ERROR` on bad input.
  - Converts between UChars and char subtype for `MeasureUnit` internals.
- **Dependencies**: ICU string/char utilities, `measunit_impl`.
- **Integration role**: Canonical currency unit object used by amount and formatting APIs.
- **Risks**:
  - Legacy constructor tolerates some malformed inputs by falling back to default currency.
  - Error+default behavior can mask caller bugs if status not checked.
- **Study notes**: Constructor behavior differs between pointer and `StringPiece`; this matters in API migrations.

## FILE: `sources/gaming/wine/libs/icui18n/dangical.cpp`
- **Purpose**: Implements Korean traditional `DangiCalendar` as `ChineseCalendar` specialization with custom astronomical timezone rules.
- **Important symbols/config**:
  - `DANGI_EPOCH_YEAR = -2332`.
  - Global cached timezone `gDangiCalendarZoneAstroCalc` with `UInitOnce`.
  - Ad-hoc historical timezone adjustments (including special 1897 fix).
  - Cleanup registered via `ucln_i18n_registerCleanup`.
- **Dependencies**: Chinese calendar base, rule-based timezone APIs, mutex/init, cleanup framework.
- **Integration role**: Locale calendar variant (`calendar=dangi`) in ICU calendar ecosystem.
- **Risks**:
  - Historical approximations/hardcoded transitions may differ from authoritative civil history.
  - Global state and init/cleanup ordering issues if modified carelessly.
- **Study notes**: Accuracy rationale is documented inline; treat timezone rule changes as high-risk.

## FILE: `sources/gaming/wine/libs/icui18n/dangical.h`
- **Purpose**: Declares `DangiCalendar` API and type metadata.
- **Important symbols/config**:
  - Inherits `ChineseCalendar`.
  - Exposes `clone`, class IDs, `getType() -> "dangi"`.
  - Private default constructor blocks uninitialized use.
- **Dependencies**: calendar/timezone headers and Chinese calendar.
- **Integration role**: Public class declaration for dangi calendar instantiation.
- **Risks**: Minimal; declaration-only.
- **Study notes**: Runtime behavior depends on `dangical.cpp` static timezone setup.

## FILE: `sources/gaming/wine/libs/icui18n/datefmt.cpp`
- **Purpose**: Core `DateFormat` base implementation: factory creation, format/parse orchestration, locale pattern caching, calendar/number format ownership.
- **Important symbols/config**:
  - `DateFmtBestPatternKey` + `UnifiedCache` for skeleton-to-best-pattern caching.
  - Factories: `createTimeInstance`, `createDateInstance`, `createDateTimeInstance`, `createInstanceForSkeleton`.
  - Supports host-specific path on Win32 (`@compat=host`).
  - Relative format branch via `RelativeDateFormat`.
  - Leniency ties calendar leniency + boolean parse attributes.
- **Dependencies**: `SimpleDateFormat`, `DateTimePatternGenerator`, `RelativeDateFormat`, `UnifiedCache`, `Calendar`, `NumberFormat`.
- **Integration role**: Central backbone for nearly all ICU date formatting/parsing entry points.
- **Risks**:
  - `getTimeZone()` fallback allocates default timezone and returns reference (ownership subtlety).
  - Behavior differs across factory paths (host format, relative format, skeleton path).
  - Parsing uses cloned calendar; non-lenient failures collapse to parse error index at start.
- **Study notes**: For behavior debugging, start from `create(...)` factory path, then inspect selected subclass.

## FILE: `sources/gaming/wine/libs/icui18n/dayperiodrules.cpp`
- **Purpose**: Loads and serves CLDR day-period rule sets (morning/afternoon/night, noon/midnight flags) per locale.
- **Important symbols/config**:
  - Global `DayPeriodRulesData` (`locale->setNum` map + `rules[]`) lazily loaded with `UInitOnce`.
  - Resource sink pipeline:
    - Count max ruleset (`DayPeriodRulesCountSink`),
    - Parse locales/rules (`DayPeriodRulesDataSink`).
  - Supports cutoff semantics (`from`, `before`, deprecated `after`, `at`).
  - `parseSetNum` requires keys like `set1` and forbids set `0`.
- **Dependencies**: ICU resource bundle APIs, hash/mutex/cleanup utilities.
- **Integration role**: Provides locale day-period segmentation used in date/time formatting logic.
- **Risks**:
  - Strict parser: malformed resource data causes `U_INVALID_FORMAT_ERROR` globally.
  - Global load failure blocks all lookups (`getInstance` returns null).
  - Wrap-around interval logic is subtle (24/0 transitions).
- **Study notes**: `setDayPeriodForHoursFromCutoffs()` is the key correctness hotspot.

## FILE: `sources/gaming/wine/libs/icui18n/dayperiodrules.h`
- **Purpose**: Declares `DayPeriodRules` model and lookup API.
- **Important symbols/config**:
  - `DayPeriod` enum includes `MIDNIGHT/NOON`, split periods (`morning1/2`, etc.), and `AM/PM`.
  - Public lookup `getInstance(locale)` and query helpers (`hasMidnight`, `getDayPeriodForHour`, midpoint).
- **Dependencies**: locale, resource, hash support headers.
- **Integration role**: Type interface consumed by date/time formatting code needing day-period semantics.
- **Risks**: API assumes hour in `[0,23]`; no explicit guard here.
- **Study notes**: Midpoint computation handles wrap-around periods by 12-hour shift logic.

## FILE: `sources/gaming/wine/libs/icui18n/dcfmtsym.cpp`
- **Purpose**: Implements `DecimalFormatSymbols` initialization, locale data loading, numbering-system digit setup, currency symbol/spacing behavior.
- **Important symbols/config**:
  - Default symbol bootstrap in `initialize()`.
  - Data sink `DecFmtSymDataSink` loads `NumberElements/*/symbols` with fallback.
  - Numbering system digits populate zero..nine and `fCodePointZero`.
  - Currency setup via `setCurrency()` and CLDR currency pattern/separators.
  - `CurrencySpacingSink` loads/normalizes before/after currency spacing rules.
- **Dependencies**: resource bundles, numbering system, currency APIs, locale-based mixin.
- **Integration role**: Foundational symbol table used by decimal/currency formatters.
- **Risks**:
  - Multiple fallback layers can hide missing/bad resource data.
  - Custom currency symbol flags and currency reset sequencing can create subtle state differences.
  - Monetary separators may default to generic separators if specific data missing.
- **Study notes**: Investigate symbol issues by tracing sink load order (requested numbering system first, then `latn` fallback).

## FILE: `sources/gaming/wine/libs/icui18n/decContext.cpp`
- **Purpose**: C-level decNumber context operations (status flags, rounding mode, default profiles, status-string conversions).
- **Important symbols/config**:
  - `uprv_decContextDefault` supports `DEC_INIT_BASE/DECIMAL32/64/128`.
  - Status manipulation APIs: clear/save/restore/test/set (quiet/non-quiet variants).
  - Signal raising is compiled out in ICU (`#if 0`).
- **Dependencies**: `decContext.h`, `decNumberLocal.h`.
- **Integration role**: Runtime arithmetic policy/state carrier for decimal operations in ICU’s decNumber integration.
- **Risks**:
  - Caller misuse of status/traps can silently accumulate errors.
  - String-to-status mapping only accepts known canonical strings.
- **Study notes**: This is mostly deterministic bitfield plumbing; correctness hinges on flag definitions in header.

## FILE: `sources/gaming/wine/libs/icui18n/decContext.h`
- **Purpose**: Defines `decContext` struct, rounding enum, status/trap flags, constants, and function prototypes for decimal context handling.
- **Important symbols/config**:
  - Compile-time feature flags: `DECEXTFLAG`, `DECSUBSET`.
  - Exception bit taxonomy (`DEC_*`), IEEE groupings, and condition strings.
  - Initialization profiles (`DEC_INIT_DECIMAL32/64/128`).
- **Dependencies**: ICU base headers (`utypes.h`, `putilimp.h`).
- **Integration role**: Contract header for all decimal context consumers/producers.
- **Risks**:
  - Behavior changes significantly with `DECEXTFLAG`/`DECSUBSET` compile options.
  - Commented invariants must be respected by all callers.
- **Study notes**: Read this first before tracing `decContext.cpp` or decNumber arithmetic behavior.

## FILE: `sources/gaming/wine/libs/icui18n/decNumber.h`
- **Purpose**: Declares decNumber representation, flags, macros, and full arithmetic/conversion API surface used internally by ICU.
- **Important symbols/config**:
  - `decNumber` struct (`digits`, `exponent`, `bits`, `lsu[]`).
  - ICU customization: `DECDPUN 1` (one decimal digit per unit).
  - Bit flags: `DECNEG`, `DECINF`, `DECNAN`, `DECSNAN`.
  - Extensive `uprv_decNumber*` function prototypes for ops and utilities.
- **Dependencies**: `decContext.h`.
- **Integration role**: Primary decimal arithmetic type interface backing ICU decimal-number functionality.
- **Risks**:
  - Layout/size assumptions (`DECNUMDIGITS`, trailing storage) are easy to misuse.
  - Changing `DECDPUN` or struct expectations is ABI/behavior sensitive.
- **Study notes**: Memory model comments (extra units may follow struct) are essential for safe allocation and interop.

