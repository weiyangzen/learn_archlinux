# Research: sources/gaming/wine/libs/icucommon/characterproperties.cpp

Source group: `group-020058-12f5f425e46b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icucommon/LICENSE`
- **Purpose:** Declares licensing terms for bundled ICU/Unicode components (Unicode Terms of Use + legacy ICU 1.8.1–57.1 notice).
- **Important symbols/configuration:** Copyright windows (`1991-2022 Unicode`, `1995-2016 IBM and others`), permission grant, warranty disclaimer, advertising-use restriction.
- **Dependencies:** Legal dependency on Unicode Terms of Use URL; affects redistribution/documentation packaging.
- **Integration role:** Governs how this `icucommon` subset can be copied, modified, distributed in Wine.
- **Risks / study notes:** Packaging/compliance risk if notices are omitted from binaries/docs.

### FILE: `sources/gaming/wine/libs/icucommon/Makefile.in`
- **Purpose:** Build recipe for static ICU common library (`libicucommon.a`).
- **Important symbols/configuration:** `EXTRADEFS` includes `U_DISABLE_RENAMING=1`, `U_STATIC_IMPLEMENTATION`, `U_COMMON_IMPLEMENTATION`, Windows ICU data dir define (`"globalization/icu"`), deprecated attribute override.
- **Dependencies:** Enumerates a very large ICU common source set; compile flags shape ABI/symbol behavior.
- **Integration role:** Central assembly point wiring ICU common into Wine build.
- **Risks / study notes:** Macro choices can cause ABI/symbol mismatch with other ICU builds; source list drift can silently change feature surface.

### FILE: `sources/gaming/wine/libs/icucommon/appendable.cpp`
- **Purpose:** Base implementation for ICU `Appendable` UTF-16 appending helpers.
- **Important symbols/configuration:** `appendCodePoint()`, `appendString()`, `reserveAppendCapacity()`, `getAppendBuffer()`.
- **Dependencies:** `unicode/appendable.h`, UTF-16 macros (`U16_LEAD/U16_TRAIL`).
- **Integration role:** Provides default behavior for appendable sinks used by higher-level Unicode operations.
- **Risks / study notes:** Default `reserveAppendCapacity()` is a no-op success; implementers must override for real preallocation/performance.

### FILE: `sources/gaming/wine/libs/icucommon/bmpset.cpp`
- **Purpose:** Optimized membership and span logic for UnicodeSet over BMP/UTF-8 paths.
- **Important symbols/configuration:** `latin1Contains`, `table7FF`, `bmpBlockBits`, `list4kStarts`, `containsFFFD`, `span/spanBack/spanUTF8/spanBackUTF8`, `overrideIllegal()`.
- **Dependencies:** UnicodeSet inversion list, UTF-8/UTF-16 macros, `containsSlow()` binary search fallback.
- **Integration role:** Performance-critical primitive for regex/breaking/UnicodeSet-heavy operations.
- **Risks / study notes:** Complex bit packing and legality handling (surrogates/truncated UTF-8) is bug-prone; correctness tied to inversion-list invariants.

### FILE: `sources/gaming/wine/libs/icucommon/bmpset.h`
- **Purpose:** Declares `BMPSet` fast-path data structure/API.
- **Important symbols/configuration:** Constructor with parent inversion list, `contains`, UTF-16/UTF-8 span APIs, private `findCodePoint`, table fields.
- **Dependencies:** `unicode/uniset.h`, ICU memory base class.
- **Integration role:** Contract consumed by frozen UnicodeSet internals.
- **Risks / study notes:** Public comments define encoding assumptions; maintenance must preserve table semantics documented here.

