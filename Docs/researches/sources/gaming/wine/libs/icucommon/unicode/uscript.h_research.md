# Research: sources/gaming/wine/libs/icucommon/unicode/uscript.h

Source group: `group-020095-a56e98318491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/unicode/urename.h`

- **Purpose:** Machine-generated symbol-renaming layer for ICU C exports. It macro-remaps public/internal ICU symbol names through `U_ICU_ENTRY_POINT_RENAME(...)` to versioned/namespace-safe entry points.
- **Key symbols/config:**
  - `U_DISABLE_RENAMING` gates the entire mechanism.
  - IntelliSense bypass: renaming disabled under `defined(_MSC_VER) && defined(__INTELLISENSE__)`.
  - Requires `U_ICU_ENTRY_POINT_RENAME` from `umachine.h` or fallback `uvernum.h`; hard `#error` if still missing.
  - Massive `#define oldName U_ICU_ENTRY_POINT_RENAME(oldName)` table spans converters, locale, collation, regex, set APIs, etc.
- **Dependencies:** `unicode/uconfig.h`, `unicode/umachine.h`, `unicode/uvernum.h`.
- **Integration role:** Central ABI/symbol-isolation header included via ICU platform headers (`umachine.h` path); critical when multiple ICU versions or similarly named symbols may coexist in one process.
- **Risks:**
  - Editing manually is high-risk (explicitly machine-generated).
  - Mismatch between library symbols and this mapping causes link/runtime failures.
  - Toggling `U_DISABLE_RENAMING` inconsistently across translation units can break ABI expectations.
- **Study notes:** Treat this as generated artifact from ICU tooling (`tools/genren.pl`); for upgrades, regenerate from upstream ICU rather than patching defines by hand.

## `sources/gaming/wine/libs/icucommon/unicode/urep.h`

- **Purpose:** Defines C callback interface for ICU “replaceable text” objects used by transliteration APIs.
- **Key symbols/config:**
  - `typedef void* UReplaceable;` opaque host object handle.
  - `UReplaceableCallbacks` function table: `length`, `charAt`, `char32At`, `replace`, `extract`, `copy`.
  - Wrapped in `U_CDECL_BEGIN/END` for C linkage ABI consistency.
- **Dependencies:** `unicode/utypes.h` (types/macros like `UChar`, `UChar32`, `int32_t`, calling conventions).
- **Integration role:** Adapter boundary between ICU transliteration engine and caller-owned text storage model.
- **Risks:**
  - Incorrect UTF-16 semantics (`charAt` vs `char32At`) can corrupt supplementary-character behavior.
  - Bad range handling in callbacks can cause memory bugs.
  - Attribute-preservation requirements in `replace`/`copy` are semantic obligations not enforced by types.
- **Study notes:** Implementation quality of these callbacks determines transliterator correctness and performance; validate with surrogate-pair and in-place mutation edge cases.

## `sources/gaming/wine/libs/icucommon/unicode/ures.h`

- **Purpose:** Core C API for ICU resource bundles (locale data loading, fallback resolution, keyed/indexed lookup, iteration).
- **Key symbols/config:**
  - Opaque `UResourceBundle`.
  - `UResType` enum (`URES_STRING`, `URES_BINARY`, `URES_TABLE`, `URES_ARRAY`, `URES_INT`, `URES_INT_VECTOR`, etc.) plus deprecated aliases.
  - Open/close APIs: `ures_open`, `ures_openDirect`, `ures_openU`, `ures_close`.
  - Data access APIs for UTF-16/UTF-8 strings, binary blobs, int/int vector, key/type/size.
  - Iteration and lookup: `ures_getNextResource`, `ures_getByIndex`, `ures_getByKey`, related UTF-8 helpers.
  - Compile-time API shaping via `U_HIDE_DEPRECATED_API`, `U_HIDE_INTERNAL_API`, `U_SHOW_CPLUSPLUS_API`.
