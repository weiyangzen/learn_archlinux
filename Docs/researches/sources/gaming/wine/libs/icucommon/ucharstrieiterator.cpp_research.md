# Research: sources/gaming/wine/libs/icucommon/ucharstrieiterator.cpp

Source group: `group-020070-f7b3c58982a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/uchar.cpp`

- **Purpose**: Core Unicode character-property API layer (`u_is*`, `u_digit`, script/block lookup) backed by generated ICU property tries/vectors.
- **Important symbols/configuration**:
  - `GET_PROPS(c, result)` reads `propsTrie` (`UTRIE2_GET16`).
  - Category/property macros: `GET_CATEGORY`, `CAT_MASK`, `U_GC_*_MASK`, `UPROPS_*`.
  - Property-vector access: `u_getUnicodeProperties(c, column)` via `propsVectorsTrie`/`propsVectors`.
  - Script APIs: `uscript_getScript`, `uscript_hasScript`, `uscript_getScriptExtensions` use `scriptExtensions` + `UPROPS_SCRIPT_X_*`.
  - Set-boundary helpers: `uchar_addPropertyStarts()`, `upropsvec_addPropertyStarts()`.
- **Dependencies**: `unicode/uchar.h`, `unicode/uscript.h`, `utrie2.h`, `uprops.h`, generated `uchar_props_data.h`, plus ICU memory/assert internals.
- **Integration role**: Foundational implementation used by higher-level ICU text, regex, collation, identifier, and set logic.
- **Risks**:
  - Heavy reliance on bit encodings in generated data; schema drift breaks behavior silently.
  - POSIX/Java/Unicode whitespace and identifier variants intentionally differ; easy to misuse.
  - Numeric decoding paths are dense and branch-heavy (`UPROPS_NTV_*` ranges), sensitive to off-by-one interpretation.
- **Study notes**:
  - Trace property flow: code point -> `propsTrie` -> category masks.
  - Compare `u_isWhitespace`, `u_isspace`, `u_isUWhiteSpace` semantics side-by-side.
  - Map scriptX thresholds to return behavior (`Common`/`Inherited`/extensions).

## `sources/gaming/wine/libs/icucommon/ucharstrie.cpp`

- **Purpose**: Runtime traversal of serialized `UCharsTrie` for prefix matching and value retrieval.
- **Important symbols/configuration**:
  - Traversal state: `pos_`, `remainingMatchLength_`.
  - Entry points: `first/next`, `firstForCodePoint`, `nextForCodePoint`, `next(ConstChar16Ptr, int32_t)`.
  - Core node walkers: `nextImpl`, `branchNext`.
  - Introspection helpers: `findUniqueValue*`, `getNextUChars`, `getNextBranchUChars`.
- **Dependencies**: `unicode/ucharstrie.h`, `appendable.h`, UTF-16 helpers (`U16_LEAD/U16_TRAIL`), ICU memory/assert.
- **Integration role**: Fast read-only trie matcher for compact string-key tables (tokenization, locale data, parser tables).
- **Risks**:
  - Encoded-node format is compact but fragile; pointer math and node-type decoding must stay in lockstep with builder.
  - `stop()` state transitions can cause subtle no-match behavior if caller sequencing is wrong.
  - Surrogate/code point split paths can diverge from unit-based matching expectations.
- **Study notes**:
  - Read with serialized format constants from header to decode each branch/linear/value case.
  - Follow `branchNext` delta handling carefully; it is the structural hotspot.

## `sources/gaming/wine/libs/icucommon/ucharstriebuilder.cpp`

- **Purpose**: Builds serialized `UCharsTrie` from `(UnicodeString, int32)` pairs.
- **Important symbols/configuration**:
  - `UCharsTrieElement` stores string offsets into shared `strings` buffer plus value.
  - `add()` accumulates entries; `buildUChars()` sorts and validates duplicates.
  - Serialization primitives: `writeValueAndFinal`, `writeValueAndType`, `writeDeltaTo`, reverse-growth buffer `uchars`.
  - Node specialization: `UCTLinearMatchNode` hashing/equality/write for dedup optimization.
