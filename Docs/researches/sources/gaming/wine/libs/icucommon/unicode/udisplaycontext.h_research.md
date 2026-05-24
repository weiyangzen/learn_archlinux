# Research: sources/gaming/wine/libs/icucommon/unicode/udisplaycontext.h

Source group: `group-020092-8cc7200a0bc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/unicode/ucnv.h`
- **Purpose:** Core ICU C API for charset conversion between external encodings and UTF-16, including streaming conversion, alias resolution, converter lifecycle, and fallback behavior.
- **Important symbols/configuration:** `UConverterType`, `UConverterPlatform`, callback typedefs (`UConverterToUCallback`, `UConverterFromUCallback`), open/close APIs (`ucnv_open*`, `ucnv_close`), streaming APIs (`ucnv_fromUnicode`, `ucnv_toUnicode`), convenience APIs (`ucnv_convert`, `ucnv_fromUChars`, `ucnv_toUChars`), set/query callbacks, substitution controls, alias APIs, `UCNV_GET_MAX_BYTES_FOR_STRING`.
- **Dependencies:** `ucnv_err.h` (callback args/reasons/default handlers), `uenum.h` (enumerations), optional `localpointer.h`; many APIs compile only when `!UCONFIG_NO_CONVERSION`.
- **Integration role:** Primary conversion surface used by higher-level ICU services and any code normalizing legacy encodings to Unicode; also provides alias/metadata APIs that feed encoding discovery flows.
- **Risks:** Stateful streaming misuse (`flush`, reset, pointer advancement), callback error handling mistakes, confusion around CCSID APIs (discouraged), deprecated clone path (`ucnv_safeClone`), buffer sizing pitfalls if max-char-size/preflighting is skipped.
- **Study notes:** Track the three layers: lifecycle/opening, conversion execution (streaming vs whole-string), and error policy via callbacks. Pay attention to ownership/lifetime of returned strings and to thread-safety caveats (`ucnv_setDefaultName` is not thread-safe).

## `sources/gaming/wine/libs/icucommon/unicode/ucnv_cb.h`
- **Purpose:** Helper write APIs intended only for custom converter callback implementations.
- **Important symbols/configuration:** `ucnv_cbFromUWriteBytes`, `ucnv_cbFromUWriteSub`, `ucnv_cbFromUWriteUChars`, `ucnv_cbToUWriteUChars`, `ucnv_cbToUWriteSub`.
- **Dependencies:** `ucnv.h` + `ucnv_err.h`; gated by `!UCONFIG_NO_CONVERSION`.
- **Integration role:** Internal-facing extension point for advanced users implementing custom error callbacks set via `ucnv_setFromUCallBack` / `ucnv_setToUCallBack`.
- **Risks:** Misuse outside callback context can corrupt conversion flow; overflow semantics are unusual (callbacks may continue with `U_BUFFER_OVERFLOW_ERROR`), offset indexing is relative to callback source position and easy to get wrong.
- **Study notes:** Read together with `ucnv_err.h` docs on callback reasons and with `ucnv_fromUnicode`/`ucnv_toUnicode` pointer contracts.

## `sources/gaming/wine/libs/icucommon/unicode/ucnv_err.h`
- **Purpose:** Declares converter callback protocol structs/reasons and ICU-provided predefined callback handlers (stop/skip/substitute/escape).
- **Important symbols/configuration:** `UConverterCallbackReason`, `UConverterFromUnicodeArgs`, `UConverterToUnicodeArgs`, context option macros (`UCNV_SUB_STOP_ON_ILLEGAL`, escape style constants), predefined handlers (`UCNV_*_CALLBACK_*`).
- **Dependencies:** `utypes.h`; conversion gated by `!UCONFIG_NO_CONVERSION`.
- **Integration role:** Policy layer for conversion error behavior, plugged into converter objects via `ucnv_setFromUCallBack`/`ucnv_setToUCallBack`.
- **Risks:** Treating callbacks as direct callable utilities (explicitly discouraged), misunderstanding `reason` lifecycle events (`RESET`, `CLOSE`, `CLONE`), and mishandling context ownership during cloning.
- **Study notes:** Separate "conversion failure status" from "callback handling status"; callbacks may clear failure and continue.

