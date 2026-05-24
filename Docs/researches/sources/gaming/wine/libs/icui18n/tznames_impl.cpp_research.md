# Research: sources/gaming/wine/libs/icui18n/tznames_impl.cpp

Source group: `group-020123-b8933b6705f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/tznames_impl.cpp`
- **Purpose:** Full ICU i18n implementation for time zone naming/parsing: CLDR display names (`TimeZoneNamesImpl`) and TZDB abbreviation-based names (`TZDBTimeZoneNames`).
- **Important symbols/config:** `TextTrieMap` (lazy-built trie), `ZNStringPool` (string interning), `ZNames`/`ZNamesLoader` (name records + resource loading), global caches `gTZDBNamesMap`/`gTZDBNamesTrie`, mutexes (`gDataMutex`, per-trie/per-map locks), placeholders `EMPTY`/`DUMMY_LOADER`, key limits `ZID_KEY_MAX`, `MZ_PREFIX_LEN`.
- **Dependencies:** ICU resource APIs (`ures_*`, `ResourceSink`), zone metadata (`ZoneMeta`, Olson mappings), calendar/timezone APIs, ICU cleanup registry (`ucln_i18n_registerCleanup`), hash/vector/mutex internals.
- **Integration role:** Central backend used by formatting/parsing paths that need localized TZ names and meta-zone resolution; also supplies trie-based name matching for parser consumers.
- **Risks/study notes:** Heavy manual memory ownership (mixed `new/delete`, `uprv_malloc/free`, hash deleters), global mutable caches + lazy init increase race/cleanup sensitivity, fallback behavior (`EMPTY`, `NO_NAME`) is subtle, and parsing correctness depends on staged trie population (`find()` does 1st/2nd/3rd attempts with progressively broader loads).

### `sources/gaming/wine/libs/icui18n/tznames_impl.h`
- **Purpose:** Private interface declarations for the timezone-name subsystem.
- **Important symbols/config:** `ZONE_NAME_U16_MAX`, `CharacterNode`, `TextTrieMap`, `ZNStringPool`, `TimeZoneNamesImpl`, `TZDBTimeZoneNames`.
- **Dependencies:** Public ICU `tznames`, locale/resource APIs, internal hash/vector/mutex headers.
- **Integration role:** Contract surface for the `.cpp` implementation and consumers inside ICU i18n.
- **Risks/study notes:** API mixes C++ ownership and raw pointers; `TextTrieMap` stores opaque `void*` values with external deleters, so correctness depends on consistent deleter wiring.

### `sources/gaming/wine/libs/icui18n/tzrule.cpp`
- **Purpose:** Implements timezone rule model objects (`TimeZoneRule` hierarchy) and transition-time calculations.
- **Important symbols/config:** `TimeZoneRule`, `InitialTimeZoneRule`, `AnnualTimeZoneRule` (`MAX_YEAR`), `TimeArrayTimeZoneRule`, `compareDates`, `DateTimeRule::TimeRuleType` handling (`UTC_TIME`, `WALL_TIME`).
- **Dependencies:** Gregorian math helpers (`Grego`), calendar constants, ICU sort utility (`uprv_sortArray`).
- **Integration role:** Core rule engine used by timezone implementations to compute next/previous transition starts.
- **Risks/study notes:** Several constructors/operators ignore allocation/sort errors beyond TODO comments; raw pointer ownership (`fDateTimeRule`, dynamic start-time arrays) requires careful copy/assignment behavior review.

### `sources/gaming/wine/libs/icui18n/tztrans.cpp`
- **Purpose:** Implements `TimeZoneTransition` value object (time + from/to rules).
- **Important symbols/config:** `TimeZoneTransition` constructors, clone, assignment, `setFrom/setTo`, `adoptFrom/adoptTo`.
- **Dependencies:** `TimeZoneRule` polymorphic cloning/comparison.
- **Integration role:** Transport object for transition queries (`BasicTimeZone`-style APIs, calendar transition lookups).
- **Risks/study notes:** Null assumptions in assignment (`setFrom(*right.fFrom)`/`setTo(*right.fTo)`) rely on callers not assigning from partially-null instances.

### `sources/gaming/wine/libs/icui18n/ucal.cpp`
- **Purpose:** C API bridge (`ucal_*`) to ICU C++ calendar/timezone objects.
- **Important symbols/config:** `_createTimeZone`, timezone enumeration/open/close, timezone ID conversion (canonical/windows), DST heuristics (`ucal_getDSTSavings`), transition API (`ucal_getTimeZoneTransitionDate`), locale keyword values for calendars.
- **Dependencies:** ICU `Calendar`, `TimeZone`, `GregorianCalendar`, `SimpleTimeZone`, `BasicTimeZone`, locale/resource internals (`ulocimp_*`, `ures_*`, `ulist`).
- **Integration role:** Stable C ABI entrypoint used by C clients and wrappers that need calendar/timezone operations.
- **Risks/study notes:** Many functions cast `UCalendar*` to `Calendar*` without deep validation, behavior relies on ICU conventions (invalid zone IDs mapping to GMT), and dynamic_cast/typeid gates can produce `U_UNSUPPORTED_ERROR` surprises for non-Gregorian subclasses.

### `sources/gaming/wine/libs/icui18n/ucln_in.cpp`
- **Purpose:** i18n-library cleanup registry implementation.
- **Important symbols/config:** `gCleanupFunctions[UCLN_I18N_COUNT]`, `i18n_cleanup()`, `ucln_i18n_registerCleanup()`.
- **Dependencies:** Core cleanup framework (`ucln.h`, `ucln_imp.h`), ICU mutex/assert.
- **Integration role:** Central teardown path for module-level globals (including timezone/collation caches).
- **Risks/study notes:** Cleanup order is enum-order sensitive; wrong registration type can break dependency teardown. Global mutable cleanup table requires synchronization (provided via local `Mutex`).