- **Dependencies**: `StringTrieBuilder` base behavior, `uarrsort`, `UnicodeString`, `ustr_hashUCharsN`, ICU alloc/memcpy.
- **Integration role**: Authoring-time/initialization-time companion to `UCharsTrie` runtime reader.
- **Risks**:
  - Memory growth strategy (`4x` elements, `2x` output) can spike peak memory.
  - Duplicate key rejection is strict (`U_ILLEGAL_ARGUMENT_ERROR`).
  - Offset/value encoding boundaries (`kMax*`) must match runtime decoder exactly.
- **Study notes**:
  - Verify symmetry with `ucharstrie.cpp` decoding paths.
  - Track reverse serialization (`ucharsCapacity-ucharsLength`) to avoid mental inversion errors.

## `sources/gaming/wine/libs/icucommon/ucharstrieiterator.cpp`

- **Purpose**: DFS-style iterator over trie entries, yielding key/value pairs (optionally max key length limited).
- **Important symbols/configuration**:
  - State: `pos_`, `remainingMatchLength_`, `skipValue_`, `maxLength_`, `str_`, `stack_` (`UVector32`).
  - `next()` manages branch backtracking via packed stack entries (offset + remaining branch count + string length).
  - `branchNext()` pushes alternate edges and follows first edge.
- **Dependencies**: `unicode/ucharstrie.h`, `UnicodeString`, `uvectr32.h`.
- **Integration role**: Enumeration API for trie contents and prefix expansions.
- **Risks**:
  - Iterator allocates heap state (`UVector32`), unlike lightweight trie cursor.
  - Packed stack encoding uses bit packing; mistakes here corrupt traversal order.
  - `maxLength_` truncation changes normal traversal semantics and requires careful caller handling.
- **Study notes**:
  - Step through `next()` once with a small trie to understand `skipValue_` and branch pop/push flow.

## `sources/gaming/wine/libs/icucommon/uchriter.cpp`

- **Purpose**: `UCharCharacterIterator` implementation over raw UTF-16 buffers, with 16-bit and code-point navigation.
- **Important symbols/configuration**:
  - Constructors accept raw pointer/length and range (`begin/end/pos`).
  - 16-bit methods: `first/last/current/next/previous/setIndex`.
  - Code-point methods: `first32/current32/next32/previous32/setIndex32/move32` using `U16_*` macros.
  - RTTI macro: `UOBJECT_DEFINE_RTTI_IMPLEMENTATION`.
- **Dependencies**: `unicode/uchriter.h`, `unicode/utf16.h`, `unicode/ustring.h`, `ustr_hashUCharsN`.
- **Integration role**: Bridges legacy iterator interfaces to UTF-16 storage used across ICU text APIs.
- **Risks**:
  - Holds external pointer without ownership/lifetime management.
  - `setText()` forces invalid lengths to zero; silent normalization may hide upstream bugs.
  - Equality uses `typeid` + raw pointer identity semantics, not deep content identity alone.
- **Study notes**:
  - Compare behavior of `next()` vs `nextPostInc()` and `next32()` vs `next32PostInc()` for boundary handling.

## `sources/gaming/wine/libs/icucommon/ucln.h`

- **Purpose**: Public internal cleanup registration API for ICU library/module teardown ordering.
- **Important symbols/configuration**:
  - `ECleanupLibraryType` defines coarse cleanup domains (`UCLN_IO`, `UCLN_I18N`, `UCLN_COMMON`, etc.).
  - Function types: `cleanupFunc`, `initFunc`.
  - APIs: `ucln_registerCleanup()`, `ucln_cleanupOne()`.
- **Dependencies**: `unicode/utypes.h`.
- **Integration role**: Coordination layer to avoid circular dependencies while centralizing cleanup.
- **Risks**:
  - Explicitly not thread-safe cleanup path; misuse in concurrent contexts is dangerous.
  - Cleanup ordering is contract-critical.