## `sources/gaming/wine/libs/icucommon/unicode/ucnvsel.h`
- **Purpose:** Encoding selector API that precomputes which converters can represent input text.
- **Important symbols/configuration:** `UConverterSelector`, `ucnvsel_open`, `ucnvsel_selectForString`, `ucnvsel_selectForUTF8`, serialization APIs (`ucnvsel_serialize`, `ucnvsel_openFromSerialized`), `UConverterUnicodeSet` selector mode.
- **Dependencies:** `uset.h`, `utf16.h`, `uenum.h`, `ucnv.h`; gated by `!UCONFIG_NO_CONVERSION`.
- **Integration role:** Optimization utility for workflows needing candidate charset filtering before conversion attempts.
- **Risks:** Lifetime coupling for serialized buffers (must remain valid), selector invalidates returned enumerations once closed, and selection semantics depend on roundtrip vs fallback set choice.
- **Study notes:** Useful when repeated text checks amortize selector construction cost; serialize for fast startup reuse.

## `sources/gaming/wine/libs/icucommon/unicode/uconfig.h`
- **Purpose:** Central compile-time feature switches controlling ICU module inclusion and platform behavior.
- **Important symbols/configuration:** `UCONFIG_NO_CONVERSION`, `UCONFIG_NO_FORMATTING`, `UCONFIG_NO_IDNA`, `UCONFIG_NO_FILE_IO`, `UCONFIG_ONLY_COLLATION`, `UCONFIG_NO_NORMALIZATION`, `UCONFIG_NO_SERVICE`, plus Windows-specific mapping/preference toggles.
- **Dependencies:** Consumed transitively by most ICU headers; optional `uconfig_local.h` when `UCONFIG_USE_LOCAL`.
- **Integration role:** Build-shaping header that decides ABI/API availability and feature surface in this ICU copy.
- **Risks:** Contradictory macro combinations trigger compile errors; disabling foundational modules can break tools/build pipeline; behavior changes can be subtle (e.g., default UTF headers include, dynamic loading).
- **Study notes:** Any missing API in other headers is often explained by `UCONFIG_*` guards here.

## `sources/gaming/wine/libs/icucommon/unicode/ucpmap.h`
- **Purpose:** Abstract immutable mapping API from Unicode code points to integer values.
- **Important symbols/configuration:** `UCPMap`, `UCPMapRangeOption`, `ucpmap_get`, `ucpmap_getRange`, `UCPMapValueFilter`.
- **Dependencies:** `utypes.h`.
- **Integration role:** Shared abstraction used by trie implementations (`UCPTrie`) and range iteration logic.
- **Risks:** Incorrect surrogate-range option use can produce semantic mistakes in UTF-16-oriented logic; invalid code points return implementation-defined error values.
- **Study notes:** Prefer `getRange` for efficient interval iteration instead of per-code-point scanning.

## `sources/gaming/wine/libs/icucommon/unicode/ucptrie.h`
- **Purpose:** Immutable high-performance Unicode code point trie API with binary serialization and macro-level fast lookup paths.
- **Important symbols/configuration:** `UCPTrie`, `UCPTrieType` (`FAST`/`SMALL`), `UCPTrieValueWidth` (8/16/32-bit), open/close/binary APIs, `ucptrie_get/getRange`, fast macros (`UCPTRIE_FAST_GET`, `UCPTRIE_FAST_U16_NEXT`, `UCPTRIE_FAST_U8_NEXT`, etc.).
- **Dependencies:** `ucpmap.h`, `utf8.h`, optional `localpointer.h`.
- **Integration role:** Core data structure for Unicode property tables and other dense code point mappings requiring speed/compactness tradeoffs.
- **Risks:** Macro misuse on wrong trie type/value width can return bogus values or crash; binary memory must stay valid/aligned; UTF-8/UTF-16 fast macros require strict pointer/limit discipline.
- **Study notes:** Use function APIs first for safety; drop to macros only for hot paths with guaranteed trie type and validated input assumptions.

