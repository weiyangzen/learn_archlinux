# Research: sources/gaming/wine/libs/icucommon/loadednormalizer2impl.cpp

Source group: `group-020059-a17239438b63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/dictbe.cpp`
- **Purpose:** Implements dictionary-based break engines for Thai/Lao/Burmese/Khmer/CJK, plus shared scanning (`DictionaryBreakEngine`) and candidate selection (`PossibleWord`).
- **Important symbols/config:** Script-specific thresholds (`*_LOOKAHEAD`, `*_MIN_WORD_SPAN`, combine/prefix thresholds), Thai suffix constants, `isPhraseBreaking` path in CJK, compile gates `!UCONFIG_NO_BREAK_ITERATION` and `!UCONFIG_NO_NORMALIZATION`.
- **Dependencies:** `UText`, `UnicodeSet`, `DictionaryMatcher`, `UVector32`, `Normalizer2`, ICU resource bundles (`ja/extensions`), trie-backed dictionaries.
- **Integration role:** Core segmentation logic used by ICU break iteration for SA/CJK scripts; maps dictionary matches into break offsets pushed into `foundBreaks`.
- **Risks/study notes:** Complex control flow (`goto foundBest`, multi-pass lookahead), index mapping between code units/code points/normalized text, TODO-marked “iffy” resync blocks (Lao/Burmese), raw `DictionaryMatcher*` ownership in destructors.

### `sources/gaming/wine/libs/icucommon/dictbe.h`
- **Purpose:** Declares dictionary break engine class hierarchy and interfaces.
- **Important symbols/config:** Abstract `divideUpDictionaryRange()`, `findBreaks()`, per-script engine classes, `LanguageType` for CJK.
- **Dependencies:** `LanguageBreakEngine` (`brkeng.h`), `UnicodeSet`, `UText`, `Hashtable` (for CJK skip set), `DictionaryMatcher`.
- **Integration role:** Contract surface consumed by ICU break iterator internals when selecting and invoking language/script engines.
- **Risks/study notes:** Thread-safety depends on immutable post-construction state; ownership of adopted dictionaries is manual and must remain consistent with implementations.

### `sources/gaming/wine/libs/icucommon/dictionarydata.cpp`
- **Purpose:** Implements trie-backed dictionary matchers (`UCharsDictionaryMatcher`, `BytesDictionaryMatcher`) and dictionary data swapping (`udict_swap`).
- **Important symbols/config:** Trie type flags (`TRIE_TYPE_*`, `TRIE_HAS_VALUES`), byte transform constants, joiner special cases (`U+200D`→`0xFF`, `U+200C`→`0xFE`).
- **Dependencies:** `UCharsTrie`, `BytesTrie`, `UText`, `UDataMemory`, ICU data swap APIs.
- **Integration role:** Backend used by break engines to query candidate words + costs/values from serialized `.dict` data.
- **Risks/study notes:** Transform rejects out-of-range code points via `U_SENTINEL`; swap logic is format-version strict (`Dict`, version 1) and hard-fails on unexpected trie type.

### `sources/gaming/wine/libs/icucommon/dictionarydata.h`
- **Purpose:** Declares dictionary data format constants and matcher interfaces.
- **Important symbols/config:** `DictionaryData::IX_*` index layout, transform encoding masks, abstract `DictionaryMatcher::matches()` contract (lengths, cpLengths, values, prefix).
- **Dependencies:** ICU data/utext/trie headers and swap declarations.
- **Integration role:** Shared ABI between dictionary data loader, matchers, and dictionary-based break iteration.
- **Risks/study notes:** API expects precise units (native index vs code points); misuse can corrupt segmentation behavior.

### `sources/gaming/wine/libs/icucommon/dtintrv.cpp`
- **Purpose:** Simple `DateInterval` value object implementation.
- **Important symbols/config:** `fromDate`, `toDate`, clone/copy/equality.
- **Dependencies:** `unicode/dtintrv.h`, ICU RTTI macros.
- **Integration role:** Utility container for date interval formatting APIs.
- **Risks/study notes:** Minimal logic; no validation of interval ordering (`from <= to`).

