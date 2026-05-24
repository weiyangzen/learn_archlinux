# Research: sources/gaming/wine/libs/icucommon/localeprioritylist.cpp

Source group: `group-020060-37afa03a51d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/localematcher.cpp`
- **Purpose:** Implements ICU `LocaleMatcher` core (builder, matching, result resolution) and C API adapters `uloc_acceptLanguage()` / `uloc_acceptLanguageFromHTTP()`.
- **Important symbols/config:** `LocaleMatcher::Builder`, `LocaleMatcher::Result`, `LocaleLsrIterator`, `getBestSuppIndex()`, `ULocMatchLifetime`, threshold/demotion/favor/direction knobs, `makeResolvedLocale()` merge behavior.
- **Dependencies:** `XLikelySubtags` (maximize to LSR), `LocaleDistance` (distance scoring), `LocalePriorityList` (Accept-Language parsing), ICU hash/vector/memory utilities.
- **Integration role:** Central locale negotiation path used by higher-level language fallback and HTTP Accept-Language handling.
- **Risks:** Heavy manual ownership transfer (raw pointers + move ops); subtle threshold/demotion interactions can change match ordering; duplicate supported LSRs are intentionally retained (space overhead, possible debugging confusion).
- **Study notes:** Trace with inputs containing duplicates, variants/extensions, and multiple desired locales to verify demotion and exact-match fast path behavior.

### `sources/gaming/wine/libs/icucommon/localeprioritylist.cpp`
- **Purpose:** Parses locale priority strings (HTTP-style) into weighted locale entries, deduplicates, and sorts by weight.
- **Important symbols/config:** `LocaleAndWeight`, `WEIGHT_ONE=1000`, `parseWeight()`, `add()`, `sort()`, hash map keyed by `Locale`.
- **Dependencies:** ICU `Locale`, `UHashtable`, `MaybeStackArray`, `uprv_sortArray`.
- **Integration role:** Feeds ordered desired/supported locale lists to matcher APIs.
- **Risks:** Lenient parser accepts non-strict whitespace/fraction forms; duplicates are tombstoned then re-added (correct but non-obvious); q=0 entries are dropped by design.
- **Study notes:** Validate malformed inputs and duplicate/q=0 behavior against RFC expectations in callers.

### `sources/gaming/wine/libs/icucommon/localeprioritylist.h`
- **Purpose:** Public/internal interface for parsed weighted locale list and iterator semantics.
- **Important symbols/config:** `LocalePriorityList`, `Iterator`, `getLength()` vs `getLengthIncludingRemoved()`, `orphanLocaleAt()`.
- **Dependencies:** ICU `Locale::Iterator` contract and memory ownership conventions.
- **Integration role:** Used by `LocaleMatcher` and Accept-Language entry points.
- **Risks:** Iterator skips removed/null entries, so index semantics differ from raw storage; ownership transfer via `orphanLocaleAt()` must be consumed carefully.
- **Study notes:** Track which callers rely on “including removed” indexing.

### `sources/gaming/wine/libs/icucommon/localsvc.h`
- **Purpose:** Declares optional user-provided local service hook (`uprv_svc_hook`) behind `U_LOCAL_SERVICE_HOOK`.
- **Important symbols/config:** `U_LOCAL_SERVICE_HOOK` compile-time gate, hook signature `(const char* what, UErrorCode*) -> void*`.
- **Dependencies:** Build configuration and service-specific factory types outside this file.
- **Integration role:** Extension seam for embedding/custom service instantiation.
- **Risks:** Untyped `void*` contract shifts safety to callers; ABI/ownership mismatches are easy if hook implementations drift.
- **Study notes:** Find actual hook users to document required `what` keys and lifetime rules.

### `sources/gaming/wine/libs/icucommon/locavailable.cpp`
- **Purpose:** Provides available-locale discovery for C++ (`Locale::getAvailableLocales`) and C (`uloc_*Available*`) APIs.
- **Important symbols/config:** `availableLocaleList`, `gAvailableLocaleNames/counts`, `AvailableLocalesSink`, `AvailableLocalesStringEnumeration`, init-once + cleanup registration.
- **Dependencies:** ICU resource bundles (`res_index` with `InstalledLocales`/`AliasLocales`), `umtx_initOnce`, cleanup framework.
- **Integration role:** Canonical source of “installed/alias/combined” locale name enumeration.
- **Risks:** `uloc_getAvailable()` uses `offset > count` check (not `>=`), which appears off-by-one; global arrays rely on init/cleanup discipline.
- **Study notes:** Confirm off-by-one behavior in runtime/tests and whether callers guard index bounds.

### `sources/gaming/wine/libs/icucommon/locbased.cpp`
- **Purpose:** Implements `LocaleBased` utility for exposing/storing valid/actual locale IDs in service objects.
- **Important symbols/config:** `getLocale()`, `getLocaleID()`, `setLocaleIDs()` overloads.
- **Dependencies:** `ULocDataLocaleType`, ICU string helpers.
- **Integration role:** Shared helper to normalize locale metadata behavior across ICU services.
- **Risks:** Raw char-buffer aliasing; correctness depends on caller-provided buffer size (`ULOC_FULLNAME_CAPACITY`).
- **Study notes:** Locate all wrappers using this helper to verify buffer ownership and lifetime.