## `sources/gaming/wine/libs/icucommon/unicode/ucurr.h`
- **Purpose:** Currency metadata API (ISO 4217) for symbols, names, fractions, rounding, availability, and locale/date lookup.
- **Important symbols/configuration:** `UCurrencyUsage`, `UCurrNameStyle`, `UCurrCurrencyType`, key APIs (`ucurr_forLocale`, `ucurr_getName`, `ucurr_getDefaultFractionDigitsForUsage`, `ucurr_openISOCurrencies`, `ucurr_isAvailable`, `ucurr_getNumericCode`), optional registration APIs under `!UCONFIG_NO_SERVICE`.
- **Dependencies:** `utypes.h`, `uenum.h`; gated by `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Backing data source for currency formatting and locale-aware currency presentation logic.
- **Risks:** Fraction/rounding metadata can change across ICU/CLDR versions, so unsafe for persistent storage schema decisions; registration APIs mutate global service state.
- **Study notes:** Treat values as display policy, not financial canonical truth.

## `sources/gaming/wine/libs/icucommon/unicode/udata.h`
- **Purpose:** ICU data loading abstraction for opening packaged/binary data, querying metadata, and overriding data sources.
- **Important symbols/configuration:** `UDataMemory`, `UDataInfo`, `udata_open/openChoice/close/getMemory/getInfo`, override APIs (`udata_setCommonData`, `udata_setAppData`), file access mode `UDataFileAccess` + `udata_setFileAccess`.
- **Dependencies:** `utypes.h`, optional `localpointer.h`.
- **Integration role:** Foundational runtime for loading converter tables, resources, and other ICU data blobs; many higher-level APIs depend on it indirectly.
- **Risks:** Thread-safety and call-order constraints (`udata_setFileAccess` and data source overrides must happen before data loads), memory alignment requirements, and ownership/lifetime mistakes for external data buffers.
- **Study notes:** Understand difference between ICU common data vs app data packages; `isAcceptable` callback is key for format/version gating.

## `sources/gaming/wine/libs/icucommon/unicode/udisplaycontext.h`
- **Purpose:** Enum definitions for display context settings used by formatting/display APIs.
- **Important symbols/configuration:** `UDisplayContextType`, `UDisplayContext` values for dialect handling, capitalization context, display length, and substitute handling.
- **Dependencies:** `utypes.h`; gated by `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Shared option vocabulary for locale display names, date symbol capitalization behavior, and fallback-substitution policy.
- **Risks:** Numeric values are explicitly non-stable internal encodings; code should use enum constants only.
- **Study notes:** Context values are type-partitioned (high-byte grouping), enabling retrieval by `UDisplayContextType`.

## `sources/gaming/wine/libs/icucommon/unicode/uenum.h`
- **Purpose:** Generic C string enumeration interface used across ICU APIs.
- **Important symbols/configuration:** `UEnumeration`, lifecycle (`uenum_close`), traversal (`uenum_next`, `uenum_unext`, `uenum_reset`, `uenum_count`), constructors from string arrays, optional C++ bridge `uenum_openFromStringEnumeration`.
- **Dependencies:** `utypes.h`, optional `localpointer.h`.
- **Integration role:** Common iterator ABI returned by many ICU APIs (converter aliases, currencies, selectors, etc.).
- **Risks:** Returned string pointers are invalidated on next enumeration call; expensive `uenum_count` depending on backing source; out-of-sync conditions need explicit error handling.
- **Study notes:** Choose `next` vs `unext` based on expected encoding path to avoid invariant-conversion issues.

## `sources/gaming/wine/libs/icucommon/unicode/uidna.h`
- **Purpose:** IDNA processing API; modern object-based UTS #46/IDNA2008 interfaces plus deprecated IDNA2003 compatibility functions.
- **Important symbols/configuration:** `UIDNA` service object, options (`UIDNA_USE_STD3_RULES`, `UIDNA_CHECK_BIDI`, `UIDNA_CHECK_CONTEXTJ`, transitional flags), `UIDNAInfo` with `errors`, conversion APIs for label/domain and UTF-16/UTF-8 variants, error bitmask constants `UIDNA_ERROR_*`.
- **Dependencies:** `utypes.h`, `parseerr.h`, `<stdbool.h>`, optional `localpointer.h`; gated by `!UCONFIG_NO_IDNA`.
- **Integration role:** Internationalized domain normalization/conversion layer for DNS lookup and user display pipelines.
- **Risks:** Silent functional drift if legacy IDNA2003 APIs are used (deprecated); callers must inspect `UIDNAInfo.errors` even when `UErrorCode` is success; buffer sizing and transitional/nontransitional behavior affect output stability.
- **Study notes:** Prefer `uidna_openUTS46` + `uidna_*ToASCII/ToUnicode*` APIs; treat deprecations as migration targets.

