# Research: sources/gaming/wine/libs/icucommon/unicode/uobject.h

Source group: `group-020094-0b09a7213923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/unicode/unistr.h`
- **Purpose:** Defines ICU’s core C++ UTF-16 string type `icu::UnicodeString` (read/write string API, aliasing, normalization-adjacent comparisons/search, case mapping hooks, conversions, buffer access).
- **Important symbols/config:** `UnicodeString`, `US_INV`, `UNICODE_STRING*` macros, `UNISTR_FROM_*_EXPLICIT`, `UNISTR_OBJECT_SIZE` (default `64`), storage flags (`kIsBogus`, `kUsingStackBuffer`, `kRefCounted`, `kBufferIsReadonly`, `kOpenGetBuffer`) and `US_STACKBUF_SIZE`.
- **Dependencies:** `utypes.h`, `rep.h` (`Replaceable` base), `char16ptr.h`, `stringpiece.h`, `bytestream.h`, optional `BreakIterator`, optional conversion (`UConverter`), `Locale`, `Edits`.
- **Integration role:** Central text primitive used across ICU C++ APIs; bridges low-level UTF-16 operations with higher-level features (casing, UTF-8/UTF-32 conversion, transliteration via `Replaceable`).
- **Risks:** Code-unit vs code-point misuse; alias lifetime hazards (`setTo(... alias ...)`, `tempSubString()`); `getBuffer()/releaseBuffer()` open-state misuse; malformed surrogate behavior undefined in code-point-order compares; “bogus” state propagation can mask errors.
- **Study notes:** Trace public inline wrappers to `do*` internals (`doReplace`, `doCompare`, etc.); study union/flag layout for short-string optimization and copy-on-write behavior; verify compile-time toggles (`UCONFIG_NO_CONVERSION`, `UCONFIG_NO_BREAK_ITERATION`) in this repo’s build.

## `sources/gaming/wine/libs/icucommon/unicode/unorm.h`
- **Purpose:** Legacy C normalization API kept for backward compatibility; documented as replaced by `unorm2.h`.
- **Important symbols/config:** `UNormalizationMode` (`UNORM_NFC/NFD/NFKC/NFKD/FCD/...`), `UNORM_UNICODE_3_2`, `UNORM_COMPARE_NORM_OPTIONS_SHIFT`, deprecated entry points (`unorm_normalize`, `unorm_quickCheck*`, `unorm_isNormalized*`, `unorm_next/previous`, `unorm_concatenate`).
- **Dependencies:** `utypes.h`, `uiter.h`, `unorm2.h`; gated by `!UCONFIG_NO_NORMALIZATION`, plus `U_FORCE_HIDE_DEPRECATED_API` / `U_HIDE_DEPRECATED_API`.
- **Integration role:** Compatibility layer for old callers while newer implementations route to `unorm2` behavior.
- **Risks:** Heavy deprecation surface; missing API visibility depending on deprecation macros; overlap rules and buffer sizing pitfalls; iterative APIs require careful iterator reset on overflow.
- **Study notes:** Prefer migration to `unorm2` in new code; audit call sites that rely on `UNORM_MAYBE` and old option bit behavior.

## `sources/gaming/wine/libs/icucommon/unicode/unorm2.h`
- **Purpose:** Modern ICU C normalization API using immutable `UNormalizer2` instances, including standard and custom normalization data.
- **Important symbols/config:** `UNormalization2Mode` (`UNORM2_COMPOSE/DECOMPOSE/FCD/COMPOSE_CONTIGUOUS`), `UNormalizationCheckResult`, instance factories (`unorm2_get*Instance`, `unorm2_getInstance`), core ops (`unorm2_normalize`, `unorm2_append`, `unorm2_normalizeSecondAndAppend`), checks (`isNormalized`, `quickCheck`, `spanQuickCheckYes`), property helpers (`getDecomposition`, `composePair`, boundaries/inert), `unorm_compare`.
- **Dependencies:** `utypes.h`, `stringoptions.h` (compare/fold flags), `uset.h` (filtered normalizer), optional C++ local pointer wrapper.
- **Integration role:** Primary normalization engine for collation/search/equivalence workflows and custom normalization data loading.
- **Risks:** Ownership rules are strict (`getInstance` singletons must not be closed; filtered instances must be closed); source/destination non-overlap requirements; misuse of `UNORM_INPUT_IS_FCD` can yield incorrect compare assumptions.
- **Study notes:** For fast pipelines, use `spanQuickCheckYes` + `normalizeSecondAndAppend`; ensure options passed to `unorm_compare` combine case/ordering/normalization bits correctly.

## `sources/gaming/wine/libs/icucommon/unicode/uobject.h`
- **Purpose:** Defines ICU C++ base infrastructure: `UMemory` (allocation hooks) and `UObject` (virtual destructor + legacy class ID RTTI hook).
- **Important symbols/config:** `UClassID`, `U_NO_THROW` aliasing `U_NOEXCEPT`, optional allocator overrides under `U_OVERRIDE_CXX_ALLOCATION`, placement/debug `new` variants, RTTI helper macros `UOBJECT_DEFINE_RTTI_IMPLEMENTATION` and `_ABSTRACT_...`.
- **Dependencies:** `utypes.h`, `platform.h`; active only with `U_SHOW_CPLUSPLUS_API`.
- **Integration role:** Common ancestor for ICU C++ class hierarchy, enabling consistent memory behavior and historical RTTI pattern.
- **Risks:** Allocator override mismatches can destabilize cross-module allocation/free; “poor man’s RTTI” is legacy and can be misapplied if mixed inconsistently with compiler RTTI.
- **Study notes:** Check repo build flags for `U_OVERRIDE_CXX_ALLOCATION` and debug new support; verify RTTI macros are used only in `.cpp` as intended.

