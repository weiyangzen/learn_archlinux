# Research: sources/gaming/wine/libs/icui18n/units_complexconverter.cpp

Source group: `group-020124-625c0fdcd025`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/udat.cpp`
- **Purpose:** Main C API bridge for ICU date/time formatting/parsing (`udat_*`) over C++ `DateFormat`, `SimpleDateFormat`, and `RelativeDateFormat`.
- **Important symbols/config:** `verifyIsSimpleDateFormat`, `verifyIsRelativeDateFormat`, global `gDateFieldMapping` + `static_assert` sync check, global opener hook `gOpener` with `udat_registerOpener()/unregister`.
- **Dependencies:** `datefmt/smpdtfmt/reldtfmt/calendar/timezone/dtfmtsym/numfmt`, `umtx` for opener lock, `ufieldpositer` for field iteration.
- **Integration role:** Core ABI layer used by C callers (and wrappers like Wine) for format/parse, pattern I/O, symbols, locale/context, and calendar-field mapping.
- **Risks:** Many reinterpret casts + runtime type checks; mixed error signaling conventions (`-1`, `0`, status); TODO-marked APIs missing `UErrorCode`; shared global opener can be contention/ordering-sensitive.
- **Study notes:** Read in clusters: object lifecycle (`open/close/clone`), format/parse paths, symbols APIs, relative-date extensions, then specialized setters via `DateFormatSymbolsSingleSetter`.

### `sources/gaming/wine/libs/icui18n/udateintervalformat.cpp`
- **Purpose:** C API wrapper for ICU `DateIntervalFormat`.
- **Important symbols/config:** `UPRV_FORMATTED_VALUE_CAPI_AUTO_IMPL` for `UFormattedDateInterval`; `udtitvfmt_open/format/formatToResult`.
- **Dependencies:** `dtitvfmt`, `dtintrv`, timezone, display context, formatted-value impl helpers.
- **Integration role:** Exposes interval formatting both as plain text buffer and structured formatted result object.
- **Risks:** Strict argument validation on lengths; assumes caller manages `UFormattedDateInterval` lifecycle correctly.
- **Study notes:** Compare `udtitvfmt_format` and `udtitvfmt_formatToResult` to see old buffer API vs newer formatted-value API split.

### `sources/gaming/wine/libs/icui18n/udatpg.cpp`
- **Purpose:** C API for `DateTimePatternGenerator` (skeleton-based pattern generation/customization).
- **Important symbols/config:** `udatpg_getBestPattern*`, `addPattern`, append-item/dateTimeFormat setters/getters, skeleton enumeration openers.
- **Dependencies:** `dtptngen`, `uenum/strenum` bridge utilities.
- **Integration role:** Locale-aware pattern synthesis layer used by formatters to derive patterns from skeletons/options.
- **Risks:** APIs returning internal `UnicodeString` buffers expose lifetime coupling; partial validation across setters.
- **Study notes:** Track “static helpers” vs instance methods (`staticGetSkeleton` vs generator stateful methods).

### `sources/gaming/wine/libs/icui18n/ufieldpositer.cpp`
- **Purpose:** Minimal C wrapper around `FieldPositionIterator`.
- **Important symbols/config:** `ufieldpositer_open/next/close`.
- **Dependencies:** `fpositer`.
- **Integration role:** Shared iterator used by format APIs that return per-field boundaries.
- **Risks:** Caller must pass valid iterator pointer; no deep safety checks.
- **Study notes:** Small, good reference for ICU C wrapper pattern.

### `sources/gaming/wine/libs/icui18n/uitercollationiterator.cpp`
- **Purpose:** Implements `UCharIterator`-backed collation iterators, including FCD-checking/normalizing variant.
- **Important symbols/config:** `UIterCollationIterator` basic traversal; `FCDUIterCollationIterator` state machine (`ITER_CHECK_FWD/BWD`, `ITER_IN_FCD_SEGMENT`, normalized states), `nextSegment/previousSegment/normalize`.
- **Dependencies:** collation core (`collation*`), FCD utilities, `Normalizer2Impl`, `uiter`.
- **Integration role:** Feeds code points/CE32 values into collation pipeline while preserving normalization correctness lazily.
- **Risks:** Complex bidirectional state transitions; surrogate edge handling; incremental normalization logic is bug-prone.
- **Study notes:** Understand `getOffset()` behavior per state first, then follow forward path (`handleNextCE32`) and backward path symmetry.

### `sources/gaming/wine/libs/icui18n/uitercollationiterator.h`
- **Purpose:** Declares iterator classes used by collation engine for `UCharIterator` sources.
- **Important symbols/config:** Public overrides from `CollationIterator`; private state enum and segment indices for FCD variant.
- **Dependencies:** collation and normalizer headers.
- **Integration role:** Interface contract consumed by collation internals.
- **Risks:** State invariants are implicit; misuse of `start/pos/limit` assumptions can corrupt traversal.
- **Study notes:** Keep enum comments nearby while reading `.cpp`; they encode core invariants.

### `sources/gaming/wine/libs/icui18n/ulistformatter.cpp`
- **Purpose:** C API for ICU `ListFormatter`.
- **Important symbols/config:** `ulistfmt_open*`, `ulistfmt_format`, formatted-value macro for `UFormattedList`, helper `getUnicodeStrings`.
- **Dependencies:** `listformatter`, local pointer/array helpers, formatted-value impl.
- **Integration role:** Formats localized conjunction/disjunction/unit lists from UTF-16 arrays.
- **Risks:** Input array/length mismatch validation is strict; lifetime/ownership of formatted result wrappers matters.
- **Study notes:** `getUnicodeStrings` uses stack buffer for <=4 elements, heap otherwise (performance detail).

### `sources/gaming/wine/libs/icui18n/ulocdata.cpp`
- **Purpose:** Locale-data C API (exemplar sets, delimiters, measurement system, paper size, locale display pattern/separator, CLDR version).
- **Important symbols/config:** `ULocaleData` struct with `noSubstitute` + two bundles; measurement keys (`MeasurementSystem`, `PaperSize`).
- **Dependencies:** resource bundle APIs (`ures*`), locale helpers (`ulocimp_getRegionForSupplementalData`), Unicode set/string APIs.
- **Integration role:** Pulls structured locale metadata from ICU resources and supplementalData.
- **Risks:** Manual bundle lifecycle; fallback/no-substitute interaction subtle; direct `u_strncpy` usage requires caller capacity discipline.
- **Study notes:** Measurement lookup path: locale -> region -> supplementalData `measurementData` -> fallback `001`.

### `sources/gaming/wine/libs/icui18n/umsg.cpp`
- **Purpose:** C wrapper for `MessageFormat`, including varargs format/parse convenience APIs.
- **Important symbols/config:** `MessageFormatAdapter` (accesses arg type list/conflict flag), `umsg_*` object APIs, `umsg_autoQuoteApostrophe` state machine.
- **Dependencies:** `msgfmt`, `fmtable`, `ustr_imp`, varargs handling.
- **Integration role:** Legacy-compatible message formatting/parsing bridge for C callers.
- **Risks:** Varargs type mismatch can cause UB; parsing writes into caller pointers without size metadata; several paths assume specific `Formattable` kinds.
- **Study notes:** Distinguish convenience one-shot APIs (`u_formatMessage*`) from reusable formatter APIs (`umsg_open` + `umsg_vformat/vparse`).

### `sources/gaming/wine/libs/icui18n/unesctrn.cpp`
- **Purpose:** Transliterator converting escape syntaxes (Unicode/Java/C/XML/XML10/Perl/Any) into code points.
- **Important symbols/config:** Encoded `SPEC_*` arrays + `END` sentinel; `registerIDs`; `handleTransliterate` parser over prefix/digits/suffix forms.
- **Dependencies:** transliteration base, `u_digit`, UTF-16 helpers, ICU memory utils.
- **Integration role:** Registers `Hex-Any/*` transliterators in ICU registry.
- **Risks:** Incremental mode partial-match handling is delicate; malformed sequences simply pass through.
- **Study notes:** The encoded spec format (header + prefix/suffix) is key to understanding extensibility.

### `sources/gaming/wine/libs/icui18n/unesctrn.h`
- **Purpose:** Declaration of `UnescapeTransliterator`.
- **Important symbols/config:** Owned `UChar* spec` pattern encoding, overrides `clone`/RTTI/`handleTransliterate`.
- **Dependencies:** `translit.h`.
- **Integration role:** Internal transliterator implementation class behind registered IDs.
- **Risks:** Raw pointer ownership for `spec` (copy/destruct correctness required).
- **Study notes:** Header comments describe encoded spec layout succinctly; use them as parser contract.

### `sources/gaming/wine/libs/icui18n/uni2name.cpp`
- **Purpose:** Transliterator from characters to `\N{UNICODE NAME}` form (`Any-Name`).
- **Important symbols/config:** delimiters `OPEN_DELIM`/`CLOSE_DELIM`, use of `u_charName(..., U_EXTENDED_CHAR_NAME, ...)`.
- **Dependencies:** Unicode name/property APIs, transliteration base, UTF-16 helpers.
- **Integration role:** Reverse of unescape-style transliteration for debugging/serialization-ish workflows.
- **Risks:** Depends on character name data availability (`uprv_getMaxCharNameLength`); allocation failure degrades to no-op behavior.
- **Study notes:** Handles whole code points and updates transliteration offsets carefully after replacements.

### `sources/gaming/wine/libs/icui18n/uni2name.h`
- **Purpose:** Declaration of `UnicodeNameTransliterator`.
- **Important symbols/config:** constructors, clone, RTTI methods, protected transliteration override.
- **Dependencies:** `translit.h`.
- **Integration role:** Class contract for `Any-Name` transliteration.
- **Risks:** Assignment operator disabled privately (copy semantics intentional).
- **Study notes:** Lightweight header; behavior is fully in `.cpp`.

### `sources/gaming/wine/libs/icui18n/units_complexconverter.cpp`
- **Purpose:** Converts one unit into mixed output units (e.g., meter -> foot+inch), including rounding/carry propagation.
- **Important symbols/config:** `units_` sorted largest->smallest; `unitsConverters_` chain; `convert`, `greaterThanOrEqual`, `applyRounder`.
- **Dependencies:** `UnitsConverter`, `MeasureUnitImpl`, rounding internals (`RoundingImpl`, `DecimalQuantity`), stack-vector/array utilities.
- **Integration role:** Core engine for mixed-unit outputs used by usage/unit-routing.
- **Risks:** Floating precision edge cases, NaN/Inf special handling, sign logic differs for single vs multi-unit outputs.
- **Study notes:** Read `init()` comments; they explain converter chaining model clearly.

### `sources/gaming/wine/libs/icui18n/units_complexconverter.h`
- **Purpose:** Interface for `ComplexUnitsConverter`.
- **Important symbols/config:** constructors for different entry points, `convert`, `greaterThanOrEqual`; public TODO-exposed internals (`unitsConverters_`, `units_`).
- **Dependencies:** units conversion/data headers, rounding headers, measure types.
- **Integration role:** Shared contract for unit router and formatting pipeline.
- **Risks:** Some internals intentionally public pending API cleanup (future churn likely).
- **Study notes:** Windows explicit template instantiations are ABI-related, not logic-related.

### `sources/gaming/wine/libs/icui18n/units_converter.cpp`
- **Purpose:** Fundamental scalar/compound unit conversion logic, factor parsing, convertibility checks, and reciprocal handling.
- **Important symbols/config:** `Factor` operations (`multiply/divide/power/applyPrefix/substituteConstants`), parsing helpers (`extractFactorConversions`), `extractConvertibility`, `UnitsConverter::convert/convertInverse`.
- **Dependencies:** `ConversionRates` data, `MeasureUnitImpl`, double-conversion parser, ICU math/util helpers.
- **Integration role:** Base conversion primitive used by complex converter and unit router.
- **Risks:** Hardcoded symbolic constants mapping; precision drift via repeated `pow`/double math; status-driven control flow can mask partial work if unchecked.
- **Study notes:** Follow flow: load source/target-to-base factors -> merge by convertibility -> apply offsets for simple units only.

### `sources/gaming/wine/libs/icui18n/units_converter.h`
- **Purpose:** Declares unit conversion types and APIs.
- **Important symbols/config:** `Constants` + `constantsValues`, `Factor`, `ConversionRate`, `Convertibility`, `UnitsConverter` class.
- **Dependencies:** measure-unit internals and unit data.
- **Integration role:** Public internal header tying converter algorithm to loaded conversion metadata.
- **Risks:** Hardcoded constants must stay aligned with CLDR unit constants.
- **Study notes:** `extractConvertibility` contract explicitly excludes mixed units.

### `sources/gaming/wine/libs/icui18n/units_data.cpp`
- **Purpose:** Loads conversion rates and unit preference data from ICU resources and resolves locale/usage/region fallbacks.
- **Important symbols/config:** `ConversionRateDataSink`, `UnitPreferencesSink`, metadata binary search/fallback (`default`, `001`), keyword handling (`measure`, `rg`, `mu`).
- **Dependencies:** `ResourceSink`, `ures_getAllItemsWithFallback`, locale keyword APIs, decimal parsing for `geq`.
- **Integration role:** Data backend for `UnitsConverter` and `UnitsRouter`.
- **Risks:** Strict resource key assumptions; linear search in `extractConversionInfo`; fallback logic complexity can surface missing-resource errors.
- **Study notes:** Metadata ordering invariant is validated while loading; lookup uses binary search + layered fallback.

### `sources/gaming/wine/libs/icui18n/units_data.h`
- **Purpose:** Data model declarations for conversion rates and unit preferences.
- **Important symbols/config:** `ConversionRateInfo`, `ConversionRates`, `UnitPreference`, `UnitPreferenceMetadata`, `UnitPreferences`.
- **Dependencies:** char/string utility containers and ICU object base types.
- **Integration role:** Shared schema and APIs between resource loaders and conversion/routing logic.
- **Risks:** Copy-heavy structs with manual status handling; metadata consistency depends on loader discipline.
- **Study notes:** `UnitPreferenceMetadata` is effectively an index over a flat preferences array.

### `sources/gaming/wine/libs/icui18n/units_router.cpp`
- **Purpose:** Chooses locale/usage-appropriate output units and runs conversion using thresholds (`geq`) and precision skeletons.
- **Important symbols/config:** `UnitsRouter::init`, `route`, `parseSkeletonToPrecision("precision-increment/...")`.
- **Dependencies:** `ConversionRates`, `UnitPreferences`, `ComplexUnitsConverter`, number rounding internals.
- **Integration role:** Policy layer on top of conversion primitives for user-facing, locale-sensitive unit formatting behavior.
- **Risks:** Only supports increment precision skeleton; assumes preference ordering correctness; may mutate caller rounder precision.
- **Study notes:** Selection loop checks absolute quantity against limits in target’s largest unit.

### `sources/gaming/wine/libs/icui18n/units_router.h`
- **Purpose:** Declares routing result and converter preference structures plus `UnitsRouter` API.
- **Important symbols/config:** `RouteResult`, `ConverterPreference` (converter + limit + precision + target unit), `getOutputUnits`.
- **Dependencies:** complex converter/data/measure headers.
- **Integration role:** Interface for usage-sensitive unit routing in formatting stack.
- **Risks:** Behavior depends on sorted preference limits; comments document this as a hard requirement.
- **Study notes:** `ConverterPreference` stores both algorithm object and declarative preference metadata.

### `sources/gaming/wine/libs/icui18n/unum.cpp`
- **Purpose:** Large C API wrapper for ICU number formatting/parsing (`unum_*`) across decimal, currency, compact, and rule-based styles.
- **Important symbols/config:** `unum_open` style switch, parse helper `parseRes`, attribute/text/symbol/pattern getters/setters, formattable bridges.
- **Dependencies:** `NumberFormat`, `DecimalFormat`, optional `RuleBasedNumberFormat` (`U_HAVE_RBNF`), symbols/currency/formattable/context APIs.
- **Integration role:** Central numeric formatting ABI for C consumers.
- **Risks:** Extensive runtime downcasts and style-dependent support; mixed return/error conventions; some APIs expose internal assumptions (e.g., supported subclasses).
- **Study notes:** Attribute APIs split into universally supported vs DecimalFormat-only branches; parse/format families share consistent preflight aliasing pattern.

### `sources/gaming/wine/libs/icui18n/unumsys.cpp`
- **Purpose:** C API for numbering system metadata.
- **Important symbols/config:** `unumsys_open/openByName/openAvailableNames`, radix/name/algorithmic getters, description extraction.
- **Dependencies:** `NumberingSystem`, `uenum`.
- **Integration role:** Small helper layer used by callers needing locale numbering-system discovery.
- **Risks:** `openByName` uniquely requires explicit pre-check because underlying API doesn’t early-return on failure status.
- **Study notes:** Straightforward wrapper; good low-complexity contrast to `unum.cpp`.