### `sources/gaming/wine/libs/icucommon/edits.cpp`
- **Purpose:** Implements compact edit-script storage (`Edits`) and bidirectional iterators for source/destination index mapping.
- **Important symbols/config:** Packed unit formats (`MAX_UNCHANGED`, short-change encoding, trail-length encoding), `mergeAndAppend()` composing A→B with B→C.
- **Dependencies:** ICU memory utils, `UnicodeString`, utility formatting.
- **Integration role:** Shared diff/index-mapping primitive for normalization/transforms and APIs needing change tracking.
- **Risks/study notes:** Encoding/iterator state machine is dense and error-prone; overflow handling is explicit but subtle; correctness depends on careful `remaining/index/dir` transitions.

### `sources/gaming/wine/libs/icucommon/emojiprops.cpp`
- **Purpose:** Loads emoji property data (`uemoji`) and serves code point/string property queries.
- **Important symbols/config:** Singleton + `UInitOnce`, data format check (`Emoj` v1.x), code point bit fields and string-tries for sequence properties, cleanup registration.
- **Dependencies:** `UCPTrie`, `UCharsTrie`, ICU data loader, mutex/cleanup framework.
- **Integration role:** Backend for ICU `UProperty` emoji checks and set population.
- **Risks/study notes:** Only selected properties handled in code-point path; unsupported properties return false by design; correctness tied to index table integrity in data file.

### `sources/gaming/wine/libs/icucommon/emojiprops.h`
- **Purpose:** Declares `EmojiProps` API, on-disk index layout, and bit assignments.
- **Important symbols/config:** `IX_*` offsets, `BIT_*` enums, `stringTries[6]`.
- **Dependencies:** ICU trie/data/set internals.
- **Integration role:** Internal interface used by Unicode property/set code.
- **Risks/study notes:** Tight coupling to data file schema; enum drift would break property decoding.

### `sources/gaming/wine/libs/icucommon/errorcode.cpp`
- **Purpose:** Small implementation of C++ `ErrorCode` wrapper helpers.
- **Important symbols/config:** `reset()`, `assertSuccess()`, `errorName()`.
- **Dependencies:** `unicode/errorcode.h`, `u_errorName`.
- **Integration role:** Utility ergonomics around `UErrorCode` for C++ callers.
- **Risks/study notes:** `assertSuccess()` delegates failure handling to virtual `handleFailure()` behavior elsewhere.

### `sources/gaming/wine/libs/icucommon/filteredbrk.cpp`
- **Purpose:** Implements filtered sentence break iterator that suppresses breaks for exceptions (e.g., abbreviations).
- **Important symbols/config:** Reverse trie (`kMATCH`/`kPARTIAL`), optional forward trie for partial matches, builder loads locale `exceptions/SentenceBreak`, compile gate `!UCONFIG_NO_FILTERED_BREAK_ITERATION`.
- **Dependencies:** Base `BreakIterator`, `UCharsTrieBuilder`, ICU resources, `UVector`-based string set, mutex atomics.
- **Integration role:** Wraps delegate sentence iterator to apply locale-tailored exception filtering at runtime.
- **Risks/study notes:** Shared-data refcounting and iterator state reset must stay correct; matching logic around spaces/partials is heuristic-driven and sensitive to trie contents.

### `sources/gaming/wine/libs/icucommon/filterednormalizer2.cpp`
- **Purpose:** `FilteredNormalizer2` that applies normalization only within a `UnicodeSet` filter.
- **Important symbols/config:** Span-loop alternation (`USET_SPAN_SIMPLE`/`NOT_CONTAINED`), UTF-8 path with optional `Edits`, append/normalize merge behavior.
- **Dependencies:** `Normalizer2`, `UnicodeSet`, `UnicodeString`, `ByteSink`, `Edits`.
- **Integration role:** Provides selective normalization for APIs needing script/range-limited behavior.
- **Risks/study notes:** Boundary merge between first suffix and second prefix is subtle; wrong span handling can alter unfiltered text unexpectedly.

### `sources/gaming/wine/libs/icucommon/hash.h`
- **Purpose:** Inline C++ wrapper around C `UHashtable`.
- **Important symbols/config:** Constructors for key policy/size, key/value deleter setup, typed helpers (`puti/geti`).
- **Dependencies:** `uhash` C API, `UnicodeString`, ICU memory.
- **Integration role:** Internal convenience container used across ICU common code (including CJK skip-set usage).
- **Risks/study notes:** Non-copyable by design; ownership semantics depend on deleter configuration (default key deleter set).

