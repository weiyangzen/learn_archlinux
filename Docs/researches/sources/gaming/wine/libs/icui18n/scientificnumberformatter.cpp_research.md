# Research: sources/gaming/wine/libs/icui18n/scientificnumberformatter.cpp

Source group: `group-020119-8416932e0cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/rulebasedcollator.cpp`
- **Purpose:** Main ICU `RuleBasedCollator` implementation: locale/rule-based collation comparison, sort key generation, collation key APIs, and attribute/reordering control.
- **Important symbols/configuration:** `RuleBasedCollator`, `CollationKeyByteSink`, `FixedSortKeyByteSink`, `doCompare()` (UTF-16/UTF-8/UCharIterator variants), `setAttribute()`, `setReorderCodes()`, `setVariableTop()`, `internalNextSortKeyPart()`, `UCONFIG_NO_COLLATION` guard.
- **Dependencies:** Heavy use of ICU collation internals (`CollationData`, `CollationSettings`, `CollationCompare`, `CollationFastLatin`, iterator variants, `Normalizer2Impl`), locale APIs, Unicode set/string utilities, shared-object refcounting.
- **Integration role:** Central execution path for all high-level collation operations in i18n; bridges user-facing `Collator` APIs to low-level CE iteration, normalization, and sort-key encoding.
- **Risks:** Very high algorithmic complexity; correctness depends on FCD/NFD transitions, unsafe-backward prefix rollback, and fast-path bailout behavior. Manual buffer growth and shared-object lifecycle must stay consistent.
- **Study notes:** Start with `doCompare()` flow (prefix -> fast Latin -> iterator compare -> identical level), then attribute mutation (`copyOnWrite`), then sort key path (`writeSortKey`, identical level, chunked key parts).

## `sources/gaming/wine/libs/icui18n/scientificnumberformatter.cpp`
- **Purpose:** Post-processes scientific number formatting into either superscript exponent style or markup-wrapped exponent style.
- **Important symbols/configuration:** `ScientificNumberFormatter`, nested `SuperscriptStyle`/`MarkupStyle`, `createSuperscriptInstance()`, `createMarkupInstance()`, `getPreExponent()`, superscript digit/sign tables.
- **Dependencies:** `DecimalFormat`, `DecimalFormatSymbols`, `FieldPositionIterator`, UnicodeSet helpers for localized plus/minus detection, UTF-16 char iteration.
- **Integration role:** Wraps locale scientific formatting output and transforms exponent fragments by field boundaries without reimplementing numeric formatting.
- **Risks:** Assumes exponent field content is digit/sign parsable; invalid chars raise `U_INVALID_CHAR_FOUND`. Relies on field tagging fidelity from `DecimalFormat`.
- **Study notes:** Read style `format()` methods first; they are the behavioral core. `createInstance()` is mostly ownership/clone plumbing.

## `sources/gaming/wine/libs/icui18n/scriptset.cpp`
- **Purpose:** Bitset-backed script membership utility (`UScriptCode` sets) with set algebra, parsing/display, hashing, and script-extension loading.
- **Important symbols/configuration:** `ScriptSet::bits[]`, `SCRIPT_LIMIT`, `set/test/reset`, `Union/intersect/intersects/contains`, `countMembers`, `nextSetBit`, `parseScripts`, `setScriptExtensions`, exported `uhash_*ScriptSet`.
- **Dependencies:** `uscript_*`, `u_getPropertyValueEnum(UCHAR_SCRIPT, ...)`, `MaybeStackArray`, ICU memory helpers.
- **Integration role:** Lightweight core type for spoof/confusable-related script logic and hash-table keys.
- **Risks:** Fixed `SCRIPT_LIMIT` can drift from Unicode script growth; `nextSetBit()` is linear scan; `uhash_compareScriptSet()` returns boolean-cast for nonzero member-count diff (questionable comparator semantics).
- **Study notes:** Validate all status/error paths and hash/comparator contract expectations where used by ICU hash containers.

## `sources/gaming/wine/libs/icui18n/scriptset.h`
- **Purpose:** Public declaration of `ScriptSet` API and C-style hash callbacks.
- **Important symbols/configuration:** `SCRIPT_LIMIT = 224`, set operations, parse/display helpers, `setScriptExtensions`, `uhash_compare/hash/delete/equalsScriptSet`.
- **Dependencies:** `uscript.h`, `uelement.h`, ICU object/memory types.
- **Integration role:** Shared interface used by multiple i18n modules needing compact script set operations.
- **Risks:** Public constant encodes structural size; changing it impacts binary data assumptions called out in comments.
- **Study notes:** Header comments explain design constraint: compatibility with prebuilt binary data drove bitset shape.