### `sources/gaming/wine/libs/icucommon/locbased.h`
- **Purpose:** Declares `LocaleBased` wrapper and macro `U_LOCALE_BASED`.
- **Important symbols/config:** Const and non-const aliasing constructors, accessors/mutators for valid/actual locale IDs.
- **Dependencies:** Service structs embedding locale buffers.
- **Integration role:** Header-level reuse point for legacy service implementations.
- **Risks:** Const-cast constructor (`const char*` to `char*`) can hide mutability hazards.
- **Study notes:** Prefer auditing callsites that pass truly immutable storage.

### `sources/gaming/wine/libs/icucommon/locdispnames.cpp`
- **Purpose:** Implements locale display-name retrieval for C++ `Locale` convenience methods and C `uloc_getDisplay*` APIs.
- **Important symbols/config:** `_getStringOrCopyKey()`, `_getDisplayNameForComponent()`, `uloc_getDisplayName()` pattern/separator composition, script stand-alone fallback, keyword/currency display handling.
- **Dependencies:** ICU resource bundles (`Languages`, `Scripts`, `Countries`, etc.), `uloc_*` parsing helpers, Unicode string termination/preflight conventions.
- **Integration role:** Low-level display-name backend used by locale UI/reporting APIs.
- **Risks:** Complex in-place buffer/preflight/retry logic is error-prone; mixed fallback paths may produce subtle differences by component/data availability.
- **Study notes:** Test edge locales (empty language, script-only, many keywords, long names) and compare preflight vs write paths.

### `sources/gaming/wine/libs/icucommon/locdistance.cpp`
- **Purpose:** Implements distance scoring engine used by `LocaleMatcher`, backed by prebuilt trie + partition data.
- **Important symbols/config:** Distance bit flags, singleton init/cleanup, `getBestIndexAndDistance()`, `getDesSuppScriptDistance()`, `getRegionPartitionsDistance()`, paradigm LSR handling.
- **Dependencies:** `XLikelySubtags` distance data blobs, `BytesTrie`, `LSR`, matcher direction/favor enums.
- **Integration role:** Core algorithmic scorer for language/script/region matching and tie-breaking.
- **Risks:** Dense bit-packed logic and threshold arithmetic are fragile to changes; assumptions validated only in debug asserts; two-way direction checks can be costlier.
- **Study notes:** Instrument with representative supported sets to inspect tie-breakers and threshold clipping.

### `sources/gaming/wine/libs/icucommon/locdistance.h`
- **Purpose:** Declares `LocaleDistance` API/constants and distance/index packing helpers.
- **Important symbols/config:** `DISTANCE_SHIFT`, `INDEX_SHIFT`, `DISTANCE_MASK`, `shiftDistance()/getIndex()/getDistanceFloor()`, `isParadigmLSR()`.
- **Dependencies:** `LSR`, `BytesTrie`, `LocaleMatcher` enums, likely-subtag data structures.
- **Integration role:** Contract layer between matcher and distance implementation.
- **Risks:** Packed return value protocol is non-obvious; misuse of bit extraction can silently corrupt matching decisions.
- **Study notes:** Keep a quick-reference for index/distance packing when debugging matcher outputs.

### `sources/gaming/wine/libs/icucommon/locdspnm.cpp`
- **Purpose:** Implements object-oriented `LocaleDisplayNames` (`LocaleDisplayNamesImpl`) and C wrappers `uldn_*`.
- **Important symbols/config:** `ICUDataTable`, `LocaleDisplayNamesImpl::initialize()`, context handling (`UDialectHandling`, capitalization, length, substitute), `appendWithSep()`, `localeDisplayName()` assembly logic.
- **Dependencies:** ICU lang/region resources, `SimpleFormatter`, `BreakIterator`, currency names, keyword APIs.
- **Integration role:** Higher-level display-name service with richer context controls than `uloc_getDisplay*`.
- **Risks:** Many fallback/context branches; capitalization path uses shared static mutex around break iterator operations; formatting/parens replacement logic can affect locale-specific output nuance.
- **Study notes:** Compare outputs across context combinations (`DIALECT`, `CAPITALIZATION`, `LENGTH`, `SUBSTITUTE`) for regressions.

### `sources/gaming/wine/libs/icucommon/locid.cpp`
- **Purpose:** Core `Locale` implementation: parsing, canonicalization, keyword operations, default-locale management, static locale cache, alias-data driven replacements.
- **Important symbols/config:** `Locale::init()`, `initBaseName()`, move/copy ops, `locale_set_default_internal()`, `AliasData`/`AliasReplacer`, `KNOWN_CANONICALIZED` fast-path table, keyword enumerations, BCP47 conversion helpers.
- **Dependencies:** `ulocimp_*` parsing/canonicalization, ICU metadata aliases (`metadata/alias`), hash tables, init-once and cleanup framework.
- **Integration role:** Foundational locale object behavior consumed by nearly all ICU locale APIs (matching, display names, keyword handling, language tag conversion).
- **Risks:** Very high complexity + manual memory management; canonicalization logic mutates across multiple alias passes; subtle thread-safety boundaries around global default locale and caches.
- **Study notes:** Prioritize auditing `Locale::init()` error paths, alias replacement loops, and default-locale global state interactions under concurrent access.

