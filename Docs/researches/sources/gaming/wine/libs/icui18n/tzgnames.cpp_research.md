# Research: sources/gaming/wine/libs/icui18n/tzgnames.cpp

Source group: `group-020122-d180dc337af5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/tridpars.cpp`
- Purpose: Implements ICU transliterator ID parsing and instantiation (`filter`, `single`, `compound` IDs), plus special-inverse registration (`Any-NFC` <-> `Any-NFD` style behavior).
- Important symbols/config:
  - Delimiters/constants: `ID_DELIM=';'`, `TARGET_SEP='-'`, `VARIANT_SEP='/'`, `ANY`, `ANY-Null`.
  - Direction handling: `FORWARD`/`REVERSE` (`UTRANS_FORWARD`/`UTRANS_REVERSE`).
  - Global special inverse cache: `SPECIAL_INVERSES`, `gSpecialInversesInitOnce`, `LOCK`.
- Dependencies:
  - ICU core types (`UnicodeString`, `UnicodeSet`, `ParsePosition`, `Transliterator`, `UVector`).
  - Utility/parsing helpers (`ICU_Utility::*`), cleanup registration (`ucln_i18n_registerCleanup`), mutex/init-once APIs.
- Integration role: This is the parser/normalizer bridge between textual transliterator IDs and runtime `Transliterator` object chains used by ICU transliteration APIs.
- Risks:
  - Manual memory management is pervasive (`new/delete`, vector deleters), so error-path leaks/regressions are easy.
  - Parsing is intentionally permissive in some edge forms (e.g., trailing delimiters), which can surprise callers.
  - Reverse/special-inverse behavior depends on global mutable table + locking.
- Study notes:
  - Trace call flow: `parseCompoundID` -> `parseSingleID` -> `parseFilterID` -> `specsToID/specsToSpecialInverse` -> `instantiateList`.
  - Verify cleanup lifecycle (`init`/`cleanup`) when embedded in long-lived host process.

## `sources/gaming/wine/libs/icui18n/tridpars.h`
- Purpose: Public/static interface declaration for transliterator ID parsing utilities; defines `Specs` and `SingleID` data carriers.
- Important symbols/config:
  - API surface: `parseFilterID`, `parseSingleID`, `parseGlobalFilter`, `parseCompoundID`, `instantiateList`, `IDtoSTV`, `STVtoID`, `registerSpecialInverse`, `cleanup`.
  - Compile gate: `#if !UCONFIG_NO_TRANSLITERATION`.
- Dependencies: Forward-declares `Transliterator`, `UnicodeSet`, `UVector`; includes ICU base/string headers.
- Integration role: Contract layer used by transliteration components to parse IDs consistently without exposing parser internals.
- Risks:
  - Comments describe non-null expectations that rely on implementation discipline.
  - Static-only class + global state means hidden coupling across call sites.
- Study notes:
  - Compare header comments against `.cpp` behavior for permissive parsing and reverse/global filter semantics.

## `sources/gaming/wine/libs/icui18n/tzfmt.cpp`
- Purpose: Core implementation of `TimeZoneFormat`: formats/parses time zones across localized GMT, ISO-8601, zone IDs, short IDs, exemplar locations, generic/specific names.
- Important symbols/config:
  - Style parse flag matrix: `STYLE_PARSE_FLAGS`, `ISO_Z_STYLE_FLAG`, `ISO_LOCAL_STYLE_FLAG`.
  - Locale/resource-driven patterns: `gmtFormat`, `gmtZeroFormat`, `hourFormat`; fallback defaults.
  - Offset constraints: `MAX_OFFSET` (<24h), `MAX_OFFSET_HOUR/MINUTE/SECOND`.
  - Global ID tries: `gZoneIdTrie`, `gShortZoneIdTrie` with init-once + cleanup.
- Dependencies:
  - ICU formatting/calendar/timezone stack (`TimeZoneNames`, `TimeZoneGenericNames`, `TZDBTimeZoneNames`, `ZoneMeta`, resource bundles).
  - `TextTrieMap` for ID lookup; mutex/init-once/cleanup infra.
