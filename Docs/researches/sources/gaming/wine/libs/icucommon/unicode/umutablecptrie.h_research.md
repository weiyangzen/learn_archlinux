# Research: sources/gaming/wine/libs/icucommon/unicode/umutablecptrie.h

Source group: `group-020093-4f2369d1ad70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/uiter.h`
- **Purpose:** Defines ICU’s C-level abstract UTF-16 code unit iterator (`UCharIterator`) plus helpers for code point iteration and state save/restore.
- **Important symbols/config:** `UCharIteratorOrigin` (`UITER_START/CURRENT/LIMIT/ZERO/LENGTH`), `UITER_UNKNOWN_INDEX`, `UITER_NO_STATE`, function-pointer typedefs (`getIndex`, `move`, `next`, etc.), setup helpers (`uiter_setString`, `uiter_setUTF8`, `uiter_setUTF16BE`), optional C++ wrappers under `U_SHOW_CPLUSPLUS_API`.
- **Dependencies:** `unicode/utypes.h`; optional forward refs to ICU C++ `CharacterIterator`/`Replaceable`.
- **Integration role:** Core adapter layer allowing ICU APIs to consume text from different backends (UTF-16, UTF-8, C++ iterator objects) through one uniform callback struct.
- **Risks:** Caller/provider contract is strict; protected fields must stay coherent with callbacks. `move()` may return unknown index for UTF-8/state-restored paths; naïve users may assume concrete UTF-16 index. Lifetime is external (context pointer not copied).
- **Study notes:** Distinguish code unit API (`current/next/previous`) from code point helpers (`uiter_*32`). State APIs optimize resuming iteration, especially for non-UTF-16 storage.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/uldnames.h`
- **Purpose:** C API for localized display names of locales and locale components.
- **Important symbols/config:** Opaque `ULocaleDisplayNames`, `UDialectHandling` (`ULDN_STANDARD_NAMES`, `ULDN_DIALECT_NAMES`), constructors `uldn_open`/`uldn_openForContext`, getters for locale/language/script/region/variant/key/value display names, `uldn_getContext`.
- **Dependencies:** `utypes.h`, `uscript.h`, `udisplaycontext.h`; gated by `!UCONFIG_NO_FORMATTING`; C++ local pointer helper under `U_SHOW_CPLUSPLUS_API`.
- **Integration role:** Higher-level naming service used by UI-facing locale presentation, and cleaner alternative to piecemeal display APIs.
- **Risks:** Buffer preflight/truncation semantics apply everywhere; must inspect returned required length and `UErrorCode`. API availability changes when formatting is disabled.
- **Study notes:** Prefer `uldn_openForContext` for capitalization/dialect/context control; use `uldn_close` or RAII helper to avoid leaks.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/uloc.h`
- **Purpose:** Main C locale identifier API: parsing, canonicalization, display, enumeration, matching, likely-subtags, BCP47 conversions, keyword handling.
- **Important symbols/config:** Locale constants (`ULOC_US`, etc.), capacity constants (`ULOC_FULLNAME_CAPACITY`, etc.), separators (`ULOC_KEYWORD_SEPARATOR`, `...ASSIGN`, `...ITEM_SEPARATOR`), enums `ULocDataLocaleType`, `ULocAvailableType`, `ULayoutType`, `UAcceptResult`; many `uloc_*` functions across lifecycle and conversions.
- **Dependencies:** `utypes.h`, `uenum.h`; feature gates include `U_HIDE_SYSTEM_API`, `U_HIDE_DEPRECATED_API`, internal guards.
- **Integration role:** Foundational locale plumbing for virtually all ICU subsystems and resource fallback behavior.
- **Risks:** Easy misuse around normalization vs canonicalization vs alias mapping (they are not equivalent). Many APIs truncate into caller buffers. Some APIs are legacy/platform-specific (LCID). Keyword mutation API has nonstandard overflow semantics (no partial write).
- **Study notes:** Separate concerns when reading:  
  `uloc_getName/uloc_canonicalize` (ID form),  
  `uloc_addLikelySubtags/minimizeSubtags` (CLDR likely-subtags),  
  `uloc_forLanguageTag/toLanguageTag` (BCP47 bridge),  
  `uloc_openAvailableByType` (availability sets incl. aliases).

