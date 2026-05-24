# Research: sources/gaming/wine/libs/icucommon/unicode/uversion.h

Source group: `group-020097-e3cca38147b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/unicode/utf_old.h`
- **Purpose:** Legacy compatibility header preserving pre-ICU-2.4 UTF macros (`UTF_*`, `UTF8_*`, `UTF16_*`, `UTF32_*`) while steering users to `U8_*`/`U16_*`/modern APIs.
- **Important symbols/configuration:** `U_HIDE_OBSOLETE_UTF_OLD_H` (default `0`) and `U_HIDE_DEPRECATED_API` gate all obsolete content; `UTF_SIZE` fixed to `16`; legacy error sentinels `UTF_ERROR_VALUE`, `UTF8_ERROR_VALUE_1/2`; large alias surface mapping old names to newer macros.
- **Dependencies:** Includes `unicode/utf.h`, `unicode/utf8.h`, `unicode/utf16.h`; references ICU internals like `utf8_countTrailBytes`, `utf8_nextCharSafeBody`, `utf8_prevCharSafeBody`, `utf8_appendCharSafeBody`.
- **Integration role:** Lets older code in the Wine ICU fork compile without immediate migration, especially code expecting historical macro names/signatures and “safe/unsafe/strict” behavior.
- **Risks:** Macro-heavy API has side effects and weak type safety; unsafe forms assume valid boundaries; legacy UTF-8 error signaling can collide conceptually with valid code point handling; toggling hide macros can break downstream builds abruptly.
- **Study notes:** Treat this as migration scaffolding, not canonical behavior. Prefer tracing where old macros are used and replacing with `U8_*`/`U16_*` primitives.

## `sources/gaming/wine/libs/icucommon/unicode/utrace.h`
- **Purpose:** Public C tracing/logging API for ICU internals via callback hooks, levels, and structured trace event IDs.
- **Important symbols/configuration:** `UTraceLevel` (`UTRACE_OFF`..`UTRACE_VERBOSE`); `UTraceFunctionNumber` ranges (`0x1000` conversion, `0x2000` collation, `0x3000` udata, `0x4000` break iterator); callback types `UTraceEntry`, `UTraceExit`, `UTraceData`; control APIs `utrace_setLevel`, `utrace_setFunctions`, `utrace_getFunctions`; formatter APIs `utrace_vformat`, `utrace_format`.
- **Dependencies:** `stdarg.h`, `unicode/utypes.h`; compile-time API visibility flags (`U_HIDE_DEPRECATED_API`, `U_HIDE_INTERNAL_API`) alter available enum members.
- **Integration role:** Process-wide observability layer for ICU behavior without a debugger; supports external tooling by exposing event numbers and a trace formatting mini-language.
- **Risks:** Global callbacks affect all threads; callback implementations must be thread-safe and reentrancy-aware; varargs format/type mismatches are easy to introduce; deprecated `*_LIMIT` enum values are explicitly unstable.
- **Study notes:** For reliable tooling, key off stable event IDs and names, not deprecated limit markers. Keep callback code minimal to avoid perturbing ICU execution.

## `sources/gaming/wine/libs/icucommon/unicode/utypes.h`
- **Purpose:** Core ICU foundation header for platform types, visibility/import-export macros, date type/constants, and the full `UErrorCode` model.
- **Important symbols/configuration:** `U_SHOW_CPLUSPLUS_API`, `U_HIDE_DRAFT_API`, `U_HIDE_INTERNAL_API`; ICU data naming/entry macros (`U_ICUDATA_NAME`, `U_ICUDATA_ENTRY_POINT` family); library API linkage macros (`U_COMMON_API`, `U_I18N_API`, etc.) selected by build defines; `UDate` + time constants; `UErrorCode` enum and `U_SUCCESS`/`U_FAILURE`; `u_errorName()`.
- **Dependencies:** Includes `umachine.h`, `uversion.h`, `uconfig.h`, optional `utf.h` (unless `U_NO_DEFAULT_INCLUDE_UTF_HEADERS`), and `float.h`.
- **Integration role:** Central ABI/control plane used by essentially all ICU C/C++ headers and implementation units; determines symbol visibility, error semantics, and baseline type behavior.
- **Risks:** Mis-set build defines can cause import/export mismatch and link/runtime ABI issues; hiding internal/draft/deprecated API changes header surface unexpectedly; deprecated limit constants are documented as numerically unstable.
- **Study notes:** When debugging ICU integration, inspect compile definitions first; many “mystery” link/API issues originate from this header’s configuration branches.

## `sources/gaming/wine/libs/icucommon/unicode/uvernum.h`
- **Purpose:** Canonical compile-time ICU version and symbol-renaming constants.
- **Important symbols/configuration:** Version tuple here is `72.1.0.3` (`MAJOR 72`, `MINOR 1`, `PATCH 0`, `BUILDLEVEL 3`); `U_ICU_VERSION_SUFFIX _72`; `U_ICU_ENTRY_POINT_RENAME()` macro family controlled by `U_HAVE_LIB_SUFFIX` and `U_DISABLE_VERSION_SUFFIX`; collation version constants `UCOL_RUNTIME_VERSION 9`, `UCOL_BUILDER_VERSION 9`.
- **Dependencies:** Used by `uversion.h` and naming logic elsewhere; interacts with platform suffix macros such as `U_LIB_SUFFIX_C_NAME`.
- **Integration role:** Drives symbol versioning, library naming compatibility, and data-version coordination across ICU components.
- **Risks:** Header/library/data version skew causes load/link failures or subtle runtime incompatibility; custom suffix/renaming settings can fragment ABI if inconsistent across modules.
- **Study notes:** In mixed builds, verify this file matches linked ICU binaries and data package naming (`icudt...`) exactly.

## `sources/gaming/wine/libs/icucommon/unicode/uversion.h`
- **Purpose:** Public API and constants for ICU version parsing/formatting/querying, plus C++ namespace-versioning macros.
- **Important symbols/configuration:** `UVersionInfo` (`uint8_t[4]`), limits (`U_MAX_VERSION_LENGTH`, `U_MAX_VERSION_STRING_LENGTH`, delimiter); C++ namespace macros (`U_NAMESPACE_BEGIN/END`, `U_NAMESPACE_QUALIFIER`) tied to renaming; APIs `u_versionFromString`, `u_versionFromUString`, `u_versionToString`, `u_getVersion`.
- **Dependencies:** Includes `umachine.h` and `uvernum.h`; function implementations noted as living in `putil.c`.
- **Integration role:** Runtime-facing layer for version checks and string/binary conversion; also standardizes namespace indirection for C++ ICU symbols.
- **Risks:** Different renaming/namespace settings across translation units can break C++ linkage assumptions; callers must provide sufficient output buffers (documented max length) for conversion helpers.
- **Study notes:** Use this API rather than manual parsing when validating ICU version compatibility at runtime.

