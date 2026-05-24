# Research: sources/gaming/wine/libs/icucommon/unistr_titlecase_brkiter.cpp

Source group: `group-020081-0dfce7f19942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/unisetspan.cpp`
- **Purpose:** Implements `UnicodeSetStringSpan` runtime for `span()`/`spanBack()` in UTF-16 and UTF-8, including `CONTAINED`, `SIMPLE` (longest-match), and `NOT_CONTAINED`.
- **Important symbols/config:** `OffsetList` (circular offset-flag buffer), `makeSpanLengthByte()`, `LONG_SPAN`/`ALL_CP_CONTAINED` encoding usage, helpers like `matches16CPB()`, `spanOne*()` and `spanNot*()` paths.
- **Dependencies:** `UnicodeSet`, `UnicodeString`, `UVector`, UTF-8/UTF-16 macros (`U8_*`, `U16_*`), `u_strToUTF8`, ICU memory utilities (`uprv_malloc`, `uprv_free`).
- **Integration role:** Performance-critical bridge for UnicodeSet entries that include strings (not just code points); precomputes per-string overlap metadata and optional UTF-8 copies.
- **Risks:** Highly stateful control flow with overlap/backtracking; subtle boundary correctness around surrogates and UTF-8 trail bytes; OOM paths disable string-span behavior by zeroing max lengths.
- **Study notes:** Read constructor metadata layout first, then trace one loop in `span()` (`offsets`, `spanLength`, `pos/rest`) before comparing with `spanBack()` and UTF-8 variants.

### `sources/gaming/wine/libs/icucommon/unisetspan.h`
- **Purpose:** Declares `UnicodeSetStringSpan` and mode flags for direction/encoding/condition combinations.
- **Important symbols/config:** Bitmask enums (`FWD`, `BACK`, `UTF16`, `UTF8`, `CONTAINED`, `NOT_CONTAINED`, `ALL`), special span-byte sentinels (`LONG_SPAN`, `ALL_CP_CONTAINED`), inline `needsStringSpanUTF16/UTF8()`.
- **Dependencies:** `unicode/uniset.h`, `UVector`/`UnicodeString` usage implied via members and ctor signature.
- **Integration role:** Internal contract used by UnicodeSet machinery to decide whether fast code-point-only span is enough or string-aware span logic is needed.
- **Risks:** Packed shared metadata block (`utf8Lengths` + span lengths + UTF-8 bytes) is memory-layout-sensitive.

### `sources/gaming/wine/libs/icucommon/unistr.cpp`
- **Purpose:** Core `UnicodeString` implementation (storage model, constructors, assignment/move, append/replace, extraction, UTF conversion helpers, indexing/search, reversal, padding, hashing, buffer APIs).
- **Important symbols/config:** Refcounted heap buffer + short-string stack buffer + alias modes (`kShortString`, `kLongString`, `kReadonlyAlias`, `kWritableAlias`), `cloneArrayIfNeeded()`, `kMaxCapacity`, `kOpenGetBuffer` contract.
- **Dependencies:** ICU C APIs (`u_str*`, `u_mem*`, UTF macros), atomics (`umtx_atomic_*`), memory helpers, `ByteSink`, `Appendable`.
- **Integration role:** Foundational text container used across ICU common library and wrappers (`Replaceable`, hash utilities).
- **Risks:** Complex aliasing/COW semantics; overlap/self-append and buffer ownership edge cases; open-buffer misuse can corrupt invariants; many error paths transition to bogus state.
- **Study notes:** Learn lifecycle via `allocate()`/`releaseArray()`/`cloneArrayIfNeeded()` first; then mutation hot paths (`doReplace`, `doAppend`).

### `sources/gaming/wine/libs/icucommon/unistr_case.cpp`
- **Purpose:** Case-insensitive compare and core case-mapping mutation pipeline for `UnicodeString`.
- **Important symbols/config:** `doCaseCompare()` via `u_strcmpFold`; `caseMap()` with two strategies (in-place/temp buffer vs `Edits` + replacement list); `foldCase()`.
- **Dependencies:** `casemap`, `ucasemap_imp`, `Edits`, optional `BreakIterator`.
- **Integration role:** Shared engine for lower/upper/title/fold operations, minimizing reallocations for common “few edits” case.
- **Risks:** Error-state propagation to bogus string; overflow path allocates forced new buffer and relies on old pointer lifetime; iterator text must reflect original buffer during mapping.
- **Study notes:** Compare “short/writable” path vs “long/collect-edits” path to understand performance behavior.

