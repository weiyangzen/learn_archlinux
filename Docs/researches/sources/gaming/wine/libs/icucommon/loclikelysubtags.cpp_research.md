# Research: sources/gaming/wine/libs/icucommon/loclikelysubtags.cpp

Source group: `group-020061-c24e2ef708a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icucommon/loclikely.cpp`
- **Purpose:** Legacy ICU implementation for locale maximization/minimization (`likelySubtags`), RTL detection, and inferred region lookup for supplemental data.
- **Important symbols/config:** `unknownLanguage/script/region`, `findLikelySubtags()`, `createTagString*()`, `parseTagString()`, `_uloc_addLikelySubtags()`, `_uloc_minimizeSubtags()`, `CHECK_TRAILING_VARIANT_SIZE`, public APIs `uloc_addLikelySubtags()` / `uloc_minimizeSubtags()` / `uloc_isRightToLeft()`.
- **Dependencies:** ICU resource bundles (`likelySubtags`, `langInfo`-adjacent data), `ByteSink`/`CheckedArrayByteSink`, `uloc_*` parsing/canonicalization helpers, script APIs (`u_getPropertyValueEnum`, `uscript_isRightToLeft`).
- **Integration role:** Core locale canonicalization path used by C/C++ locale APIs; also feeds orientation behavior and region inference when explicit region is absent.
- **Risks/notes:** Old code path is still active while newer `XLikelySubtags` exists elsewhere (divergence risk); heavy manual buffer/error handling with `goto`; strict trailing variant validation may reject malformed-but-seen-in-the-wild IDs; behavior around stripping `und_` is subtle and easy to regress.

### FILE: `sources/gaming/wine/libs/icucommon/loclikelysubtags.cpp`
- **Purpose:** Newer data-driven likely-subtags engine (`XLikelySubtags`) plus locale-distance data loading for matcher use.
- **Important symbols/config:** `XLikelySubtagsData::load()`, `readStrings()`, singleton (`gLikelySubtags`, `umtx_initOnce`), `makeMaximizedLsr*()`, `maximize()`, `compareLikely()`, `getLikelyIndex()`, pseudolocale prefixes (`'`, `+`, `,`), `SKIP_SCRIPT`.
- **Dependencies:** `langInfo` resources (`likely`, optional `match` tables), `BytesTrie`, `CharStringMap`, `UniqueCharStrings`, `LSR`, ICU cleanup registry.
- **Integration role:** Main internal engine for LocaleMatcher/locale-distance logic; designed to replace old `loclikely.cpp` API path (explicit TODO notes this is not fully switched yet).
- **Risks/notes:** Strict binary/data-shape assumptions (array lengths divisible by 2/3 etc.); partial optional matcher data handling; explicit pseudolocale rules can diverge from general locale normalization if changed inconsistently.

### FILE: `sources/gaming/wine/libs/icucommon/loclikelysubtags.h`
- **Purpose:** Public-internal declaration surface for `XLikelySubtags` and `LocaleDistanceData`.
- **Important symbols/config:** move-only `LocaleDistanceData`, `XLikelySubtags::getSingleton()`, `makeMaximizedLsrFrom()`, `compareLikely()`, `getDistanceData()`, `SKIP_SCRIPT`.
- **Dependencies:** `BytesTrie`, `Locale`, `CharStringMap`, `LSR`, `UResourceBundle`.
- **Integration role:** Contract layer between likely-subtags engine and consumers like locale distance/matcher components.
- **Risks/notes:** Raw-pointer ownership semantics are subtle (moved/orphaned arrays, no copy ops); API intentionally internal and tightly coupled to resource data format.