### FILE: `sources/gaming/wine/libs/icucommon/brkeng.cpp`
- **Purpose:** Implements language break-engine factory/dispatch and fallback handling.
- **Important symbols/configuration:** `UnhandledEngine`, `ICULanguageBreakFactory::getEngineFor/loadEngineFor/loadDictionaryMatcherFor`, script switching (Thai/Lao/Myanmar/Khmer/CJK), LSTM-first fallback chain.
- **Dependencies:** ICU script/resource/data APIs, dictionary matcher classes, mutex/stack utilities.
- **Integration role:** Runtime selection of segmentation engines for dictionary/LSTM-based word/line breaks.
- **Risks / study notes:** Ownership/error-path complexity (engine vs matcher vs LSTM data); per-script resource availability can degrade behavior silently.

### FILE: `sources/gaming/wine/libs/icucommon/brkeng.h`
- **Purpose:** Interface definitions for break engines/factories.
- **Important symbols/configuration:** Abstract `LanguageBreakEngine` and `LanguageBreakFactory`; `UnhandledEngine`; `ICULanguageBreakFactory`.
- **Dependencies:** `UText`, script codes, vector/set forward declarations.
- **Integration role:** Extension seam for ICU break-iterator language-specific segmentation.
- **Risks / study notes:** Thread-safety expectations are mostly contractual/documented, not enforced by type system.

### FILE: `sources/gaming/wine/libs/icucommon/brkiter.cpp`
- **Purpose:** Core `BreakIterator` instance creation, locale/resource loading, service registration.
- **Important symbols/configuration:** `buildInstance`, `create*Instance`, `makeInstance`, service singleton (`gService`, `gInitOnceBrkiter`), line-break keyword handling (`lb`, `lw`), sentence filtering (`ss=standard`).
- **Dependencies:** ICU resource/data bundles, `RuleBasedBreakIterator`, optional ICU service framework.
- **Integration role:** Main factory path from API call to concrete rule-based iterator configured by locale and keywords.
- **Risks / study notes:** Resource/key lookup failures become null returns; service/default fallback behavior is historically complex and easy to regress.

### FILE: `sources/gaming/wine/libs/icucommon/bytesinkutil.cpp`
- **Purpose:** Utilities for writing UTF transformations into `ByteSink` with optional `Edits` tracking.
- **Important symbols/configuration:** `appendChange` overloads, `appendCodePoint`, `appendTwoBytes`, `appendUnchanged`, `CharStringByteSink`.
- **Dependencies:** UTF-8/UTF-16 macros, `ByteSink`, `Edits`, `CharString`.
- **Integration role:** Shared helper for transliteration/normalization/conversion codepaths that emit UTF-8 plus edit maps.
- **Risks / study notes:** Length math overflow checks are present but critical; `CharStringByteSink::Append` intentionally swallows errors.

### FILE: `sources/gaming/wine/libs/icucommon/bytesinkutil.h`
- **Purpose:** Declarations for byte sink helper APIs and `CharStringByteSink`.
- **Important symbols/configuration:** Static utility-only class (`delete` ctor), append APIs with options/edits/error propagation.
- **Dependencies:** `unicode/bytestream.h`, `unicode/edits.h`, ICU assert/memory helpers.
- **Integration role:** Public ICU-common internal header for consistent sink+edits behavior.
- **Risks / study notes:** Callers must honor pointer-range and error-code contracts to avoid silent truncation/misreported edits.

### FILE: `sources/gaming/wine/libs/icucommon/bytestream.cpp`
- **Purpose:** Base `ByteSink` behavior and bounded sink implementation.
- **Important symbols/configuration:** `ByteSink::GetAppendBuffer/Flush`, `CheckedArrayByteSink` (`size_`, `appended_`, `overflowed_`, `Reset`).
- **Dependencies:** `cmemory` memcpy wrappers.
- **Integration role:** Foundational output abstraction used by trie/string/transform components.
- **Risks / study notes:** `CheckedArrayByteSink` records overflow state but does not throw; callers must inspect state for truncation.

