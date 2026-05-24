# Research: sources/gaming/wine/libs/icucommon/uniset_closure.cpp

Source group: `group-020080-70fcdf43c9f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icucommon/unames.cpp`
- **Purpose**: Implements ICU character-name services backed by `unames.icu` data: name lookup (`u_charName`), reverse lookup (`u_charFromName`), name enumeration (`u_enumCharNames`), max-name metadata (`uprv_getMaxCharNameLength`), and data swapping (`uchar_swapNames`).
- **Important symbols/configuration**: `UCharNames` offsets (`tokenStringOffset/groupsOffset/groupStringOffset/algNamesOffset`), compressed group model (`GROUP_SHIFT=5`, 32 code points per group), token expansion logic (`expandName`/`compareName`), algorithmic ranges (`AlgorithmicRange` types 0/1), synthetic extended names (`<category-HEX>`), globals `uCharNames`, `gMaxNameLength`, `gNameSet`, and one-time init via `gCharNamesInitOnce`.
- **Dependencies**: ICU data layer (`udata_openChoice`, `udata_getMemory`, cleanup registry), Unicode property APIs (`u_charType`, category constants), threading/init primitives (`umtx_initOnce`, `UInitOnce`), and charset/data-swap infra (`UDataSwapper`, `udata_swap*`).
- **Integration role**: Core backend for Unicode naming functionality used by higher-level ICU APIs and tools; also participates in ICU data build/portability through swap logic.
- **Risks**: Highly stateful compressed parsing with many sentinel values (`-1`, `-2`, `';'`) and duplicated near-identical routines (`expandName` vs `compareName`, `getAlgName`/`findAlgName`, `enumAlgNames`/`findAlgName`) that can drift if patched inconsistently; fixed-size stack buffers (`char[200]`, `upper/lower[120]`) require careful bounds assumptions.
- **Study notes**: Read flow in this order: data load/init → group lookup (`getGroup`) → name expansion → algorithmic naming → public API dispatch. For correctness work, focus on semicolon field-skipping rules, extended-name fallback behavior, and swap-time token permutation logic.

## FILE: `sources/gaming/wine/libs/icucommon/unifiedcache.cpp`
- **Purpose**: Implements thread-safe singleton unified cache with reference-count-aware lifecycle, in-progress placeholders, and incremental eviction.
- **Important symbols/configuration**: globals `gCache`, `gCacheMutex`, `gInProgressValueAddedCond`, `gCacheInitOnce`; eviction knobs `DEFAULT_MAX_UNUSED=1000`, `DEFAULT_PERCENTAGE_OF_IN_USE=100`, `MAX_EVICT_ITERATIONS=10`; sentinel `fNoValue` for “construction in progress / no value”.
- **Dependencies**: ICU hash table (`uhash_*`), ICU cleanup framework (`ucln_cmn`), atomic helpers (`umtx_atomic_inc/dec` via methods), C++ sync (`std::mutex`, `std::condition_variable`), `SharedObject` reference model.
- **Integration role**: Runtime shared-object deduplication/cache for ICU subsystems; coordinates concurrent object creation so one thread builds while others wait.
- **Risks**: Concurrency-sensitive transitions between placeholder and final value; correctness depends on strict lock discipline and matching hard/soft ref updates. Cleanup manually invokes destructors for static-allocated mutex/condvar pointers, so lifecycle assumptions must remain aligned with allocation strategy.
- **Study notes**: Follow `_get()` path: `_poll()` → create object on miss → `_putIfAbsentAndGet()` reconciliation. Then study eviction path (`_computeCountOfItemsToEvict` + `_runEvictionSlice`) and destructor behavior (`flush` then `_flush(true)`).

## FILE: `sources/gaming/wine/libs/icucommon/unifiedcache.h`
- **Purpose**: Declares unified cache API, key abstractions, and contracts for typed cache access with `SharedObject` values.
- **Important symbols/configuration**: `CacheKeyBase` virtual contract (`hashCode`, `clone`, `createObject`, `equals`, `writeDescription`), templates `CacheKey<T>` and `LocaleCacheKey<T>`, and `UnifiedCache` methods (`get`, `getByLocale`, `setEvictionPolicy`, `flush`, stats).
- **Dependencies**: ICU object model (`UObject`), `Locale`, `UnicodeString` utilities, `SharedObject`/`UnifiedCacheBase`, `UHashtable`/`UHashElement`.
- **Integration role**: Type-safe front door for cache consumers; key implementations in ICU modules plug into `createObject()` and reuse cache dedup/refcount semantics.
- **Risks**: API requires callers to honor refcount conventions (`ptr` ownership rules); mutable key metadata (`fCreationStatus`, `fIsPrimary`) is cache-internal and easy to misuse if abstractions are bypassed.
- **Study notes**: Treat header comments as protocol specs. Most bugs here come from violating pre/postconditions around lock ownership and reference counting described on private helpers.

## FILE: `sources/gaming/wine/libs/icucommon/unifilt.cpp`
- **Purpose**: Provides `UnicodeFilter` default matcher behavior and glue from `UnicodeFilter` to `UnicodeMatcher`.
- **Important symbols/configuration**: `UnicodeFilter::matches()` matches one code point forward/backward using `contains()` and surrogate-aware offset movement (`U16_LENGTH`); supports incremental matching (`U_PARTIAL_MATCH`).
- **Dependencies**: `Replaceable`, UTF-16 macros (`utf16.h`), transliteration rule interfaces (`rep.h`, `unifilt.h`).
- **Integration role**: Shared base behavior used by transliteration/matching components that implement filter semantics via `contains()`.
- **Risks**: Direction-sensitive offset arithmetic is subtle; any change can break reverse matching around surrogate pairs.
- **Study notes**: Verify behavior for `offset<limit`, `offset>limit`, and `offset==limit` incremental paths with surrogate-pair test cases.

