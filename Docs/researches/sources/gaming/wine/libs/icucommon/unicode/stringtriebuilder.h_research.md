# Research: sources/gaming/wine/libs/icucommon/unicode/stringtriebuilder.h

Source group: `group-020090-c46a4bcce9bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/unicode/rep.h`
- **Purpose:** Declares `Replaceable`, an abstract C++ text container interface for in-place replace/copy operations while preserving per-character metadata.
- **Important symbols/config:** `Replaceable::extractBetween()`, `handleReplaceBetween()`, `copy()`, `hasMetaData()`, `clone()`, and protected virtuals `getLength()/getCharAt()/getChar32At()`. Enabled only under `U_SHOW_CPLUSPLUS_API`.
- **Dependencies:** `utypes.h`, `uobject.h`, forward `UnicodeString`.
- **Integration role:** Used by ICU text-transform/transliteration-style APIs that need mutable text abstraction beyond plain `UnicodeString`.
- **Risks:** Metadata-preservation rules are contractual, not enforced; subclasses can easily violate no-op replacement semantics and break higher-level algorithms.
- **Study notes:** Implementations are in `unistr.cpp` (no `rep.cpp`), so behavior details require following that file.

## `sources/gaming/wine/libs/icucommon/unicode/resbund.h`
- **Purpose:** C++ wrapper class `ResourceBundle` over ICU C resource bundle API for locale data access.
- **Important symbols/config:** Many constructors for package/locale forms; data access (`getString`, `getBinary`, `getIntVector`, `getUInt`, `getInt`), iteration (`hasNext`, `getNext`, `resetIterator`), lookup (`get(index|key)`), locale/version APIs, RTTI helpers. Deprecated/internal APIs gated by `U_HIDE_DEPRECATED_API` and `U_HIDE_INTERNAL_API`.
- **Dependencies:** `ures.h`, `unistr.h`, `locid.h`, `uobject.h`.
- **Integration role:** Primary C++ entrypoint for ICU locale resource consumption (formatting data, locale metadata, etc.).
- **Risks:** Fallback/default-locale warnings (`U_USING_FALLBACK_WARNING`, `U_USING_DEFAULT_WARNING`) can hide missing locale assets if callers only check hard failures.
- **Study notes:** Ownership semantics matter (`fResource`, `fLocale`), and C/C++ bridge constructor from `UResourceBundle*` copies rather than adopts.

## `sources/gaming/wine/libs/icucommon/unicode/schriter.h`
- **Purpose:** Declares `StringCharacterIterator`, a concrete `UCharCharacterIterator` over `UnicodeString` (full string or subrange).
- **Important symbols/config:** Constructors with range/position variants, `setText()`, `getText()`, equality operator, `clone()`, class-ID methods.
- **Dependencies:** `chariter.h`, `uchriter.h`, `UnicodeString`.
- **Integration role:** Adapter for APIs that consume `CharacterIterator` while source data is `UnicodeString`.
- **Risks:** Several constructors explicitly document undefined behavior for out-of-range positions; callers must validate bounds.
- **Study notes:** Stores an internal copy of `UnicodeString` (`text`), so iterator lifetime is decoupled from original argument.

## `sources/gaming/wine/libs/icucommon/unicode/simpleformatter.h`
- **Purpose:** Defines `SimpleFormatter`, a lightweight MessageFormat subset for numbered placeholders only.
- **Important symbols/config:** `applyPattern*`, `getArgumentLimit()`, fixed-arity `format()` overloads, generic `formatAndAppend()/formatAndReplace()`, internal compiled pattern encoding in `compiledPattern`.
- **Dependencies:** `unistr.h`; friend to `number::impl::SimpleModifier`.
- **Integration role:** Fast path for simple pattern substitution in ICU internals, especially number-format modifier plumbing.
- **Risks:** Alias constraints (`appendTo/result` must not conflict with certain inputs) and argument-limit preconditions are easy to misuse.
- **Study notes:** Pattern compiler stores arg limit at index 0 and interleaves literal segments/arg markers; useful when debugging formatting offsets.

## `sources/gaming/wine/libs/icucommon/unicode/std_string.h`
- **Purpose:** Central ICU header for safe `<string>` inclusion in C++ API builds.
- **Important symbols/config:** `U_SHOW_CPLUSPLUS_API` gate; workaround forward-decl of `std::type_info` for older `libstdc++` bug.
- **Dependencies:** `utypes.h`, standard `<string>`.
- **Integration role:** Normalizes standard string include behavior across ICU headers/platforms.
- **Risks:** Seemingly trivial header but affects ABI/compile compatibility in mixed toolchains.
- **Study notes:** Historical compatibility shim indicates this code targets broad compiler/runtime ranges.

