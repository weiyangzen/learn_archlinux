# Research: sources/gaming/wine/libs/icucommon/unicode/messagepattern.h

Source group: `group-020089-0e98ea686512`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/unicode/localpointer.h`

- **Purpose**: ICU C++ RAII smart-pointer utilities without exceptions, covering single objects (`LocalPointer`), arrays (`LocalArray`), and C-style resources via `U_DEFINE_LOCAL_OPEN_POINTER`.
- **Important symbols/config**:
  - `LocalPointerBase<T>`: non-copyable, stack-only (`operator new` deleted), ownership helpers (`orphan()`, `adoptInstead()`).
  - `LocalPointer<T>` / `LocalArray<T>`: destructor + move semantics + `std::unique_ptr` interop.
  - `adoptInsteadAndCheckErrorCode(...)`: ICU-style error propagation (`U_MEMORY_ALLOCATION_ERROR`) without exceptions.
  - `U_HAVE_PLACEMENT_NEW` gates deleted placement-new overload.
- **Dependencies**: `unicode/utypes.h`, `<memory>`, ICU macros (`U_SUCCESS`, `U_NOEXCEPT`, `UBool`).
- **Integration role**: foundational ownership layer used across ICU C++ APIs (notably in `locid.h` templates) to avoid leaks and align with `UErrorCode` flow.
- **Risks**:
  - Base class destructor does not delete; correctness depends on using concrete subclasses.
  - Move assignment notes UB on self-move.
  - Raw alias access (`getAlias`, `operator->`) can outlive ownership if misused.
- **Study notes**: Compare with `std::unique_ptr` behavior; pay attention to how ICU adds explicit error-code patterns on top of RAII.

## `sources/gaming/wine/libs/icucommon/unicode/locdspnm.h`

- **Purpose**: abstract C++ interface for localized display names of locales and locale components.
- **Important symbols/config**:
  - `LocaleDisplayNames` (pure virtual interface).
  - Factory overloads: `createInstance(locale)`, `createInstance(locale, UDialectHandling)`, and context-array variant (`UDisplayContext*`).
  - Display APIs for locale, language, script (`char*` and `UScriptCode`), region, variant, key, and key-value.
  - Enabled only with `U_SHOW_CPLUSPLUS_API` and `!UCONFIG_NO_FORMATTING`.
- **Dependencies**: `locid.h`, `strenum.h`, `uscript.h`, `uldnames.h`, `udisplaycontext.h`.
- **Integration role**: user-facing naming layer used by formatting/UI code that needs human-readable locale metadata.
- **Risks**:
  - Factory returns raw pointer; caller ownership/lifetime must be handled correctly.
  - Behavior can vary by context settings and resolved display locale.
- **Study notes**: Track relationship between older `UDialectHandling` and newer context-based configuration.

## `sources/gaming/wine/libs/icucommon/unicode/locid.h`

- **Purpose**: primary ICU C++ `Locale` value type and locale-manipulation API.
- **Important symbols/config**:
  - Many static well-known locales (`getUS()`, `getFrench()`, etc.) and default locale APIs (`getDefault`, `setDefault`).
  - Constructors from language/country/variant/keywords and BCP47 (`forLanguageTag`, `toLanguageTag`).
  - Keyword APIs: legacy and Unicode keyword get/set/create enumeration.
  - Canonicalization/subtag APIs: `createCanonical`, `canonicalize`, `addLikelySubtags`, `minimizeSubtags`.
  - Embedded iterator interfaces (`Iterator`, `RangeIterator`, `ConvertingIterator`).
  - Template helpers use `LocalPointer<StringEnumeration>`.
- **Dependencies**: `bytestream.h`, `localpointer.h`, `stringpiece.h`, `uloc.h`, `putil.h`, `uobject.h`.
- **Integration role**: central locale identifier object consumed by nearly all ICU locale-sensitive services.
- **Risks**:
  - Locale validity is not strictly enforced at construction; bogus states possible (`isBogus`).
  - Mixed legacy-vs-Unicode keyword semantics can surprise callers.
  - Default-locale mutation is process-global and potentially disruptive.
- **Study notes**: Distinguish name forms (`getName` vs `getBaseName`) and understand error-code-first programming style.

## `sources/gaming/wine/libs/icucommon/unicode/messagepattern.h`

- **Purpose**: parser and compact part-list representation for ICU MessageFormat/Choice/Plural/Select patterns.
- **Important symbols/config**:
  - Enums: `UMessagePatternApostropheMode`, `UMessagePatternPartType`, `UMessagePatternArgType`.
  - `MessagePattern::Part` carries type/index/length/value/limit linkage.
  - Parse entry points: `parse`, `parseChoiceStyle`, `parsePluralStyle`, `parseSelectStyle`.
  - Query APIs: `countParts`, `getPart`, `getLimitPartIndex`, `getNumericValue`, `getPluralOffset`.
  - Helpers: `validateArgumentName`, `autoQuoteApostropheDeep`.
  - Gated by `!UCONFIG_NO_FORMATTING`.
- **Dependencies**: `parseerr.h`, `unistr.h`, ICU core types/macros.
- **Integration role**: internal syntax engine for higher-level formatting classes and tooling around message validation/conversion.
- **Risks**:
  - Complex nested grammar; off-by-one/index-limit errors are easy in consumers.
  - Apostrophe-mode differences can alter message behavior.
  - Internal limits (`MAX_LENGTH`, `MAX_VALUE`) imply overflow/error paths.
- **Study notes**: Treat it as a parse-event stream (parts) rather than AST objects; recursion is via part boundaries.

## `sources/gaming/wine/libs/icucommon/unicode/normalizer2.h`

- **Purpose**: modern ICU normalization API (NFC/NFD/NFKC/NFKD/NFKC_CF + custom data), immutable singleton-style instances.
- **Important symbols/config**:
  - Factories: `getNFCInstance()`, `getNFDInstance()`, `getNFKCInstance()`, `getNFKDInstance()`, `getNFKCCasefoldInstance()`, generic `getInstance(...)`.
  - Core ops: `normalize`, `normalizeSecondAndAppend`, `append`, `isNormalized`, `quickCheck`, `spanQuickCheckYes`.
  - UTF-8 specialized APIs with `ByteSink`/`Edits`: `normalizeUTF8`, `isNormalizedUTF8`.
  - Boundary/introspection APIs: `hasBoundaryBefore/After`, `isInert`, decomposition and composition helpers.
  - `FilteredNormalizer2` wraps a `Normalizer2` with `UnicodeSet`-based selective normalization.
  - Gated by `!UCONFIG_NO_NORMALIZATION`.
- **Dependencies**: `stringpiece.h`, `uniset.h`, `unistr.h`, `unorm2.h`.
- **Integration role**: canonical normalization backend reused by text processing, collation prep, and compatibility pathways.
- **Risks**:
  - Caller must not delete singleton instances from factories.
  - Error-code handling is mandatory; many methods are virtual with mode-specific behavior.
  - `FilteredNormalizer2` aliases external `Normalizer2`/`UnicodeSet`; lifetimes must outlive wrapper.
- **Study notes**: Learn boundary-based incremental normalization (`spanQuickCheckYes + normalizeSecondAndAppend`) for performance.

## `sources/gaming/wine/libs/icucommon/unicode/normlzr.h`

- **Purpose**: legacy `Normalizer` C++ API maintained for backward compatibility, mostly delegating to `Normalizer2`.
- **Important symbols/config**:
  - Deprecated static normalize/compose/decompose/quickCheck/isNormalized/concatenate.
  - Unique retained feature: `compare(...)` canonical-equivalence/case-folding comparison path.
  - Iterator-style normalization API (`next`, `previous`, `setIndexOnly`, etc.) over `CharacterIterator`.
  - Extensive deprecation guards (`U_HIDE_DEPRECATED_API`, `U_FORCE_HIDE_DEPRECATED_API`).
- **Dependencies**: `chariter.h`, `normalizer2.h`, `unorm.h`, `unistr.h`.
- **Integration role**: compatibility shim for older callers expecting classic API surface/iterator behavior.
- **Risks**:
  - Deprecated surface increases maintenance burden and migration risk.
  - DONE sentinel (`0xffff`) ambiguity with non-character code point noted in docs.
  - Mixed old/new option semantics can confuse implementations.
- **Study notes**: Prefer `Normalizer2` for new code; only use this header when supporting legacy interfaces.

## `sources/gaming/wine/libs/icucommon/unicode/parseerr.h`

- **Purpose**: C struct (`UParseError`) for detailed parse diagnostics beyond `UErrorCode`.
- **Important symbols/config**:
  - `U_PARSE_CONTEXT_LEN` fixed context buffer length (16).
  - `UParseError` fields: `line`, `offset`, `preContext`, `postContext`.
- **Dependencies**: `utypes.h`.
- **Integration role**: shared parse-error reporting contract used by rule/pattern parsers (e.g., message patterns, break rules).
- **Risks**:
  - Small fixed context buffers can truncate useful diagnostics.
  - Parsers may leave optional fields unsupported/empty.
- **Study notes**: Interpret `offset` relative to `line` only when `line >= 1`.

## `sources/gaming/wine/libs/icucommon/unicode/parsepos.h`

- **Purpose**: lightweight C++ parse cursor/error-index object used by formatter parsers.
- **Important symbols/config**:
  - `ParsePosition` fields: `index` and `errorIndex`.
  - Inline getters/setters, equality ops, clone, class ID RTTI helpers.
- **Dependencies**: `uobject.h`, `utypes.h`.
- **Integration role**: mutable state object passed between parse operations to continue from current position.
- **Risks**:
  - Shared mutable state can cause subtle bugs if reused incorrectly across independent parse flows.
  - No bounds validation in setters.
- **Study notes**: Keep parse success (`index` advance) and failure location (`errorIndex`) semantics separate.

## `sources/gaming/wine/libs/icucommon/unicode/platform.h`

- **Purpose**: core ICU platform/compiler feature detection and portability macro layer.
- **Important symbols/config**:
  - Platform IDs (`U_PF_*`) and resolver logic for `U_PLATFORM`.
  - Capability flags: Win32/POSIX/Linux-based/Darwin-based.
  - Endianness, integer-header availability, wchar sizing, `char16_t` support.
  - ABI/visibility/calling-convention macros: `U_EXPORT`, `U_IMPORT`, `U_EXPORT2`, `U_CALLCONV`.
  - C++ feature macros: `U_CPLUSPLUS_VERSION`, `U_NOEXCEPT`, `U_FALLTHROUGH`, etc.
- **Dependencies**: `uconfig.h`, `uvernum.h`; platform headers conditionally.
- **Integration role**: foundational compile-time contract that all ICU headers/code rely on.
- **Risks**:
  - Wrong macro detection causes pervasive ABI/behavior breakage.
  - Cross-compilation/toolchain edge cases can silently misconfigure types/features.
- **Study notes**: Any porting/debugging of ICU build issues usually starts here.

## `sources/gaming/wine/libs/icucommon/unicode/ptypes.h`

- **Purpose**: portable fixed-width integer type setup (`int8_t`...`uint64_t`) for ICU.
- **Important symbols/config**:
  - Forces `__STDC_LIMIT_MACROS` for C++.
  - Includes `platform.h` feature decisions (`U_HAVE_STDINT_H`, `U_HAVE_INTTYPES_H`).
  - Fallback typedef block when standard headers are absent.
- **Dependencies**: `<stddef.h>`, `platform.h`, optionally `<stdint.h>` / `<inttypes.h>`.
- **Integration role**: basic type foundation used transitively by most ICU APIs.
- **Risks**:
  - Fallback typedef assumptions may fail on unusual compilers/ABIs.
  - Conflicts possible if system headers partially define types.
- **Study notes**: Relevant mainly for very old/nonstandard toolchains.

## `sources/gaming/wine/libs/icucommon/unicode/putil.h`

- **Purpose**: C API for platform utility functions and file/path separator macros.
- **Important symbols/config**:
  - Data-path APIs: `u_getDataDirectory`, `u_setDataDirectory`.
  - Internal timezone override APIs (guarded internal API).
  - Separator macros: `U_FILE_SEP_CHAR`, `U_PATH_SEP_CHAR`, etc. based on Win32-vs-POSIX.
  - Invariant charset conversion helpers: `u_charsToUChars`, `u_UCharsToChars`.
- **Dependencies**: `utypes.h` plus platform macros transitively.
- **Integration role**: bootstrapping/runtime environment hooks for ICU data loading and minimal platform text conversions.
- **Risks**:
  - `u_setDataDirectory` and timezone directory setters are not thread-safe if called late.
  - `u_charsToUChars` helpers are only safe for invariant-character subset, not general charset conversion.
- **Study notes**: For real encoding conversion use conversion APIs (`ucnv`), not invariant helpers.

## `sources/gaming/wine/libs/icucommon/unicode/rbbi.h`

- **Purpose**: `RuleBasedBreakIterator` C++ API for rule-driven text boundary detection (word/line/sentence/etc.).
- **Important symbols/config**:
  - Constructors from source rules, precompiled binary rules, and `UDataMemory`.
  - Full break-iterator operations (`next`, `previous`, `following`, `preceding`, `isBoundary`, status APIs).
  - Rule metadata/status access: `getRules`, `getRuleStatus`, `getRuleStatusVec`, `getBinaryRules`.
  - Internal machinery references: break caches, dictionary engines, trie-driven state tables.
  - Enabled only with `!UCONFIG_NO_BREAK_ITERATION`.
- **Dependencies**: `brkiter.h`, `udata.h`, `parseerr.h`, `schriter.h`, plus internal RBBI structs/classes.
- **Integration role**: concrete high-performance break engine behind factory-created ICU break iterators.
- **Risks**:
  - Complex state-machine + dictionary fallback paths are error-prone.
  - Binary-rule compatibility constrained by ICU version, endianness, charset family.
  - Text ownership/lifetime nuances across `CharacterIterator`, `UnicodeString`, and `UText`.
- **Study notes**: Distinguish public stable API from extensive internal/private implementation hooks exposed for testing/build internals.