- **Dependencies:** `unicode/utypes.h`, `unicode/uloc.h`; optional C++ helpers via `localpointer.h`/`unistr.h`.
- **Integration role:** Primary locale-data retrieval layer that higher-level ICU subsystems rely on (formatting, collation, plural rules, etc.).
- **Risks:**
  - Returned pointers often alias mapped/shared ICU data; invalid after `ures_close`.
  - Non-fatal statuses (`U_USING_FALLBACK_WARNING`, `U_USING_DEFAULT_WARNING`) can hide missing-locale coverage if unchecked.
  - `ures_openDirect` disables fallback and warns alias behavior undefined.
  - UTF-8 conversion helpers can overflow buffers / report conversion errors; strict `UErrorCode` discipline required.
- **Study notes:** For robust callers, always check `UErrorCode`, and explicitly decide whether fallback warnings are acceptable for your feature.

## `sources/gaming/wine/libs/icucommon/unicode/uscript.h`

- **Purpose:** C API for Unicode Script metadata and lookups (ISO 15924/Unicode script properties, script extensions, script behavior traits).
- **Key symbols/config:**
  - Large `UScriptCode` enum (script constants, aliases, deprecations).
  - Lookup APIs: `uscript_getCode`, `uscript_getName`, `uscript_getShortName`, `uscript_getScript`.
  - Script_Extensions APIs: `uscript_hasScript`, `uscript_getScriptExtensions`.
  - Behavioral metadata: `UScriptUsage`, `uscript_getUsage`, `uscript_isRightToLeft`, `uscript_breaksBetweenLetters`, `uscript_isCased`.
  - Sample string API: `uscript_getSampleString` (+ C++ variant if enabled).
- **Dependencies:** `unicode/utypes.h`.
- **Integration role:** Used by text segmentation, locale/script inference, identifier/security logic, and script-aware UI/text processing.
- **Risks:**
  - Enum limit constants are deprecated as stable bounds; rely on property max APIs instead.
  - Alias-heavy enum can confuse strict equality assumptions across “equivalent” script codes.
  - Buffer-capacity and error-code handling required for multi-script returns.
- **Study notes:** For pure alias parsing, comments recommend `u_getPropertyValueEnum(UCHAR_SCRIPT, alias)` as a faster path than locale-sensitive `uscript_getCode`.

## `sources/gaming/wine/libs/icucommon/unicode/uset.h`

- **Purpose:** C wrapper for ICU `UnicodeSet` with rich set algebra over code points plus optional multi-code-point strings.
- **Key symbols/config:**
  - Opaque `USet`.
  - Pattern flags: `USET_IGNORE_SPACE`, `USET_CASE_INSENSITIVE`, `USET_ADD_CASE_MAPPINGS`.
  - Span engine mode enum `USetSpanCondition` (`NOT_CONTAINED`, `CONTAINED`, `SIMPLE`).
  - Serialized representation `USerializedSet` and related APIs.
  - Extensive APIs: construction, mutation, property/pattern application, containment, iteration, span/spanBack (UTF-16/UTF-8), serialization.
  - C++ smart pointer wrappers behind `U_SHOW_CPLUSPLUS_API`.
- **Dependencies:** `unicode/utypes.h`, `unicode/uchar.h` (property constants/types).
- **Integration role:** Foundational primitive for regex/transliteration/spoofing/property-based matching and other Unicode-heavy matching workflows.
- **Risks:**
  - String elements change semantics vs code-point-only sets (notably `span`, complement behavior, forward/backward partition differences).
  - `uset_complement()` keeps strings; not equivalent to pure code-point complement unless strings are removed explicitly.
  - Serialization currently drops multicharacter strings.
  - Mutating frozen sets are documented as no-op; callers can silently assume mutation happened.
- **Study notes:** When debugging matching bugs, first determine whether the set contains strings (`uset_hasStrings`) because many “intuitive” set laws only hold for code-point-only sets.