### `sources/gaming/wine/libs/icucommon/unistr_case_locale.cpp`
- **Purpose:** Locale-sensitive `toLower()`/`toUpper()` wrappers that may consult default locale.
- **Important symbols/config:** `ustrcase_getCaseLocale(NULL|locale.getBaseName())`, calls `caseMap(... ustrcase_internalToLower/Upper)`.
- **Dependencies:** `Locale`, `ucasemap`, `ucasemap_imp`.
- **Integration role:** Separates locale-dependent case APIs from core implementation to reduce dependency cycles.
- **Risks:** Behavior depends on runtime locale resolution and case-locale mapping logic.

### `sources/gaming/wine/libs/icucommon/unistr_cnv.cpp`
- **Purpose:** Codepage conversion constructors and extraction paths (`UnicodeString` <-> bytes via `UConverter`).
- **Important symbols/config:** Conditional build `#if !UCONFIG_NO_CONVERSION`; fast UTF-8/default-converter paths; “invariant character” path when codepage is empty string; `doCodepageCreate()` growth loop.
- **Dependencies:** `ucnv`, `ustr_cnv`, default converter cache (`u_getDefaultConverter`), `u_strFrom/ToUTF8WithSub`.
- **Integration role:** Legacy and explicit-encoding interoperability layer for non-UTF8 and named codepages.
- **Risks:** API mixes `uint32_t`/`int32_t` capacities (careful pinning to avoid pointer wrap); conversion errors can partially process then set bogus; converter state/reset correctness matters.
- **Study notes:** Track conversion in two stages: preflight/growth and final terminate (`u_terminateChars`).

### `sources/gaming/wine/libs/icucommon/unistr_props.cpp`
- **Purpose:** Property-dependent string ops; this file currently provides `UnicodeString::trim()`.
- **Important symbols/config:** Uses `u_isWhitespace()` plus explicit ASCII space check; scans both ends with `U16_NEXT/PREV`.
- **Dependencies:** `uchar`, UTF-16 macros.
- **Integration role:** Keeps character-property-dependent logic isolated from `unistr.cpp`.
- **Risks:** In-place mutation via `setLength()` and `doReplace()`; semantics follow ICU whitespace definition plus U+0020.

### `sources/gaming/wine/libs/icucommon/unistr_titlecase_brkiter.cpp`
- **Purpose:** BreakIterator-based titlecasing APIs (`toTitle` overloads).
- **Important symbols/config:** `#if !UCONFIG_NO_BREAK_ITERATION`; `ustrcase_getTitleBreakIterator()`, `ustrcase_internalToTitle`.
- **Dependencies:** `BreakIterator`, `Locale`, `ucasemap_imp`.
- **Integration role:** Locale+boundary aware titlecasing entry points, split out to avoid dependency cycles.
- **Risks:** If iterator acquisition fails, string becomes bogus; option handling delegated to internal titlecase helper.

### `sources/gaming/wine/libs/icucommon/unorm.cpp`
- **Purpose:** Legacy C normalization API wrappers around `Normalizer2`/`unorm2`.
- **Important symbols/config:** `unorm_quickCheck*`, `unorm_isNormalized*`, `unorm_normalize`, iterator APIs (`unorm_next/previous`), `unorm_concatenate`; optional `UNORM_UNICODE_3_2` via `FilteredNormalizer2`.
- **Dependencies:** `Normalizer2Factory`, `FilteredNormalizer2`, `UCharIterator`, `UnicodeSet` 3.2 filter.
- **Integration role:** Compatibility surface preserving older `unorm_*` APIs while delegating core logic to newer normalizer stack.
- **Risks:** Argument overlap checks (notably concatenate right/dest) must hold; iterator chunking depends on `hasBoundaryBefore()` behavior.

