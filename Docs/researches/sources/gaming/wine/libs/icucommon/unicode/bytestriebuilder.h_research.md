# Research: sources/gaming/wine/libs/icucommon/unicode/bytestriebuilder.h

Source group: `group-020088-dbde36b1249b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/unicode/appendable.h`
- **Purpose:** Defines `icu::Appendable`, a Unicode append sink abstraction (code unit/code point/string), plus `UnicodeStringAppendable` adapter.
- **Important symbols/config:** `U_SHOW_CPLUSPLUS_API` gate; pure virtual `appendCodeUnit()` as minimum contract; default implementations for `appendCodePoint()`, `appendString()`, `reserveAppendCapacity()`, `getAppendBuffer()`.
- **Dependencies:** `utypes.h`, `uobject.h`, forward `UnicodeString`.
- **Integration role:** Shared sink interface for APIs that can write into multiple destination types without templating every caller.
- **Risks:** Error reporting is out-of-band (no `UErrorCode` params), so implementers must enforce a safe “failed” state; buffer returned by `getAppendBuffer()` is short-lived and prefix-only for `appendString()`.
- **Study notes:** Compare semantics with `ByteSink` (`bytestream.h`); verify subclass behavior around allocation and no-copy append paths.

### `sources/gaming/wine/libs/icucommon/unicode/brkiter.h`
- **Purpose:** Core abstract `BreakIterator` API for text boundary detection (word/line/sentence/character) with locale-aware factories.
- **Important symbols/config:** `UCONFIG_NO_BREAK_ITERATION` compile stub path; `DONE=-1`; factory methods (`createWordInstance`, etc.); service registration (`registerInstance/unregister`) behind `!UCONFIG_NO_SERVICE`.
- **Dependencies:** `uobject`, `unistr`, `chariter`, `locid`, `ubrk`, `strenum`, `utext`, `umisc`.
- **Integration role:** Foundational boundary engine used by casing/titlecasing, text editing, selection, wrapping, and segmentation APIs.
- **Risks:** Lifetime/aliasing pitfalls (`setText` retains references; `setText(UText*)` shallow-clones); locale fallback warnings in status; registration ordering requirements (startup/shutdown) to avoid undefined behavior with caches.
- **Study notes:** Track distinction between `CharacterIterator`/`UText` backends and native index units; review rule status APIs for word-break category extraction.

### `sources/gaming/wine/libs/icucommon/unicode/bytestream.h`
- **Purpose:** Defines byte-output sink interface `ByteSink` and standard implementations.
- **Important symbols/config:** `Append()`, `AppendU8()` overloads (`char`/`char8_t`), `GetAppendBuffer()`, `Flush()`; `CheckedArrayByteSink`; template `StringByteSink<StringClass>`.
- **Dependencies:** `uobject.h`, `std_string.h`.
- **Integration role:** Common output abstraction for UTF-8 transforms (case mapping, IDNA UTF-8 APIs, trie helpers) with optional zero-copy append-buffer optimization.
- **Risks:** `CheckedArrayByteSink` truncates on overflow silently except `Overflowed()` flag; callers must handle result lengths and not assume full writes.
- **Study notes:** Review sink contract symmetry with `Appendable`; inspect consumers for required `Flush()` calls.

### `sources/gaming/wine/libs/icucommon/unicode/bytestrie.h`
- **Purpose:** Read/traverse a compact serialized trie mapping byte sequences to integer values.
- **Important symbols/config:** `BytesTrie`, traversal (`first/next/current`), value access (`getValue()`), state save/restore (`State`, `getState64/resetToState64`), `Iterator`.
- **Dependencies:** `stringpiece`, `uobject`, `ustringtrie`; forward `ByteSink`, `BytesTrieBuilder`, `CharString`, `UVector32`.
- **Integration role:** High-performance runtime lookup structure for byte-keyed tables encoded by `BytesTrieBuilder`.
- **Risks:** Aliased backing bytes must remain immutable/living; `getValue()` valid only after value-bearing result; 64-bit state is unchecked and only valid for identically initialized trie objects.
- **Study notes:** Understand node encoding constants (`kMinLinearMatch`, value/delta encodings) to debug traversal/data corruption issues.