## `sources/gaming/wine/libs/icucommon/unicode/strenum.h`
- **Purpose:** Abstract `StringEnumeration` base for enumerating strings in `char*`, `char16_t*`, or `UnicodeString` forms.
- **Important symbols/config:** Core pure virtuals `count()` and `reset()`, default-convertible `next()/unext()/snext()`, buffer helpers `ensureCharsCapacity()`, `setChars()`.
- **Dependencies:** `uobject.h`, `unistr.h`.
- **Integration role:** C++ side of ICU enumeration patterns, complementing C `uenum` style APIs.
- **Risks:** Returned pointers are invalidated by subsequent iterator calls/reset/destruction; easy lifetime bug source.
- **Study notes:** Subclasses must override at least one of `next()`/`snext()` to avoid conversion-loop pitfalls alluded to in comments.

## `sources/gaming/wine/libs/icucommon/unicode/stringoptions.h`
- **Purpose:** Defines shared bitmask constants for case mapping, titlecasing, edits tracking, and string comparison behaviors.
- **Important symbols/config:** `U_FOLD_CASE_*`, `U_TITLECASE_*`, `U_EDITS_NO_RESET`, `U_OMIT_UNCHANGED_TEXT`, `U_COMPARE_*`, `UNORM_INPUT_IS_FCD`.
- **Dependencies:** `utypes.h`.
- **Integration role:** Cross-header option contract used by `ucasemap`, normalization, string compare, and titlecase APIs.
- **Risks:** Bit reuse across unrelated APIs is intentional; passing wrong option sets to the wrong API can silently alter behavior.
- **Study notes:** Comments document mask ownership in internal headers; good map for tracing option interpretation paths.

## `sources/gaming/wine/libs/icucommon/unicode/stringpiece.h`
- **Purpose:** `StringPiece` is a non-owning, read-only byte-span wrapper (`const char*` + length), ICU-style analog to string view.
- **Important symbols/config:** Constructors from C strings, `std::string`, generic `data()/size()` types, and optional `char8_t`/`u8string` support; mutators `set`, `remove_prefix/suffix`; search/compare APIs.
- **Dependencies:** `uobject.h`, `std_string.h`, `<type_traits>`, `<cstddef>`.
- **Integration role:** Avoids copy-heavy conversions in APIs that accept UTF-8/byte slices.
- **Risks:** Lifetime is external; `ptr_` can dangle. `data()` may be non-NUL-terminated or contain embedded NULs, unsafe for C string consumers.
- **Study notes:** Template constructor intentionally supports `std::string_view`-like types via `data()/size()` detection.

## `sources/gaming/wine/libs/icucommon/unicode/stringtriebuilder.h`
- **Purpose:** Abstract base for trie serialization builders (`BytesTrieBuilder`/`CharsTrieBuilder`) with node dedup and compacting strategies.
- **Important symbols/config:** Build option enum `UStringTrieBuildOption` (`FAST`/`SMALL`); extensive internal node hierarchy (`Node`, `ValueNode`, `LinearMatchNode`, `Branch*Node`), node hashing/equality, register/dedup methods.
- **Dependencies:** `uobject.h`, internal `UHashtable`.
- **Integration role:** Core infrastructure to compile string-keyed tries used by ICU lookup/state machines.
- **Risks:** Heavy use of internal APIs (`U_HIDE_INTERNAL_API`) and ownership-transfer semantics; misuse can cause memory errors or incorrect trie sharing.
- **Study notes:** Right-edge-first numbering/writing logic is key to correct backward serialization and duplicate suppression.

## `sources/gaming/wine/libs/icucommon/unicode/symtable.h`
- **Purpose:** Interface/mixin for symbol-name resolution and symbol-reference parsing (`$name`) in rule-based text processing.
- **Important symbols/config:** `SYMBOL_REF` (`$`), pure virtual `lookup()`, `lookupMatcher()`, `parseReference()`.
- **Dependencies:** `uobject.h`; forward declarations `ParsePosition`, `UnicodeFunctor`, `UnicodeSet`, `UnicodeString`.
- **Integration role:** Used by parser-driven components (notably transliteration rule engines) to bind symbolic variables/matchers.
- **Risks:** Parsing semantics are implementation-defined beyond contract; inconsistencies can desync rule parsing and lookup.
- **Study notes:** Not derived from `UObject` by design (interface-only class), so RTTI/object lifecycle differs from most ICU C++ classes.

