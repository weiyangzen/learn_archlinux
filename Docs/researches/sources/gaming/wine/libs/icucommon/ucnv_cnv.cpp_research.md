# Research: sources/gaming/wine/libs/icucommon/ucnv_cnv.cpp

Source group: `group-020071-4a2000d683be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/ucnv2022.cpp`

- **Purpose**
  - Implements ICU’s ISO-2022 family converters (JP/KR/CN variants, plus optional generic ISO-2022) for both to-Unicode and from-Unicode paths, including stateful escape/shift handling.
- **Important symbols/config**
  - `UConverterDataISO2022`: per-converter runtime state (subconverter cache, ISO-2022 state machines, locale/version, name).
  - `ISO2022State`: designation/invocation state (`cs[4]`, `g`, `prevG`) for G0..G3 + shifts.
  - `jpCharsetMasks[]`, `StateEnum`, `Variant2022`: version/variant gating and state mapping.
  - Escape parsing tables: `normalize_esq_chars_2022`, `escSeqStateTable_Key_2022`, `..._Value_2022` (+ optional generic result table).
  - Core routines: `_ISO2022Open/_Close/_Reset`, `changeState_2022()`, variant-specific `UConverter_{to,from}Unicode_ISO_2022_*`.
  - Compile-time gates: `UCONFIG_NO_CONVERSION`, `UCONFIG_NO_LEGACY_CONVERSION`, `UCONFIG_ONLY_HTML_CONVERSION`, `U_ENABLE_GENERIC_ISO_2022`.
- **Dependencies**
  - ICU conversion core (`ucnv_imp.h`, `ucnv_bld.h`, `ucnv_cnv.h`, `ucnvmbcs.h`) and callback APIs (`ucnv_cb.h`).
  - Loads subconverters via `ucnv_loadSharedData()`/`ucnv_open()` (e.g., Shift-JIS, KSC5601, CNS tables).
- **Integration role**
  - Registers `UConverterImpl`/`UConverterSharedData` for `ISO_2022`, `ISO_2022_JP`, `ISO_2022_KR`, `ISO_2022_CN`.
  - Relies on framework-managed callback/error/overflow pipelines and contributes Unicode-set filtering logic.
- **Risks**
  - Very stateful logic (escape parsing + line reset rules + G-state transitions) is regression-prone.
  - Duplicated low-level mapping logic (`MBCS_*_ISO2022`) must stay aligned with `ucnvmbcs.c`.
  - Variant/version behavioral differences (JP versions, KR v0/v1, CN v0/v1/v2) are easy to break silently.
  - Legacy generic ISO-2022 path is explicitly documented as limited/bug-prone and often disabled.
- **Study notes**
  - Read in flow: open/reset/close -> `changeState_2022()` -> JP/KR/CN to/from routines.
  - Track invariants around `toULength`, `fromUChar32`, `key`, `isEmptySegment`, and SI/SO/SS2/SS3 behavior.
  - Ticket-5691 comments are key for illegal-sequence reporting semantics.

---

## `sources/gaming/wine/libs/icucommon/ucnv_bld.cpp`

- **Purpose**
  - Builder/loader/cache manager for ICU converters: name resolution, shared-data loading/unloading, converter instantiation, default converter handling, and `.cnv` swap logic.
- **Important symbols/config**
  - `converterData[]`: type-indexed table of built-in converter shared data.
  - `cnvNameType[]`: normalized algorithmic-name -> `UConverterType` map (binary searched).
  - Global cache: `SHARED_DATA_HASHTABLE`, `cnvCacheMutex`; available-name cache `gAvailableConverters`.
  - Key routines: `ucnv_loadSharedData()`, `ucnv_load()`, `ucnv_unload()`, `ucnv_createConverterFromSharedData()`, `ucnv_flushCache()`.
  - Option parsing: `parseConverterOptions()` (`locale=`, `version=`, `swaplfnl`).
  - Data load path: `createConverterFromFile()` + `ucnv_data_unFlattenClone()`.
- **Dependencies**
  - ICU data subsystem (`udata_*`), alias IO (`ucnv_io_*`), hash/mutex/util modules, conversion core headers.
- **Integration role**
  - Central factory/cache layer used by public `ucnv_open`-style APIs and internal nested loads (e.g., ISO-2022 subconverters).
  - Coordinates lifecycle between immutable algorithmic shared data and reference-counted data-based converters.
- **Risks**
  - Concurrency correctness depends on strict lock discipline around shared cache/refcounts.
  - Mixed cached/non-cached behavior (e.g., package loads not cached) can hide lifecycle bugs.
  - Default converter name caching is intentionally only partially thread-safe (`set` not fully safe by design).
  - `ucnv_swap()` is format-version sensitive and complex; malformed tables can cause subtle failures.
- **Study notes**
  - For behavior/debugging, focus on: canonicalization path -> algorithmic fast-path -> cached data-path.
  - Watch `onlyTestIsLoadable` branches; they avoid full initialization and change cleanup behavior.
  - `ucnv_flushCache()` double-pass logic matters for extension/delta converter dependencies.

---

## `sources/gaming/wine/libs/icucommon/ucnv_bld.h`

- **Purpose**
  - Internal core header defining converter runtime/shared structures, option bits, and builder-layer APIs.