### `sources/gaming/wine/libs/icucommon/unicode/bytestriebuilder.h`
- **Purpose:** Builder that collects unique byte-sequence/value pairs and serializes them into `BytesTrie` format.
- **Important symbols/config:** `add()`, `build()`, `buildStringPiece()`, `clear()`; inherits `StringTrieBuilder` and overrides node-writing primitives.
- **Dependencies:** `bytestrie.h`, `stringpiece.h`, `stringtriebuilder.h`.
- **Integration role:** Authoring/serialization side for compact trie data consumed by `BytesTrie`.
- **Risks:** Input keys must be unique; object lifecycle constraints after `build()` (must `clear()` before further `add()`); ownership transfer nuances between `build()` and `buildStringPiece()`.
- **Study notes:** Trace `writeValueAndType()/writeDeltaTo()` with `BytesTrie` decode constants for format compatibility.

### `sources/gaming/wine/libs/icucommon/unicode/caniter.h`
- **Purpose:** `CanonicalIterator` enumerates canonically equivalent strings for an input (NFD-based).
- **Important symbols/config:** Guarded by `!UCONFIG_NO_NORMALIZATION`; macro `CANITER_SKIP_ZEROES`; methods `setSource/reset/next`; internal `permute`.
- **Dependencies:** `uobject`, `unistr`; forward `Hashtable`, `Normalizer2`, `Normalizer2Impl`.
- **Integration role:** Specialized normalization/canonical-equivalence tooling, mainly for small-string analysis/testing-oriented workflows.
- **Risks:** Combinatorial explosion for larger strings (explicitly not optimized for long inputs); many heap-managed internal pieces arrays.
- **Study notes:** Focus on segment/equivalent extraction pipeline (`getEquivalents*`, `extract`) and memory cleanup (`cleanPieces()`).

### `sources/gaming/wine/libs/icucommon/unicode/casemap.h`
- **Purpose:** Low-level static case mapping APIs for UTF-16 and UTF-8 (lower/upper/title/fold), optionally recording edit mappings.
- **Important symbols/config:** `CaseMap` static methods; options include `U_OMIT_UNCHANGED_TEXT`, `U_EDITS_NO_RESET`, fold/title flags; title APIs gated by `!UCONFIG_NO_BREAK_ITERATION`.
- **Dependencies:** `stringpiece`, `uobject`; forward `BreakIterator`, `ByteSink`, `Edits`.
- **Integration role:** Core transform entry points used where callers need performance, explicit buffers/sinks, and index mapping via `Edits`.
- **Risks:** Source/destination must not overlap (buffer variants); `edits` undefined on failure; locale-sensitive/context-sensitive behavior can change string length.
- **Study notes:** Compare sink-based UTF-8 overloads vs buffer-returning overloads; validate options interplay with titlecasing boundary iterator behavior.

### `sources/gaming/wine/libs/icucommon/unicode/char16ptr.h`
- **Purpose:** Wrapper types for safe-ish implicit conversion to `char16_t*` from bit-compatible pointer types, plus helpers to `UChar*`/`OldUChar*`.
- **Important symbols/config:** `Char16Ptr`, `ConstChar16Ptr`; `U_ALIASING_BARRIER` macro path (`clang/gcc asm volatile`); conditional constructors (`uint16_t*`, `wchar_t*` when width 2).
- **Dependencies:** `utypes.h`, `<cstddef>`.
- **Integration role:** Cross-platform ABI/aliasing bridge in mixed `char16_t`/`UChar`/legacy code during ICU API transitions.
- **Risks:** Relies on bit-compatibility assumptions; aliasing barriers are compiler/platform-conditional; misuse can still violate strict aliasing on unsupported compilers.
- **Study notes:** Check build-time macros (`U_CHAR16_IS_TYPEDEF`, `U_SIZEOF_WCHAR_T`) to know which conversions exist.

