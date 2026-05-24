# Research: sources/gaming/wine/libs/icucommon/static_unicode_sets.cpp

Source group: `group-020067-935bc6e3f190`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/serv.h`
- Purpose: Core ICU service framework API (`ICUService`, keys, factories, listeners, visibility/display-name queries, registration lifecycle).
- Important symbols/config: `UCONFIG_NO_SERVICE` gates stubs vs full API; `ICUServiceKey` fallback/descriptor model; `ICUServiceFactory` abstract creation contract; `SimpleFactory`; `ServiceListener`; `ICUService` caches (`serviceCache`, `idCache`, `dnCache`) and timestamp for fail-fast behavior.
- Dependencies: ICU core types (`UnicodeString`, `Locale`, `UErrorCode`, `UObject`), internal `Hashtable`, `UVector`, notifier API.
- Integration role: Base abstraction used by locale-aware service layer (`ICULocaleService`) and concrete factories; enables plugin-like registration/override ordering.
- Risks: Ownership-heavy API (adoption/deletion of factories/instances), clone contract is mandatory (`cloneInstance` pure virtual), cache/listener consistency depends on correct reset/clear paths.
- Study notes: Read alongside `servloc.h` + `servls.cpp` to see concrete key/fallback behavior and registration call paths.

### `sources/gaming/wine/libs/icucommon/servlk.cpp`
- Purpose: Implements `LocaleKey` behavior for locale canonicalization, descriptors, and fallback chain.
- Important symbols/config: `LocaleKey::createWithCanonicalFallback`, `_kind`, `_primaryID`, `_fallbackID`, `_currentID`; fallback strips trailing `_` segments then switches to fallback locale then empty then bogus.
- Dependencies: `servloc.h`, `LocaleUtility`, `ICUServiceKey` base.
- Integration role: Runtime key used by locale services/factories to drive matching and progressive fallback.
- Risks: Assumes underscore-delimited locale fallback semantics; direct cast patterns in callers require key type correctness.
- Study notes: Verify `isFallbackOf()` prefix logic when auditing locale matching edge cases.

### `sources/gaming/wine/libs/icucommon/servlkf.cpp`
- Purpose: Base implementation of locale-aware factory (`LocaleKeyFactory`) with supported-ID filtering and display-name behavior.
- Important symbols/config: `_coverage` bit semantics (`VISIBLE` vs `INVISIBLE`), `create()` dispatch to `handleCreate()`, `handlesKey()` via `getSupportedIDs()`.
- Dependencies: `servloc.h`, `Hashtable`, `LocaleUtility`.
- Integration role: Reusable superclass for concrete factories (`SimpleLocaleKeyFactory`, `ICUResourceBundleFactory`).
- Risks: C-style cast to `LocaleKey` in `create()` assumes valid key subtype; default `getSupportedIDs()` returns null (subclasses must implement).
- Study notes: Coverage flag affects both visibility map and display-name availability.

### `sources/gaming/wine/libs/icucommon/servloc.h`
- Purpose: Locale-specialized service layer declarations (`LocaleKey`, locale factories, `ICULocaleService`).
- Important symbols/config: `LocaleKey::KIND_ANY`; `LocaleKeyFactory` coverage enum; `SimpleLocaleKeyFactory`; `ICUResourceBundleFactory`; `ICULocaleService` overloads and fallback-locale validation.
- Dependencies: `serv.h`, `locutil.h`, ICU locale/string classes.
- Integration role: Primary typed API wrapping generic service framework for locale-based lookups.
- Risks: Overload complexity (UnicodeString vs Locale) can create ambiguity; fallback behavior tied to default locale updates.
- Study notes: Pair with `servls.cpp`, `servslkf.cpp`, `servrbf.cpp` for actual behavior.

### `sources/gaming/wine/libs/icucommon/servls.cpp`
- Purpose: Implements `ICULocaleService` operations (locale-based get/register, locale enumeration, fallback-locale cache invalidation).
- Important symbols/config: `get(locale, kind, actualReturn, status)`, `registerInstance(...)` overload chain, `ServiceEnumeration` with timestamp sync checks (`U_ENUM_OUT_OF_SYNC_ERROR`), `validateFallbackLocale()` with static mutex.
- Dependencies: `servloc.h`, `LocaleUtility`, `UVector`, `StringEnumeration`.
- Integration role: Concrete service endpoint used by ICU components expecting locale-driven object resolution.
- Risks: Enumeration snapshots can go stale; fallback locale updates clear only service cache, so correctness depends on cache partitioning assumptions.
- Study notes: Review timestamp semantics with `ICUService::getTimestamp()` for concurrent mutation scenarios.

### `sources/gaming/wine/libs/icucommon/servnotf.cpp`
- Purpose: Implements notifier/listener registration and synchronous change notification.
- Important symbols/config: global `notifyLock`; `ICUNotifier::addListener/removeListener/notifyChanged`; duplicate-listener suppression by pointer identity.
- Dependencies: `servnotf.h`, `UVector`, ICU mutex.
- Integration role: Event infrastructure used by `ICUService` to broadcast factory-list changes.
- Risks: `notifyChanged()` executes callbacks under lock and on caller thread; slow/reentrant listeners can block or deadlock.
- Study notes: Match this with `servnotf.h` comments; code is synchronous (not queued-thread model).

### `sources/gaming/wine/libs/icucommon/servnotf.h`
- Purpose: Notification API definitions (`EventListener`, `ICUNotifier`).
- Important symbols/config: `UCONFIG_NO_SERVICE` gating; abstract `acceptsListener()` and `notifyListener()` contracts.
- Dependencies: ICU `UObject`, `UnicodeString`, mutex/vector internals.
- Integration role: Type-erased observer base for service-change signaling.
- Risks: Listener lifetime is external (stored raw pointers); caller must avoid dangling listeners.
- Study notes: Subclasses must implement type-safe filtering/casting correctly to avoid UB.

### `sources/gaming/wine/libs/icucommon/servrbf.cpp`
- Purpose: Implements `ICUResourceBundleFactory`, a locale factory backed by ICU resource bundles.
- Important symbols/config: `_bundleName`, `getSupportedIDs()` via `LocaleUtility::getAvailableLocaleNames`, `handleCreate()` returns `new ResourceBundle(pkg, loc, status)`.
- Dependencies: `servloc.h`, `resbund` APIs.
- Integration role: Standard factory for services driven by locale data in ICU resource packages.
- Risks: Fixed `char pkg[20]` extraction can reject long bundle names (returns null); assumes invariant-char bundle names.
- Study notes: If investigating missing service objects, inspect bundle-name truncation path first.

### `sources/gaming/wine/libs/icucommon/servslkf.cpp`
- Purpose: Implements `SimpleLocaleKeyFactory` for one object bound to one locale/kind.
- Important symbols/config: `_obj` adoption/deletion, `_id`, `_kind`; `create()` matches key kind + currentID then clones via `service->cloneInstance`.
- Dependencies: `servloc.h`, `LocaleUtility`.
- Integration role: Backing factory used by `ICULocaleService::registerInstance`.
- Risks: Correctness depends on `cloneInstance` implementation; failed clone returns null silently.
- Study notes: Visibility behavior mirrors `_coverage` bit in `updateVisibleIDs()`.

### `sources/gaming/wine/libs/icucommon/sharedobject.cpp`
- Purpose: Implements reference-counted shared-object mechanics and cache interaction hooks.
- Important symbols/config: `SharedObject::addRef/removeRef/getRefCount/deleteIfZeroRefCount`; `UnifiedCacheBase::handleUnreferencedObject`.
- Dependencies: `sharedobject.h`, atomic mutex utilities, unified cache interface.
- Integration role: Common ownership primitive for cacheable immutable-ish ICU internals.
- Risks: After `removeRef()` reaches zero on cached objects, object may be deleted asynchronously; any post-call access is unsafe.
- Study notes: Comments document strict lifetime rules; important for debugging UAFs.

### `sources/gaming/wine/libs/icucommon/sharedobject.h`
- Purpose: Declarations for `SharedObject` and `UnifiedCacheBase`.
- Important symbols/config: `softRefCount` (cache-internal), `hardRefCount` (external refs), `cachePtr`; templates `copyOnWrite`, `copyPtr`, `clearPtr`.
- Dependencies: `uobject.h`, atomic primitives.
- Integration role: Shared refcount contract used by unified cache and copy-on-write consumers.
- Risks: `copyOnWrite()` assumes functional copy ctor; misuse with mutable shared state can violate thread-safety expectations.
- Study notes: Distinguish hard vs soft refs when interpreting refcount behavior.

### `sources/gaming/wine/libs/icucommon/simpleformatter.cpp`
- Purpose: Implements lightweight numbered-argument formatter with compiled pattern representation.
- Important symbols/config: `ARG_NUM_LIMIT=0x100`; parser in `applyPatternMinMaxArguments`; `formatAndAppend` vs `formatAndReplace`; apostrophe/brace parsing rules.
- Dependencies: `unicode/simpleformatter.h`, `UnicodeString`, ICU error/status patterns.
- Integration role: Fast alternative to heavier message formatting for simple templates.
- Risks: Strict syntax (no whitespace around arg numbers); aliasing hazards handled but easy to misuse if passing `result` among values incorrectly.
- Study notes: Compiled pattern encodes text segments as length markers above `ARG_NUM_LIMIT`.

### `sources/gaming/wine/libs/icucommon/sources.txt`
- Purpose: Build/source manifest listing ICU common compilation units.
- Important symbols/config: Enumerates `.cpp` translation units including service, locale, Unicode, conversion, trie, cache modules.
- Dependencies: Consumed by build scripts/tooling (not runtime code).
- Integration role: Defines composition of `icucommon` library in this tree.
- Risks: Divergence from actual build system can cause missing-object or stale-source confusion.
- Study notes: Useful map for locating neighboring implementations of headers in this work item.

### `sources/gaming/wine/libs/icucommon/sprpimpl.h`
- Purpose: Internal StringPrep profile structures/constants and helper declarations.
- Important symbols/config: `UCONFIG_NO_IDNA` gate; `_SPREP_DATA_TYPE "spp"`; `UStringPrepType`; profile indexes (`_SPREP_INDEX_*`); `UStringPrepProfile` layout.
- Dependencies: IDNA/StringPrep headers, trie/data swapper, bidi props.
- Integration role: Internal contract for loading/interpreting/swap-processing StringPrep binary data.
- Risks: Tight coupling to binary format/versioned indexes; changes require format compatibility management.
- Study notes: `_SPREP_INDEX_TOP` comment explicitly warns format version implications.

### `sources/gaming/wine/libs/icucommon/static_unicode_sets.cpp`
- Purpose: Initializes and serves shared frozen UnicodeSets used mainly for number parsing.
- Important symbols/config: `gUnicodeSets[UNISETS_KEY_COUNT]`, static empty fallback object, one-time init via `umtx_initOnce`, cleanup registration `ucln_common_registerCleanup`.
- Dependencies: `static_unicode_sets.h`, `UnicodeSet`, resource bundle parsing (`ures_getAllItemsWithFallback`), cleanup infra.
- Integration role: Central cache of parse-lenient/strict symbol sets and derived unions used across formatting/parsing code.
- Risks: Data-loading failure falls back to empty set (safe but behavior-reducing); key-class detection in `ParseDataSink` relies on hardcoded exemplar characters.
- Study notes: Derived sets (`ALL_SEPARATORS`, `DIGITS_OR_*`) are computed post-resource load and frozen.

### `sources/gaming/wine/libs/icucommon/static_unicode_sets.h`
- Purpose: Public internal API for static UnicodeSet retrieval by enum key.
- Important symbols/config: `unisets::Key` enum taxonomy (ignorables, separators, signs, currency, combined sets), `get()`, `chooseFrom()` overloads, `kCurrencyEntries`.
- Dependencies: ICU UnicodeSet/UnicodeString.
- Integration role: Lightweight indirection layer so consumers share one initialized set pool.
- Risks: Enum comments note known typo (`SCRICT_PERIOD`) and semantic coupling between strict/non-strict unions.
- Study notes: API guarantees non-null frozen set, possibly empty on init error.

### `sources/gaming/wine/libs/icucommon/stringpiece.cpp`
- Purpose: Implements `StringPiece` non-owning byte-string slice utilities.
- Important symbols/config: constructors with bounds clamping; `set`, `find`, `compare`, `operator==`, `npos`.
- Dependencies: `unicode/stringpiece.h`, ICU cstring/cmemory helpers.
- Integration role: Common lightweight string-view helper across ICU internals.
- Risks: `find()` is O(N²) naive search and uses manual index/goto logic; non-owning pointer requires caller lifetime discipline.
- Study notes: Equality optimization checks last byte before `memcmp` for common-prefix-heavy strings.

### `sources/gaming/wine/libs/icucommon/stringtriebuilder.cpp`
- Purpose: Core trie-builder engine for compact/faster string trie serialization.
- Important symbols/config: dual build modes (`USTRINGTRIE_BUILD_FAST`/`_SMALL`), node dedup via `uhash` (`hashNode/equalNodes`), branch/linear-match node construction and reverse-write delta encoding.
- Dependencies: `unicode/stringtriebuilder.h`, `uhash`, RTTI (`typeid`), assertions.
- Integration role: Underpins generation of compact lookup automata for ICU string-keyed data structures.
- Risks: Complex recursive/iterative encoding paths are error-prone; dedup correctness depends on `hash` + `operator==` contracts per node type.
- Study notes: Study `markRightEdgesFirst()` + `writeUnlessInsideRightEdge()` interaction to understand offset minimization.

### `sources/gaming/wine/libs/icucommon/uarrsort.cpp`
- Purpose: Internal array sorting utilities with stable insertion sort and unstable quicksort.
- Important symbols/config: `MIN_QSORT=9`; comparator helpers (`uprv_uint16Comparator`, etc.); `uprv_stableBinarySearch`; `uprv_sortArray` dispatcher with `sortStable`.
- Dependencies: `uarrsort.h`, `cmemory.h`, `MaybeStackArray` allocator helper.
- Integration role: Shared low-level sorter for ICU internal containers/data prep.
- Risks: Comparator implementations for signed ints use subtraction (potential overflow semantics for extreme values); quicksort is not stable unless requested.
- Study notes: Stable path uses insertion sort + rightmost-equal insertion point to preserve order.

### `sources/gaming/wine/libs/icucommon/uarrsort.h`
- Purpose: Declarations for internal generic sort/binary-search comparator API.
- Important symbols/config: `UComparator` signature; `uprv_sortArray`; convenience comparators; stable binary search contract (`largest equal index`).
- Dependencies: ICU base types/macros.
- Integration role: C-style interface consumed by ICU internals needing generic sortable buffers.
- Risks: Raw `void*` + `itemSize` interface is type-unsafe; caller must provide correct comparator and element sizing.
- Study notes: Error handling is fully `UErrorCode`-based and must be pre-checked by callers.

### `sources/gaming/wine/libs/icucommon/uassert.h`
- Purpose: ICU assertion/unreachable macro definitions with debug/release behavior.
- Important symbols/config: `U_ASSERT`, `UPRV_UNREACHABLE_ASSERT`, `UPRV_UNREACHABLE_EXIT`, customizable via predefines.
- Dependencies: `unicode/utypes.h`, `<assert.h>` (debug), `<stdlib.h>` (`abort`).
- Integration role: Central defensive-check macro layer used across common code.
- Risks: In non-debug C++ builds `U_ASSERT` compiles to no-op, so runtime guarantees rely on explicit checks.
- Study notes: Distinguishes “assert in debug” unreachable vs “always abort” unreachable paths.