- **Study notes**:
  - Cross-read with `ucln_cmn.h/.cpp` to see actual order and registration storage.

## `sources/gaming/wine/libs/icucommon/ucln_cmn.cpp`

- **Purpose**: Common-library cleanup implementation and dispatch for per-library and per-common-component cleanup functions.
- **Important symbols/configuration**:
  - Registries: `gCommonCleanupFunctions[]`, `gLibCleanupFunctions[]`.
  - Entry points: `uprv_u_cleanup()`, public `u_cleanup()`, `ucln_cleanupOne()`, `ucln_lib_cleanup()`.
  - Registration: `ucln_common_registerCleanup()` (mutex special-case for `UCLN_COMMON_MUTEX`), `ucln_registerCleanup()`.
  - MSFT change: `u_cleanup()` is no-op when `ICU_DATA_DIR_WINDOWS` is defined.
- **Dependencies**: `uclean.h`, `mutex.h`, `umutex.h`, tracing (`utracimp.h`), `ucln_imp.h` auto-cleanup glue.
- **Integration role**: Global shutdown path for ICU common state/caches/mutexes.
- **Risks**:
  - Thread-safety caveats and global-state mutation during shutdown.
  - Platform-conditional no-op behavior can mask expected cleanup in some builds.
  - Ordering mistakes can leak or crash due to dependency inversion.
- **Study notes**:
  - Follow two-phase cleanup loop: library types first, then common-function slots.
  - Review comments around ticket 10295 for lock/`call_once` recursion context.

## `sources/gaming/wine/libs/icucommon/ucln_cmn.h`

- **Purpose**: Declares common cleanup function IDs and registration/cleanup internals.
- **Important symbols/configuration**:
  - `ECleanupCommonType` ordered list (must reflect cleanup order), ending with `UCLN_COMMON_MUTEX` and `UCLN_COMMON_COUNT`.
  - APIs: `utrace_cleanup()`, `ucln_lib_cleanup()`, `ucln_common_registerCleanup()`.
- **Dependencies**: `ucln.h`, `unicode/utypes.h`.
- **Integration role**: Central index contract used by common subsystems to register teardown callbacks.
- **Risks**:
  - Enum reorder/regression can break implicit dependency ordering.
- **Study notes**:
  - Treat enum order as ABI/behavioral contract, not cosmetic list.

## `sources/gaming/wine/libs/icucommon/ucln_imp.h`

- **Purpose**: Platform/compiler-specific auto-cleanup wiring (`atexit`, `DllMain`, destructor attributes, custom hooks).
- **Important symbols/configuration**:
  - Compile-time switches: `UCLN_NO_AUTO_CLEANUP`, `UCLN_AUTO_LOCAL`, `UCLN_AUTO_ATEXIT`, `UCLN_FINI`, `U_PLATFORM_HAS_WIN32_API`.
  - `UCLN_CLEAN_ME_UP` maps to `u_cleanup()` for common or `ucln_cleanupOne(UCLN_TYPE)` for others.
  - Includes inline Windows `DllMain` stub when relevant.
- **Dependencies**: `ucln.h`, `stdlib.h`, and possibly `windows.h`.
- **Integration role**: Ensures cleanup runs automatically at process/module termination per platform policy.
- **Risks**:
  - Header is intentionally single-include; misuse triggers compile error.
  - Auto-cleanup ordering vs other subsystems (`atexit`) is not guaranteed.
  - `windows.h` inclusion constraints can break builds if compilation flags mismatch.
- **Study notes**:
  - Map which macro path is active in this build to understand real cleanup trigger behavior.

## `sources/gaming/wine/libs/icucommon/ucmndata.cpp`

- **Purpose**: Validation and lookup logic for ICU common data packages with two TOC formats (`CmnD` offset-based, `ToCP` pointer-based).
- **Important symbols/configuration**:
  - Endian-safe helpers: `udata_getHeaderSize()`, `udata_getInfoSize()`.
  - Prefix-aware binary search helpers for TOC lookup.
  - Dispatch tables: `CmnDFuncs`, `ToCPFuncs`.
  - Validator/initializer: `udata_checkCommonData()` sets `udm->vFuncs` and `udm->toc`.