### `sources/gaming/wine/libs/icucommon/unicode/chariter.h`
- **Purpose:** Abstract forward and bidirectional/random-access character iteration interfaces over Unicode text.
- **Important symbols/config:** `ForwardCharacterIterator` (minimal forward API) and `CharacterIterator` (full API); `DONE=0xffff`; origin enum `kStart/kCurrent/kEnd`.
- **Dependencies:** `uobject.h`, `unistr.h`.
- **Integration role:** Common polymorphic text cursor interface used by boundary analysis and legacy/new iteration code.
- **Risks:** Mixing code-unit and code-point iteration can break surrogate handling assumptions; implementers must keep base indices (`begin/end/pos/textLength`) consistent.
- **Study notes:** Prefer post-increment APIs (`nextPostInc`/`next32PostInc`) for efficiency; verify invariants around `setIndex32` and `move32`.

### `sources/gaming/wine/libs/icucommon/unicode/dtintrv.h`
- **Purpose:** Simple `DateInterval` value object holding `fromDate`/`toDate` (`UDate` pair).
- **Important symbols/config:** getters, equality/inequality, clone, ICU RTTI methods (`getStaticClassID/getDynamicClassID`).
- **Dependencies:** `uobject.h`.
- **Integration role:** Transport type for date interval formatting and related APIs.
- **Risks:** No validation of chronological ordering in header contract; semantics depend on consumer expectations.
- **Study notes:** Check formatter code for assumptions (`from <= to`) and timezone interpretation.

### `sources/gaming/wine/libs/icucommon/unicode/edits.h`
- **Purpose:** Records structural string edit spans (changed vs unchanged) and supports index mapping between source/destination.
- **Important symbols/config:** `addUnchanged`, `addReplace`, `lengthDelta`, `mergeAndAppend`; nested `Edits::Iterator` with fine/coarse and changes-only modes.
- **Dependencies:** `uobject.h`; forward `UnicodeString`.
- **Integration role:** Enables styled-text-safe transforms and source/destination index reconciliation (heavily used by case mapping APIs).
- **Risks:** Undefined iterator state after out-of-bounds searches; mapping inside change spans collapses to edit end (not precise interior mapping); internal error state must be propagated via `copyErrorTo`.
- **Study notes:** Understand iterator flavors and when coarse merging is acceptable vs fine-grained edits needed.

### `sources/gaming/wine/libs/icucommon/unicode/enumset.h`
- **Purpose:** Internal template `EnumSet<T,min,limit>` implementing compact enum-backed boolean flags.
- **Important symbols/config:** bit operations `add/remove/contains/set/get`; validity checks; internal API-oriented.
- **Dependencies:** `utypes.h`.
- **Integration role:** Lightweight replacement for multiple boolean fields in ICU internals.
- **Risks:** Bit width fixed to `uint32_t` (effective max ~32 enum slots); no runtime guard in `flag()` if enum out of range unless callers validate.
- **Study notes:** Confirm enum ranges for each instantiation to avoid overflow/undefined shifts.

### `sources/gaming/wine/libs/icucommon/unicode/errorcode.h`
- **Purpose:** C++ wrapper `ErrorCode` around `UErrorCode` for ergonomic C/C++ ICU API calls.
- **Important symbols/config:** conversion operators to `UErrorCode&`/`*`; `assertSuccess()` hook via virtual `handleFailure()`.
- **Dependencies:** `uobject.h`.
- **Integration role:** RAII-friendly error handling base class for custom policies (throw/log/assert) while preserving ICU status style.
- **Risks:** Base destructor does nothing; automatic failure handling requires subclass destructor logic; throwing from destructors remains dangerous.
- **Study notes:** Good pattern anchor for project-specific error adapters; inspect existing subclasses in repo.

### `sources/gaming/wine/libs/icucommon/unicode/filteredbrk.h`
- **Purpose:** `FilteredBreakIteratorBuilder` wraps a `BreakIterator` with suppression exceptions (e.g., avoid sentence break after “Mr.”).
- **Important symbols/config:** Active only when both break iteration and filtered break iteration are enabled; creation via locale defaults or empty builder; `suppressBreakAfter/unsuppressBreakAfter`.
- **Dependencies:** `brkiter.h`.
- **Integration role:** CLDR segmentation-exception layer on top of base break iterators.
- **Risks:** Ownership transfer (`adoptBreakIterator`) can lead to use-after-adopt mistakes; behavior changes with locale exception data.
- **Study notes:** Distinguish “suppress boundary” (removal only) from creating new boundaries; review deprecated `build()` aliasing.