### `sources/gaming/wine/libs/icui18n/ucln_in.h`
- **Purpose:** Declares i18n cleanup enum and registration API.
- **Important symbols/config:** `ECleanupI18NType` ordering (`UCLN_I18N_START ... UCLN_I18N_COUNT`), `ucln_i18n_registerCleanup`.
- **Dependencies:** ICU base types and cleanup function type.
- **Integration role:** Cross-module contract for registering cleanup hooks by subsystem.
- **Risks/study notes:** Enum order is explicitly semantic (dependency order); inserting/reordering entries can silently alter cleanup behavior.

### `sources/gaming/wine/libs/icui18n/ucol.cpp`
- **Purpose:** Main C collation API implementation wrapping C++ `Collator`/`RuleBasedCollator`.
- **Important symbols/config:** `ucol_openBinary`, `ucol_cloneBinary`, `ucol_safeClone`, sortkey APIs (`ucol_getSortKey`, `ucol_mergeSortkeys`, `ucol_getBound`), attribute/reorder APIs, compare APIs (`ucol_strcoll`, UTF-8 variant), tracing hooks.
- **Dependencies:** ICU collation C++ classes, `utracimp` tracing, internal collation constants.
- **Integration role:** High-traffic C ABI layer for string comparison/sort key generation and collator configuration.
- **Risks/study notes:** Some functions assume non-null objects and follow ICU “crash-on-invalid-this” style in places; callers must honor preconditions and error code discipline.

### `sources/gaming/wine/libs/icui18n/ucol_imp.h`
- **Purpose:** Private collation implementation header bridging C and C++ internals.
- **Important symbols/config:** `ucol_equals` declaration, `U_ICUDATA_COLL` data-tree macro, `CollationLoader` class interface/state machine methods.
- **Dependencies:** Public C collation API types; in C++ mode locale/resource/cache infrastructure.
- **Integration role:** Shared internal contract between runtime collation APIs and resource-loading logic.
- **Risks/study notes:** Mixed C/C++ compilation requirements are strict; changes must preserve plain-C compatibility for C tests.

### `sources/gaming/wine/libs/icui18n/ucol_res.cpp`
- **Purpose:** Resource-driven collation loading/cache logic and locale keyword enumeration APIs.
- **Important symbols/config:** `CollationLoader` state-machine methods (`loadFromLocale/Bundle/Collations/Data`), root rules init (`gInitOnceUcolRes`, `rootBundle/rootRules`), cleanup hook `ucol_res_cleanup`.
- **Dependencies:** ICU resources, collation data reader/root/tailoring, unified cache, cleanup registry (`ucln_i18n_registerCleanup`), locale APIs.
- **Integration role:** Backing implementation for `ucol_open`, collation tailoring resolution, keyword values for locales.
- **Risks/study notes:** Complex fallback logic (search/default/standard) and cache-recursion behavior are correctness-critical; warning-code normalization (`U_USING_DEFAULT_WARNING`) affects API-observable behavior.

### `sources/gaming/wine/libs/icui18n/ucol_sit.cpp`
- **Purpose:** “Short definition string” parser/normalizer/open path for collators (`ucol_openFromShortString` family).
- **Important symbols/config:** `CollatorSpec`, `OptionsList`, option-letter table (`ShortStringOptions`), locale assembly helpers, variable-top parsing (`T`/`B` options).
- **Dependencies:** Collation C APIs, locale canonicalization, resource lookup for collation defaults.
- **Integration role:** Legacy compact configuration interface for creating/configuring collators from encoded strings.
- **Risks/study notes:** Parser is strict and stateful; malformed option sequences map to `U_ILLEGAL_ARGUMENT_ERROR`. Capacity limits (`internalBufferSize`, fixed element capacities) are potential truncation/error points.

### `sources/gaming/wine/libs/icui18n/ucoleitr.cpp`
- **Purpose:** C API for collation element iteration and processed collation elements (PCE) generation.
- **Important symbols/config:** `ucol_openElements`/`next`/`previous`/`setText`, helper buffers `RCEBuffer`/`PCEBuffer`, `UCollationPCE::processCE` handling strength/shifted/variable top.
- **Dependencies:** `CollationElementIterator`, `RuleBasedCollator`, ICU memory utils.
- **Integration role:** Low-level iteration API used by advanced collation consumers (tokenization, custom match logic, diagnostics).
- **Risks/study notes:** Manual growable buffers and reverse-iteration buffering are error-prone areas; processed-CE logic has comments noting known complexity/limitations around continuations.

### `sources/gaming/wine/libs/icui18n/ucsdet.cpp`
- **Purpose:** C API wrapper for charset detection (`CharsetDetector`/`CharsetMatch`).
- **Important symbols/config:** `ucsdet_open/close`, `setText`, `detect/detectAll`, confidence/name/language accessors, input filter toggles, detectable-charset controls.
- **Dependencies:** Charset detector engines (`csrsbcs`, `csrmbcs`, `csrutf8`, `csrucode`, `csr2022`) and core detector classes.
- **Integration role:** ABI layer exposing ICU charset detection to C consumers.
- **Risks/study notes:** Thin wrappers assume valid object lifetimes and pointer types; null checks are inconsistent across functions, so caller-side validation is important.