### FILE: `sources/gaming/wine/libs/icucommon/locmap.cpp`
- **Purpose:** Bidirectional mapping between Windows LCID values and ICU/POSIX locale IDs, with platform API fast paths when available.
- **Important symbols/config:** massive static `ILcidPosixElement` tables/macros; `uprv_convertToPosix()`, `uprv_convertToLCIDPlatform()`, `uprv_convertToLCID()`, `LANGUAGE_LCID`, `FIX_LANGUAGE_ID_TAG`.
- **Dependencies:** Windows NLS APIs (`LCIDToLocaleName`, `LocaleNameToLCID`) behind compile flags; ICU locale/tag conversion (`uloc_toLanguageTag`, keyword parsing).
- **Integration role:** Backend for `uloc_getLCID`/platform interop; preserves round-trip compatibility for legacy and variant locale identifiers.
- **Risks/notes:** Table is manually curated and explicitly noted as needing periodic updates; duplicates/aliases and fallback heuristics can create surprising mappings; search logic uses binary+linear fallbacks and is correctness-sensitive for edge locales.

### FILE: `sources/gaming/wine/libs/icucommon/locmap.h`
- **Purpose:** Header for LCID mapping APIs and language-id extraction macro.
- **Important symbols/config:** `LANGUAGE_LCID(hostID)`, declarations for `uprv_convertToPosix`, `uprv_convertToLCIDPlatform`, `uprv_convertToLCID`.
- **Dependencies:** ICU base types (`utypes.h`).
- **Integration role:** Internal bridge header used by locale/LCID conversion call sites.
- **Risks/notes:** Small surface, but consumers must respect “don’t call directly” note for some functions and use higher-level APIs.

### FILE: `sources/gaming/wine/libs/icucommon/locresdata.cpp`
- **Purpose:** Locale resource fallback helpers and layout-orientation retrieval.
- **Important symbols/config:** `uloc_getTableStringWithFallback()`, `_uloc_getOrientationHelper()`, `uloc_getCharacterOrientation()`, `uloc_getLineOrientation()`.
- **Dependencies:** `ures_*` fallback APIs, `uloc_canonicalize`, legacy language/country ID replacement helpers.
- **Integration role:** Provides robust table-level fallback semantics beyond top-level bundle fallback; used for locale layout metadata.
- **Risks/notes:** Explicit fallback chaining logic is complex; malformed/looping fallback metadata could be problematic; orientation decoding trusts first char of resource value.

### FILE: `sources/gaming/wine/libs/icucommon/locutil.cpp`
- **Purpose:** Locale utility helpers for service/transliteration builds: canonical casing, Locale/String conversion, available-locale caching.
- **Important symbols/config:** `LocaleUtility::canonicalLocaleString()`, `initLocaleFromName()`, `initNameFromLocale()`, `getAvailableLocaleNames()`, `isFallbackOf()`, global cache with `umtx_initOnce`.
- **Dependencies:** `resbund`, `uenum`, ICU `Hashtable`, cleanup registry, mutex APIs.
- **Integration role:** Shared utility layer for locale-aware service lookup and resource enumeration.
- **Risks/notes:** Canonicalization is intentionally partial (case-only up to `@`/`.`); conversion hack around `'@'` encoding is delicate; global cache lifetime/threading correctness depends on cleanup/init ordering.

### FILE: `sources/gaming/wine/libs/icucommon/locutil.h`
- **Purpose:** Declaration of `LocaleUtility` static helper class.
- **Important symbols/config:** method declarations matching implementation in `locutil.cpp`.
- **Dependencies:** ICU types and `hash.h`.
- **Integration role:** Internal utility interface for locale/service subsystems.
- **Risks/notes:** Conditional compilation (`!UCONFIG_NO_SERVICE || !UCONFIG_NO_TRANSLITERATION`) means API availability varies by build.

### FILE: `sources/gaming/wine/libs/icucommon/lsr.cpp`
- **Purpose:** Implementation of `LSR` (Language-Script-Region) value object used by likely-subtags and locale matching.
- **Important symbols/config:** prefixed constructor for pseudolocales, move ctor/assignment, `indexForRegion()`, `isEquivalentTo()`, `operator==`, `setHashCode()`.
- **Dependencies:** ICU memory/string/hash utilities.
- **Integration role:** Fundamental data unit for trie lookup results and locale-distance computations.
- **Risks/notes:** Region normalization compacts only well-formed 2-letter/3-digit codes; ill-formed regions collapse to index 0 and require extra string compare path.