### `sources/gaming/wine/libs/icucommon/unicode/icudataver.h`
- **Purpose:** C API declaration to fetch ICU data version from resource bundle.
- **Important symbols/config:** `U_ICU_VERSION_BUNDLE`, `U_ICU_DATA_KEY`, `u_getDataVersion(...)`.
- **Dependencies:** `utypes.h` only.
- **Integration role:** Runtime validation/introspection of ICU data package compatibility.
- **Risks:** Depends on resource availability; caller must pass and inspect `UErrorCode*`.
- **Study notes:** Useful for startup diagnostics in packaged environments (e.g., Wine-distributed ICU data sets).

### `sources/gaming/wine/libs/icucommon/unicode/icuplug.h`
- **Purpose:** Internal C plugin framework for runtime-loaded ICU extension modules.
- **Important symbols/config:** Gated by `UCONFIG_ENABLE_PLUGINS`; plugin token `UPLUG_TOKEN`; reason/level enums; APIs for metadata, context, load/unload, iteration.
- **Dependencies:** `utypes.h`.
- **Integration role:** Startup-time extensibility and behavior injection, with config-file-driven loading.
- **Risks:** Marked internal/tech preview; ordering constraints between low/high-level plugins and ICU initialization; thread-safety caveat for plugin iteration; dynamic library/security surface.
- **Study notes:** If enabled in product builds, audit config sources and library load paths; confirm cleanup/unload behavior (`uplug_setPlugNoUnload`).

### `sources/gaming/wine/libs/icucommon/unicode/idna.h`
- **Purpose:** C++ `IDNA` abstraction (UTS #46 implementation) for label/domain ASCII/Unicode conversion, including UTF-8 variants.
- **Important symbols/config:** Available only if `!UCONFIG_NO_IDNA`; factory `createUTS46Instance(options)`; result/error container `IDNAInfo`.
- **Dependencies:** `bytestream.h`, `stringpiece.h`, `uidna.h`, `unistr.h`.
- **Integration role:** Core internationalized domain processing for DNS/display pipelines.
- **Risks:** Error outcomes are primarily in `IDNAInfo` (not always fatal `UErrorCode`); transitional/nontransitional option differences can alter output; severe label errors can leave Unicode in ASCII path.
- **Study notes:** Track `UIDNA_*` option semantics and how `IDNAInfo::isTransitionalDifferent()` should influence caller policy.

### `sources/gaming/wine/libs/icucommon/unicode/localebuilder.h`
- **Purpose:** Stateful builder for constructing syntactically well-formed `Locale` objects and BCP 47-compatible fields/extensions.
- **Important symbols/config:** `setLanguageTag`, granular setters (`setLanguage/script/region/variant`), extension APIs, Unicode locale attribute/keyword APIs, `build()`, internal status tracking.
- **Dependencies:** `locid.h`, `localematcher.h`, `stringpiece.h`, `uobject.h`.
- **Integration role:** Safer locale construction/mutation layer than direct constructors, used when validating user/config locale inputs.
- **Risks:** Builder stores internal error state and many setters become no-ops after failure until `clear()`; subtle difference between empty string and null-type semantics for keywords.
- **Study notes:** Understand normalization behavior (e.g., region uppercasing, variant lowercasing) and how `copyErrorTo()` integrates with external status handling.

### `sources/gaming/wine/libs/icucommon/unicode/localematcher.h`
- **Purpose:** Immutable locale negotiation engine matching desired locales to supported locales with CLDR distance data.
- **Important symbols/config:** `LocaleMatcher::Builder`; options enums (`ULocMatchFavorSubtag`, `ULocMatchDemotion`, `ULocMatchDirection`); `Result` including `makeResolvedLocale()`.
- **Dependencies:** `locid.h`, `stringpiece.h`, `uobject.h`; internal structures (`LSR`, `LocaleDistance`, `XLikelySubtags`, `UHashtable`, `UVector`).
- **Integration role:** Central accept-language/user-locale resolution for internationalized application fallback.
- **Risks:** Behavior depends on CLDR distance data and may shift across ICU/CLDR updates; supported-locale ordering only partially determines outcomes due to preference stratification and LSR collapsing.
- **Study notes:** Evaluate builder knobs (`setMaxDistance`, demotion, direction) against product UX expectations; inspect resolved-locale extension carry-over semantics.