## `sources/gaming/wine/libs/icui18n/search.cpp`
- **Purpose:** Base `SearchIterator` state machine for forward/backward text search iteration and attribute handling.
- **Important symbols/configuration:** `USearch` state block (`isOverlap`, `isCanonicalMatch`, `elementComparisonType`, match index/length), traversal APIs (`first/next/previous/...`), text/break iterator setters.
- **Dependencies:** `BreakIterator`, `CharacterIterator`, `UnicodeString`, ICU C memory (`uprv_malloc/free`), conditional on collation + break iteration features.
- **Integration role:** Shared scaffold used by concrete search implementations (via `handleNext/handlePrev`, `setOffset/getOffset` from derived classes).
- **Risks:** Manual heap allocation for `m_search_`; copy/assignment semantics are shallow for some fields (pointer-based state), so lifecycle/aliasing behavior must be understood carefully.
- **Study notes:** Focus on direction-switch logic in `next()/previous()` and reset/match-not-found offset behavior, since subtle iteration bugs usually originate there.

## `sources/gaming/wine/libs/icui18n/selfmt.cpp`
- **Purpose:** Implements ICU `SelectFormat` (`{keyword{message} ... other{...}}`) formatting.
- **Important symbols/configuration:** `SelectFormat::applyPattern`, `format(keyword,...)`, `findSubMessage`, handling of `"other"`, JDK apostrophe mode branch via `MessageImpl`.
- **Dependencies:** `MessagePattern`, `PatternProps`, `MessageImpl`, `Formattable`, standard ICU formatting infrastructure.
- **Integration role:** Select/plural-style message formatting component used by higher-level message formatting flows.
- **Risks:** Keyword must be identifier-like; missing/invalid pattern state gives `U_INVALID_STATE_ERROR`; parsing intentionally unsupported (`parseObject` always errors).
- **Study notes:** `findSubMessage()` is the selection core; it scans selector-message pairs and falls back to `"other"`.

