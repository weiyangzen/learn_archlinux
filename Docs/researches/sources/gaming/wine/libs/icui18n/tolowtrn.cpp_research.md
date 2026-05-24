# Research: sources/gaming/wine/libs/icui18n/tolowtrn.cpp

Source group: `group-020121-33491c999fc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icui18n/taiwncal.cpp`
- Purpose: Implements ICU `TaiwanCalendar` (ROC/Minguo) as a `GregorianCalendar` variant where year/era mapping differs.
- Important symbols/configuration: `kTaiwanEraStart=1911`, `kGregorianEpoch=1970`, eras `MINGUO`/`BEFORE_MINGUO`; compiled only under `!UCONFIG_NO_FORMATTING`.
- Dependencies: `gregocal.h`, `Calendar` field APIs (`internalGet`, `internalSet`, `newerField`), `umtx_initOnce` for lazy static init.
- Integration role: Provides calendar type `"roc"` and conversion between Gregorian extended year and ROC era/year; used by locale/calendar services (`@calendar=roc`).
- Risks: Era boundary math is subtle (no year 0 in era fields); default century start is runtime-derived (`now - 80 years`), making behavior time-dependent across runs.
- Study notes: `handleGetExtendedYear()` and `handleComputeFields()` are the core bidirectional mapping points.

### FILE: `sources/gaming/wine/libs/icui18n/taiwncal.h`
- Purpose: Declares `TaiwanCalendar` API and overrides.
- Important symbols/configuration: `EEras { BEFORE_MINGUO=0, MINGUO=1 }`; overrides for `handleGetExtendedYear`, `handleComputeFields`, `handleGetLimit`, default-century methods.
- Dependencies: Inherits `GregorianCalendar`; gated by `!UCONFIG_NO_FORMATTING`.
- Integration role: Public/internal class contract used by ICU calendar factory and polymorphic RTTI.
- Risks: Header comment says “Only one Era” but enum defines two eras; potential confusion for maintainers.
- Study notes: `getType()` is documented as “Taiwan” but implementation returns `"roc"` (CLDR-compatible).

### FILE: `sources/gaming/wine/libs/icui18n/timezone.cpp`
- Purpose: Core ICU `TimeZone` runtime: system/default zone creation, Olson resource loading, enumeration, display names, canonicalization, and Windows mapping.
- Important symbols/configuration: resource keys `zoneinfo64`, `Names/Zones/Rules/Regions/TZVersion`; static zones `GMT` and `Etc/Unknown`; custom ID limits `hh<=23, mm/ss<=59`; compile gates `!UCONFIG_NO_FORMATTING`, `U_PLATFORM_USES_ONLY_WIN32_API`.
- Dependencies: `OlsonTimeZone`, `SimpleTimeZone`, `ZoneMeta`, `TimeZoneFormat`, `TimeZoneNames`, resource bundle APIs (`ures_*`), platform tz hooks (`uprv_tzset`, `uprv_tzname`, `uprv_timezone`), ICU mutex/init-once/cleanup infra.
- Integration role: Backbone for all timezone resolution and formatting in i18n stack; bridges OS tz info + ICU tz database + CLDR metadata.
- Risks: Heavy global mutable state with multiple init-once paths; performance hotspots (`createSystemTimeZone` in enumeration-by-offset loop); binary-search assumes sorted `Names`; subtle fallback behaviors for unknown/ambiguous host IDs.
- Study notes: Key flows are `createTimeZone()`, `detectHostTimeZone()`, `initMap()` for zone type filters, and `getDisplayName()` style fallback logic.

### FILE: `sources/gaming/wine/libs/icui18n/titletrn.cpp`
- Purpose: Implements `Any-Title` transliterator (titlecase words, lowercase subsequent cased chars).
- Important symbols/configuration: `setMaximumContextLength(2)` for contractions like “can’t”; incremental handling via `UCaseContext`; compiled under `!UCONFIG_NO_TRANSLITERATION`.
- Dependencies: `CaseMapTransliterator`, `ucase_toFullTitle`, `ucase_toFullLower`, `ucase_getTypeOrIgnorable`.
- Integration role: One of built-in transliterators registered by transliteration registry.
- Risks: TODO notes acknowledge heuristic word detection (no real break iterator); uses `UCASE_LOC_ROOT` (not locale-tailored titlecasing).
- Study notes: Mode switch (`doTitle`) is driven by cased/uncased/case-ignorable transitions.