### FILE: `sources/gaming/wine/libs/icucommon/bytestrie.cpp`
- **Purpose:** Runtime traversal/query logic for compact serialized byte trie.
- **Important symbols/configuration:** `next/current`, `branchNext`, `readValue`, `jumpByDelta`, unique-value detection, `getNextBytes`.
- **Dependencies:** Encoded trie format constants from `bytestrie.h`, `ByteSink`.
- **Integration role:** Fast key-byte lookup engine for dictionaries and compact maps.
- **Risks / study notes:** Encoding/decoding logic is dense and highly stateful; malformed trie bytes can cause subtle traversal errors if not validated upstream.

### FILE: `sources/gaming/wine/libs/icucommon/bytestriebuilder.cpp`
- **Purpose:** Builds/serializes `BytesTrie` from `(byte-sequence, value)` pairs.
- **Important symbols/configuration:** `BytesTrieElement`, `add`, `build/buildStringPiece`, duplicate-key rejection, delta/value variable-length encoding.
- **Dependencies:** `StringTrieBuilder`, `CharString`, sorting/hash helpers.
- **Integration role:** Offline/in-memory construction path used to generate compact trie payloads consumed by `BytesTrie`.
- **Risks / study notes:** Memory footprint can spike (stores full copies pre-build); duplicate detection and encoding bounds are correctness-critical.

### FILE: `sources/gaming/wine/libs/icucommon/bytestrieiterator.cpp`
- **Purpose:** Iterator over all key/value entries in serialized `BytesTrie`.
- **Important symbols/configuration:** `BytesTrie::Iterator` state (`pos_`, `remainingMatchLength_`, `stack_`, `str_`), `next/reset/branchNext`.
- **Dependencies:** `CharString`, `UVector32`.
- **Integration role:** Enables enumeration/debugging/export of trie contents.
- **Risks / study notes:** Heap allocation required for iterator internals; truncation via `maxStringLength` yields synthetic `value_=-1` state.

### FILE: `sources/gaming/wine/libs/icucommon/caniter.cpp`
- **Purpose:** Canonical equivalence iterator (enumerates strings canonically equivalent to source).
- **Important symbols/configuration:** `CanonicalIterator::setSource/next/reset`, recursive `permute`, `getEquivalents/getEquivalents2/extract`.
- **Dependencies:** Normalizer2/NFC impl, UnicodeSet/Hashtable utilities.
- **Integration role:** Niche normalization tooling for canonical-closure style operations/testing.
- **Risks / study notes:** Combinatorial explosion and recursion depth make it unsuitable for long inputs; many allocation/error paths.

### FILE: `sources/gaming/wine/libs/icucommon/capi_helper.h`
- **Purpose:** Template helper to bridge opaque C handles and C++ objects with runtime validation.
- **Important symbols/configuration:** `IcuCApiHelper<...>`, magic-number guard `fMagic`, `validate()`, `exportForC()`, destructor invalidation.
- **Dependencies:** ICU error codes and reinterpret-cast layout assumption.
- **Integration role:** Safety layer for mixed C/C++ API boundaries.
- **Risks / study notes:** Relies on object layout compatibility and first-base assumptions; wrong `kMagic`/type pairing yields runtime format errors.

### FILE: `sources/gaming/wine/libs/icucommon/characterproperties.cpp`
- **Purpose:** Lazy caches for Unicode property inclusion sets, binary property sets, and int-property maps.
- **Important symbols/configuration:** Global caches (`gInclusions`, `sets`, `maps`), init-once functions, cleanup registration, `u_getBinaryPropertySet`, `u_getIntPropertyMap`.
- **Dependencies:** property sources (`uchar`, `uprops`, `ubidi`, normalization, emoji), mutable/immutable code point trie APIs, mutex/init-once utilities.
- **Integration role:** Speeds repeated property queries by building frozen sets and immutable tries once.
- **Risks / study notes:** Global mutable cache + cleanup lifecycle must stay synchronized; expensive initialization on first use for some properties.