### FILE: `sources/gaming/wine/libs/icucommon/lsr.h`
- **Purpose:** `LSR` struct definition, flags, and ownership semantics.
- **Important symbols/config:** explicitness flags (`EXPLICIT_*`), `REGION_INDEX_LIMIT`, move-only behavior, optional owned storage for prefixed variants.
- **Dependencies:** ICU base/object headers.
- **Integration role:** Shared header used by likely-subtags and matcher components.
- **Risks/notes:** Mixed alias/owned pointer model demands careful lifetime handling by callers.

### FILE: `sources/gaming/wine/libs/icucommon/lstmbe.cpp`
- **Purpose:** LSTM-based dictionary break engine implementation for Southeast Asian scripts.
- **Important symbols/config:** array wrappers (`ConstArray1D/2D`, `Array1D/2D`), `LSTMData` resource loader, `Vectorizer` variants (code points vs grapheme clusters), `compute()` (LSTM gates), `LSTMBreakEngine::divideUpDictionaryRange()` with BIES tagging.
- **Dependencies:** break iterator/dictionary engine framework, brkitr resources, `UText`, `UVector32`, `UHashtable`, Unicode script APIs.
- **Integration role:** ML segmentation backend plugged into ICU break iteration for scripts with dictionary-style word boundaries.
- **Risks/notes:** Assumes IEEE754 float layout and mostly BMP in one vectorizer path; memory usage scales with sequence length (`hBackward` allocation TODO notes OOM risk); model/resource schema must match exact matrix shapes.

### FILE: `sources/gaming/wine/libs/icucommon/lstmbe.h`
- **Purpose:** Public-internal declarations for LSTM break engine and model lifecycle APIs.
- **Important symbols/config:** `LSTMBreakEngine`, `CreateLSTMBreakEngine`, `CreateLSTMData*`, `DeleteLSTMData`, `LSTMDataName`.
- **Dependencies:** dictionary break engine interfaces, Unicode set/text/resource headers.
- **Integration role:** API boundary for constructing script-specific LSTM break engines from resources.
- **Risks/notes:** Ownership expectations are important (`LSTMBreakEngine` deletes `LSTMData` it receives).

### FILE: `sources/gaming/wine/libs/icucommon/messageimpl.h`
- **Purpose:** Helper facade around `MessagePattern` internals for message formatting behavior.
- **Important symbols/config:** `MessageImpl::jdkAposMode()`, `appendReducedApostrophes()`, `appendSubMessageWithoutSkipSyntax()`.
- **Dependencies:** `messagepattern.h`.
- **Integration role:** Shared helper logic used by message formatting codepaths needing Java-compatible apostrophe handling.
- **Risks/notes:** Tiny API, but behavior-critical for escaping/quoting compatibility.

### FILE: `sources/gaming/wine/libs/icucommon/messagepattern.cpp`
- **Purpose:** Full parser/storage implementation of ICU `MessagePattern` (MessageFormat, choice/plural/select styles).
- **Important symbols/config:** parser entry points (`parse*Style`), recursive `parseMessage/parseArg/...`, `Part` and numeric value lists, apostrophe auto-quoting, selector/type detection helpers.
- **Dependencies:** `PatternProps`, UTF-16 helpers, ICU memory/strings, `MessageImpl`.
- **Integration role:** Core syntax engine behind ICU message formatting APIs and plural/select behavior.
- **Risks/notes:** Complex recursive parser with many edge-case branches (quoting, nesting, offsets, numeric syntax); strict syntax/size limits can reject malformed patterns early; correctness here directly affects i18n formatting safety.

### FILE: `sources/gaming/wine/libs/icucommon/mutex.h`
- **Purpose:** RAII C++ wrapper for ICU `umtx_lock/unlock`.
- **Important symbols/config:** `Mutex` ctor locks, dtor unlocks, deleted copy/assignment/new to enforce stack-scope lock use.
- **Dependencies:** `umutex.h`, ICU base object types.
- **Integration role:** Lightweight synchronization helper across ICU C++ internals.
- **Risks/notes:** Non-recursive lock behavior depends on underlying `UMutex`; misuse via long critical sections can still cause contention/deadlock despite RAII safety.