### FILE: `sources/gaming/wine/libs/icui18n/titletrn.h`
- Purpose: Declares `TitlecaseTransliterator`.
- Important symbols/configuration: `clone()`, RTTI hooks, `handleTransliterate()` override; private copy-assignment disabled.
- Dependencies: `CaseMapTransliterator` from `casetrn.h`, transliteration core headers.
- Integration role: Type contract used by registration and polymorphic transliterator APIs.
- Risks: Locale parameter mentioned in comments but constructor is parameterless (doc drift).
- Study notes: Behavior specifics are in `.cpp`; header mainly establishes lifecycle/RTTI interface.

### FILE: `sources/gaming/wine/libs/icui18n/tmunit.cpp`
- Purpose: Implements immutable `TimeUnit` (year/month/day/week/hour/minute/second) as `MeasureUnit` subclass.
- Important symbols/configuration: `createInstance()` validates `UTimeUnitFields`; maps enum to unit identifier strings via `initTime()`.
- Dependencies: `MeasureUnit` ownership model and ICU error propagation.
- Integration role: Unit object used by `TimeUnitAmount` and `TimeUnitFormat`.
- Risks: Non-singleton design can cause allocation churn for large volumes of repeated same unit objects.
- Study notes: Big comment documents why singleton optimization was intentionally avoided for API compatibility.

### FILE: `sources/gaming/wine/libs/icui18n/tmutamt.cpp`
- Purpose: Implements `TimeUnitAmount` (`Measure` + numeric quantity + `TimeUnit`).
- Important symbols/configuration: Constructors accept `Formattable` or `double` + `UTimeUnitFields`; unit created with `TimeUnit::createInstance`.
- Dependencies: `Measure` ownership/adoption semantics.
- Integration role: Data carrier for formatting/parsing duration-like unit amounts.
- Risks: `getTimeUnit()` uses cast from `getUnit()`; assumes invariant that unit is always `TimeUnit`.
- Study notes: Equality and cloning are delegated to `Measure`.

### FILE: `sources/gaming/wine/libs/icui18n/tmutfmt.cpp`
- Purpose: Implements `TimeUnitFormat` for localized formatting/parsing of unit amounts with plural/style handling.
- Important symbols/configuration: styles `UTMUTFMT_FULL_STYLE`/`ABBREVIATED_STYLE`; resource keys `units`, `unitsShort`, `duration`; fallback defaults like `"{0} h"`.
- Dependencies: `MeasureFormat`, `PluralRules`, `MessageFormat`, ICU resource fallback APIs, custom `Hashtable` ownership logic.
- Integration role: Converts between text and `TimeUnitAmount` for locale-sensitive unit strings.
- Risks: Parsing is exhaustive/expensive (iterates units × plural counts × styles); manual memory management for `MessageFormat**` arrays is error-prone; several TODO/error-path comments indicate historical fragility.
- Study notes: Data structure is `fTimeUnitToCountToPatterns[unit] -> {pluralCount -> [full,short]}`; `checkConsistency()` synthesizes missing patterns via locale-chain + `"other"` + hardcoded fallback.

### FILE: `sources/gaming/wine/libs/icui18n/tolowtrn.cpp`
- Purpose: Implements `Any-Lower` transliterator wrapper.
- Important symbols/configuration: `CaseMapTransliterator("Any-Lower", ucase_toFullLower)`; transliteration build gate `!UCONFIG_NO_TRANSLITERATION`.
- Dependencies: Unicode case mapping internals and transliteration base class.
- Integration role: Built-in transliterator prototype registered at transliterator startup.
- Risks: No additional locale tailoring in this wrapper beyond what underlying case map function/context supports.
- Study notes: Minimal class; behavior mostly inherited from `CaseMapTransliterator`.