### `sources/gaming/wine/libs/icucommon/unormcmp.cpp`
- **Purpose:** Implements `unorm_compare()` for canonical-equivalence-aware and optional case-insensitive comparison.
- **Important symbols/config:** Internal `_COMPARE_EQUIV`; core `unorm_cmpEquivFold()` with small decomposition/folding stacks; `_normalize()` pre-step with FCD or NFD depending options (Turkic-I handling).
- **Dependencies:** `Normalizer2Impl`, `ucase_toFullFolding`, normalization factories, UnicodeSet filter for Unicode 3.2 mode.
- **Integration role:** High-level “canonical caseless compare” implementation used by legacy normalization compare API.
- **Risks:** Very subtle surrogate/backtracking logic; assumptions documented about case-fold preserving FCD/NFD; difficult to maintain and test without edge-case corpus.
- **Study notes:** Read comments before code; then trace one mismatch path through fold/decompose push-pop levels.

### `sources/gaming/wine/libs/icucommon/unormimp.h`
- **Purpose:** Internal constants and data-format documentation for legacy normalization data (`unorm.icu`).
- **Important symbols/config:** Bit masks for norm32/aux trie, index enums (`_NORM_INDEX_*`, `_NORM_SET_INDEX_*`), decomposition flag masks, NX options.
- **Dependencies:** `udataswp.h`; gated by `!UCONFIG_NO_NORMALIZATION`.
- **Integration role:** Shared spec header for runtime/data-generation code interpreting normalization tries and extra data blobs.
- **Risks:** Format coupling: any mismatch with generated data format breaks normalization behavior.

### `sources/gaming/wine/libs/icucommon/uobject.cpp`
- **Purpose:** Base object/runtime allocation plumbing (`UMemory` new/delete overrides, `UObject` basics).
- **Important symbols/config:** Active under `U_OVERRIDE_CXX_ALLOCATION`; routes allocations to `uprv_malloc/free`; `uprv_deleteUObject()` C API helper.
- **Dependencies:** `unicode/uobject.h`, `cmemory.h`.
- **Integration role:** Ensures ICU C++ object allocation can be centralized/overridden independent of global `new/delete`.
- **Risks:** Binary compatibility implications when customized; allocator mismatch would be catastrophic.

### `sources/gaming/wine/libs/icucommon/uposixdefs.h`
- **Purpose:** Central POSIX feature-test macro setup for implementation files.
- **Important symbols/config:** Defines `_XOPEN_SOURCE` (default 600), conditional `_XOPEN_SOURCE_EXTENDED`, Solaris C99 workaround in C++, macOS GCC `_POSIX_C_SOURCE`.
- **Dependencies:** None by design; must be included before system headers.
- **Integration role:** Prevents platform-header API visibility issues in POSIX-dependent source files.
- **Risks:** Include-order critical; wrong macro values can silently change API declarations/behavior.

### `sources/gaming/wine/libs/icucommon/uprefs.cpp`
- **Purpose:** Windows-only user-preferences bridge from NLS settings to BCP47 Unicode extension subtags.
- **Important symbols/config:** Build guards `U_PLATFORM_USES_ONLY_WIN32_API && UCONFIG_USE_WINDOWS_PREFERENCES_LIBRARY`; mapping helpers for calendar/sort/weekday/hour cycle/measurement/currency; `uprefs_getBCP47Tag()` aggregator.
- **Dependencies:** Win32 `GetLocaleInfoEx`, ICU `CharString`, `u_strToUTF8`, memory helpers, optional test wrapper (`UPREFS_TEST`).
- **Integration role:** Produces a canonicalized locale tag with `-u` extensions representing user regional preferences.
- **Risks:** Mapping incompleteness returns `U_UNSUPPORTED_ERROR` and fallback warning; Windows/NLS constant drift; manual string parsing (`_` sort suffix, quoted time pattern scanning) can miss unusual formats.
- **Study notes:** Follow status-handling macros; unsupported mapping is intentionally downgraded to warning when building the final tag.

### `sources/gaming/wine/libs/icucommon/uprefs.h`
- **Purpose:** Public declaration for Windows preferences API.
- **Important symbols/config:** Declares `int32_t uprefs_getBCP47Tag(char*, int32_t, UErrorCode*)` under same Win32/config guards.
- **Dependencies:** `platform.h`, `utypes.h`.
- **Integration role:** Stable header entry point for callers retrieving user preference BCP47 tag.
- **Risks:** Guarded availability means callers must compile-conditionally handle absence on non-Windows or disabled builds.