## `sources/gaming/wine/libs/icucommon/unicode/ubidi.h`
- **Purpose:** Main C API for Unicode Bidirectional Algorithm processing, including paragraph/line resolution, run extraction, mapping, reordering, and inverse/variant modes.
- **Important symbols/config:** Types `UBiDi`, `UBiDiLevel`, enums `UBiDiDirection`, `UBiDiReorderingMode`, `UBiDiReorderingOption`; lifecycle `ubidi_open/openSized/close`; processing `ubidi_setPara`, `ubidi_setLine`; run/map APIs; output APIs `ubidi_writeReordered`/`ubidi_writeReverse`; option bits like `UBIDI_DO_MIRRORING`.
- **Dependencies:** `utypes.h`, `uchar.h`; C++ local pointer helper under `U_SHOW_CPLUSPLUS_API`.
- **Integration role:** Foundational bidi engine for layout/text rendering pipelines and higher-level wrappers.
- **Risks:** Many preconditions (buffer sizes, parent/child object lifetime, streaming processed length vs source length). Incorrect option/mode combinations can produce unexpected mappings or non-roundtrippable output.
- **Study notes:** Header docs are unusually rich and include algorithmic caveats (surrogate/combining ordering, mapping invalid values), worth treating as normative usage guidance.

## `sources/gaming/wine/libs/icucommon/unicode/ubiditransform.h`
- **Purpose:** Higher-level bidi transformation engine for converting between logical/visual orders with optional mirroring and Arabic shaping.
- **Important symbols/config:** `UBiDiOrder` (`LOGICAL`/`VISUAL`), `UBiDiMirroring`, opaque `UBiDiTransform`, `ubiditransform_transform()`, lifecycle open/close.
- **Dependencies:** `ubidi.h`, `uchar.h`, `utypes.h`; C++ local pointer helper.
- **Integration role:** Convenience orchestration over `ubidi_setPara` + reorder + shaping for end-to-end layout form conversions.
- **Risks:** Not thread-safe when reusing one `UBiDiTransform`; visual-RTL combinations require extra reverse handling and are only partially native to `UBiDi`.
- **Study notes:** Direction indicator bits in shaping options are engine-managed; caller-provided direction shaping flags are ignored.

## `sources/gaming/wine/libs/icucommon/unicode/ubrk.h`
- **Purpose:** C API for ICU BreakIterator (character/word/line/sentence boundaries), including locale/rule-based and binary-rule initialization.
- **Important symbols/config:** `UBreakIteratorType`, `UBRK_DONE`, status tag enums (`UWordBreak`, `ULineBreakTag`, `USentenceBreakTag`), constructors (`ubrk_open`, `ubrk_openRules`, `ubrk_openBinaryRules`), traversal (`next/previous/following/...`), rule status retrieval, locale query, binary rule export.
- **Dependencies:** `uloc.h`, `utext.h`, `parseerr.h`; optional C++ local pointer helper.
- **Integration role:** Core segmentation API used by tokenization, editing, line wrapping, and titlecasing support.
- **Risks:** Iterators alias underlying text; moved/freed/modified input without refresh causes invalid behavior. Rule binaries are version/platform dependent.
- **Study notes:** `setUText()` returns native indices of backing encoding (e.g., UTF-8 byte indices), not always UTF-16 offsets.

## `sources/gaming/wine/libs/icucommon/unicode/ucasemap.h`
- **Purpose:** Service-object-based case mapping API (`UCaseMap`) for UTF-16 titlecase and UTF-8 lower/upper/title/fold operations.
- **Important symbols/config:** `ucasemap_open/close`, locale/options getters/setters, optional break-iterator adoption for titlecasing, conversion funcs `ucasemap_utf8ToLower/Upper/Title/FoldCase`, plus UTF-16 `ucasemap_toTitle`.
- **Dependencies:** `stringoptions.h`, `ustring.h`; break iterator dependency when `!UCONFIG_NO_BREAK_ITERATION`.
- **Integration role:** High-performance reusable casing context, avoiding repeated setup in batch transformations.
- **Risks:** Non-thread-safe titlecasing path due to mutable adopted break iterator; ownership transfer in `ucasemap_setBreakIterator()` can surprise callers.
- **Study notes:** UTF-8 APIs are direct transforms with buffer preflight semantics (capacity 0) and strict non-overlap requirements.

## `sources/gaming/wine/libs/icucommon/unicode/ucat.h`
- **Purpose:** POSIX-like message catalog wrapper (`u_catopen/u_catgets/u_catclose`) backed by ICU resource bundles.
- **Important symbols/config:** `u_nl_catd` typedef to `UResourceBundle*`; flattened key model `<set>%<msg>` for set/message addressing.
- **Dependencies:** `utypes.h`, `ures.h`.
- **Integration role:** Compatibility layer for code expecting `catopen/catgets`-style APIs while using ICU localization resources.
- **Risks:** Missing resource returns default string `s`, so callers can mask localization defects unless they inspect `UErrorCode`.
- **Study notes:** Locale fallback semantics mirror ICU resource behavior (requested -> fallback -> default/root), not strict POSIX catalog lookup behavior.