### `sources/gaming/wine/libs/icucommon/icudataver.cpp`
- **Purpose:** Exposes ICU data version retrieval (`u_getDataVersion`).
- **Important symbols/config:** Reads `U_ICU_VERSION_BUNDLE` and `U_ICU_DATA_KEY`.
- **Dependencies:** ICU resource bundle APIs (`ures_openDirect`, `ures_getVersionByKey`).
- **Integration role:** Runtime introspection of loaded ICU data package version.
- **Risks/study notes:** Silent no-op if output buffer is null; caller must pass valid `UErrorCode*`.

### `sources/gaming/wine/libs/icucommon/icuplug.cpp`
- **Purpose:** Implements ICU plugin framework: registration, dynamic loading, lifecycle callbacks, config-file bootstrap.
- **Important symbols/config:** `UPlugData`, plugin/library static arrays (`UPLUG_PLUGIN_INITIAL_COUNT`, `UPLUG_LIBRARY_INITIAL_COUNT`), levels (`UPLUG_LEVEL_*`), compile gates `UCONFIG_ENABLE_PLUGINS` and `U_ENABLE_DYLOAD`.
- **Dependencies:** ICU cleanup, dynamic loader wrappers (`uprv_dl_open/dlsym/close`), file/env handling (`ICU_PLUGINS`).
- **Integration role:** Extensibility hook for ICU initialization (`uplug_init` called from `u_init` path).
- **Risks/study notes:** Fixed-size static registries cap number of plugins/libs; many failure paths preserve “error plugins”; global mutable state and unload sequencing are delicate.

### `sources/gaming/wine/libs/icucommon/icuplugimp.h`
- **Purpose:** Internal declarations for plugin loader internals.
- **Important symbols/config:** Prototypes for library open/close/find, `uplug_init`, plugin-file query, internal plugin access.
- **Dependencies:** `unicode/icuplug.h`, plugin compile gate.
- **Integration role:** Private bridge between public plugin API and implementation.
- **Risks/study notes:** Internal-only surface; misuse outside guarded build paths can break ABI expectations.

### `sources/gaming/wine/libs/icucommon/loadednormalizer2impl.cpp`
- **Purpose:** Loads serialized Normalizer2 data and manages singleton/cache instances for NFC/NFKC/NFKC_CF.
- **Important symbols/config:** Data format acceptor (`"Nrm2"` formatVersion 4), `UCPTrie` loading, `Norm2AllModes` singleton init/cleanup and name-based cache.
- **Dependencies:** ICU data APIs, trie APIs, mutex/init-once, `uhash`, `Norm2AllModes`/`Normalizer2Impl`.
- **Integration role:** Core provider behind `Normalizer2::get*Instance()` and C `unorm2_*` entry points.
- **Risks/study notes:** Global cache lifetime and race handling rely on locking + “check-then-put”; incorrect data indexes produce hard format errors.

### `sources/gaming/wine/libs/icucommon/localebuilder.cpp`
- **Purpose:** Implements fluent `LocaleBuilder` for validated locale/language-tag construction plus extension editing.
- **Important symbols/config:** Field validators (`ultag_is*`), extension normalization (`_`→`-`, lowercase), special `"attribute"` keyword handling, internal `status_` error accumulation.
- **Dependencies:** `Locale`, `ulocimp` conversion helpers, `StringEnumeration`, `CharString`.
- **Integration role:** User-facing locale composition utility feeding ICU locale parsing/keyword systems.
- **Risks/study notes:** Stateful error model means once `status_` fails, later calls no-op; extension copy/validation mixes legacy and Unicode key/type conversion paths.

### `sources/gaming/wine/libs/icucommon/localefallback_data.h`
- **Purpose:** Generated static tables for locale fallback behavior (default script mapping + parent locale overrides) used by resource fallback logic.
- **Important symbols/config:** `scriptCodeChars`, `dsLocaleIDChars`, `defaultScriptTable`, `parentLocaleChars`, `parentLocaleTable`; guarded by `INCLUDED_FROM_URESBUND_CPP`.
- **Dependencies:** Consumed by `uresbund.cpp`; generated by CLDR-to-ICU tooling.
- **Integration role:** Data-only backbone for locale inheritance and script-default resolution.
- **Risks/study notes:** Mechanically generated and large; manual edits are unsafe; correctness tied to generator/CLDR input versions.