## FILE: `sources/gaming/wine/libs/icucommon/unifunct.cpp`
- **Purpose**: Minimal base implementation for `UnicodeFunctor` RTTI and default null conversions.
- **Important symbols/configuration**: `toMatcher()` and `toReplacer()` return `0` by default; derived classes override as needed.
- **Dependencies**: `unicode/unifunct.h`.
- **Integration role**: Abstract polymorphic root for transliteration functors; safe defaults avoid accidental type assumptions.
- **Risks**: Downstream code must check for null when probing functor capabilities.
- **Study notes**: Small but foundational for dynamic dispatch in transliteration framework.

## FILE: `sources/gaming/wine/libs/icucommon/uniquecharstr.h`
- **Purpose**: Stack-friendly deduplicating store for invariant `char*` strings derived from UTF-16 sources, returning stable integer offsets.
- **Important symbols/configuration**: `UniqueCharStrings::add()` deduplicates by UTF-16 pointer key in `UHashtable`, appends NUL-separated content into `CharString`, `freeze()` gates mutation, `get()` resolves stored offset to `char*`.
- **Dependencies**: `CharString`, ICU hash APIs (`uhash_init/geti/puti/close`), `UnicodeString`, error codes/asserts.
- **Integration role**: Utility for resource-building/serialization paths where many repeated strings should share storage.
- **Risks**: Dedup key is pointer identity for UTF-16 buffers, not full-content canonicalization at insertion-time; caller must ensure source buffer stability/lifetime and exact NUL termination assumptions.
- **Study notes**: Lifecycle is intentional: add → freeze → get/orphan. Misordering (e.g., add after freeze) returns `U_NO_WRITE_PERMISSION`.

## FILE: `sources/gaming/wine/libs/icucommon/uniset.cpp`
- **Purpose**: Main `UnicodeSet` implementation for code point ranges + optional multichar strings, including set algebra, matching, spans, serialization, and pattern generation.
- **Important symbols/configuration**: inversion-list representation with sentinel `UNICODESET_HIGH` (`0x110000`), mutable arrays `list/buffer`, optional `strings` vector, frozen-time accelerators (`BMPSet`, `UnicodeSetStringSpan`), and bogus/frozen state handling.
- **Dependencies**: broad ICU text stack (`UnicodeString`, UTF-8/UTF-16 helpers, pattern utilities, vectors, memory utilities), plus span optimizers (`bmpset.h`, `unisetspan.h`).
- **Integration role**: Core primitive used across transliteration, regex-like matching, property parsing outputs, and segmentation logic.
- **Risks**: Many in-place range operations (`add/retain/exclusiveOr`) rely on strict invariants and sentinel correctness; frozen/bogus guards prevent mutation but can hide upstream misuse if ignored.
- **Study notes**: Learn internal model first (`findCodePoint`, inversion-list parity), then algebra methods, then freeze-time optimization paths. Test both code-point-only and string-containing sets because behavior/perf paths diverge.

## FILE: `sources/gaming/wine/libs/icucommon/uniset_closure.cpp`
- **Purpose**: Adds case-closure/case-mapping expansion and pattern-constructor overloads that hook closure behavior during parsing.
- **Important symbols/configuration**: `UnicodeSet::closeOver()` supports `USET_CASE_INSENSITIVE` and `USET_ADD_CASE_MAPPINGS`; uses `ucase_*` full mappings and optional `BreakIterator` for titlecasing strings.
- **Dependencies**: case APIs (`ucase.h`), `BreakIterator`/`Locale`, `RuleCharacterIterator` parsing path, and `USetAdder` callbacks.
- **Integration role**: Enables `[...]/i`-style semantic expansion for UnicodeSet parsing/processing without burdening base `uniset.cpp` with extra dependencies.
- **Risks**: Case closure can significantly increase set/string cardinality; behavior differs depending on build option `UCONFIG_NO_BREAK_ITERATION`.
- **Study notes**: Distinguish “full closure” vs “add case mappings only”; they intentionally produce different results for special cases (e.g., long s / Kelvin-like cases).

## FILE: `sources/gaming/wine/libs/icucommon/uniset_props.cpp`
- **Purpose**: Implements Unicode property-aware `UnicodeSet` parsing and application (`[:...:]`, `\p{...}`, `\P{...}`, `\N{...}`), plus property-filter scanning and cached helper sets.
- **Important symbols/configuration**: special aliases (`ANY`, `ASCII`, `Assigned`), singleton cached set `uni32Singleton` (`[:age=3.2:]`), parser entrypoints (`applyPatternIgnoreSpace`, `applyPropertyPattern`), and filter dispatch (`applyIntPropertyValue`, `applyPropertyAlias`).
- **Dependencies**: Unicode property APIs (`u_getPropertyEnum`, `u_getPropertyValueEnum`, `u_getBinaryPropertySet`, `u_charFromName`, `u_charAge`, `uscript_hasScript`), parser machinery (`RuleCharacterIterator`), and property metadata infra (`CharacterProperties`, `propname`, `normalizer2impl`).
- **Integration role**: Property grammar engine that feeds/extends `UnicodeSet` used throughout ICU rule parsing and text processing.
- **Risks**: Complex grammar/state machine with recursion depth limit (`MAX_DEPTH=100`); subtle differences between code-point complement and full-set semantics (notably strings are removed on complement in property contexts).
- **Study notes**: Trace parse pipeline as: detect pattern flavor → parse prop/value/inversion → map aliases to `UProperty`/value → populate via filter or prebuilt property set. Pay attention to loose-name munging for `na` and `age` handling.