- **Important symbols/config**
  - `UConverterStaticData`, `UConverterSharedData`, `UConverter` struct layouts.
  - Limits/constants: `UCNV_ERROR_BUFFER_LENGTH`, `UCNV_MAX_SUBCHAR_LEN`, `UCNV_MAX_CHAR_LEN`.
  - Option bits: `UCNV_OPTION_VERSION`, `UCNV_OPTION_SWAP_LFNL`.
  - Shared-data initializer macro: `UCNV_IMMUTABLE_SHARED_DATA_INITIALIZER`.
  - Public-internal APIs declared for load/unload/swap/cache enumeration.
- **Dependencies**
  - Pulls in conversion core and MBCS/extension types (`ucnv_cnv.h`, `ucnvmbcs.h`, `ucnv_ext.h`).
- **Integration role**
  - Defines ABI contract used across implementation units (`ucnv_*` files) for callbacks, state buffers, error handling, and cloning behavior.
- **Risks**
  - Struct layout stability is critical; many code paths assume exact field semantics and sizes.
  - Header comment notes fixed-size constraints tied to `.cnv` format (e.g., subchar length).
- **Study notes**
  - Understand `UConverter` buffer/state fields (`toUBytes`, `fromUChar32`, `preToU/preFromU`) before reading converter implementations.
  - `sharedDataCached`, `isCopyLocal`, `isExtraLocal` govern ownership and cleanup safety.

---

## `sources/gaming/wine/libs/icucommon/ucnv_cb.cpp`

- **Purpose**
  - Implements callback helper APIs used by converters/callbacks to emit bytes/UChars/substitutions while preserving framework semantics.
- **Important symbols/config**
  - From-Unicode helpers: `ucnv_cbFromUWriteBytes`, `ucnv_cbFromUWriteUChars`, `ucnv_cbFromUWriteSub`.
  - To-Unicode helpers: `ucnv_cbToUWriteUChars`, `ucnv_cbToUWriteSub`.
  - Handles recursion/overflow by redirecting into converter error buffers when target is full.
- **Dependencies**
  - Uses low-level writers from `ucnv_cnv.cpp` (`ucnv_fromUWriteBytes`, `ucnv_toUWriteUChars`).
  - Depends on converter state fields in `UConverter` from `ucnv_bld.h`.
- **Integration role**
  - Shared utility layer for callback implementations across converter types; keeps offset propagation and overflow behavior consistent.
- **Risks**
  - Recursive `ucnv_fromUnicode()` path in `ucnv_cbFromUWriteUChars()` can loop if caller misconfigures callbacks/data.
  - Error-buffer overflow paths intentionally escalate to `U_INTERNAL_PROGRAM_ERROR`.
- **Study notes**
  - For custom callback behavior, this file defines expected safe write patterns and overflow handling contracts.

---

## `sources/gaming/wine/libs/icucommon/ucnv_cnv.cpp`

- **Purpose**
  - Provides core utility functions for converter implementations: writing output units/offsets and basic Unicode set helpers.
- **Important symbols/config**
  - Unicode-set helpers: `ucnv_getCompleteUnicodeSet()`, `ucnv_getNonSurrogateUnicodeSet()`.
  - Output writers: `ucnv_fromUWriteBytes()`, `ucnv_toUWriteUChars()`, `ucnv_toUWriteCodePoint()`.
  - Buffer overflow handling writes remainder into converter error buffers and sets `U_BUFFER_OVERFLOW_ERROR`.
- **Dependencies**
  - Uses `UConverter` state/buffers from `ucnv_bld.h` and Unicode macros from ICU headers.
- **Integration role**
  - Common leaf utilities called by many converter implementations and callback helper code.
- **Risks**
  - Offset correctness depends on caller-provided `sourceIndex`; wrong indices propagate globally.
  - Error-buffer length assumptions rely on shared constants and caller discipline.
- **Study notes**
  - These routines are foundational; many higher-level behaviors are wrappers around these writes.

---

## `sources/gaming/wine/libs/icucommon/ucnv_cnv.h`

- **Purpose**
  - Defines converter implementation interface (`UConverterImpl`) and conversion framework contracts for all converter types.
- **Important symbols/config**
  - `UConverterLoadArgs` and initializer macro.
  - Function pointer typedefs for load/open/reset/toUnicode/fromUnicode/getNextUChar/writeSub/safeClone/getUnicodeSet/UTF-8 direct convert.
  - `UConverterSetFilter` enum used by Unicode-set extraction logic.
  - Fallback policy macros: `TO_U_USE_FALLBACK`, `FROM_U_USE_FALLBACK`, `IS_PRIVATE_USE`.
  - Constant markers: `missingCharMarker`, `UCNV_GET_NEXT_UCHAR_USE_TO_U`.
  - Extern declarations for built-in converter shared-data singletons.
- **Dependencies**
  - Couples conversion APIs (`ucnv.h`), callback APIs, and set internals (`uset_imp.h`).
- **Integration role**
  - Vtable/contract layer that binds framework (`ucnv.c`/builder) to specific converter implementations like ISO-2022/MBCS/UTF variants.
- **Risks**
  - Contract violations in implementations (state carryover, offsets, error signaling) can corrupt framework behavior broadly.
  - Macro-based fallback behavior can surprise if callers expect strict roundtrip-only semantics.
- **Study notes**
  - Treat this as the spec for implementing a converter type; many subtle runtime guarantees are documented in these comments.