### FILE: `sources/gaming/wine/libs/icui18n/tolowtrn.h`
- Purpose: Declares `LowercaseTransliterator`.
- Important symbols/configuration: clone/RTTI methods; copy-assignment private.
- Dependencies: `casetrn.h`, transliterator framework.
- Integration role: Exposes type for registry and polymorphic use.
- Risks: Header comments mention locale parameter not present in constructor (stale docs).
- Study notes: Interface-only; logic is in `.cpp`/base class.

### FILE: `sources/gaming/wine/libs/icui18n/toupptrn.cpp`
- Purpose: Implements `Any-Upper` transliterator wrapper.
- Important symbols/configuration: `CaseMapTransliterator("Any-Upper", ucase_toFullUpper)`.
- Dependencies: Unicode case mapping core + transliteration base.
- Integration role: Built-in uppercase transform registered in transliterator registry.
- Risks: Same wrapper-level limitation as lowercase variant; relies on base/context semantics.
- Study notes: Small adapter class; clone/copy semantics mirror other case transliterators.

### FILE: `sources/gaming/wine/libs/icui18n/toupptrn.h`
- Purpose: Declares `UppercaseTransliterator`.
- Important symbols/configuration: clone/RTTI APIs; private assignment operator.
- Dependencies: transliteration and case-map base headers.
- Integration role: Registration/type declaration counterpart to `toupptrn.cpp`.
- Risks: Constructor docs mention locale arg but signature has none.
- Study notes: Pure declaration; runtime behavior comes from base class and `.cpp`.

### FILE: `sources/gaming/wine/libs/icui18n/translit.cpp`
- Purpose: Main `Transliterator` framework implementation: API entrypoints, filtering/rollback engine, instance creation, display names, and global registry initialization.
- Important symbols/configuration: separators `-`, `;`, `/`; registry singleton+mutex; compile gates `!UCONFIG_NO_TRANSLITERATION` and optional `!UCONFIG_NO_BREAK_ITERATION`.
- Dependencies: parser/registry (`tridpars`, `transreg`), rule engine (`rbt*`), compound/null transliterators, resource bundles, Unicode sets/filters, mutex and cleanup infra.
- Integration role: Central orchestration layer used by all transliterator subclasses and user-facing creation APIs.
- Risks: Complex incremental rollback path in `filteredTransliterate()` is correctness-sensitive; several TODOs note error-handling gaps/leak risks; global registry lifecycle affects all transliterator instances.
- Study notes: Critical paths are `createInstance()` (compound ID parsing + instantiation), `createBasicInstance()` (alias/reget loop), and `initializeRegistry()` (loads rule IDs + registers built-ins/special inverses).

### FILE: `sources/gaming/wine/libs/icui18n/transreg.cpp`
- Purpose: Implements internal transliterator registry data model and lookup/instantiation pipeline.
- Important symbols/configuration: `TransliteratorAlias` types (`SIMPLE`, `COMPOUND`, `RULES`), `TransliteratorEntry` tagged union, fallback constants (`ANY`, variant bitmask limits).
- Dependencies: `TransliteratorParser`, `RuleBasedTransliterator`, `CompoundTransliterator`, `ResourceBundle`, `LocaleUtility`, ICU hash/vector utilities.
- Integration role: Backend for `Transliterator` registry operations (put/get/remove/enumeration/fallback matching).
- Risks: Variant mask limited to 31 variants; multistage alias parsing/reget is intricate; TODO comments indicate potential nullptr/status leak corners.
- Study notes: Lookup order is dynamic exact -> static locale lookup -> fallback across source/target locale/script chain, then no-variant fallbacks.

### FILE: `sources/gaming/wine/libs/icui18n/transreg.h`
- Purpose: Declares transliteration registry internals (`TransliteratorAlias`, `TransliteratorRegistry`).
- Important symbols/configuration: public registry API (`get/reget/put/remove`), available-ID/source-target-variant enumeration APIs, cleanup hook declaration.
- Dependencies: ICU `Hashtable`, `UVector`, transliterator core types and parser types.
- Integration role: Interface contract used by `translit.cpp` to manage system/user transliterator registrations.
- Risks: API requires strict call ordering for rule-based aliases (`get` -> `alias.parse` outside mutex -> `reget` inside mutex); misuse can deadlock/corrupt flow.
- Study notes: Header documentation is valuable for understanding mutex/ownership expectations and why alias indirection exists.