- **Dependencies**: `unicode/udata.h`, `ucmndata.h`, `udatamem.h`, C string helpers.
- **Integration role**: Core of packaged ICU data access (resources/converters/tables) from one mapped blob.
- **Risks**:
  - Pointer TOC format is legacy and relocation-unfriendly (commented as removable).
  - Strict header/format checks reject incompatible package metadata.
  - Length inference for final entry may be `-1`; callers must tolerate unknown length.
- **Study notes**:
  - Understand how `UDataMemory` function pointers abstract TOC type differences.
  - Prefix-length optimization is a targeted perf trick in repeated `strcmp` during binary search.

## `sources/gaming/wine/libs/icucommon/ucmndata.h`

- **Purpose**: Internal common-data structures and function-pointer interface declarations.
- **Important symbols/configuration**:
  - Data package naming: `COMMON_DATA_NAME` with Windows OS ICU override (`"icudtl"` when `ICU_DATA_DIR_WINDOWS`).
  - Structures: `MappedData`, `DataHeader`, `UDataOffsetTOCEntry`, `UDataOffsetTOC`.
  - Virtualized lookup interface: `LookupFn`, `NumEntriesFn`, `commonDataFuncs`.
  - API: `udata_checkCommonData()`.
- **Dependencies**: `unicode/udata.h`, `umapfile.h`.
- **Integration role**: Shared contract used by data-loader internals to validate and access packaged data entries.
- **Risks**:
  - Header layout and offsets are binary-format sensitive.
  - Build-time macro changes alter package-name resolution behavior.
- **Study notes**:
  - Pair with `ucmndata.cpp` to see concrete implementations of `Lookup`/`NumEntries`.

## `sources/gaming/wine/libs/icucommon/ucnv.cpp`

- **Purpose**: Main converter API implementation: open/close/clone/reset, to/from Unicode conversion, callbacks, overflow/pivot handling, convenience wrappers, metadata helpers.
- **Important symbols/configuration**:
  - Converter lifecycle: `ucnv_open*`, `ucnv_close`, `ucnv_safeClone`, `ucnv_clone`.
  - Stateful reset path: `_reset()` with `UConverterResetChoice`.
  - Core conversion engines: `_fromUnicodeWithCallback`, `_toUnicodeWithCallback`.
  - Overflow buffers: `ucnv_outputOverflowFromUnicode`, `ucnv_outputOverflowToUnicode`.
  - Cross-converter pipeline: `ucnv_convertEx` (pivot buffer, optional direct UTF-8 fast path).
  - Convenience wrappers: `ucnv_fromUChars`, `ucnv_toUChars`, `ucnv_convert`, algorithmic conversion helpers.
  - Misc utilities: signature detection (`ucnv_detectUnicodeSignature`), pending counts, ambiguity/file-separator fixes, fallback toggles.
- **Dependencies**: `ucnv_imp.h` internals, callback headers, UTF/UTF-16 macros, converter builder/data modules, tracing/memory/string utilities.
- **Integration role**: Central runtime for all charset conversions in ICU; many higher-level APIs depend on this behavior.
- **Risks**:
  - Extremely stateful logic (replay buffers, callbacks, offsets, flush semantics) is error-prone under partial input/streaming.
  - Overflow/error callback interplay can create subtle behavior differences across converter implementations.
  - `safeClone` alignment/memory ownership and callback clone hooks require strict correctness.
  - Multiple platform/config guards (`UCONFIG_NO_CONVERSION`, legacy conversion switches) change reachable code paths significantly.
- **Study notes**:
  - Start with `ucnv_fromUnicode`/`ucnv_toUnicode` wrappers, then drill into `_withCallback` loops.
  - Trace one streaming conversion with partial multibyte input to understand replay/flush behavior.
  - Compare direct UTF-8 path in `ucnv_convertEx` vs pivot path for performance/debug implications.