### FILE: `sources/gaming/wine/libs/icucommon/chariter.cpp`
- **Purpose:** Base implementations/constructors for character iterator abstractions.
- **Important symbols/configuration:** `ForwardCharacterIterator`, `CharacterIterator` bounds fields (`textLength`, `begin`, `end`, `pos`), `firstPostInc`.
- **Dependencies:** `unicode/chariter.h`.
- **Integration role:** Shared iterator boundary logic used by text traversal APIs.
- **Risks / study notes:** Mostly straightforward; correctness depends on consistent subclass behavior for movement APIs.

### FILE: `sources/gaming/wine/libs/icucommon/charstr.cpp`
- **Purpose:** Implementation of ICU internal owned byte-string (`CharString`).
- **Important symbols/configuration:** move ops, `append` overloads, `appendNumber`, `getAppendBuffer`, invariant conversion appenders, path separator helpers.
- **Dependencies:** `MaybeStackArray`, ICU conversion/util helpers, memory wrappers.
- **Integration role:** Core lightweight byte container used across ICU common internals.
- **Risks / study notes:** Self-append and buffer-alias cases are explicitly handled; API is error-code driven and easy to misuse if status is ignored.

### FILE: `sources/gaming/wine/libs/icucommon/charstr.h`
- **Purpose:** Declaration of `CharString` API/semantics.
- **Important symbols/configuration:** no copy ctor/assignment, explicit `copyFrom`, mutable append buffer contract, invariant/path helpers.
- **Dependencies:** `UnicodeString`, `MaybeStackArray`.
- **Integration role:** Standard internal string utility underpinning many helper classes.
- **Risks / study notes:** Stores raw bytes with embedded NUL allowed; callers must use `length()` not C-string assumptions in binary contexts.

### FILE: `sources/gaming/wine/libs/icucommon/charstrmap.h`
- **Purpose:** Minimal non-owning `const char* -> const char*` map wrapper.
- **Important symbols/configuration:** move-only `CharStringMap`, `uhash_openSize` with char hash/compare, `get/put`.
- **Dependencies:** ICU `uhash`.
- **Integration role:** Small utility for transient mappings without string ownership overhead.
- **Risks / study notes:** Does not copy/adopt keys/values; dangling pointer risk if backing strings outlive map improperly.

### FILE: `sources/gaming/wine/libs/icucommon/cmemory.cpp`
- **Purpose:** Central ICU heap allocation hooks and wrappers.
- **Important symbols/configuration:** `uprv_malloc/realloc/free/calloc`, zero-size sentinel `zeroMem`, `u_setMemoryFunctions`, cleanup reset.
- **Dependencies:** platform default allocators via `putilimp.h`; optional debug allocation counters.
- **Integration role:** Single allocation chokepoint for ICU C/C++ internals, enabling custom allocator injection.
- **Risks / study notes:** Special `malloc(0)` semantics (`zeroMem`) require callers not to free via non-ICU APIs; global allocator function pointers are process-wide.

### FILE: `sources/gaming/wine/libs/icucommon/cmemory.h`
- **Purpose:** Memory utility macros, allocator declarations, and internal smart-container templates.
- **Important symbols/configuration:** assert-wrapped `uprv_memcpy/memmove`, `UPRV_LENGTHOF`, `LocalMemory`, `MaybeStackArray`, `MaybeStackHeaderAndArray`, `MemoryPool`, `MaybeStackVector`, `STATIC_NEW`.
- **Dependencies:** ICU asserts/localpointer/uobject.
- **Integration role:** Foundational infra for safe-ish allocation patterns used across ICU common.
- **Risks / study notes:** Templates explicitly warn about POD-only usage for some classes; misuse with non-trivial types can leak/destruct incorrectly.