## FILE: `sources/gaming/wine/libs/icucommon/unicode/umachine.h`
- **Purpose:** Platform-abstraction base types/macros for ICU C/C++ ABI, integer limits, boolean and Unicode scalar/code-unit types.
- **Important symbols/config:** Calling/visibility macros (`U_CAPI`, `U_CDECL_BEGIN/END`, deprecation attrs), block-macro wrappers (`UPRV_BLOCK_MACRO_BEGIN/END`), `UBool`, `UChar`, `OldUChar`, `UChar32`, `U_SENTINEL`, wchar UTF model detection (`U_WCHAR_IS_UTF16/32`), legacy `TRUE/FALSE` guard (`U_DEFINE_FALSE_AND_TRUE`).
- **Dependencies:** `unicode/ptypes.h`, standard headers `<stdbool.h>`, `<stddef.h>`, plus `urename.h`.
- **Integration role:** Lowest-level contract file included by `utypes.h`; controls portability and binary compatibility expectations across ICU headers.
- **Risks:** Type-configuration macros (`UCHAR_TYPE`, wchar assumptions) can create ABI mismatches if inconsistent across units. Deprecated bool macros can collide with external code.
- **Study notes:** Key modern point: C++ side defaults `UChar` to `char16_t`; `UChar32` is signed `int32_t` with sentinel `-1`.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/umisc.h`
- **Purpose:** Small miscellaneous C API definitions shared by ICU modules.
- **Important symbols/config:** `UFieldPosition` (field index + begin/end offsets), `URegistryKey` (opaque registration handle) under `!UCONFIG_NO_SERVICE`.
- **Dependencies:** `unicode/utypes.h`.
- **Integration role:** Common lightweight struct/typedef header used by formatting/service registration APIs.
- **Risks:** Minimal; mainly ABI struct layout stability and optional type presence when service layer is disabled.
- **Study notes:** `UFieldPosition` is foundational in formatted-output field boundary reporting.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/umutablecptrie.h`
- **Purpose:** C API for mutable Unicode code point trie builder, used to create compact immutable `UCPTrie`.
- **Important symbols/config:** Opaque `UMutableCPTrie`; lifecycle (`open/clone/close`), conversion (`fromUCPMap`, `fromUCPTrie`), access/update (`get`, `set`, `setRange`, `getRange`), finalize (`buildImmutable(type, valueWidth)`), C++ local pointer helper.
- **Dependencies:** `utypes.h`, `ucpmap.h`, `ucptrie.h`, `utf8.h`; optional `localpointer.h`.
- **Integration role:** Build-time/edit-time data structure for Unicode property/range tables before producing runtime-efficient immutable trie.
- **Risks:** `buildImmutable()` empties mutable trie after compaction; upper bits truncated when narrowing value width; pathological mappings can fail with `U_INDEX_OUTOFBOUNDS_ERROR`.
- **Study notes:** Best workflow is batch `setRange()` edits, then one `buildImmutable()`. `getRange()` is key for efficient range iteration and merging.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/unifilt.h`
- **Purpose:** C++ abstract `UnicodeFilter` class for selecting which Unicode code points participate in operations (notably transliteration).
- **Important symbols/config:** `U_ETHER` sentinel for out-of-range context positions, pure virtual `contains(UChar32)`, matcher bridge methods (`toMatcher`, `matches`), inheritance from `UnicodeFunctor` + `UnicodeMatcher`.
- **Dependencies:** C++-only (`U_SHOW_CPLUSPLUS_API`), includes `unifunct.h` and `unimatch.h`.
- **Integration role:** Filter/matcher adapter in transliteration pipeline where filtering subset logic is required.
- **Risks:** Documented protocol compromise: stubbed matcher methods in some subclasses may violate full matcher expectations if used in rule-based matching contexts.
- **Study notes:** Treat as interface boundary; correctness depends on where filter instances are used (plain filtering vs full matcher parsing/execution).

## FILE: `sources/gaming/wine/libs/icucommon/unicode/unifunct.h`
- **Purpose:** C++ abstract base for Unicode match/replace functors used by transliteration machinery.
- **Important symbols/config:** Pure virtual `clone()`, conversion hooks `toMatcher()`/`toReplacer()`, RTTI-lite via `getStaticClassID` + pure virtual `getDynamicClassID`, context hook `setData(TransliterationRuleData*)`.
- **Dependencies:** C++-only; `uobject.h`; forward refs to matcher/replacer/rule-data classes.
- **Integration role:** Unifies polymorphic objects that may act as matcher and/or replacer without C++ multiple-inheritance casting assumptions.
- **Risks:** Subclasses must correctly implement conversion hooks and RTTI IDs; otherwise runtime misclassification/dispatch issues.
- **Study notes:** Important architectural piece for ICU’s custom RTTI and transliteration rule indirection.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/unimatch.h`
- **Purpose:** C++ mixin interface for Unicode text matching over `Replaceable`.
- **Important symbols/config:** `UMatchDegree` (`U_MISMATCH`, `U_PARTIAL_MATCH`, `U_MATCH`), pure virtual `matches()`, `toPattern()`, `matchesIndexValue()`, `addMatchSetTo()`.
- **Dependencies:** C++-only; forward declarations for `Replaceable`, `UnicodeString`, `UnicodeSet`.
- **Integration role:** Matcher protocol used by rule-based transliteration and related parsing/indexing paths.
- **Risks:** Offset/limit directionality contract is subtle (forward vs reverse). Implementations must preserve surrogate-pair boundary invariants.
- **Study notes:** `incremental` mode semantics are crucial: only there is `U_PARTIAL_MATCH` valid.

## FILE: `sources/gaming/wine/libs/icucommon/unicode/uniset.h`
- **Purpose:** Full C++ `UnicodeSet` implementation (code point ranges + multichar strings), pattern parser, set algebra, matcher/filter behavior, freezing/perf optimizations.
- **Important symbols/config:** Inherits `UnicodeFilter`; core constants `MIN_VALUE/MAX_VALUE`; internal flags including bogus-state; pattern APIs (`applyPattern`, `toPattern`), property APIs (`applyIntPropertyValue`, `applyPropertyAlias`), containment/span APIs (UTF-16 and UTF-8), set algebra (`add/retain/remove/complement`), freeze/thaw API, serialization API, C interop via `USet*` casts.
- **Dependencies:** C++-only; includes `ucpmap.h`, `unifilt.h`, `unistr.h`, `uset.h`; numerous internal collaborators (`BMPSet`, `UnicodeSetStringSpan`, `SymbolTable`, etc.).
- **Integration role:** Central set abstraction across regex-like parsing, transliteration matching, text boundary/rule engines, and property-driven character classes.
- **Risks:** Complex mutability model: frozen sets silently refuse modification. Complement semantics with strings are non-intuitive (`complement()` keeps strings; code-point complement in patterns removes strings). Many methods can set bogus state instead of surfacing `UErrorCode`.
- **Study notes:** For performance, freeze before repeated `contains()/span()` usage. Distinguish “character set” operations from “string element” operations (`addAll(UnicodeString)` vs `add(UnicodeString)`).