## `sources/gaming/wine/libs/icui18n/selfmtimpl.h`
- **Purpose:** Internal support header with character constant macros used by select/message formatting internals.
- **Important symbols/configuration:** Macro constants for ASCII punctuation/letters (`LOW_*`, `CAP_*`, braces, quotes, digits), formatting guard `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** ICU format/localization headers, `uvector`, `hash`.
- **Integration role:** Legacy shared constant definitions to avoid repeated literals across related source files.
- **Risks:** Macro-heavy style can pollute namespace and reduce type safety; file guard uses `SELFMTIMPL` naming, easy to mismatch in edits.
- **Study notes:** Mostly infrastructure; little runtime behavior here.

## `sources/gaming/wine/libs/icui18n/sharedbreakiterator.cpp`
- **Purpose:** Tiny destructor/constructor implementation for shared break-iterator wrapper.
- **Important symbols/configuration:** `SharedBreakIterator(BreakIterator*)`, destructor `delete ptr`, `!UCONFIG_NO_BREAK_ITERATION`.
- **Dependencies:** `sharedbreakiterator.h`, `BreakIterator`.
- **Integration role:** Implements ownership semantics for shared cached break iterators.
- **Risks:** Assumes unique ownership of adopted pointer; no null checks needed but misuse by callers can double-delete.
- **Study notes:** Behavior is simple; thread-safety guarantees are documented in the header, not enforced here.

## `sources/gaming/wine/libs/icui18n/sharedbreakiterator.h`
- **Purpose:** Declares reference-counted wrapper (`SharedObject`) around mutable `BreakIterator`.
- **Important symbols/configuration:** `get()/operator->/operator*`, deleted copy/assign, explicit comment that callers must serialize access with a mutex.
- **Dependencies:** `sharedobject.h`, forward-declared `BreakIterator`.
- **Integration role:** Cache-friendly container for expensive iterator instances while preserving class-local synchronization policy.
- **Risks:** Concurrency safety is contractual, not intrinsic; exposing wrapper outside controlled class boundaries can violate assumptions.
- **Study notes:** Header comment is critical to correct use; treat this as “shared ownership, externally synchronized mutable object.”

## `sources/gaming/wine/libs/icui18n/sharedcalendar.h`
- **Purpose:** Declares shared wrapper for `Calendar` with locale-cache factory hook.
- **Important symbols/configuration:** `SharedCalendar`, read-only accessors, `LocaleCacheKey<SharedCalendar>::createObject(...)` specialization declaration.
- **Dependencies:** `sharedobject.h`, `unifiedcache.h`, `Calendar` forward declaration.
- **Integration role:** Enables cached per-locale calendar reuse in ICU’s unified cache framework.
- **Risks:** Ownership/lifetime depends on cache correctness; header only declares behavior, implementation details live elsewhere.
- **Study notes:** Pair this with corresponding `.cpp` specialization to understand construction policy and cache key semantics.

## `sources/gaming/wine/libs/icui18n/shareddateformatsymbols.h`
- **Purpose:** Shared cached wrapper for `DateFormatSymbols`.
- **Important symbols/configuration:** `SharedDateFormatSymbols(loc,type,status)`, `get()`, locale-cache specialization for `LocaleCacheKey<SharedDateFormatSymbols>`.
- **Dependencies:** `DateFormatSymbols`, `sharedobject.h`, `unifiedcache.h`, formatting feature guard.
- **Integration role:** Reduces repeated symbol table construction for date formatting by locale/type.
- **Risks:** Constructor stores status-dependent object; callers must propagate `UErrorCode` correctly.
- **Study notes:** Look for external cache consumers to see reuse scope (date formatter factories).

## `sources/gaming/wine/libs/icui18n/sharednumberformat.h`
- **Purpose:** Shared wrapper for `NumberFormat` plus locale-cache construction hook.
- **Important symbols/configuration:** `SharedNumberFormat(NumberFormat*)`, const accessors, `LocaleCacheKey<SharedNumberFormat>::createObject(...)`.
- **Dependencies:** `sharedobject.h`, `unifiedcache.h`, `NumberFormat` forward declaration.
- **Integration role:** Reusable per-locale number-format instances via ICU unified cache.
- **Risks:** Adopted pointer ownership is strict; mutation/thread-safety expectations depend on consumer usage pattern.
- **Study notes:** Compare with other `Shared*` wrappers for consistent ownership/refcount idiom.

## `sources/gaming/wine/libs/icui18n/sharedpluralrules.h`
- **Purpose:** Shared wrapper for `PluralRules` and locale-cache factory declaration.
- **Important symbols/configuration:** `SharedPluralRules(PluralRules*)`, operator accessors, `LocaleCacheKey<SharedPluralRules>::createObject(...)`.
- **Dependencies:** `sharedobject.h`, `unifiedcache.h`, `PluralRules` forward declaration.
- **Integration role:** Caches plural rule objects, which are expensive to build and locale-dependent.
- **Risks:** Same shared mutable/ownership concerns as other wrappers; no direct null-guarding in interface.
- **Study notes:** Check consuming code for whether plural rules are treated immutable post-construction.

## `sources/gaming/wine/libs/icui18n/simpletz.cpp`
- **Purpose:** Full `SimpleTimeZone` implementation: DST rule encoding/decoding, offset calculation, local-time resolution, and transition-rule generation.
- **Important symbols/configuration:** `construct()`, `setStartRule/setEndRule`, `decodeStartRule/decodeEndRule`, `getOffset(...)` overloads, `compareToRule`, lazy `checkTransitionRules()/initTransitionRules()`, DST rule modes (`DOM`, `DOW_IN_MONTH`, `DOW_GE_DOM`, `DOW_LE_DOM`).
- **Dependencies:** `BasicTimeZone`, `GregorianCalendar`, `Grego`, timezone rule classes (`AnnualTimeZoneRule`, `InitialTimeZoneRule`, `TimeZoneTransition`, `DateTimeRule`), `UMutex`.
- **Integration role:** Legacy but still central fixed-rule timezone engine used where full Olson/IANA historical zone data is not required.
- **Risks:** DST logic is highly branchy (southern hemisphere, wall/standard/UTC modes, ambiguous/nonexistent local times). Thread safety uses a global static mutex for lazy init; potential contention.
- **Study notes:** Understand three rule representations (encoded API, decoded internal, streamed compatibility). Then trace `getOffset` + `compareToRule` to validate boundary behavior near transitions.