### FILE: `sources/gaming/wine/libs/icucommon/cpputils.h`
- **Purpose:** Small C++ utility header for array copies and UnicodeString buffer prechecks.
- **Important symbols/configuration:** `uprv_arrayCopy` overloads, `uprv_checkCanGetBuffer`.
- **Dependencies:** `cmemory`, `UnicodeString`.
- **Integration role:** Convenience wrappers reducing repeated memcpy/copy boilerplate.
- **Risks / study notes:** Minimal validation; assumes caller provides valid ranges and compatible buffer sizes.

### FILE: `sources/gaming/wine/libs/icucommon/cstr.cpp`
- **Purpose:** `CStr` adapter converting `UnicodeString` to temporary `const char*`.
- **Important symbols/configuration:** conversion path using `UnicodeString::extract` and `CharString`; fallback invariant conversion with `?`.
- **Dependencies:** `UnicodeString`, `CharString`, invariant-char helpers.
- **Integration role:** Debug/test/logging helper for APIs expecting narrow C strings.
- **Risks / study notes:** Conversion may be lossy (platform code page or `?` fallback); lifetime tied to temporary object.

### FILE: `sources/gaming/wine/libs/icucommon/cstr.h`
- **Purpose:** Declares `CStr` helper class and usage contract.
- **Important symbols/configuration:** callable operator `operator()`, copy/assign deleted.
- **Dependencies:** `UnicodeString`, `CharString`.
- **Integration role:** Lightweight interop utility at C++ call sites (e.g., printf/debug output).
- **Risks / study notes:** Pointer returned is ephemeral; misuse outside temporary lifetime causes dangling access.

### FILE: `sources/gaming/wine/libs/icucommon/cstring.cpp`
- **Purpose:** ICU internal C-string helpers with locale-independent ASCII/EBCDIC behavior.
- **Important symbols/configuration:** case helpers (`uprv_toupper`, `uprv_tolower` variants), `uprv_stricmp/strnicmp`, integer/string conversions, `uprv_strdup/strndup`.
- **Dependencies:** `cmemory`, compile-time charset family macros.
- **Integration role:** Stable cross-platform string primitives avoiding libc locale/casing pitfalls.
- **Risks / study notes:** Case-insensitive comparisons are ASCII-repertoire only by design; not general Unicode case folding.

### FILE: `sources/gaming/wine/libs/icucommon/cstring.h`
- **Purpose:** Declarations/macros for ICU C-string utilities.
- **Important symbols/configuration:** wraps standard C funcs (`uprv_str*` macros), charset-family-selected `uprv_tolower`, strdup/compare/conversion APIs.
- **Dependencies:** `cmemory`, std C headers.
- **Integration role:** Central header for string operations used throughout ICU common internals.
- **Risks / study notes:** Macro wrapping can hide function boundaries/debugging; behavior intentionally differs from locale-sensitive libc in some cases.

### FILE: `sources/gaming/wine/libs/icucommon/cwchar.cpp`
- **Purpose:** Fallback implementations for wide-char ops when platform lacks them.
- **Important symbols/configuration:** guarded by `#if !U_HAVE_WCSCPY`, defines `uprv_wcscat/wcscpy/wcslen`.
- **Dependencies:** `cwchar.h`.
- **Integration role:** Portability shim for older/non-conforming libc environments.
- **Risks / study notes:** Simple loops assume valid NUL-terminated input; no bounds checking.

### FILE: `sources/gaming/wine/libs/icucommon/cwchar.h`
- **Purpose:** Internal wide-char abstraction header.
- **Important symbols/configuration:** maps to system `wc*` when available, otherwise declares ICU fallbacks; wraps `wcstombs/mbstowcs`.
- **Dependencies:** `utypes.h`, optional `<wchar.h>`.
- **Integration role:** Isolates wchar portability concerns from broader ICU code.
- **Risks / study notes:** Conversion wrappers inherit platform multibyte/wide-char behavior and locale dependence.