- Integration role: Main engine used by ICU date/time formatting/parsing when timezone text/offset interpretation is required.
- Risks:
  - Complexity/ambiguity in parse fallback chain; longest-match heuristics can produce non-obvious picks.
  - Heavy lazy-initialization and global/shared caches; lock contention possible.
  - Noted TODOs: thread-safety caveat in cloning generic names; parser long/short GMT distinction intentionally loose.
- Study notes:
  - Focus on parse pipeline order (`parse`): requested style -> fallback styles -> optional `ALL_STYLES`.
  - Review pattern parsing (`parseOffsetPattern`) and abutting-digit handling (`fAbuttingOffsetHoursAndMinutes`) for locale-specific bugs.

## `sources/gaming/wine/libs/icui18n/tzgnames.cpp`
- Purpose: Implements runtime-generated generic timezone naming (`location`, `long`, `short`) with caching and trie-backed matching.
- Important symbols/config:
  - Core class: `TZGNCore` (locale-specific data, maps, trie, formatters).
  - Cache structs/keys: `PartialLocationKey`, `TZGNCoreRef`, global cache with refcount+sweep.
  - Patterns: `regionFormat`, `fallbackFormat` from `zoneStrings`.
- Dependencies:
  - `TimeZoneNames` data source, `ZoneMeta`, `LocaleDisplayNames`, multiple ICU timezone impls (`Olson`, `Simple`, `RuleBased`, `VTimeZone`) for DST logic.
  - `TextTrieMap`, `UHashtable`, mutex/cleanup utilities.
- Integration role: Supplies generic name generation/matching used by `TimeZoneFormat` (`getTimeZoneGenericNames`, `findBestMatch`).
- Risks:
  - Expensive fallback path can load all zone names into trie (`fGNamesTrieFullyLoaded`) under lock.
  - Pointer-identity keying for pooled IDs assumes stable canonical pointer pools.
  - DST heuristic window (`kDstCheckRange` 184 days) may still hit edge cases near transitions.
- Study notes:
  - Key algorithm to review: `formatGenericNonLocationName` (standard-vs-generic decision, golden-zone comparison).
  - Matching behavior: combine `TimeZoneNames` matches + local trie matches; conflict workaround for standard/location collisions.

## `sources/gaming/wine/libs/icui18n/tzgnames.h`
- Purpose: Public declaration for `TimeZoneGenericNames` and `UTimeZoneGenericNameType`.
- Important symbols/config:
  - Name types: `UTZGNM_LOCATION`, `UTZGNM_LONG`, `UTZGNM_SHORT`.
  - API: `createInstance`, `clone`, `getDisplayName`, `getGenericLocationName`, `findBestMatch`.
  - Compile gate: `#if !UCONFIG_NO_FORMATTING`.
- Dependencies: ICU locale/string/timezone naming headers.
- Integration role: Consumer-facing interface used by formatter/parser layers needing generic timezone names.
- Risks:
  - Hidden global cache semantics are not visible here; callers may assume cheap instance creation/cloning.
- Study notes:
  - Pair with `tzgnames.cpp` to understand lifecycle and thread/contention implications behind simple API.

## `sources/gaming/wine/libs/icui18n/tznames.cpp`
- Purpose: Implements `TimeZoneNames` factory/delegation and shared cache (`TimeZoneNamesDelegate` over `TimeZoneNamesImpl`), plus match collection utilities.
- Important symbols/config:
  - Global cache: `gTimeZoneNamesCache`, refcount, sweep interval/expiration.
  - Factory methods: `createInstance` (delegate/cache), `createTZDBInstance` (direct TZDB names).
  - Match container: `TimeZoneNames::MatchInfoCollection`.
- Dependencies:
  - Internal impls (`tznames_impl.h`), hash/mutex/cleanup infra, ICU locale/string/time utilities.
- Integration role: Base timezone-name provider used by `TimeZoneFormat` and `TimeZoneGenericNames`.
- Risks:
  - Shared mutable cache with manual refcounting; correctness depends on lock discipline.
  - Dynamic cast in equality and delegate indirection can obscure concrete behavior/perf.
- Study notes:
  - Follow object ownership: delegate lifetime decrements cache refcount; cache sweeper evicts unreferenced stale entries.
  - Compare default base implementations vs overridden impl in `tznames_impl.cpp` for performance-sensitive paths.

